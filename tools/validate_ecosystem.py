"""Check repository discovery, module manifests, and offline registry pin."""

import hashlib
import json
import re
from graphlib import TopologicalSorter
from pathlib import Path

from jsonschema import Draft202012Validator, FormatChecker

ROOT = Path(__file__).resolve().parents[1]


def file(relative):
    path = (ROOT / relative).resolve()
    if not path.is_relative_to(ROOT) or not path.is_file():
        raise ValueError(f"Missing repository file: {relative}")
    return path


def read(path):
    return json.loads(file(path).read_text(encoding="utf-8"))


def validate(document, name):
    schema = read(f"schemas/{name}.schema.json")
    Draft202012Validator(schema, format_checker=FormatChecker()).validate(document)


def index(entries):
    result = {entry["id"]: entry for entry in entries}
    if len(result) != len(entries):
        raise ValueError("Duplicate discovery identifier.")
    return result


def check_dependencies(entries):
    graph = {}
    for key, entry in entries.items():
        dependencies = entry["dependencies"]
        if set(dependencies) - entries.keys():
            raise ValueError(f"Unknown dependency in {key}")
        graph[key] = dependencies
    TopologicalSorter(graph).prepare()


def check_repositories():
    ecosystem = read("ecosystem.json")
    validate(ecosystem, "ecosystem")
    repos = index(ecosystem["repositories"])
    check_dependencies(repos)
    canonical = repos[ecosystem["canonicalSpecification"]]
    if canonical["name"] != "orbit" or canonical["status"] != "established":
        raise ValueError("The canonical specification must identify the established ORBIT repository.")
    for repo in repos.values():
        has_entry_points = set(repo["agentEntryPoints"]) == {"instructions", "readingList", "manifest"}
        if (repo["status"] == "established") != has_entry_points:
            raise ValueError(f"Repository status and discovery paths disagree: {repo['id']}")
    for path in [*canonical["canonicalResources"], *canonical["agentEntryPoints"].values()]:
        file(path)


def check_modules():
    catalog = index(read("registry/modules.json")["entries"])
    paths = read("specification/modules/index.json")["manifests"]
    if paths.keys() != catalog.keys():
        raise ValueError("Module index and catalog must cover the same IDs.")
    requirements = index(read("requirements/registry.json")["entries"])
    standards = index(read("registry/standards.json")["entries"])
    modules = {}
    for ident, path in paths.items():
        manifest = read(path)
        validate(manifest, "module-manifest")
        modules[ident] = manifest
        summary = catalog[ident]
        expected = {"id": ident, "name": summary["name"], "maturity": summary["maturity"],
                    "priority": summary["priority"], "dependencies": summary["moduleDependencies"]}
        if any(manifest[key] != value for key, value in expected.items()):
            raise ValueError(f"Catalog and module manifest disagree: {ident}")
        required = {req["id"] for req in requirements.values() if ident in req["modules"]}
        if set(manifest["requirementReferences"]) != required or set(manifest["relatedStandards"]) - standards.keys():
            raise ValueError(f"Invalid requirement or standards trace: {ident}")
        for field in ("schemaReferences", "examples", "conformanceReferences"):
            for resource in manifest[field]:
                file(resource)
        for resource in manifest["entryPoints"].values():
            file(resource)
    check_dependencies(modules)


def check_snapshot():
    snapshot = read("registry/snapshot.json")
    if not re.fullmatch(r"[0-9a-f]{40}", snapshot["revision"]):
        raise ValueError("Registry snapshot must pin an immutable Git commit.")
    for entry in snapshot["files"]:
        digest = hashlib.sha256(file(entry["path"]).read_bytes()).hexdigest()
        if digest != entry["sha256"]:
            raise ValueError(f"Pinned registry content changed: {entry['path']}")


if __name__ == "__main__":
    check_repositories()
    check_modules()
    check_snapshot()
    print("Ecosystem, module manifests, and registry snapshot passed.")
