"""Software-only structural tests for the Q3 static contract catalog.

These tests inspect Kritva-owned JSON metadata only. They must never import or
invoke upstream skills, engineering tools, or process engineering payloads.
"""
from __future__ import annotations

import copy
import json
import unittest
from pathlib import Path

from jsonschema import Draft202012Validator


ROOT = Path(__file__).resolve().parents[3]
CATALOG_PATH = ROOT / "engineering/contracts/cross-skill-static-contracts.v0.1.0.json"
SCHEMA_PATH = ROOT / "engineering/schemas/cross-skill-static-contract-catalog.schema.json"
FIXTURE_PATH = Path(__file__).parent / "fixtures/synthetic_metadata_descriptor.json"

EXPECTED_SKILLS = {
    "parametric-part-cad",
    "quick-fea",
    "linkage-synthesis",
    "tolerance-stackup",
    "dfm-review",
    "design-review-package",
    "material-selection",
    "drawing-gdt-review",
    "engineering-calc-report",
}


def load_json(path: Path):
    return json.loads(path.read_text(encoding="utf-8"))


class CrossSkillStaticContractCatalogTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.catalog = load_json(CATALOG_PATH)
        cls.schema = load_json(SCHEMA_PATH)
        Draft202012Validator.check_schema(cls.schema)
        cls.validator = Draft202012Validator(cls.schema)

    def assert_catalog_valid(self, catalog):
        errors = sorted(self.validator.iter_errors(catalog), key=lambda error: list(error.path))
        self.assertEqual([], [error.message for error in errors])

    def assert_catalog_invalid(self, catalog):
        self.assertTrue(list(self.validator.iter_errors(catalog)))

    def test_schema_is_valid_draft_2020_12(self):
        self.assertEqual(
            "https://json-schema.org/draft/2020-12/schema", self.schema["$schema"]
        )

    def test_catalog_is_valid(self):
        self.assert_catalog_valid(self.catalog)

    def test_exact_nine_contracts_and_unique_ids(self):
        contracts = self.catalog["contracts"]
        self.assertEqual(9, len(contracts))
        self.assertEqual(EXPECTED_SKILLS, {item["skill_id"] for item in contracts})
        ids = [item["contract_id"] for item in contracts]
        self.assertEqual(9, len(set(ids)))

    def test_all_contracts_preserve_provenance_and_no_execution_guards(self):
        pin = self.catalog["upstream_provenance"]
        for contract in self.catalog["contracts"]:
            with self.subTest(skill=contract["skill_id"]):
                audit = contract["source_audit"]
                self.assertEqual(pin["commit"], audit["upstream_commit"])
                self.assertEqual(pin["tree"], audit["upstream_tree"])
                self.assertTrue(audit["source_files"])
                for source in audit["source_files"]:
                    self.assertRegex(source["git_blob_sha"], r"^[a-f0-9]{40}$")
                self.assertEqual("MOCK_ONLY", contract["execution_mode"])
                self.assertEqual("NOT_RUN", contract["result_state_policy"]["initial_state"])
                self.assertEqual("NOT_RUN", contract["result_state_policy"]["engineering_result"])
                self.assertIs(contract["result_state_policy"]["upstream_invoked"], False)
                self.assertIs(contract["result_state_policy"]["engineering_evidence"], False)
                guard = contract["execution_guard"]
                self.assertIs(guard["upstream_invocation_allowed"], False)
                self.assertIs(guard["engineering_tool_invocation_allowed"], False)
                self.assertIs(guard["kritva_design_data_allowed"], False)
                self.assertIs(guard["engineering_output_generation_allowed"], False)
                self.assertIs(guard["synthetic_fixtures_only"], True)

    def test_synthetic_fixture_contains_metadata_labels_only(self):
        fixture = load_json(FIXTURE_PATH)
        self.assertIs(fixture["synthetic"], True)
        self.assertEqual("METADATA_ONLY", fixture["fixture_class"])
        self.assertTrue(fixture["field_names"])
        forbidden = {"geometry", "dimensions", "loads", "materials", "tolerances",
                     "drawings", "mechanism_coordinates"}
        self.assertTrue(forbidden.issubset(set(fixture["prohibited_payloads"])))
        self.assertFalse(set(fixture["field_names"]) & forbidden)

    def test_rejects_unknown_catalog_field(self):
        candidate = copy.deepcopy(self.catalog)
        candidate["unexpected_execution_switch"] = True
        self.assert_catalog_invalid(candidate)

    def test_rejects_changed_upstream_invocation_invariant(self):
        candidate = copy.deepcopy(self.catalog)
        candidate["common_contract_rules"]["upstream_invoked"] = True
        self.assert_catalog_invalid(candidate)

    def test_rejects_changed_engineering_evidence_invariant(self):
        candidate = copy.deepcopy(self.catalog)
        candidate["contracts"][0]["result_state_policy"]["engineering_evidence"] = True
        self.assert_catalog_invalid(candidate)

    def test_rejects_unsupported_state_without_review_escalation(self):
        candidate = copy.deepcopy(self.catalog)
        candidate["contracts"][0]["result_state_policy"]["unsupported_disposition"] = "PASS"
        self.assert_catalog_invalid(candidate)

    def test_rejects_missing_source_provenance(self):
        candidate = copy.deepcopy(self.catalog)
        del candidate["contracts"][0]["source_audit"]["upstream_commit"]
        self.assert_catalog_invalid(candidate)

    def test_rejects_unknown_or_unapproved_execution_mode(self):
        candidate = copy.deepcopy(self.catalog)
        candidate["contracts"][0]["execution_mode"] = "UPSTREAM"
        self.assert_catalog_invalid(candidate)

    def test_rejects_contract_count_drift(self):
        candidate = copy.deepcopy(self.catalog)
        candidate["contracts"].pop()
        self.assert_catalog_invalid(candidate)


if __name__ == "__main__":
    unittest.main()
