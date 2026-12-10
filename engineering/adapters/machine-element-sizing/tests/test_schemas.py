"""Draft 2020-12 schema tests for the machine-element-sizing mock contract.

These tests validate JSON structure only. They never invoke upstream engineering code.
The approved jsonschema dependency must already be present in the controlled test
environment; the test harness does not install packages or access the network.
"""
from __future__ import annotations

import copy
import importlib.metadata
import json
from pathlib import Path
import unittest

from jsonschema import Draft202012Validator


HERE = Path(__file__).resolve().parent
ADAPTER_DIR = HERE.parent
ENGINEERING_DIR = ADAPTER_DIR.parents[1]
SCHEMA_DIR = ENGINEERING_DIR / "schemas"
FIXTURE_DIR = ADAPTER_DIR / "fixtures"

REQUEST_SCHEMA_PATH = SCHEMA_DIR / "machine-element-sizing-request.schema.json"
RESULT_SCHEMA_PATH = SCHEMA_DIR / "machine-element-sizing-mock-result.schema.json"


def load_json(path: Path):
    with path.open(encoding="utf-8") as stream:
        return json.load(stream)


class MachineElementSizingSchemaTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.request_schema = load_json(REQUEST_SCHEMA_PATH)
        cls.result_schema = load_json(RESULT_SCHEMA_PATH)
        cls.request_validator = Draft202012Validator(cls.request_schema)
        cls.result_validator = Draft202012Validator(cls.result_schema)

    def test_approved_jsonschema_version_is_present(self):
        self.assertEqual(importlib.metadata.version("jsonschema"), "4.26.0")

    def test_both_schemas_are_valid_draft_2020_12_schemas(self):
        Draft202012Validator.check_schema(self.request_schema)
        Draft202012Validator.check_schema(self.result_schema)

    def test_valid_synthetic_request_fixture_matches_schema(self):
        request = load_json(FIXTURE_DIR / "valid-bolt-request.json")
        self.assertEqual(list(self.request_validator.iter_errors(request)), [])

    def test_all_invalid_request_fixtures_are_rejected_by_schema(self):
        names = (
            "invalid-bolt-zero-count.json",
            "invalid-shaft-nonferrous-basis.json",
            "invalid-gear-tooth-count.json",
            "invalid-bolt-unknown-field.json",
            "invalid-bolt-missing-load.json",
        )
        for name in names:
            with self.subTest(fixture=name):
                request = load_json(FIXTURE_DIR / name)
                self.assertTrue(
                    list(self.request_validator.iter_errors(request)),
                    msg=f"{name} unexpectedly satisfied the request schema",
                )

    def test_mock_result_fixture_matches_result_schema(self):
        result = load_json(FIXTURE_DIR / "mock-result-contract-pass.json")
        self.assertEqual(list(self.result_validator.iter_errors(result)), [])

    def test_result_schema_rejects_engineering_execution_or_evidence_claims(self):
        result = load_json(FIXTURE_DIR / "mock-result-contract-pass.json")
        mutations = (
            ("engineering_result", "PASS"),
            ("upstream_invoked", True),
            ("engineering_evidence", True),
            ("execution_mode", "ENGINEERING"),
        )
        for key, value in mutations:
            with self.subTest(field=key):
                candidate = copy.deepcopy(result)
                candidate[key] = value
                self.assertTrue(
                    list(self.result_validator.iter_errors(candidate)),
                    msg=f"result schema accepted prohibited value for {key}",
                )


if __name__ == "__main__":
    unittest.main()
