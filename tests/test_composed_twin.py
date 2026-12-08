"""Regression coverage for the proposed composed-twin contracts."""

import unittest
from copy import deepcopy

from jsonschema_path import SchemaPath
from openapi_spec_validator import OpenAPIV31SpecValidator
from pyld import jsonld

from tools.composed_twin import RECORDS, SCHEMA_DIRECTORY, TWIN_SCHEMA, check_composed_twin
from tools.project_semantics import CONTEXT, project
from tools.validate import ROOT, Repository, read_json_file


SITE = ROOT / "examples/composed-twin/staging-site.json"
GRAPH_ID = "urn:example:projection:site:r2"
PROV = "http://www.w3.org/ns/prov#"
VOCAB = "https://open-orbit.github.io/vocabulary/0.2.0-draft.1#"


def semantic_errors(document):
    errors = []
    check_composed_twin(document, lambda location, code, _message: errors.append((location, code)))
    return errors


class ComposedTwinTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.site = read_json_file(SITE)
        cls.repo = Repository(ROOT)
        cls.repo.load()
        cls.repo.load_schemas()

    def test_module_dependencies_and_record_owners_agree_with_schema(self):
        schema = self.repo.data[TWIN_SCHEMA]
        modules = schema["properties"]["modules"]
        catalog = {row["id"]: row["moduleDependencies"] for row in self.repo.data["registry/modules.json"]["entries"]}
        expected = {ident: catalog[ident] for ident in modules["properties"] if catalog[ident]}
        self.assertEqual(modules["dependentRequired"], expected)
        owners = {}
        for spec in schema["properties"]["entities"]["items"]["oneOf"]:
            uri, kind = spec["$ref"].rsplit("/", 1)
            owners[kind] = uri.split("#")[0].rsplit(":", 1)[-1].upper()
        self.assertEqual(owners, {kind: module for kind, (module, _fields) in RECORDS.items()})

    def test_scoped_identity_rejects_reuse_but_accepts_a_separate_revision(self):
        document = deepcopy(self.site)
        source = document["sources"][0]
        asset = document["entities"][0]
        copy = dict(asset, id="urn:example:record:prior-asset", provenance=dict(asset["provenance"]))
        document["entities"].append(copy)
        location = f"/entities/{len(document['entities']) - 1}/provenance/nativeId"
        self.assertEqual(semantic_errors(document), [(location, "identity.duplicate-native")])
        document["sources"].append(dict(source, id="urn:example:source:0", revision="export-1"))
        copy["provenance"]["source"] = "urn:example:source:0"
        self.assertEqual(semantic_errors(document), [])

    def test_precedence_rejects_cycles_and_cross_schedule_calendars(self):
        document = deepcopy(self.site)
        dep = next(row for row in document["entities"] if row["kind"] == "precedence")
        reverse = dict(dep, id="urn:example:record:reverse", predecessor=dep["successor"], successor=dep["predecessor"],
                       provenance=dict(dep["provenance"], nativeId="reverse"))
        document["entities"].append(reverse)
        self.assertEqual(semantic_errors(document), [("/entities", "dependency.cycle")])
        document["entities"].pop()
        schedule = next(row for row in document["entities"] if row["kind"] == "schedule")
        document["entities"].append(dict(schedule, id="urn:example:record:other-schedule",
                                         provenance=dict(schedule["provenance"], nativeId="other-schedule")))
        calendar = next(row for row in document["entities"] if row["kind"] == "calendar")
        calendar["schedule"] = "urn:example:record:other-schedule"
        self.assertEqual([code for _, code in semantic_errors(document)], ["reference.schedule-scope"])

    def test_time_validation_rejects_impossible_dates_and_compares_offsets(self):
        document = deepcopy(self.site)
        document["createdAt"] = "2026-02-30T12:00:00Z"
        errors = list(self.repo.schemas[TWIN_SCHEMA].iter_errors(document))
        self.assertEqual([error.validator for error in errors], ["format"])
        document["createdAt"] = self.site["createdAt"]
        row = next(row for row in document["entities"] if row["kind"] == "activity" and "window" in row)
        row["window"] = {"start":"2026-01-19T09:00:00Z", "end":"2026-01-19T10:00:00+01:00"}
        self.assertEqual([code for _, code in semantic_errors(document)], ["time.window"])

    def test_openapi_contract_resolves_snapshot_schema_offline(self):
        api = (ROOT / "specification/exchange/openapi.json").resolve()
        index = {}
        for path in (ROOT / SCHEMA_DIRECTORY).glob("*.schema.json"):
            schema = read_json_file(path)
            index[schema["$id"]] = index[path.resolve().as_uri()] = schema
        document = read_json_file(api)
        operation = document["paths"]["/twins/{twinKey}/revisions/{revision}"]["get"]
        relative = operation["responses"]["200"]["content"]["application/json"]["schema"]["$ref"]
        self.assertEqual((api.parent / relative).resolve(), ROOT / TWIN_SCHEMA)
        spec = SchemaPath.from_dict(document, base_uri=api.as_uri(), handlers={"urn": index.__getitem__, "file": index.__getitem__})
        OpenAPIV31SpecValidator(spec).validate()

    def test_projection_reproduces_the_checked_in_graph_and_expands_offline(self):
        context = read_json_file(CONTEXT)["@context"]
        projected = project(self.site, GRAPH_ID, context)
        self.assertEqual(projected, read_json_file(SITE.with_suffix(".jsonld")))

        def reject(uri, _options):
            self.fail(f"Unexpected remote document lookup: {uri}")

        graph, = jsonld.expand(projected, {"documentLoader": reject})
        self.assertEqual(graph["@id"], GRAPH_ID)
        nodes = {node["@id"]: node for node in graph["@graph"]}
        position = nodes["urn:example:record:position"]
        self.assertEqual(position[VOCAB + "eastNorthMetres"], [{"@list":[{"@value":499996}, {"@value":4500003}]}])
        actual = nodes["urn:example:record:actual"]
        self.assertIn({"@id":"urn:example:record:corrected"}, actual[PROV + "wasDerivedFrom"])
        predecessor = nodes["urn:example:record:dependency"][VOCAB + "predecessor"]
        self.assertEqual(predecessor, [{"@id":"urn:example:record:setup"}])

    def test_candidate_mappings_trace_to_real_standard_ids(self):
        known = {row["id"] for row in self.repo.data["registry/standards.json"]["entries"]}
        rows = self.repo.data["mappings/composed-twin-0.2.0-draft.1.json"]["entries"]
        listed = {row["standardId"] for row in rows}
        self.assertEqual(len(listed), len(rows))
        self.assertLessEqual(listed, known)
        self.assertTrue(all(row["sourceUrl"].startswith("https://") and row["limitations"] for row in rows))
