"""Compare IFC-native, native files with a crosswalk, and Staging Exchange."""

import json
import re
import subprocess
import tempfile
from pathlib import Path

import ifcopenshell
import ifcopenshell.validate

from exchange import elapsed_lag
from run import FIXTURES, HERE, compare, native_ifc, projected_point, read_schedule, run


def ifc_guid(number):
    # Reproducible GUIDs for additional entities in this synthetic benchmark.
    return f"{number:022}"


def build_ifc_baseline(ifc_path, facts, output, *, duration_type="ELAPSEDTIME"):
    """Encode equivalent facts in IFC entities, with no ORBIT properties."""
    model = ifcopenshell.open(str(ifc_path))
    element = model.by_guid(facts["assetGuid"])
    edge = facts["precedence"]
    assignment, = model.by_type("IfcRelAssignsToProcess")
    delivery = assignment.RelatingProcess
    delivery.Identification = edge["successorUid"]
    prepare = model.create_entity("IfcTask", GlobalId=ifc_guid(8), Name="Prepare staging area",
                                  Identification=edge["predecessorUid"], IsMilestone=False)
    model.create_entity("IfcRelSequence", GlobalId=ifc_guid(9), RelatingProcess=prepare, RelatedProcess=delivery,
                        SequenceType="FINISH_START", TimeLag=model.create_entity(
                            "IfcLagTime", LagValue=model.create_entity("IfcDuration", f"PT{edge['elapsedLagMinutes']}M"),
                            DurationType=duration_type))
    for number, role, objects in ((10, "model", [element]), (11, "schedule", [prepare, delivery])):
        document = model.create_entity("IfcDocumentInformation", Identification=role, Name=f"Source {role}",
                                       Location=facts[f"{role}Uri"], Revision=facts[f"{role}Revision"])
        model.create_entity("IfcRelAssociatesDocument", GlobalId=ifc_guid(number),
                            RelatedObjects=objects, RelatingDocument=document)
    logger = ifcopenshell.validate.json_logger()
    ifcopenshell.validate.validate(model, logger)
    if logger.statements:
        raise ValueError(f"IFC-native baseline failed validation: {logger.statements}")
    model.write(str(output))


def read_ifc_baseline(path, guid):
    model = ifcopenshell.open(str(path))
    assessment = native_ifc(path, guid)
    assessment["documents"] = {
        link.RelatingDocument.Identification: {
            "revision": link.RelatingDocument.Revision, "uri": link.RelatingDocument.Location,
            "associated": sorted(getattr(obj, "Identification", None) or obj.GlobalId for obj in link.RelatedObjects),
        }
        for link in model.by_type("IfcRelAssociatesDocument")
    }
    assessment["precedence"] = [
        {"predecessor": row.RelatingProcess.Identification, "successor": row.RelatedProcess.Identification,
         "type": row.SequenceType, "lag": row.TimeLag.LagValue.wrappedValue, "durationType": row.TimeLag.DurationType}
        for row in model.by_type("IfcRelSequence")
    ]
    return assessment


def comparable_facts(model, schedule, asset_guid, crs, position, activity, predecessor, successor, lag):
    return {
        "assetGuid": asset_guid,
        "modelRevision": model["revision"],
        "modelUri": model["uri"],
        "scheduleRevision": schedule["revision"],
        "scheduleUri": schedule["uri"],
        "position": {"crs": crs, "eastNorthMetres": position},
        "stagingActivityUid": activity,
        "precedence": {"predecessorUid": predecessor, "successorUid": successor,
                       "type": "finish-to-start", "elapsedLagMinutes": lag},
    }


def orbit_facts(document):
    sources = {row["id"]: row for row in document["sources"]}
    activities = {row["id"]: row for row in document["activities"]}
    asset, = document["assets"]
    link, = document["stagingLinks"]
    predecessor, = document["precedence"]
    task = activities[link["activity"]]
    return comparable_facts(
        sources[asset["source"]], sources[task["source"]], asset["nativeId"],
        asset["position"]["crs"], asset["position"]["eastNorthMetres"], task["nativeId"],
        activities[predecessor["predecessor"]]["nativeId"], activities[predecessor["successor"]]["nativeId"],
        predecessor["elapsedLagMinutes"],
    )


def ifc_facts(observation):
    document_model = observation["documents"]["model"]
    document_schedule = observation["documents"]["schedule"]
    guid = observation["elementGuid"]
    activity, = observation["assignments"]
    edge, = observation["precedence"]
    if guid not in document_model["associated"] or not {activity, edge["predecessor"], edge["successor"]}.issubset(
        document_schedule["associated"]
    ):
        raise ValueError("IFC document association failed to preserve provenance scope.")
    duration = re.fullmatch(r"PT(\d+)M", edge["lag"])
    if edge["type"] != "FINISH_START" or edge["durationType"] != "ELAPSEDTIME" or not duration:
        raise ValueError("The IFC edge did not preserve the expected elapsed precedence.")
    return comparable_facts(document_model, document_schedule, guid, observation["conversion"]["crs"],
                            projected_point(observation)[:2], activity, edge["predecessor"], edge["successor"],
                            int(duration.group(1)))


def cross_read_ifc(source, destination, guid):
    node = subprocess.check_output(
        ["node", str(HERE / "read-ifc.mjs"), str(source), str(destination), guid, "comparison"],
        text=True,
    )
    return json.loads(node), read_ifc_baseline(destination, guid)


def main():
    with tempfile.TemporaryDirectory(prefix="orbit-independent-comparison-") as directory:
        output = Path(directory)
        pilot = run(output)
        source_ifc = FIXTURES / "site.ifc"
        config = json.loads((output / "exchange-inputs.json").read_text(encoding="utf-8"))
        produced = json.loads((output / "staging-exchange.json").read_text(encoding="utf-8"))
        inputs = json.loads((FIXTURES / "pilot.json").read_text(encoding="utf-8"))
        elapsed = json.loads((FIXTURES / "elapsed-schedule.json").read_text(encoding="utf-8"))
        expected = comparable_facts(
            config["provenance"]["model"], config["provenance"]["schedule"], inputs["link"]["elementGuid"],
            inputs["expected"]["crs"], inputs["expected"]["projectedPoint"][:2], inputs["link"]["scheduleTaskUid"],
            elapsed["predecessorUid"], elapsed["taskUid"], elapsed["lagTenthsOfAMinute"] // 10,
        )
        orbit = orbit_facts(produced)
        compare("ORBIT result", orbit, expected)

        # Apply the pilot crosswalk to the retained source-native files.
        raw_model = native_ifc(source_ifc, config["elementGuid"])
        schedule = read_schedule(output / "elapsed-mpxj.xml", config["taskUid"])
        edge, = schedule["predecessors"]
        if raw_model["assignments"] == [schedule["taskUid"]]:
            raise ValueError("The missing-crosswalk negative case no longer discriminates the source identities.")
        if pilot["crosswalk"]["scoped"]["status"] != "resolved":
            raise ValueError("The explicit source-scoped crosswalk did not resolve the activity.")
        sidecar = comparable_facts(
            config["provenance"]["model"], config["provenance"]["schedule"], raw_model["elementGuid"],
            raw_model["conversion"]["crs"], projected_point(raw_model)[:2], schedule["taskUid"],
            edge["uid"], schedule["taskUid"], elapsed_lag(edge),
        )
        compare("Native files with a crosswalk", sidecar, expected)

        # Give the native IFC baseline the same facts from the raw-source read.
        # The published fixture supplies comparison values, not the IFC serialization.
        ifc_input = output / "ifc-native-baseline.ifc"
        ifc_rewrite = output / "ifc-native-rewrite.ifc"
        build_ifc_baseline(source_ifc, sidecar, ifc_input)
        node, native = cross_read_ifc(ifc_input, ifc_rewrite, config["elementGuid"])
        compare("IFC baseline read by web-ifc", ifc_facts(node), expected)
        compare("IFC baseline read after web-ifc rewrite", ifc_facts(native), expected)

        original_edge, = pilot["schedules"]["source"]["predecessors"]
        compare("Original schedule lag in working hours", original_edge["lagFormat"], "5")
        work_minutes, fraction = divmod(original_edge["lagTenthsOfAMinute"], 10)
        compare("Whole-minute control lag", fraction, 0)
        work_facts = {**sidecar, "precedence": {**sidecar["precedence"], "elapsedLagMinutes": work_minutes}}
        work_ifc = output / "working-time-baseline.ifc"
        build_ifc_baseline(source_ifc, work_facts, work_ifc, duration_type="WORKTIME")
        node, native = cross_read_ifc(work_ifc, output / "working-time-rewrite.ifc", config["elementGuid"])
        work_edge = [{"predecessor": original_edge["uid"], "successor": schedule["taskUid"],
                      "type": "FINISH_START", "durationType": "WORKTIME", "lag": f"PT{work_minutes}M"}]
        for reading in (node, native):
            compare("IFC working-time variant", reading["precedence"], work_edge)

        print(json.dumps({
            "scenario": "synthetic-staging-exchange",
            "fieldGroups": sorted(expected),
            "comparisons": {
                "staging-exchange-0.1.0": {"preserved": len(expected), "testedFields": len(expected)},
                "native-files-with-crosswalk": {"preserved": len(expected), "testedFields": len(expected)},
                "ifc4x3-native": {"preserved": len(expected), "testedFields": len(expected)},
            },
            "withoutCrosswalk": "unresolved-staging-activity",
            "qualifications": {
                "externalSchedulePreservesClosure": bool(pilot["schedules"]["source"]["exceptions"]),
                "externalScheduleCalendarSupport": "calendar fields remain in the native schedule",
                "orbitWorkingLag": "rejected",
                "ifcWorkingLag": {"preservedWorkMinutes": work_minutes, "durationType": "WORKTIME"},
            },
        }, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
