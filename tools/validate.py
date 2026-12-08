"""Validate repository JSON, local links, identifiers and exchange fixtures."""

import argparse
import json
import math
import os
import re
from collections import Counter
from dataclasses import asdict, dataclass
from graphlib import CycleError, TopologicalSorter
from pathlib import Path
from urllib.parse import unquote, urlsplit

from jsonschema import Draft202012Validator, FormatChecker
from jsonschema.exceptions import SchemaError
from referencing import Registry, Resource
from referencing.exceptions import Unresolvable

if __package__:
    from .composed_twin import TWIN_SCHEMA, check_composed_twin, check_package
else:
    from composed_twin import TWIN_SCHEMA, check_composed_twin, check_package

ROOT = Path(__file__).resolve().parents[1]
MANIFEST = "orbit.json"
MANIFEST_SCHEMA = "schemas/manifest.schema.json"
SCHEMA_BASE = "https://example.invalid/orbit/schemas/"
FORMAT_CHECKER = FormatChecker()
STAGING_SCHEMAS = {
    "0.1.0-draft.1": "schemas/staging-exchange.schema.json",
    "0.1.0": "schemas/staging-exchange-0.1.0.schema.json",
}
SKIP = {".git", ".venv", ".venv-pilot", "__pycache__", "node_modules"}


@dataclass(frozen=True)
class Diagnostic:
    file: str
    pointer: str
    code: str
    message: str


def pointer(parts):
    return "".join("/" + str(part).replace("~", "~0").replace("/", "~1") for part in parts)


def unique_object(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"Duplicate JSON key: {key}")
        result[key] = value
    return result


def reject_constant(value):
    raise ValueError(f"Non-JSON numeric constant: {value}")


def read_json_file(file):
    return json.loads(file.read_text(encoding="utf-8"), object_pairs_hook=unique_object,
                      parse_constant=reject_constant)


class Repository:
    def __init__(self, root):
        self.root = root.resolve()
        self.files = set()
        self.data = {}
        self.schemas = {}
        self.errors = []

    def report(self, file, location, code, message):
        self.errors.append(Diagnostic(file, location, code, message))

    def resolve(self, path):
        path = Path(path)
        return not path.is_absolute() and ".." not in path.parts and path.as_posix() in self.files

    def require_file(self, source, location, path):
        if not self.resolve(path):
            self.report(source, location, "file.missing", f"Missing repository file: {path}")
            return False
        return True

    def load(self):
        for directory, subdirectories, filenames in os.walk(self.root):
            subdirectories[:] = sorted(set(subdirectories) - SKIP)
            for name in sorted(filenames):
                file = Path(directory, name)
                relative = file.relative_to(self.root).as_posix()
                if not file.resolve().is_relative_to(self.root):
                    self.report(relative, "", "file.external", "File resolves outside the repository.")
                    continue
                if not file.is_file():
                    continue
                self.files.add(relative)
                if file.suffix == ".json":
                    self.load_json(file, relative)

    def load_json(self, file, relative):
        try:
            self.data[relative] = read_json_file(file)
        except (OSError, ValueError) as error:
            self.report(relative, "", "json.invalid", str(error))

    def load_schemas(self):
        resources = []
        identified = {}
        for path, document in self.data.items():
            if not path.startswith("schemas/") or not path.endswith(".schema.json"):
                continue
            try:
                if not isinstance(document, dict) or document.get("$schema") != Draft202012Validator.META_SCHEMA["$id"]:
                    raise ValueError("Expected JSON Schema Draft 2020-12.")
                Draft202012Validator.check_schema(document, format_checker=FORMAT_CHECKER)
                resource = Resource.from_contents(document)
                ident = resource.id()
                if ident is not None:
                    if ident in identified:
                        raise ValueError(f"Duplicate schema identifier: {ident}")
                    identified[ident] = resource
                resources.append((SCHEMA_BASE + path.removeprefix("schemas/"), resource))
            except (SchemaError, ValueError) as error:
                self.report(path, "", "schema.invalid", getattr(error, "message", str(error)))
        registry = Registry().with_resources(resources).with_resources(identified.items())
        for uri, resource in resources:
            self.schemas["schemas/" + uri.removeprefix(SCHEMA_BASE)] = Draft202012Validator(
                resource.contents, registry=registry, format_checker=FORMAT_CHECKER
            )

    def schema_errors(self, file, schema):
        if not self.require_file(file, "", schema) or file not in self.data:
            return None
        if schema not in self.schemas:
            self.report(file, "", "schema.unavailable", f"Cannot use schema: {schema}")
            return None
        try:
            return [
                Diagnostic(file, pointer(error.absolute_path), f"schema.{error.validator}", error.message)
                for error in self.schemas[schema].iter_errors(self.data[file])
            ]
        except Unresolvable as error:
            self.report(file, "", "schema.reference", f"Cannot resolve local schema reference: {error}")
            return None
        except (ValueError, KeyError) as error:
            self.report(file, "", "schema.unavailable", str(error))
            return None

    def validate_document(self, file, schema):
        if not self.require_file(MANIFEST, "", file):
            return False
        errors = self.schema_errors(file, schema)
        self.errors.extend(errors or [])
        return errors == []

    def check_markdown_links(self):
        # Repository convention uses inline links with unescaped, relative file paths.
        for path in sorted(self.files):
            if not (path.endswith(".md") or path == "llms.txt"):
                continue
            document = (self.root / path).read_text(encoding="utf-8")
            fenced = False
            for line_number, line in enumerate(document.splitlines(), 1):
                if line.lstrip().startswith("```"):
                    fenced = not fenced
                    continue
                if fenced:
                    continue
                for target in re.findall(r"\]\(([^\s)]+)\)", line):
                    parsed = urlsplit(target)
                    if parsed.scheme or parsed.netloc or not parsed.path:
                        continue
                    destination = (self.root / Path(path).parent / unquote(parsed.path)).resolve()
                    if not destination.is_relative_to(self.root) or not destination.exists():
                        self.report(path, f"/line/{line_number}", "link.broken", f"Unresolved local link: {target}")

    def check_manifest_paths(self, manifest):
        for key, path in manifest["entryPoints"].items():
            self.require_file(MANIFEST, f"/entryPoints/{key}", path)
        for key, path in manifest["validation"].items():
            if not key.lower().endswith("command"):
                self.require_file(MANIFEST, f"/validation/{key}", path)

        actual = {path for path in self.files if path.startswith("schemas/") and path.endswith(".schema.json")}
        indexed = set(manifest["schemaFiles"])
        for path in sorted(actual ^ indexed):
            self.report(MANIFEST, "/schemaFiles", "schema.index", f"Schema index disagrees with repository: {path}")

        self.check_ids(MANIFEST, "decisions", manifest["decisions"])
        for index, decision in enumerate(manifest["decisions"]):
            path = decision["path"]
            if self.require_file(MANIFEST, f"/decisions/{index}/path", path):
                contents = (self.root / path).read_text(encoding="utf-8")
                if not contents.startswith(f"# {decision['id']}.") or not re.search(
                    rf"^Status: {decision['status']}$", contents, re.IGNORECASE | re.MULTILINE
                ):
                    self.report(path, "", "decision.metadata", "ADR identifier or status differs from manifest.")

    def check_ids(self, file, field, records):
        seen = set()
        for index, record in enumerate(records):
            ident = record["id"]
            if ident in seen:
                self.report(file, f"/{field}/{index}/id", "id.duplicate", f"Duplicate identifier: {ident}")
            seen.add(ident)
        return seen

    def check_registries(self, manifest, fixtures):
        registries = {}
        for key, artifact in manifest["registries"].items():
            if self.validate_document(artifact["path"], artifact["schema"]):
                entry_schema = artifact["entrySchema"]
                if entry_schema is not None and entry_schema not in self.schemas:
                    self.report(MANIFEST, f"/registries/{key}/entrySchema", "schema.unavailable", entry_schema)
                registries[key] = (artifact["path"], self.data[artifact["path"]]["entries"])
        if len(registries) != len(manifest["registries"]):
            return

        coverage_path, coverage = registries.pop("coverage")
        gap_path, gap_evidence = registries.pop("gapEvidence")
        ids = {key: self.check_ids(path, "entries", entries) for key, (path, entries) in registries.items()}
        references = {
            "modules": {"moduleDependencies": "modules"},
            "standards": {"relatedModules": "modules"},
            "profiles": {"modules": "modules", "profileDependencies": "profiles"},
            "requirements": {"useCases": "useCases", "modules": "modules", "standards": "standards"},
            "useCases": {"actors": "stakeholders"},
            "competencyQuestions": {"useCase": "useCases", "requirements": "requirements"},
            "bibliography": {"standardId": "standards"},
            "conformance": {"requirement": "requirements", "fixtures": "fixtures"},
            "roadmap": {"dependencies": "roadmap"},
        }
        ids["fixtures"] = fixtures
        for key, fields in references.items():
            path, entries = registries[key]
            for index, entry in enumerate(entries):
                for field, target in fields.items():
                    values = entry[field]
                    if isinstance(values, str):
                        values = [values]
                    for ident in values:
                        if ident not in ids[target]:
                            self.report(path, f"/entries/{index}/{field}", "reference.unresolved",
                                        f"Unknown {target} reference: {ident}")

        for key, field in (("modules", "moduleDependencies"), ("profiles", "profileDependencies"), ("roadmap", "dependencies")):
            path, entries = registries[key]
            for ident in dependency_cycles(entries, field):
                self.report(path, "/entries", "dependency.cycle", f"Circular dependency at {ident}")

        requirements = {entry["id"]: set(entry["standards"]) for entry in registries["requirements"][1]}
        self.check_coverage(coverage_path, coverage, requirements)
        self.check_requirements(registries, coverage)
        seen = set()
        for index, entry in enumerate(gap_evidence):
            standard = entry["standard"]
            location = f"/entries/{index}/standard"
            if standard in seen:
                self.report(gap_path, location, "id.duplicate", f"Duplicate evidence entry: {standard}")
            elif standard not in ids["standards"]:
                self.report(gap_path, location, "reference.unresolved", f"Unknown standards entry: {standard}")
            seen.add(standard)

    def check_requirements(self, registries, coverage):
        requirement_path, records = registries["requirements"]
        requirements = {entry["id"]: entry for entry in records}
        coverage_pairs = {(row["requirement"], row["standard"]) for row in coverage}
        kinds_by_case = {}
        for index, entry in enumerate(records):
            for use_case in entry["useCases"]:
                kinds_by_case.setdefault(use_case, set()).add(entry["kind"])
            comparison = entry["standardComparison"]
            pair = (comparison["evidenceRequirement"], comparison["standard"])
            if comparison["standard"] not in entry["standards"] or pair not in coverage_pairs:
                self.report(requirement_path, f"/entries/{index}/standardComparison", "reference.unresolved",
                            "The comparison must list the standard and cite its pair in the pinned coverage matrix.")

        question_path, questions = registries["competencyQuestions"]
        questioned_cases = {question["useCase"] for question in questions}
        questioned_requirements = set()
        for index, question in enumerate(questions):
            for ident in question["requirements"]:
                requirement = requirements.get(ident)
                if requirement is None:
                    continue
                if question["useCase"] not in requirement["useCases"]:
                    self.report(question_path, f"/entries/{index}/requirements", "trace.inconsistent",
                                f"Requirement {ident} does not trace to the question's use case.")
                else:
                    questioned_requirements.add(ident)

        use_case_path, use_cases = registries["useCases"]
        for index, use_case in enumerate(use_cases):
            ident = use_case["id"]
            if ident not in questioned_cases or not {"information", "functional"} <= kinds_by_case.get(ident, set()):
                self.report(use_case_path, f"/entries/{index}", "trace.incomplete",
                            "A use case needs a competency question, an information requirement and a functional requirement.")

        conformance_ids = {row["requirement"] for row in registries["conformance"][1]}
        for index, entry in enumerate(records):
            ident = entry["id"]
            if ident not in questioned_requirements or ident not in conformance_ids:
                self.report(requirement_path, f"/entries/{index}", "trace.incomplete",
                            "A requirement needs a competency question and a conformance trace.")

    def check_coverage(self, path, coverage, requirements):
        seen = set()
        for index, row in enumerate(coverage):
            requirement, standard = row["requirement"], row["standard"]
            pair = (requirement, standard)
            location = f"/entries/{index}"
            if pair in seen:
                self.report(path, location, "id.duplicate", f"Duplicate coverage pair: {requirement}, {standard}")
            seen.add(pair)
            if standard not in requirements.get(requirement, set()):
                self.report(path, location, "reference.unresolved",
                            f"Coverage pair is missing from the requirement trace: {requirement}, {standard}")

    def fixture_errors(self, path, spec):
        diagnostics = self.schema_errors(path, spec["schema"])
        if diagnostics == [] and spec["check"] == "twin-exchange":
            return exchange_errors(path, self.data[path])
        if diagnostics == [] and spec["check"] == "staging-exchange":
            return staging_errors(path, self.data[path])
        if diagnostics == [] and spec["check"] in {"composed-twin", "portable-package"}:
            document = self.data[path]

            def report(location, code, message):
                diagnostics.append(Diagnostic(path, location, code, message))

            if spec["check"] == "composed-twin":
                check_composed_twin(document, report)
            else:
                check_package((self.root / path).parent, document, report)
                if not diagnostics:
                    twin = (Path(path).parent / document["twinPath"]).as_posix()
                    payload_errors = self.schema_errors(twin, TWIN_SCHEMA)
                    if payload_errors == []:
                        payload = self.data[twin]
                        if any(document[key] != payload[key] for key in ("twinId", "revision", "specificationVersion")):
                            report("/twinPath", "package.identity", "Package and snapshot identities must agree.")
                        files_by_uri = {entry["resourceUri"]: entry for entry in document["files"] if "resourceUri" in entry}
                        for record in payload["entities"]:
                            if record["kind"] != "representation" or record["href"] not in files_by_uri:
                                continue
                            entry = files_by_uri[record["href"]]
                            if any(record[key] != entry[key] for key in ("mediaType", "sha256") if key in record):
                                report("/files", "package.representation", "Mapped representation media type or digest differs from the manifest.")
                        check_composed_twin(payload, report)
                    elif payload_errors is None:
                        report("/twinPath", "package.entrypoint", "Payload must be readable JSON.")
                    else:
                        diagnostics.extend(payload_errors)
        return diagnostics

    def check_fixtures(self, manifest):
        known_paths = set()
        self.check_ids(MANIFEST, "specifications", manifest["specifications"])
        for index, spec in enumerate(manifest["specifications"]):
            location = f"/specifications/{index}"
            self.require_file(MANIFEST, f"{location}/document", spec["document"])
            if {bool(fixture["errors"]) for fixture in spec["fixtures"]} != {False, True}:
                self.report(MANIFEST, location, "fixture.coverage", "Expected both passing and failing fixtures.")
            for fixture_index, fixture in enumerate(spec["fixtures"]):
                path = fixture["path"]
                if path in known_paths:
                    self.report(MANIFEST, f"{location}/fixtures/{fixture_index}", "fixture.duplicate", path)
                known_paths.add(path)
                if not self.require_file(MANIFEST, f"{location}/fixtures/{fixture_index}/path", path):
                    continue
                diagnostics = self.fixture_errors(path, spec)
                if diagnostics is None:
                    continue
                expected = Counter(fixture["errors"])
                actual = Counter(item.code for item in diagnostics)
                if actual != expected:
                    self.report(path, "", "fixture.mismatch", f"Expected {sorted(expected.elements())}, got {sorted(actual.elements())}.")
                    self.errors.extend(diagnostics)
        return known_paths

    def run(self, example=None):
        self.load()
        self.load_schemas()
        if example is None:
            self.check_markdown_links()
        if self.validate_document(MANIFEST, MANIFEST_SCHEMA):
            manifest = self.data[MANIFEST]
            if example is None:
                self.check_manifest_paths(manifest)
                self.check_registries(manifest, self.check_fixtures(manifest))
            else:
                self.check_example(manifest, example)
        return sorted(self.errors, key=lambda error: (error.file, error.pointer, error.code, error.message))

    def check_example(self, manifest, path):
        for spec in manifest["specifications"]:
            if any(fixture["path"] == path for fixture in spec["fixtures"]):
                if self.require_file(MANIFEST, "/specifications", path):
                    self.errors.extend(self.fixture_errors(path, spec) or [])
                return
        self.report(path, "", "fixture.unindexed", "This path is not an indexed example.")


def dependency_cycles(records, field):
    graph = {record["id"]: record[field] for record in records}
    visiting = set()
    visited = set()
    cyclic = set()

    def visit(node):
        if node in visiting:
            cyclic.add(node)
        elif node in graph and node not in visited:
            visiting.add(node)
            for dependency in graph[node]:
                visit(dependency)
            visiting.remove(node)
            visited.add(node)

    for ident in graph:
        visit(ident)
    return sorted(cyclic)


def exchange_errors(path, exchange):
    errors = []
    seen = set()
    for index, entity in enumerate(exchange["entities"]):
        ident = entity["id"]
        if ident in seen:
            errors.append(Diagnostic(path, f"/entities/{index}/id", "id.duplicate", f"Duplicate entity: {ident}"))
        seen.add(ident)

    for collection, fields in (("relationships", ("source", "target")), ("representations", ("entity",))):
        for index, record in enumerate(exchange[collection]):
            for field in fields:
                ident = record[field]
                if ident not in seen:
                    errors.append(Diagnostic(path, f"/{collection}/{index}/{field}", "reference.unresolved",
                                             f"Unknown entity: {ident}"))
    return errors


def staging_errors(path, document):
    errors = []

    def report(location, code, message):
        errors.append(Diagnostic(path, location, code, message))

    def index_records(collection):
        records = {}
        for index, record in enumerate(document[collection]):
            key = record["id"]
            if key in records:
                report(f"/{collection}/{index}/id", "id.duplicate", f"Duplicate {collection} ID: {key}")
            records[key] = record
        return records

    sources = index_records("sources")
    assets = index_records("assets")
    activities = index_records("activities")
    for collection, expected_kind in (("assets", "model"), ("activities", "schedule")):
        seen = set()
        for index, record in enumerate(document[collection]):
            location = f"/{collection}/{index}"
            source = record["source"]
            if source not in sources:
                report(f"{location}/source", "reference.unresolved", f"Unknown source: {source}")
            elif sources[source]["kind"] != expected_kind:
                report(f"{location}/source", "reference.source-kind", f"Expected a {expected_kind} source.")
            identity = (source, record["nativeId"])
            if identity in seen:
                report(f"{location}/nativeId", "id.duplicate", f"Duplicate source-scoped ID: {identity}")
            seen.add(identity)

    for index, asset in enumerate(document["assets"]):
        for axis, coordinate in enumerate(asset["position"]["eastNorthMetres"]):
            if isinstance(coordinate, float) and not math.isfinite(coordinate):
                report(f"/assets/{index}/position/eastNorthMetres/{axis}", "coordinate.nonfinite",
                       "Projected coordinates must be finite.")

    for index, link in enumerate(document["stagingLinks"]):
        for field, records in (("asset", assets), ("activity", activities)):
            if link[field] not in records:
                report(f"/stagingLinks/{index}/{field}", "reference.unresolved", f"Unknown {field}: {link[field]}")

    dependencies = {key: [] for key in activities}
    pairs = set()
    for index, edge in enumerate(document["precedence"]):
        before, after = edge["predecessor"], edge["successor"]
        location = f"/precedence/{index}"
        pair = (before, after)
        if pair in pairs:
            report(location, "id.duplicate", f"Duplicate precedence pair: {pair}")
        pairs.add(pair)
        if before not in activities or after not in activities:
            report(location, "reference.unresolved", f"Unknown activity in precedence pair: {pair}")
        elif activities[before]["source"] != activities[after]["source"]:
            report(location, "reference.schedule-scope", "Precedence endpoints must share a schedule source.")
        else:
            dependencies[after].append(before)
    try:
        TopologicalSorter(dependencies).prepare()
    except CycleError as error:
        report("/precedence", "dependency.cycle", "Circular precedence: " + " → ".join(error.args[1]))
    return errors


def validate_staging_file(path):
    name = str(path)
    try:
        document = read_json_file(path)
    except (OSError, ValueError) as error:
        return [Diagnostic(name, "", "json.invalid", str(error))]
    declared = document.get("version") if isinstance(document, dict) else None
    version = declared if isinstance(declared, str) and declared in STAGING_SCHEMAS else "0.1.0"
    schema = read_json_file(ROOT / STAGING_SCHEMAS[version])
    validator = Draft202012Validator(schema, format_checker=FORMAT_CHECKER)
    diagnostics = [
        Diagnostic(name, pointer(error.absolute_path), f"schema.{error.validator}", error.message)
        for error in validator.iter_errors(document)
    ]
    return diagnostics or staging_errors(name, document)


def load_composed_snapshot(path):
    name = str(path)
    try:
        document = read_json_file(path)
    except (OSError, ValueError) as error:
        return None, [Diagnostic(name, "", "json.invalid", str(error))]
    repository = Repository(ROOT)
    repository.load()
    repository.load_schemas()
    if repository.errors:
        return document, repository.errors
    diagnostics = [
        Diagnostic(name, pointer(error.absolute_path), f"schema.{error.validator}", error.message)
        for error in repository.schemas[TWIN_SCHEMA].iter_errors(document)
    ]
    if not diagnostics:
        def report(location, code, message):
            diagnostics.append(Diagnostic(name, location, code, message))

        check_composed_twin(document, report)
    return document, diagnostics


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--format", choices=("text", "json"), default="text")
    selection = parser.add_mutually_exclusive_group()
    selection.add_argument("--example", help="Validate an indexed example without applying its expected outcome.")
    selection.add_argument("--staging-exchange", type=Path, metavar="FILE", help="Validate a versioned Staging Exchange document.")
    selection.add_argument("--composed-twin", type=Path, metavar="FILE", help="Validate an ORBIT 0.2.0-draft.1 snapshot.")
    args = parser.parse_args()
    if args.staging_exchange is not None:
        diagnostics = validate_staging_file(args.staging_exchange)
    elif args.composed_twin is not None:
        _, diagnostics = load_composed_snapshot(args.composed_twin)
    else:
        diagnostics = Repository(ROOT).run(args.example)
    if args.format == "json":
        print(json.dumps({"ok": not diagnostics, "errors": [asdict(error) for error in diagnostics]}, indent=2))
    elif diagnostics:
        for error in diagnostics:
            print(f"{error.file}{error.pointer} [{error.code}] {error.message}")
    elif args.staging_exchange is not None:
        print("Staging Exchange document passed.")
    elif args.composed_twin is not None:
        print("Composed-twin draft document passed.")
    else:
        print("Repository validation passed.")
    return int(bool(diagnostics))


if __name__ == "__main__":
    raise SystemExit(main())
