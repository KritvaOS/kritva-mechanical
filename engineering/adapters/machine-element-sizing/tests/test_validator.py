"""Unit tests for the D-223 mock-only contract validator; never invoke upstream code."""
import json
import math
import os
import sys
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
ADAPTER_DIR = os.path.dirname(HERE)
sys.path.insert(0, ADAPTER_DIR)

from validator import build_mock_result, validate_request  # noqa: E402


def fixture(name):
    with open(os.path.join(ADAPTER_DIR, "fixtures", name), encoding="utf-8") as fh:
        return json.load(fh)


class MockContractValidatorTests(unittest.TestCase):
    def test_valid_bolt_fixture_passes_contract_only(self):
        request = fixture("valid-bolt-request.json")
        errors = validate_request(request)
        self.assertEqual(errors, [])
        result = build_mock_result(request)
        self.assertEqual(result["contract_status"], "PASS")
        self.assertEqual(result["engineering_result"], "NOT_RUN")
        self.assertFalse(result["upstream_invoked"])
        self.assertFalse(result["engineering_evidence"])

    def test_invalid_fixtures_fail_closed(self):
        names = [
            "invalid-bolt-zero-count.json",
            "invalid-shaft-nonferrous-basis.json",
            "invalid-gear-tooth-count.json",
            "invalid-bolt-unknown-field.json",
            "invalid-bolt-missing-load.json",
        ]
        for name in names:
            with self.subTest(name=name):
                request = fixture(name)
                self.assertTrue(validate_request(request))

    def test_fatigue_true_requires_explicit_fatigue_strength(self):
        request = fixture("valid-bolt-request.json")
        request["inputs"]["fatigue"] = True
        self.assertTrue(any("fatigue_strength_MPa" in e for e in validate_request(request)))

    def test_nonfinite_numeric_input_is_rejected(self):
        request = fixture("valid-bolt-request.json")
        request["inputs"]["load_N"] = math.nan
        self.assertTrue(any("load_N" in e for e in validate_request(request)))

    def test_unknown_operation_is_rejected(self):
        request = fixture("valid-bolt-request.json")
        request["operation"] = "guess"
        self.assertTrue(any("operation" in e for e in validate_request(request)))

    def test_unhashable_operation_and_enum_values_fail_closed(self):
        request = fixture("valid-bolt-request.json")
        request["operation"] = ["bolt"]
        self.assertTrue(validate_request(request))
        request = fixture("valid-bolt-request.json")
        request["inputs"]["size"] = ["M8"]
        self.assertTrue(validate_request(request))

    def test_invalid_request_id_still_gets_safe_mock_result_id(self):
        request = fixture("valid-bolt-request.json")
        request["request_id"] = "bad id with spaces"
        result = build_mock_result(request)
        self.assertEqual(result["request_id"], "invalid-request")
        self.assertEqual(result["fixture_id"], "invalid-request")
        self.assertEqual(result["engineering_result"], "NOT_RUN")

    def test_wrong_upstream_pin_is_rejected(self):
        request = fixture("valid-bolt-request.json")
        request["provenance"]["upstream_commit"] = "0" * 40
        self.assertTrue(any("upstream_commit" in e for e in validate_request(request)))

    def test_assumptions_cannot_claim_engineering_approval(self):
        request = fixture("valid-bolt-request.json")
        request["assumptions"] = [{
            "id": "A1", "value": 1, "unit": "mm", "rationale": "synthetic fixture",
            "source_reference": "fixture-only", "disposition": "APPROVED"
        }]
        self.assertTrue(any("disposition" in e for e in validate_request(request)))


if __name__ == "__main__":
    unittest.main()
