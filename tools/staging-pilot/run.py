"""Run the staging fixture through independent IFC and schedule code paths."""

import argparse
import hashlib
import json
import math
import subprocess
import sys
import tempfile
from importlib.metadata import version
from pathlib import Path
from xml.etree import ElementTree

import ifcopenshell
import jpype
import jpype.imports
import mpxj  # Registers the MPXJ classpath before the JVM starts.

from exchange import MappingLoss, build_exchange, elapsed_lag
from gis import check_horizontal_crs

HERE = Path(__file__).resolve().parent
FIXTURES = HERE.parents[1] / "examples" / "staging-pilot"
XML_NS = {"p": "http://schemas.microsoft.com/project"}


def native_ifc(path, element_guid, export=None):
    model = ifcopenshell.open(str(path))
    project, = model.by_type("IfcProject")
    element = model.by_guid(element_guid)
    conversions = model.by_type("IfcMapConversion")
    conversion = None
    if conversions:
        mapping, = conversions
        conversion = {
            "crs": mapping.TargetCRS.Name,
            "mapUnit": mapping.TargetCRS.MapUnit.Name,
            "values": [mapping.Eastings, mapping.Northings, mapping.OrthogonalHeight,
                       mapping.XAxisAbscissa, mapping.XAxisOrdinate, mapping.Scale],
        }
    result = {
        "schema": model.schema_identifier,
        "projectGuid": project.GlobalId,
        "elementGuid": element.GlobalId,
        "localUnit": project.UnitsInContext.Units[0].Name,
        "localPoint": list(element.ObjectPlacement.RelativePlacement.Location.Coordinates),
        "assignments": [
            link.RelatingProcess.Identification
            for link in model.by_type("IfcRelAssignsToProcess")
            if element in link.RelatedObjects
        ],
        "conversion": conversion,
    }
    if export:
        model.write(str(export))
    return result


def wasm_ifc(path, element_guid, export=None):
    result = subprocess.run(
        ["node", str(HERE / "read-ifc.mjs"), str(path), str(export) if export else "-", element_guid],
        capture_output=True, text=True, check=False,
    )
    if result.returncode:
        raise ValueError(f"web-ifc failed for {path.name}: {result.stderr.strip()}")
    return json.loads(result.stdout)


def projected_point(model):
    conversion = model["conversion"]
    if conversion is None:
        return None
    east, north, height, axis_x, axis_y, scale = conversion["values"]
    length = math.hypot(axis_x, axis_y)
    cosine, sine = axis_x / length, axis_y / length
    x, y, z = model["localPoint"]
    return [
        east + scale * (cosine * x - sine * y),
        north + scale * (sine * x + cosine * y),
        height + scale * z,
    ]


def by_xml_uid(parent, xpath, uid):
    matches = [row for row in parent.findall(xpath, XML_NS) if text(row, "UID") == uid]
    if len(matches) != 1:
        raise ValueError(f"Expected one XML record for UID {uid}, found {len(matches)}")
    return matches[0]


def text(element, field):
    return element.findtext(f"p:{field}", namespaces=XML_NS)


def read_schedule(path, target_uid):
    """Use ElementTree as a fixture-specific reader independent of MPXJ."""
    root = ElementTree.parse(path).getroot()
    task = by_xml_uid(root, "p:Tasks/p:Task", target_uid)
    calendar_uid = text(task, "CalendarUID")
    calendar = by_xml_uid(root, "p:Calendars/p:Calendar", calendar_uid)
    dependencies = []
    for row in task.findall("p:PredecessorLink", XML_NS):
        if text(row, "CrossProject") not in (None, "0", "false"):
            raise MappingLoss("Cross-project precedence is outside the staging exchange.")
        predecessor_uid = text(row, "PredecessorUID")
        by_xml_uid(root, "p:Tasks/p:Task", predecessor_uid)
        dependencies.append({
            "uid": predecessor_uid,
            "type": text(row, "Type"),
            "lagTenthsOfAMinute": int(text(row, "LinkLag")),
            "lagFormat": text(row, "LagFormat"),
        })
    exceptions = []
    for exception in calendar.findall("p:Exceptions/p:Exception", XML_NS):
        start = exception.findtext("p:TimePeriod/p:FromDate", namespaces=XML_NS)
        end = exception.findtext("p:TimePeriod/p:ToDate", namespaces=XML_NS)
        working = text(exception, "DayWorking")
        if not start or not end or working not in {"0", "1"}:
            raise ValueError("Expected both calendar exception dates and a working flag.")
        exceptions.append({"from": start, "to": end, "working": working == "1"})
    return {
        "taskUid": text(task, "UID"), "calendarUid": calendar_uid,
        "predecessors": dependencies, "exceptions": exceptions,
    }


def write_schedule(source, destination):
    """Read and rewrite the MSPDI document through MPXJ's project model."""
    if not jpype.isJVMStarted():
        jpype.startJVM()
    from org.mpxj.mspdi import MSPDIReader, MSPDIWriter

    project = MSPDIReader().read(str(source))
    MSPDIWriter().write(project, str(destination))


def compare(label, actual, expected):
    if actual != expected:
        raise ValueError(f"{label}: expected {expected!r}, got {actual!r}")


def fingerprint(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def resolve_link(activities, task_uid, project_key=None):
    matches = [
        activity for activity in activities
        if activity["taskUid"] == task_uid
        and (project_key is None or activity["projectKey"] == project_key)
    ]
    if len(matches) != 1:
        return {"status": "missing" if not matches else "ambiguous", "matches": len(matches)}
    return {"status": "resolved", "matches": 1, "activity": matches[0]}


def exchange_round_trip(output, ifc_path, schedule_path, source_schedule, model, model_revision, expected):
    try:
        for predecessor in source_schedule["predecessors"]:
            elapsed_lag(predecessor)
    except MappingLoss as error:
        rejected = str(error)
    else:
        raise ValueError("Expected the original working-time lag to be rejected.")

    variant = json.loads((FIXTURES / "elapsed-schedule.json").read_text(encoding="utf-8"))
    tree = ElementTree.parse(schedule_path)
    task = by_xml_uid(tree.getroot(), "p:Tasks/p:Task", variant["taskUid"])
    predecessor, = [
        link for link in task.findall("p:PredecessorLink", XML_NS)
        if text(link, "PredecessorUID") == variant["predecessorUid"]
    ]
    compare("Source lag format", text(predecessor, "LagFormat"), variant["sourceLagFormat"])
    compare("Source lag amount", int(text(predecessor, "LinkLag")), variant["lagTenthsOfAMinute"])
    predecessor.find("p:LagFormat", XML_NS).text = variant["elapsedLagFormat"]
    variant_path = output / "elapsed-input.xml"
    tree.write(variant_path, encoding="utf-8", xml_declaration=True)
    rewritten = output / "elapsed-mpxj.xml"
    write_schedule(variant_path, rewritten)
    schedule = read_schedule(rewritten, variant["taskUid"])
    position = projected_point(model)[:2]
    provenance = {
        "model": {"system": "Synthetic IFC model", "revision": model_revision,
                  "uri": "urn:orbit:pilot:staging-model:site"},
        "schedule": {"system": "Synthetic MSPDI schedule", "revision": variant["revision"],
                     "uri": "urn:orbit:pilot:staging-schedule:elapsed-lag-01"},
    }
    exchange = build_exchange(model, schedule, position, provenance)
    exchange_path = output / "staging-exchange.json"
    exchange_path.write_text(json.dumps(exchange, indent=2, allow_nan=False) + "\n", encoding="utf-8")
    parameters = output / "exchange-inputs.json"
    parameters.write_text(json.dumps({"elementGuid": model["elementGuid"], "taskUid": variant["taskUid"],
                                      "provenance": provenance}), encoding="utf-8")
    rejected_path = output / "rejected-working-time.json"
    refused = subprocess.run(["node", str(HERE / "write-exchange.mjs"), str(ifc_path), str(schedule_path),
                              str(parameters), str(rejected_path)], check=False, capture_output=True, text=True)
    if refused.returncode == 0 or rejected_path.exists() or "outside the elapsed-time" not in refused.stderr:
        raise ValueError("The independent producer must reject the original working-time predecessor.")
    js_path = output / "staging-exchange-node.json"
    subprocess.run(["node", str(HERE / "write-exchange.mjs"), str(ifc_path), str(variant_path),
                    str(parameters), str(js_path)], check=True)
    compare("Independent producers", json.loads(js_path.read_text(encoding="utf-8")), exchange)
    consumed = {}
    for produced in (exchange_path, js_path):
        validation = subprocess.run([sys.executable, str(HERE.parent / "validate.py"), "--staging-exchange",
                                     str(produced)], capture_output=True, text=True, check=False)
        if validation.returncode:
            raise ValueError(f"Rejected generated file {produced.name}: {validation.stdout}{validation.stderr}")
        result = subprocess.check_output(["node", str(HERE / "read-exchange.mjs"), str(produced)], text=True)
        consumed[produced.name] = json.loads(result)
    expected_consumer = {
        "links": [{"modelRevision": model_revision, "scheduleRevision": variant["revision"],
                   "elementGuid": model["elementGuid"], "activityUid": variant["taskUid"],
                   "position": {"crs": expected["crs"], "eastNorthMetres": expected["projectedPoint"][:2]}}],
        "precedence": [{"predecessorUid": variant["predecessorUid"], "successorUid": variant["taskUid"],
                        "type": "finish-to-start", "elapsedLagMinutes": variant["lagTenthsOfAMinute"] // 10}],
    }
    for filename, view in consumed.items():
        compare(f"Independent consumer of {filename}", view, expected_consumer)
    return {"artifact": exchange_path.name, "profile": exchange["profile"], "version": exchange["version"],
            "workingTimeLagRejected": {"python": rejected, "node": True},
            "elapsedSourceSha256": fingerprint(variant_path),
            "consumer": expected_consumer, "validatedArtifacts": list(consumed)}


def run(output):
    fixture = json.loads((FIXTURES / "pilot.json").read_text(encoding="utf-8"))
    model, schedule, link, expected = (fixture[key] for key in ("model", "schedule", "link", "expected"))
    ifc_path = FIXTURES / model["file"]
    schedule_path = FIXTURES / schedule["file"]
    element_guid = link["elementGuid"]
    uid = link["scheduleTaskUid"]

    native_export = output / "ifcopenshell.ifc"
    wasm_export = output / "web-ifc.ifc"
    observations = {
        "ifcopenshell-source": native_ifc(ifc_path, element_guid, native_export),
        "web-ifc-source": wasm_ifc(ifc_path, element_guid, wasm_export),
        "web-ifc-reading-ifcopenshell": wasm_ifc(native_export, element_guid),
        "ifcopenshell-reading-web-ifc": native_ifc(wasm_export, element_guid),
    }
    residuals = {}
    for name, reading in observations.items():
        compare(name, reading, {
            "schema": expected["schema"], "projectGuid": model["projectGuid"],
            "elementGuid": element_guid, "localUnit": expected["localUnit"],
            "localPoint": expected["localPoint"], "assignments": [link["ifcTaskIdentification"]],
            "conversion": {"crs": expected["crs"], "mapUnit": expected["mapUnit"], "values": expected["mapConversion"]},
        })
        residuals[name] = math.dist(projected_point(reading), expected["projectedPoint"])
        if residuals[name] > expected["toleranceMetres"]:
            raise ValueError(f"{name}: spatial residual {residuals[name]} exceeds tolerance")

    exported = observations["ifcopenshell-reading-web-ifc"]
    gis = check_horizontal_crs(
        exported["conversion"]["crs"], projected_point(exported), expected["toleranceMetres"]
    )

    unlocated = output / "missing-map-conversion.ifc"
    incomplete = ifcopenshell.open(str(ifc_path))
    incomplete.remove(incomplete.by_type("IfcMapConversion")[0])
    incomplete.write(str(unlocated))
    compare("IfcOpenShell without transform", projected_point(native_ifc(unlocated, element_guid)), None)
    compare("web-ifc without transform", projected_point(wasm_ifc(unlocated, element_guid)), None)

    rewritten = output / "mpxj.xml"
    write_schedule(schedule_path, rewritten)
    schedule_readings = {name: read_schedule(path, uid) for name, path in (
        ("source", schedule_path), ("mpxj-rewrite", rewritten),
    )}
    for name, reading in schedule_readings.items():
        exceptions = [
            {"startDate": exception["from"][:10], "endDate": exception["to"][:10], "working": exception["working"]}
            for exception in reading["exceptions"]
        ]
        compare(name, {**reading, "exceptions": exceptions}, {
            "taskUid": uid, "calendarUid": expected["calendarUid"],
            "predecessors": [expected["predecessor"]], "exceptions": [expected["exception"]],
        })

    project_key = schedule["projectKey"]
    second_schedule = output / "second-project.xml"
    second_project = ElementTree.parse(schedule_path)
    second_project.getroot().find("p:Name", XML_NS).text = "Second synthetic project"
    second_project.write(second_schedule, encoding="utf-8", xml_declaration=True)
    second_uid = read_schedule(second_schedule, uid)["taskUid"]
    activity = {"projectKey": project_key, "taskUid": schedule_readings["mpxj-rewrite"]["taskUid"]}
    activities = [activity, {"projectKey": "second-project", "taskUid": second_uid}]
    scoped = resolve_link(activities, uid, project_key)
    unscoped = resolve_link(activities, uid)
    missing = resolve_link(activities, uid, "absent-project")
    compare("project-scoped link", scoped, {"status": "resolved", "matches": 1, "activity": activity})
    compare("unscoped link", unscoped, {"status": "ambiguous", "matches": 2})
    compare("missing link", missing, {"status": "missing", "matches": 0})
    contract = exchange_round_trip(output, ifc_path, schedule_path, schedule_readings["source"],
                                   exported, model["revision"], expected)
    return {
        "tools": {
            "ifcopenshell": version("ifcopenshell"), "mpxj": version("mpxj"),
            "python": sys.version.split()[0],
            "java": str(jpype.JClass("java.lang.System").getProperty("java.version")),
            "node": subprocess.check_output(["node", "--version"], text=True).strip(),
            "web-ifc": json.loads((HERE / "node_modules/web-ifc/package.json").read_text())["version"],
        },
        "sourceEvidence": {
            "model": {**model, "sha256": fingerprint(ifc_path)},
            "schedule": {**schedule, "sha256": fingerprint(schedule_path)},
        },
        "ifc": observations, "spatialResidualMetres": residuals,
        "horizontalGisCheck": gis,
        "fixtureAxisOrder": expected["axes"],
        "missingTransform": "unresolved",
        "schedules": schedule_readings,
        "crosswalk": {"elementGuid": element_guid, "scoped": scoped, "unscoped": unscoped, "missing": missing},
        "stagingExchange": contract,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, help="Retain the generated files in a new directory.")
    args = parser.parse_args()
    if args.output:
        args.output.mkdir()
        result = run(args.output)
    else:
        with tempfile.TemporaryDirectory(prefix="orbit-pilot-") as directory:
            result = run(Path(directory))
    print(json.dumps(result, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
