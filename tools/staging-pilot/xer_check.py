"""Inspect the selected tabular XER records independently of MPXJ."""

import re
from collections import Counter
from decimal import Decimal
from pathlib import Path

TABLES = {"PROJECT", "TASK", "TASKPRED", "CALENDAR"}
NONWORKING_DAY = re.compile(r"\(0\|\|\d+\(d\|(\d+)\)\(\)\)")


def read_tables(path):
    version = None
    table = None
    fields = ()
    tables = {name: [] for name in TABLES}
    ended = False
    with Path(path).open(encoding="cp1252") as source:
        for number, line in enumerate(source, 1):
            record, *values = line.rstrip("\r\n").split("\t")
            if number == 1 and record == "ERMHDR":
                version = values[0]
            elif record == "%T":
                table = values[0]
                fields = ()
            elif record == "%F" and table in TABLES:
                fields = values
                if len(set(fields)) != len(fields):
                    raise ValueError(f"Duplicate {table} field in {path.name}.")
            elif record == "%R" and table in TABLES:
                if not fields or len(values) > len(fields):
                    raise ValueError(f"Unexpected {table} row width in {path.name}, line {number}.")
                tables[table].append(dict(zip(fields, values, strict=False)))
            elif record == "%E":
                ended = True
                break
    if not version or not ended:
        raise ValueError(f"Incomplete XER header or end marker: {path.name}")
    return version, tables


def unique(rows, key, label):
    records = {key(row): row for row in rows}
    if len(records) != len(rows):
        raise ValueError(f"Duplicate {label} identifier.")
    return records


def nonworking_dates(calendar_data):
    _, marker, exceptions = calendar_data.partition("Exceptions()")
    if not marker:
        raise ValueError("Calendar exception section missing.")
    dates = NONWORKING_DAY.findall(exceptions)
    if NONWORKING_DAY.sub("", exceptions) != "())))":
        raise ValueError("Calendar contains an exception shape outside the benchmark reader.")
    if len(dates) != len(set(dates)):
        raise ValueError("Duplicate calendar closure date.")
    return frozenset(dates)


def project_records(path):
    version, tables = read_tables(path)
    projects = unique(tables["PROJECT"], lambda item: item["proj_id"], "project")
    if len(projects) != 1:
        raise ValueError("The benchmark takes a single-project schedule.")
    activities = unique(tables["TASK"], lambda item: (item["proj_id"], item["task_id"]), "activity")
    calendars = unique(tables["CALENDAR"], lambda item: item["clndr_id"], "calendar")
    links = Counter()
    for row in tables["TASKPRED"]:
        predecessor = (row["pred_proj_id"], row["pred_task_id"])
        successor = (row["proj_id"], row["task_id"])
        if predecessor not in activities or successor not in activities:
            raise ValueError("Precedence references an activity outside the export.")
        lag = Decimal(row["lag_hr_cnt"])
        if not lag.is_finite():
            raise ValueError("Precedence lag must be a finite decimal.")
        links[predecessor, successor, row["pred_type"], lag] += 1
    for key, activity in activities.items():
        if key[0] not in projects or activity["clndr_id"] not in calendars:
            raise ValueError("Activity references an unknown project or calendar.")
    return version, {
        "projects": {key: row["proj_short_name"] for key, row in projects.items()},
        "activities": {key: (row["task_code"], row["clndr_id"]) for key, row in activities.items()},
        "precedence": links,
        "calendars": {key: nonworking_dates(row["clndr_data"]) for key, row in calendars.items()},
    }


def counts(records):
    return {
        "projects": len(records["projects"]),
        "activities": len(records["activities"]),
        "precedenceLinks": records["precedence"].total(),
        "calendars": len(records["calendars"]),
        "calendarClosures": sum(map(len, records["calendars"].values())),
        "nonzeroLags": sum(count for (*_, lag), count in records["precedence"].items() if lag != 0),
    }


def differences(source, output):
    """Count changed record keys without publishing third-party schedule content."""
    result = {}
    for name, before in source.items():
        after = output[name]
        missing = before.keys() - after.keys()
        added = after.keys() - before.keys()
        changed = {key for key in before.keys() & after.keys() if before[key] != after[key]}
        result[name] = {"missing": len(missing), "added": len(added), "changed": len(changed)}
    return result
