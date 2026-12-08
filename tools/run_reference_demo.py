"""Run the pinned Python, TypeScript, adapter, viewer and agent exchange checks."""

import argparse
import json
import math
import subprocess
import sys
from pathlib import Path

from orbit_adapters.gis import browse_features, read_geojson
from orbit_adapters.ifc import read_ifc
from orbit_adapters.p6 import read_p6
from orbit_planner import Agent, Reviewer
from orbit_sdk import Document, validate


ROOT = Path(__file__).resolve().parents[1]


def read(path):
    return json.loads(path.read_text(encoding="utf-8"))


def require(condition, name):
    if not condition:
        raise AssertionError(name)


def typescript(cli, raw, action):
    proc = subprocess.run(["node", str(cli), action, "-"], input=raw, capture_output=True, check=False)
    if not proc.stdout:
        raise RuntimeError(proc.stderr.decode())
    return json.loads(proc.stdout)


def compare_sdks(cli):
    reviewed = [entry for entry in read(ROOT / "orbit.json")["specifications"] if
                entry["check"] == "composed-twin" or entry["schema"] == "schemas/staging-exchange-0.1.0.schema.json"]
    observations = {}
    for suite in reviewed:
        accepted = 0
        for fixture in suite["fixtures"]:
            raw = (ROOT / fixture["path"]).read_bytes()
            expected = not fixture["errors"]
            require((not validate(raw)[1]) == expected, f"Python accepted unexpected result for {fixture['path']}")
            require(typescript(cli, raw, "validate")["ok"] == expected, f"TypeScript accepted unexpected result for {fixture['path']}")
            if expected:
                require(Document(raw).inspect() == typescript(cli, raw, "inspect")["inspection"], fixture["path"])
                accepted += 1
        observations[suite["schema"].split("/")[-1]] = {"accepted":accepted,"rejected":len(suite["fixtures"])-accepted}
    return observations


def compare_adapters(cli, case, viewer):
    expected = read(case / "expected.json")
    element = read_ifc(case / "site.ifc", "urn:example:input:ifc", expected["nativeElementId"])
    p6_raw = read_p6(case / "staging.xer", "urn:example:input:p6")
    p6 = read_p6(case / "staging.xer", "urn:example:input:p6", lag_basis="working", lag_calendar="20", time_zone="America/New_York")
    control = read_geojson(case / "control.geojson", read(case / "control.geojson"), "urn:example:input:gis", 32618)
    require(not any(item["mappingDiagnostics"] for item in (element,p6,control)), "Synthetic inputs map without loss under their supplied policy")
    require(p6_raw["mappingDiagnostics"] == [{"code":"p6.lag-basis-unconfirmed","record":"1"}], "Unconfirmed lag must remain raw")
    require([row["id"] for row in p6["sourceFacts"]["activities"]] == expected["p6ActivityNativeIds"], "P6 retains both source activities")
    require(p6["sourceFacts"]["links"][0]["nativeLagHours"] == expected["p6NativeLagHours"], "P6 retains raw lag")
    point = next(row for row in element["entities"] if row["kind"] == "position")
    require(point["eastNorthMetres"] == expected["eastNorthMetres"], "IFC matches control")
    gis = next(row for row in control["entities"] if row["kind"] == "position")
    require(math.dist(gis["eastNorthMetres"], point["eastNorthMetres"]) < expected["controlToleranceMetres"], "GIS matches the IFC position")
    precedence = next(row for row in p6["entities"] if row["kind"] == "precedence")
    require(precedence["lagMinutes"] == expected["confirmedWorkingLagMinutes"], "P6 working lag retained")
    grouped = (element,p6,control)
    view = {"format":"ORBIT-COMPOSED-TWIN","specificationVersion":"0.2.0-draft.1","twinId":"urn:example:adapter-handover",
            "revision":"r1","createdAt":"2026-01-19T12:00:00Z","modules":{key:version for item in grouped for key,version in item["modules"].items()},
            "sources":[row for item in grouped for row in item["sources"]],"entities":[row for item in grouped for row in item["entities"]],
            "relationships":[{"id":"urn:example:adapter-link","type":"urn:open-orbit:relationship:related-to",
                 "source":point["target"],"target":precedence["successor"],
                 "provenance":{"source":element["sources"][0]["id"],"nativeId":"explicit-synthetic-crosswalk"}}]}
    raw = json.dumps(view, allow_nan=False).encode()
    require(Document(raw).inspect() == typescript(cli,raw,"inspect")["inspection"], "Both SDKs preserve the composed source fragments")
    layers = browse_features(Document((case / "staging-site.json").read_bytes()).value)
    types = sorted(row["geometry"]["type"] for row in layers["features"])
    require(types == expected["viewerGeometryTypes"], "Viewer expects one point and one polygon")
    require(read(viewer / "public/demo.geojson") == read(case / "viewer.geojson"), "Viewer uses the versioned example")
    return {"sources":len(view["sources"]),"crossSourceLinks":len(view["relationships"]),"ifcAndGisAgreementWithinMetres":expected["controlToleranceMetres"],
            "workingLagMinutes":precedence["lagMinutes"],"viewerGeometries":types}


def compare_agent(case, mcp, interpreter):
    raw = (case / "snapshot.json").read_bytes()
    require(raw == (mcp / "fixtures/planning-site.json").read_bytes(), "Agent clients use the same snapshot bytes")
    args, expected = read(case / "candidates.json"), read(case / "expected.json")
    require(args == read(mcp / "fixtures/candidates.json"), "Agent clients use the same candidate windows")
    agent = Agent(raw, {"read","propose"})
    scoped = agent.dispatch("search_entities", {"query":expected["query"]})
    require(scoped["matches"][0]["id"] == expected["firstSearchMatch"], "Semantic alias resolves to crane")
    current = agent.dispatch("analyze_work_package", {"package":args["package"]})
    require(current["status"] == expected["currentStatus"], "Working baseline is blocked")
    require(sorted({row["code"] for row in current["findings"]}) == expected["evidenceCodes"], "Expected evidence is surfaced")
    proposal = agent.dispatch("propose_work_window", args)
    require(proposal["window"] == expected["proposedWindow"], "First eligible candidate selected")
    require([row["status"] for row in proposal["assessed"]] == expected["candidateStatuses"], "Candidates retain blocker/unknown outcomes")
    reviewer = Reviewer("urn:example:human:superintendent", frozenset({"approve-proposals"}))
    decision = {**{key:proposal[key] for key in ("proposalSha256","snapshotSha256","action")},"reviewer":reviewer.subject,
                "decision":"approved","validFrom":"2026-01-19T10:00:00Z","validUntil":"2026-01-19T11:00:00Z"}
    checked = agent.review(proposal, decision, reviewer, "2026-01-19T10:30:00Z")
    require(checked["status"] == "approved-for-simulation" and not checked["mutationPerformed"], "Human decision covers simulation only")
    stale = agent.review(proposal, decision, reviewer, "2026-01-19T11:00:00Z")
    require(stale["status"] == "denied", "Expired decision rejected")
    foreign = subprocess.run(["node", str(mcp / "tests/independent-client.mjs"), interpreter], check=True, capture_output=True, text=True)
    output = json.loads(foreign.stdout)
    require(output["window"] == proposal["window"] and output["approvalRequired"] and output["decision"] == proposal["status"], "Independent MCP client agrees")
    return {"firstSearchMatch":scoped["matches"][0]["id"],"findings":expected["evidenceCodes"],"proposedWindow":proposal["window"],
            "review":checked["status"],"expiredReview":stale["status"],"mcpProtocol":output["protocol"],"mutationPerformed":False}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("repositories", type=Path)
    parser.add_argument("--stdio-python", default=sys.executable, help="Python executable used by the independent Node MCP client")
    args = parser.parse_args()
    locks = read(ROOT / "agent/implementation-lock.json")
    repos = args.repositories.resolve()
    for name, value in locks["repositories"].items():
        revision = subprocess.check_output(["git","-C",str(repos/name),"rev-parse","HEAD"],text=True).strip()
        require(revision == value["revision"], f"Incorrect implementation pin: {name}")
    contracts = (repos / "orbit-planner/src/orbit_planner/contracts/tools.json").read_bytes()
    require(contracts == (ROOT / "agent/tools.json").read_bytes(), "Runtime and canonical tool contracts differ")
    cli = repos / "orbit-typescript/dist/cli.js"
    examples = repos / "orbit-examples/cases"
    report = {"scope":"synthetic-reproduction","specificationRevision":locks["specificationRevision"],"sdkFixtures":compare_sdks(cli),
              "adapters":compare_adapters(cli, examples / "source-interchange", repos / "orbit-viewer"),
              "agent":compare_agent(examples / "planning", repos / "orbit-mcp", args.stdio_python)}
    print(json.dumps(report,indent=2,sort_keys=True))


if __name__ == "__main__":
    main()
