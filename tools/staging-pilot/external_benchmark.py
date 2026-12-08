"""Measure XER round-trip preservation and reproduce a published survey control."""

import argparse
import json
import math
import subprocess
import sys
import tempfile
from importlib.metadata import version
from pathlib import Path

import ifcopenshell
import jpype
from pyproj import Geod, Transformer, proj_version_str

from run import FIXTURES, HERE, fingerprint, native_ifc, projected_point, wasm_ifc
from xer_check import counts, differences, project_records

MANIFEST = FIXTURES.parent / "external-benchmark" / "sources.json"
MAX_XER_BYTES = 2_000_000


def decimal_degrees(coordinate):
    degrees, minutes, seconds, hemisphere = coordinate
    value = degrees + minutes / 60 + seconds / 3600
    return -value if hemisphere in {"W", "S"} else value


def surveyed_control(control, output):
    lon_lat = [decimal_degrees(control[key]) for key in ("longitudeDms", "latitudeDms")]
    east_north = control["eastNorthMetres"]
    projected_crs = control["projectedCrs"]
    geographic_crs = control["geographicCrs"]
    if (geographic_crs, projected_crs) != ("EPSG:6318", "EPSG:6347"):
        raise ValueError("The benchmark is defined for NAD83(2011) / UTM zone 18N.")

    transform = Transformer.from_crs(geographic_crs, projected_crs, always_xy=True)
    inverse = Transformer.from_crs(projected_crs, geographic_crs, always_xy=True)
    proj_output = {
        "projected": transform.transform(*lon_lat, errcheck=True),
        "geographic": inverse.transform(*east_north, errcheck=True),
    }
    js_output = json.loads(subprocess.check_output(
        ["node", str(HERE / "project-survey.mjs"), *(str(value) for value in (*lon_lat, *east_north))],
        text=True,
    ))
    geodesic = Geod(ellps="GRS80")
    residuals = {}
    for name, result in (("proj", proj_output), ("proj4js", js_output)):
        residuals[name] = {
            "projectedMetres": math.dist(east_north, result["projected"]),
            "geographicMetres": geodesic.inv(*lon_lat, *result["geographic"])[2],
        }

    # Place the existing synthetic IFC staging point near the surveyed control.
    # Keep its local placement and rotation. Only the CRS and map origin change.
    source = FIXTURES / "site.ifc"
    element_guid = json.loads((FIXTURES / "pilot.json").read_text(encoding="utf-8"))["link"]["elementGuid"]
    reading = native_ifc(source, element_guid)
    offset = [value - origin for value, origin in zip(projected_point(reading), reading["conversion"]["values"][:3])]
    model = ifcopenshell.open(str(source))
    conversion, = model.by_type("IfcMapConversion")
    conversion.TargetCRS.Name = projected_crs
    conversion.Eastings, conversion.Northings = (p - delta for p, delta in zip(proj_output["projected"], offset))
    control_ifc = output / "survey-anchored-synthetic.ifc"
    model.write(str(control_ifc))
    for name, read in (("ifcopenshell", native_ifc), ("web-ifc", wasm_ifc)):
        observation = read(control_ifc, element_guid)
        if observation["conversion"]["crs"] != projected_crs or observation["conversion"]["mapUnit"] != "METRE":
            raise ValueError(f"{name} did not preserve the projected CRS and metre unit.")
        residuals[name] = {"projectedMetres": math.dist(east_north, projected_point(observation)[:2])}

    tolerance = control["toleranceMetres"]
    for engine, errors in residuals.items():
        for error in errors.values():
            if not math.isfinite(error) or not 0 <= error <= tolerance:
                raise ValueError(f"{engine} exceeds {tolerance} m at survey control: {error} m")

    return {
        "controlPid": control["pid"], "coordinateEpoch": control["coordinateEpoch"],
        "geographicCrs": geographic_crs, "projectedCrs": projected_crs, "publishedEastNorthMetres": east_north,
        "toleranceMetres": tolerance, "residuals": residuals,
        "versions": {"proj": proj_version_str, "pyproj": version("pyproj"),
                     "proj4js": json.loads((HERE / "node_modules/proj4/package.json").read_text())["version"]},
    }


def schedule_round_trip(entry, source, output):
    actual_hash = fingerprint(source)
    if actual_hash != entry["sha256"]:
        raise ValueError(f"Unexpected input SHA-256 for {entry['id']}: {actual_hash}")
    original_version, original = project_records(source)
    if original_version != entry["version"] or counts(original) != entry["expected"]:
        raise ValueError(f"Unexpected source version or baseline metrics: {entry['id']}")

    if not jpype.isJVMStarted():
        jpype.startJVM()
    from org.mpxj.primavera import PrimaveraXERFileReader, PrimaveraXERFileWriter

    importer = PrimaveraXERFileReader()
    repeat = output / f"{entry['id']}-round-trip.xer"
    PrimaveraXERFileWriter().write(importer.read(str(source)), str(repeat))
    rewritten_version, rewritten = project_records(repeat)
    delta = differences(original, rewritten)
    if any(any(changes.values()) for changes in delta.values()):
        raise ValueError(f"{entry['id']} changed in a measured field: {delta}")
    # Re-import the rewritten XER through a fresh MPXJ reader as well.
    project = PrimaveraXERFileReader().read(str(repeat))
    if len(project.getCalendars()) != entry["expected"]["calendars"]:
        raise ValueError(f"Unexpected calendar count in re-imported schedule: {entry['id']}")
    return {
        "id": entry["id"], "sourceSha256": actual_hash, "sourceXerVersion": original_version,
        "outputXerVersion": rewritten_version, "counts": counts(rewritten), "differences": delta,
    }


def fetch(entry, destination):
    subprocess.run([
        "curl", "--fail", "--silent", "--show-error", "--location", "--proto", "=https",
        "--proto-redir", "=https", "--max-time", "30", "--max-filesize", str(MAX_XER_BYTES),
        "--output", str(destination), entry["url"],
    ], check=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--xer-dir", type=Path, help="Read the pinned public examples in this directory.")
    mode.add_argument("--fetch", action="store_true", help="Download the published examples to a temporary directory.")
    mode.add_argument("--survey-only", action="store_true", help="Check the published survey control offline.")
    args = parser.parse_args()
    manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
    with tempfile.TemporaryDirectory(prefix="orbit-external-benchmark-") as directory:
        work = Path(directory)
        report = {"survey": surveyed_control(manifest["control"], work)}
        if not args.survey_only:
            results = []
            for entry in manifest["xer"]:
                source = (args.xer_dir or work) / entry["file"]
                if args.fetch:
                    fetch(entry, source)
                results.append(schedule_round_trip(entry, source, work))
            report["xer"] = {"mpxjVersion": version("mpxj"), "samples": results}
    print(json.dumps(report, indent=2, sort_keys=True, allow_nan=False))


if __name__ == "__main__":
    sys.exit(main())
