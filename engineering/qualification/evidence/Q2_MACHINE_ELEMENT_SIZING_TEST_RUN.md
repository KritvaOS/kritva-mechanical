# Q2 Machine-Element-Sizing Mock Qualification Run

| Field | Recorded value |
|---|---|
| Qualification work package | Q2 — Machine-element-sizing mock completion |
| Execution date | 2026-12-10 |
| Execution disposition | **PASS — 15/15 tests** |
| Owner review | **ACCEPTED** (Dinesh Annayya, program owner; 2026-12-10) |
| Q2 execution activity | **CLOSED** |
| Repository | `KritvaOS/kritva-mechanical` |
| Repository HEAD reported by operator | `ef95579ac711adbd0566aa2d132f60a2ed670527` |
| Python | `3.13.11` |
| `jsonschema` | `4.26.0` |
| Schema dialect | JSON Schema Draft 2020-12 |
| Test count | 15 |
| Passed / failed / errors | 15 / 0 / 0 |
| Runtime | 0.086 seconds |

## Command

Executed from the repository root with `.venv-qualification` active:

```bash
python -m unittest discover \
  -s engineering/adapters/machine-element-sizing/tests -v
```

## Captured test output

```text
test_all_invalid_request_fixtures_are_rejected_by_schema (test_schemas.MachineElementSizingSchemaTests.test_all_invalid_request_fixtures_are_rejected_by_schema) ... ok
test_approved_jsonschema_version_is_present (test_schemas.MachineElementSizingSchemaTests.test_approved_jsonschema_version_is_present) ... ok
test_both_schemas_are_valid_draft_2020_12_schemas (test_schemas.MachineElementSizingSchemaTests.test_both_schemas_are_valid_draft_2020_12_schemas) ... ok
test_mock_result_fixture_matches_result_schema (test_schemas.MachineElementSizingSchemaTests.test_mock_result_fixture_matches_result_schema) ... ok
test_result_schema_rejects_engineering_execution_or_evidence_claims (test_schemas.MachineElementSizingSchemaTests.test_result_schema_rejects_engineering_execution_or_evidence_claims) ... ok
test_valid_synthetic_request_fixture_matches_schema (test_schemas.MachineElementSizingSchemaTests.test_valid_synthetic_request_fixture_matches_schema) ... ok
test_assumptions_cannot_claim_engineering_approval (test_validator.MockContractValidatorTests.test_assumptions_cannot_claim_engineering_approval) ... ok
test_fatigue_true_requires_explicit_fatigue_strength (test_validator.MockContractValidatorTests.test_fatigue_true_requires_explicit_fatigue_strength) ... ok
test_invalid_fixtures_fail_closed (test_validator.MockContractValidatorTests.test_invalid_fixtures_fail_closed) ... ok
test_invalid_request_id_still_gets_safe_mock_result_id (test_validator.MockContractValidatorTests.test_invalid_request_id_still_gets_safe_mock_result_id) ... ok
test_nonfinite_numeric_input_is_rejected (test_validator.MockContractValidatorTests.test_nonfinite_numeric_input_is_rejected) ... ok
test_unhashable_operation_and_enum_values_fail_closed (test_validator.MockContractValidatorTests.test_unhashable_operation_and_enum_values_fail_closed) ... ok
test_unknown_operation_is_rejected (test_validator.MockContractValidatorTests.test_unknown_operation_is_rejected) ... ok
test_valid_bolt_fixture_passes_contract_only (test_validator.MockContractValidatorTests.test_valid_bolt_fixture_passes_contract_only) ... ok
test_wrong_upstream_pin_is_rejected (test_validator.MockContractValidatorTests.test_wrong_upstream_pin_is_rejected) ... ok

----------------------------------------------------------------------
Ran 15 tests in 0.086s

OK
```

## Historical first attempt

The first captured attempt used `jsonschema==4.19.2` and reported 14 passed, 1 failed. The sole failure was the test enforcing the Owner-approved `4.26.0` package pin. That run is retained as historical evidence; it is not overwritten or represented as a schema defect. The successful run above used `4.26.0`.

## Owner disposition and recorded limitations

On 2026-12-10, Dinesh Annayya (identified as program owner in the repository's integration specification) explicitly directed that the Q2 execution activity be closed and the Owner review be recorded complete. The disposition is:

**ACCEPTED for the D-223 software-only Q2 mock qualification scope. Q2 execution CLOSED.**

The Owner accepts the following evidence limitations as recorded deviations for this Q2 disposition:

- The installation source/provenance for `jsonschema==4.26.0` was not included in the captured run evidence. The exact installed version was verified.
- SHA-256 hashes for the schema, validator, test and fixture files were not captured as part of this run record.
- The successful terminal output and exact runtime/package versions were supplied by the operator in the project conversation and transcribed here. No independent terminal session or CI artifact was available to this record.

These limitations are not silently treated as satisfied. The Owner's acceptance is explicit and scoped to this Q2 execution; it does not assert package provenance or file hashes that were not captured.

## Scope and safety boundary

- Kritva-owned schemas, validator, tests and synthetic fixtures only.
- No upstream engineering skill code was invoked.
- No mechanical calculations, sizing recommendations, CAD, FEA, geometry, manufacturing, procurement, fabrication or physical testing was performed.
- Synthetic/mock results are software evidence only, not engineering, mechanical, safety or physical-test evidence.
- D-003 and D-052 remain unchanged. No engineering authorization, task baseline, acceptance criterion, program gate, HOLD flag or generated status is changed.
- This Q2 disposition does not complete Q3–Q6 or the broader E2 integration stage, and does not authorize engineering execution.

## Final disposition

| Item | Disposition |
|---|---|
| Q2 test execution | **PASS — 15/15** |
| Q2 Owner review | **COMPLETE — ACCEPTED with recorded evidence limitations** |
| Q2 execution activity | **CLOSED** |
| Broader software-only qualification plan | Remains proposed; other work packages remain open |
| Mechanical/engineering qualification | Not performed; remains outside scope |
