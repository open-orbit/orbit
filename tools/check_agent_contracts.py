"""Verify discoverable Phase 6 contracts against the canonical draft and ecosystem."""

import hashlib
import json
import re
from pathlib import Path

from jsonschema import Draft202012Validator

if __package__:
    from .composed_twin import RECORDS
else:
    from composed_twin import RECORDS


ROOT = Path(__file__).resolve().parents[1]


def read(path):
    return json.loads((ROOT / path).read_text(encoding="utf-8"))


def check():
    index = read("agent/capabilities.json")
    policy = read(index["permissions"])
    definitions = read(index["tools"])
    actual_hash = hashlib.sha256((ROOT / index["tools"]).read_bytes()).hexdigest()
    if index["toolContractSha256"] != actual_hash:
        raise ValueError("Capability index and tool contract digest differ.")
    tools = definitions["tools"]
    names = [tool["name"] for tool in tools]
    if len(set(names)) != len(names) or names != [capability["tool"] for capability in index["capabilities"]]:
        raise ValueError("Capability and tool IDs must resolve uniquely.")
    for number, (tool, capability) in enumerate(zip(tools, index["capabilities"], strict=True)):
        scope = tool["permission"]
        if (capability["toolContract"] != f"{index['tools']}#/tools/{number}" or capability["permission"] != scope
                or not policy["permissions"][scope]["agentInvocable"] or tool["name"] not in policy["permissions"][scope]["tools"]):
            raise ValueError(f"Permission or tool resolution mismatch: {tool['name']}")
        for key in ("inputSchema", "outputSchema"):
            Draft202012Validator.check_schema(tool[key])
    if policy["executionActions"] or policy["permissions"]["approve-proposals"]["agentInvocable"]:
        raise ValueError("The experimental agent transport has no execution or approval tool.")

    catalog = read(index["entities"])["entries"]
    kinds = {row["kind"] for row in catalog}
    if len(kinds) != len(catalog) or kinds != RECORDS.keys():
        raise ValueError("Entity index and implemented record kinds differ.")
    for row in catalog:
        path, kind = row["schema"].split("#/$defs/")
        schema = read(path)["$defs"][kind]
        flags = {field["name"]:field["required"] for field in row["fields"]}
        if (flags.keys() != schema["properties"].keys() or set(schema["required"]) != {key for key in flags if flags[key]}
                or row["module"] != f"ORBIT-MOD-{RECORDS[kind][0]}" or not (ROOT / row["example"]).is_file()):
            raise ValueError(f"Entity documentation and schema disagree: {kind}")

    lock = read(index["implementationLock"])["repositories"]
    ecosystem = {repo["name"]:repo for repo in read("ecosystem.json")["repositories"]}
    for name, artifact in lock.items():
        owner = ecosystem[name]
        if (owner["status"] != "established" or owner["agentEntryPoints"]["manifest"] != artifact["manifest"]
                or not re.fullmatch(r"[0-9a-f]{40}", artifact["revision"])):
            raise ValueError(f"Implementation pin disagrees with ecosystem metadata: {name}")
    print(f"Verified {len(names)} agent tools, {len(kinds)} entity docs and {len(lock)} implementation pins.")


if __name__ == "__main__":
    check()
