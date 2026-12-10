"""Software-only Q3 catalog and metadata-fixture contract tests.

These tests validate Kritva-owned JSON/schema metadata only. They must never
import or invoke upstream skill code, CAD/FEA/solver tools, or engineering APIs.
"""
import copy
import json
from pathlib import Path
import unittest

from jsonschema import Draft202012Validator


ROOT = Path(__file__).resolve().parents[2]
CATALOG_PATH = ROOT / "contracts" / "cross-skill-static-contracts.v0.1.0.json"
SCHEMA_PATH = ROOT / "schemas" / "cross-skill-static-contract-catalog.schema.json"
POSITIVE_PATH = ROOT / "contracts" / "fixtures" / "positive_metadata_cases.json"
NEGATIVE_PATH = ROOT / "contracts" / "fixtures" / "negative_catalog_cases.json"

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


def load_json(path):
    with path.open(encoding="utf-8") as stream:
        return json.load(stream)


def mutate(document, case):
    """Apply one declarative mutation to a private in-memory copy."""
    target = document
    path = case["path"]
    for key in path[:-1]:
        target = target[key]
    leaf = path[-1]
    if case["operation"] == "replace":
        target[leaf] = case["value"]
    elif case["operation"] == "remove":
        del target[leaf]
    elif case["operation"] == "add":
        target[leaf] = case["value"]
    else:
        raise AssertionError(f"Unknown fixture operation: {case['operation']}")


class CrossSkillCatalogTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.catalog = load_json(CATALOG_PATH)
        cls.schema = load_json(SCHEMA_PATH)
        cls.validator = Draft202012Validator(cls.schema)

    def test_schema_is_valid_draft_2020_12(self):
        Draft202012Validator.check_schema(self.schema)

    def test_canonical_catalog_matches_schema(self):
        self.validator.validate(self.catalog)

    def test_catalog_has_exact_nine_unique_contracts(self):
        contracts = self.catalog["contracts"]
        self.assertEqual(len(contracts), 9)
        self.assertEqual({item["skill_id"] for item in contracts}, EXPECTED_SKILLS)
        self.assertEqual(len({item["contract_id"] for item in contracts}), 9)

    def test_common_rules_fail_closed(self):
        rules = self.catalog["common_contract_rules"]
        self.assertEqual(rules["execution_mode"], "MOCK_ONLY")
        self.assertEqual(rules["initial_state"], "NOT_RUN")
        self.assertEqual(rules["engineering_result"], "NOT_RUN")
        self.assertIs(rules["upstream_invoked"], False)
        self.assertIs(rules["engineering_evidence"], False)

    def test_each_contract_preserves_guards_and_state_mapping(self):
        for contract in self.catalog["contracts"]:
            with self.subTest(skill=contract["skill_id"]):
                guard = contract["execution_guard"]
                self.assertIs(guard["upstream_invocation_allowed"], False)
                self.assertIs(guard["engineering_tool_invocation_allowed"], False)
                self.assertIs(guard["kritva_design_data_allowed"], False)
                self.assertIs(guard["engineering_output_generation_allowed"], False)
                self.assertIs(guard["synthetic_fixtures_only"], True)

                states = contract["result_state_policy"]
                self.assertEqual(states["initial_state"], "NOT_RUN")
                self.assertEqual(states["missing_authorization"], "BLOCKED")
                self.assertEqual(states["ambiguous_or_unsupported"], "REVIEW_REQUIRED")
                self.assertEqual(states["unsupported_state"], "UNSUPPORTED")
                self.assertEqual(states["unsupported_disposition"], "REVIEW_REQUIRED")
                self.assertEqual(states["invalid_input"], "INVALID_INPUT")
                self.assertEqual(states["success_state"], "SOFTWARE_TEST_PASS")
                self.assertEqual(states["engineering_result"], "NOT_RUN")
                self.assertIs(states["upstream_invoked"], False)
                self.assertIs(states["engineering_evidence"], False)

    def test_source_provenance_is_consistent_and_well_formed(self):
        provenance = self.catalog["upstream_provenance"]
        self.assertRegex(provenance["commit"], r"^[a-f0-9]{40}$")
        self.assertRegex(provenance["tree"], r"^[a-f0-9]{40}$")
        for contract in self.catalog["contracts"]:
            audit = contract["source_audit"]
            self.assertEqual(audit["upstream_commit"], provenance["commit"])
            self.assertEqual(audit["upstream_tree"], provenance["tree"])
            self.assertTrue(audit["source_files"])
            for source in audit["source_files"]:
                self.assertRegex(source["git_blob_sha"], r"^[a-f0-9]{40}$")
                self.assertIn(source["review_state"], {
                    "INSPECTED", "INSPECTED_NOT_RUN", "INSPECTED_NOT_PROCESSED"
                })

    def test_positive_metadata_fixtures_cover_all_nine_skills(self):
        fixture_set = load_json(POSITIVE_PATH)
        self.assertIs(fixture_set["synthetic_only"], True)
        cases = fixture_set["cases"]
        self.assertEqual(len(cases), 9)
        self.assertEqual({case["skill_id"] for case in cases}, EXPECTED_SKILLS)
        self.assertEqual(len({case["fixture_id"] for case in cases}), 9)
        for case in cases:
            with self.subTest(fixture=case["fixture_id"]):
                self.assertIs(case["metadata_only"], True)
                self.assertEqual(case["schema_version"], "0.1.0")
                self.assertTrue(case["synthetic_label"].startswith("synthetic-"))
                self.assertNotIn("dimensions", case)
                self.assertNotIn("coordinates", case)
                self.assertNotIn("loads", case)
                self.assertNotIn("material_values", case)

    def test_negative_fixtures_are_rejected_by_schema(self):
        fixture_set = load_json(NEGATIVE_PATH)
        self.assertIs(fixture_set["synthetic_only"], True)
        self.assertGreaterEqual(len(fixture_set["cases"]), 8)
        seen = set()
        for case in fixture_set["cases"]:
            with self.subTest(case=case["case_id"]):
                self.assertNotIn(case["case_id"], seen)
                seen.add(case["case_id"])
                self.assertEqual(case["expected"], "SCHEMA_REJECT")
                mutated = copy.deepcopy(self.catalog)
                mutate(mutated, case)
                with self.assertRaises(Exception):
                    self.validator.validate(mutated)

    def test_catalog_does_not_claim_execution_or_engineering_evidence(self):
        encoded = json.dumps(self.catalog).lower()
        self.assertNotIn('"upstream_invoked": true', encoded)
        self.assertNotIn('"engineering_evidence": true', encoded)
        self.assertNotIn('"engineering_output_generation_allowed": true', encoded)


if __name__ == "__main__":
    unittest.main()
