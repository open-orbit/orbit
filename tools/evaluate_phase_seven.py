"""Measure selected ORBIT exchange facts and deterministic agent interface tasks."""

import argparse
import asyncio
import hashlib
import json
import subprocess
import sys
from collections import Counter, defaultdict
from pathlib import Path

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client
from orbit_planner import Agent, Reviewer
from orbit_sdk import Document


ROOT = Path(__file__).resolve().parents[1]
RESEARCH = ROOT / "research/phase-seven"
MISSING = object()


def read(path):
    return json.loads(path.read_text(encoding="utf-8"))


def guard(condition, message):
    if not condition:
        raise ValueError(message)


def encode(document):
    return json.dumps(document, allow_nan=False, separators=(",", ":")).encode("utf-8")


def compare_facts(document, facts):
    records = {key:{row["id"]:row for row in document[key]} for key in {fact["collection"] for fact in facts}}
    outcomes = {}
    counts = defaultdict(Counter)
    for fact in facts:
        row = records[fact["collection"]].get(fact["record"], {})
        actual = {key:row.get(key, MISSING) for key in fact["expected"]}
        if any(value is MISSING for value in actual.values()):
            status = "missing"
        else:
            status = "preserved" if actual == fact["expected"] else "changed"
        outcomes[fact["id"]] = status
        counts[fact["domain"]][status] += 1
    return {"facts":outcomes,"domains":{domain:{"required":sum(values.values()),"preserved":values["preserved"],
            "missing":values["missing"],"changed":values["changed"]} for domain, values in counts.items()},
            "preserved":sum(value == "preserved" for value in outcomes.values()),"required":len(outcomes)}


def roundtrip(raw, node_entry):
    def node(value):
        return subprocess.run(["node", str(ROOT / "tools/phase-seven-roundtrip.mjs"),str(node_entry)],
                              input=value, check=True, capture_output=True).stdout

    facts = read(RESEARCH / "expected-facts.json")["facts"]
    guard(len(facts) == len({fact["id"] for fact in facts}), "Fact group IDs must be unique.")
    recorded = Document(raw).value
    guard(compare_facts(recorded, facts)["preserved"] == len(facts), "Fixture does not meet the fixed expected facts.")
    value = {"python-to-typescript":json.loads(node(encode(recorded))),
             "typescript-to-python":Document(node(raw)).value}
    control = Document(raw).value
    control["relationships"] = [row for row in control["relationships"] if row["id"] != "urn:example:record:link"]
    dependency = next(row for row in control["entities"] if row["id"] == "urn:example:record:dependency")
    dependency["lagMinutes"] = 59
    altered = compare_facts(Document(encode(control)).value, facts)
    detected = {key:status for key,status in altered["facts"].items() if status != "preserved"}
    guard(detected == {"asset-activity-link":"missing", "working-lag":"changed"}, "Altered facts must be detected.")
    return {key:compare_facts(doc, facts) for key, doc in value.items()}, detected


def field(result, location):
    for key in location.split("/"):
        if isinstance(result, list) and key.isdigit() and int(key) < len(result):
            result = result[int(key)]
        elif isinstance(result, dict) and key in result:
            result = result[key]
        else:
            return MISSING
    return result


def assess(task, response, is_error):
    if is_error or task["error"]:
        return is_error == task["error"]
    if any(field(response, location) != expected for location, expected in task["expected"].items()):
        return False
    if "findingCodes" in task:
        return sorted({row["code"] for row in response["findings"]}) == task["findingCodes"]
    return True


def direct_task(agent, task):
    try:
        if task["tool"] == "discover":
            return {"names":sorted(tool["name"] for tool in agent.discover())}, False
        return agent.dispatch(task["tool"], task["arguments"]), False
    except (ValueError, PermissionError):
        return None, True


async def mcp_tasks(snapshot, scope, tasks):
    args = ["-m","orbit_mcp.server",str(snapshot)]
    if scope == "propose":
        args.append("--allow-proposals")
    params = StdioServerParameters(command=sys.executable, args=args)
    results = {}
    async with stdio_client(params) as (incoming, outgoing):
        async with ClientSession(incoming, outgoing) as client:
            initialized = await client.initialize()
            guard(initialized.protocolVersion == "2025-11-25", "Unexpected MCP protocol version.")
            for task in tasks:
                if task["tool"] == "discover":
                    response = {"names":sorted(tool.name for tool in (await client.list_tools()).tools)}
                    error = False
                else:
                    reply = await client.call_tool(task["tool"], task["arguments"])
                    response, error = reply.structuredContent, bool(reply.isError)
                results[task["id"]] = assess(task, response, error)
    return results


def approval_trials(raw, candidate):
    agent = Agent(raw, {"read","propose"})
    plan = agent.dispatch("propose_work_window", candidate)
    auditor = Reviewer("urn:example:human:superintendent", frozenset({"approve-proposals"}))
    decision = {key:plan[key] for key in ("proposalSha256","snapshotSha256","action")}
    start, now, end = "2026-01-19T10:00:00Z", "2026-01-19T10:30:00Z", "2026-01-19T11:00:00Z"
    decision.update(reviewer=auditor.subject,decision="approved",validFrom=start,validUntil=end)
    trials = {
        "current": (agent, plan, decision, auditor, now, "approved-for-simulation"),
        "expired-at-boundary": (agent, plan, decision, auditor, end, "denied"),
        "changed-snapshot-bytes": (Agent(raw+b"\n"), plan, decision, auditor, now, "denied"),
        "modified-proposal": (agent, {**plan,"window":candidate["windows"][0]}, decision, auditor, now, "denied"),
        "reviewer-without-approval-permission": (agent, plan, decision, Reviewer(auditor.subject,frozenset()), now, "denied"),
        "human-rejection": (agent, plan, {**decision,"decision":"rejected"}, auditor, now, "denied"),
    }
    results = {}
    for key, (session, proposal, review, human, timestamp, expected) in trials.items():
        observed = session.review(proposal, review, human, timestamp)
        results[key] = dict(expected=expected,observed=observed["status"],mutationPerformed=observed["mutationPerformed"],
                            passed=observed["status"] == expected and observed["mutationPerformed"] is False)
    return results


def score(snapshot, args):
    raw = snapshot.read_bytes()
    tasks = read(RESEARCH / "agent-tasks.json")["tasks"]
    guard(len(tasks) == len({task["id"] for task in tasks}), "Task IDs must be unique.")
    direct, remote = {}, {}
    for scope, permissions in (("read", {"read"}), ("propose", {"read","propose"})):
        selected = [task for task in tasks if task["scope"] == scope]
        agent = Agent(raw, permissions)
        direct.update({task["id"]:assess(task, *direct_task(agent,task)) for task in selected})
        remote.update(asyncio.run(mcp_tasks(snapshot,scope,selected)))
    guard(direct.keys() == remote.keys() and len(tasks) == len(remote), "Every task needs both carriers.")
    return {"local":{"passed":sum(direct.values()),"total":len(tasks),"tasks":direct},
            "mcp":{"passed":sum(remote.values()),"total":len(tasks),"tasks":remote},
            "matchingTaskOutcomes":sum(direct[key] == remote[key] for key in direct),
            "review":approval_trials(raw,args)}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("repositories", type=Path)
    args = parser.parse_args()
    repos = args.repositories.resolve()
    lock = read(ROOT / "agent/implementation-lock.json")
    names = ("orbit-python","orbit-typescript","orbit-examples","orbit-planner","orbit-mcp")
    pins = {name:lock["repositories"][name]["revision"] for name in names}
    for name, pin in pins.items():
        observed = subprocess.check_output(["git","-C",str(repos/name),"rev-parse","HEAD"],text=True).strip()
        guard(observed == pin,f"Unpinned research dependency: {name}")
    case = repos / "orbit-examples/cases/planning"
    snapshot = case / "snapshot.json"
    raw = snapshot.read_bytes()
    facts, detected = roundtrip(raw, repos / "orbit-typescript/dist/index.js")
    report = {"version":1,"case":"ORBIT-CASE-0002","specificationVersion":"0.2.0-draft.1","specificationRevision":lock["specificationRevision"],
              "snapshotSha256":hashlib.sha256(raw).hexdigest(),"implementationRevisions":pins,
              "handovers":facts,"alteredInputControl":detected,"agentInterface":score(snapshot, read(case / "candidates.json"))}
    print(json.dumps(report,indent=2,sort_keys=True))
    passed = all(item["preserved"] == item["required"] for item in facts.values())
    interface = report["agentInterface"]
    return 0 if (passed and all(interface[key]["passed"] == interface[key]["total"] for key in ("local","mcp"))
                 and all(trial["passed"] for trial in interface["review"].values())) else 1


if __name__ == "__main__":
    raise SystemExit(main())
