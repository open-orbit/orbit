"""Regression tests for the repository validation contract."""

import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from tools.validate import ROOT, Repository, validate_staging_file


class RepositoryTests(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name) / "repository"
        shutil.copytree(
            ROOT, self.root,
            ignore=shutil.ignore_patterns(".git", ".venv", ".venv-pilot", "__pycache__", "node_modules"),
        )

    def mutate(self, file, change):
        path = self.root / file
        document = json.loads(path.read_text(encoding="utf-8"))
        change(document)
        path.write_text(json.dumps(document), encoding="utf-8")

    def codes(self):
        return {error.code for error in Repository(self.root).run()}

    def test_clean_repository(self):
        self.assertEqual(Repository(self.root).run(), [])

    def test_json_rejects_duplicate_keys_and_non_finite_numbers(self):
        for data in ('{"id": 1, "id": 2}', '{"value": NaN}'):
            with self.subTest(data=data):
                (self.root / "examples/staging-area.json").write_text(data, encoding="utf-8")
                self.assertIn("json.invalid", self.codes())

    def test_manifest_shape(self):
        self.mutate("orbit.json", lambda data: data.pop("project"))
        self.assertIn("schema.required", self.codes())

    def test_invalid_standards_entry_uses_local_schema_reference(self):
        self.mutate("registry/standards.json", lambda data: data["entries"][0].pop("category"))
        self.assertIn("schema.required", self.codes())

    def test_missing_local_schema_reference_has_structured_error(self):
        def replace_reference(schema):
            schema["properties"]["entries"]["items"]["$ref"] = "nonexistent-entry.schema.json"

        self.mutate("schemas/standards-registry.schema.json", replace_reference)
        self.assertIn("schema.reference", self.codes())

    def test_duplicate_registry_id(self):
        self.mutate("registry/modules.json", lambda data: data["entries"].append(data["entries"][0]))
        self.assertIn("id.duplicate", self.codes())

    def test_unknown_module_reference(self):
        self.mutate("requirements/registry.json", lambda data: data["entries"][0]["modules"].append("ORBIT-MOD-MISSING"))
        self.assertIn("reference.unresolved", self.codes())

    def test_unknown_actor_is_rejected(self):
        self.mutate("use-cases/registry.json",
                    lambda data: data["entries"][0]["actors"].append("ORBIT-SH-9999"))
        self.assertIn("reference.unresolved", self.codes())

    def test_standards_comparison_requires_an_assessed_pair(self):
        self.mutate("requirements/registry.json", lambda data: data["entries"][0]["standardComparison"].update(
            evidenceRequirement="ORBIT-REQ-0012"))
        self.assertIn("reference.unresolved", self.codes())

    def test_competency_question_detects_missing_and_unrelated_requirements(self):
        self.mutate("requirements/competency-questions.json",
                    lambda data: data["entries"][0]["requirements"].__setitem__(0, "ORBIT-REQ-0007"))
        self.assertTrue({"trace.inconsistent", "trace.incomplete"} <= self.codes())

    def test_circular_dependency(self):
        self.mutate("registry/modules.json", lambda data: data["entries"][0]["moduleDependencies"].append("ORBIT-MOD-GEOMETRY"))
        self.assertIn("dependency.cycle", self.codes())

    def test_coverage_pairs_are_unique_and_traced(self):
        def change_coverage(data):
            rows = data["entries"]
            rows.append(rows[1].copy())
            rows[0]["standard"] = "ORBIT-STD-CSITE"

        self.mutate("research/coverage.json", change_coverage)
        self.assertTrue({"id.duplicate", "reference.unresolved"} <= self.codes())

    def test_gap_review_evidence_references_the_standards_registry(self):
        self.mutate("research/gap-review/evidence.json",
                    lambda data: data["entries"][0].update(standard="ORBIT-STD-MISSING"))
        self.assertIn("reference.unresolved", self.codes())

    def test_staging_exchange_enforces_precedence_cycle_check(self):
        path = "examples/staging-exchange/staging-area.json"
        self.mutate(path, lambda data: data["precedence"].append({
            "predecessor": "delivery", "successor": "prep",
            "type": "finish-to-start", "elapsedLagMinutes": 0,
        }))
        errors = Repository(self.root).run(path)
        self.assertEqual([(error.code, error.pointer) for error in errors],
                         [("dependency.cycle", "/precedence")])

    def test_staging_validator_accepts_unindexed_input_and_rejects_duplicate_keys(self):
        path = self.root.parent / "producer-output.json"
        shutil.copyfile(self.root / "examples/staging-exchange/staging-area.json", path)
        self.assertEqual(validate_staging_file(path), [])
        path.write_text('{"profile": "a", "profile": "b"}', encoding="utf-8")
        self.assertEqual([error.code for error in validate_staging_file(path)], ["json.invalid"])

    def test_staging_acceptance_changes_the_version_marker_only(self):
        release = json.loads((self.root / "schemas/staging-exchange-0.1.0.schema.json").read_text())
        legacy = json.loads((self.root / "schemas/staging-exchange.schema.json").read_text())
        self.assertEqual(release["properties"]["version"], {"const": "0.1.0"})
        self.assertEqual(legacy["properties"]["version"], {"const": "0.1.0-draft.1"})
        release["properties"]["version"] = legacy["properties"]["version"]
        self.assertEqual(release, legacy)
        for version in ("staging-area.json", "0.1.0/staging-area.json"):
            document = self.root / "examples" / "staging-exchange" / version
            self.assertEqual(validate_staging_file(document), [])

    def test_missing_specification_file(self):
        (self.root / "specification/core/experimental-exchange.md").unlink()
        self.assertIn("file.missing", self.codes())

    def test_broken_markdown_link(self):
        (self.root / "docs/link.md").write_text("[Missing](missing.md)\n", encoding="utf-8")
        self.assertIn("link.broken", self.codes())

    def test_negative_fixture_cannot_start_passing(self):
        self.mutate("examples/missing-id.json", lambda data: data.update(id="unexpected"))
        self.assertIn("fixture.mismatch", self.codes())

    def test_json_diagnostics_and_exit_status(self):
        self.mutate("examples/experimental-staging-area.json", lambda data: data["representations"][0].update(entity="missing"))
        process = subprocess.run(
            [sys.executable, "tools/validate.py", "--format", "json"],
            cwd=self.root, capture_output=True, text=True, check=False,
        )
        self.assertEqual(process.returncode, 1)
        payload = json.loads(process.stdout)
        self.assertFalse(payload["ok"])
        issue = next(error for error in payload["errors"] if error["code"] == "reference.unresolved")
        self.assertEqual(issue["pointer"], "/representations/0/entity")

    def test_duplicate_twin_entity(self):
        self.mutate("examples/experimental-staging-area.json", lambda data: data["entities"].append(data["entities"][0]))
        self.assertIn("id.duplicate", self.codes())

    def test_invalid_external_representation_uri(self):
        self.mutate("examples/experimental-staging-area.json", lambda data: data["representations"][0].update(uri="not a URI"))
        self.assertIn("schema.format", self.codes())

    def test_individual_example_returns_raw_result(self):
        valid = "examples/experimental-staging-area.json"
        invalid = "examples/experimental-missing-version.json"
        self.assertEqual(Repository(self.root).run(valid), [])
        self.assertEqual([error.code for error in Repository(self.root).run(invalid)], ["schema.required"])
