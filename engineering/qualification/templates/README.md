# Software Qualification Mock and Sample Templates

| Property | Value |
|---|---|
| Scope | D-223 software-only qualification |
| Status | PROPOSED templates; not qualification evidence |
| Data class | Synthetic examples only |
| Upstream execution | Prohibited |
| Engineering evidence | None |

## Purpose

This folder provides reusable templates and a synthetic checklist for exercising the software controls defined in [SKILL_INTEGRATION.md](../../SKILL_INTEGRATION.md), section 10.1.

It is intended to help build and review the Q0–Q6 qualification evidence package. It is not an engineering calculation package, drawing review package, CAD/FEA input set, or approval record.

## Files

| File | Purpose |
|---|---|
| `qualification-case.template.json` | Blank structure for a single software-only qualification case |
| `qualification-run-manifest.template.json` | Run identity, source pin, environment, fixture and output provenance |
| `test-evidence-record.template.json` | One test's expected/actual result and evidence reference |
| `synthetic-test-matrix.json` | Coverage catalogue for all 12 minimum test groups |
| `fail-closed-scenarios.json` | Required blocked/rejected/invalid/review-required scenarios |
| `qualification-summary.template.md` | Human-readable review summary and Owner disposition |

The existing machine-element-sizing fixtures remain in [the adapter fixture directory](../../adapters/machine-element-sizing/fixtures/). This folder references them; it does not duplicate or replace them.

## How to use

1. Copy a `*.template.*` file to a new, unique qualification-run directory. Never edit the template in place.
2. Replace every `REPLACE_ME` field and identify all fixture data as synthetic.
3. Keep each check's execution status as `NOT_RUN` until the test has actually been executed and its exit code and evidence have been captured.
4. Record software test outcomes as `SOFTWARE_TEST_PASS` or `SOFTWARE_TEST_FAIL`; do not use engineering PASS/FAIL.
5. Link each test to its fixture, test implementation, command, tool version, log and output hash.
6. Record skipped or blocked checks with reasons. Do not silently omit them.
7. Obtain Owner review before describing a qualification package as accepted.

## Coverage map

| Q stage | Template coverage |
|---|---|
| Q0 | Source pin and file-hash fields in the run manifest |
| Q1 | Common case, result, provenance and evidence vocabulary |
| Q2 | Existing machine-element-sizing request/result schemas, fixtures and validator tests |
| Q3 | Cross-skill contract IDs and unsupported-operation scenarios |
| Q4 | Run manifest, evidence record, output hashes and summary reconciliation |
| Q5 | Twelve-group synthetic test matrix and fail-closed scenarios |
| Q6 | Review summary and explicit Owner disposition fields |

## Safety and interpretation

- All sample identifiers and values are synthetic placeholders; do not adapt them into Kritva design inputs.
- Do not import, install, invoke or wrap upstream engineering skills.
- Do not use CAD, FEA, solvers, OCR, drawing analysis or other engineering tools.
- Do not process Kritva geometry, drawings, loads, materials, tolerances, mechanisms, supplier data or engineering requirements.
- A successful software check validates only the software contract/test case. It is not engineering-method validation, design acceptance, safety evidence or release approval.
- D-003 and D-052 remain unchanged. This folder does not authorize mechanical design, procurement, fabrication, prototypes or physical testing.

## Completion rule

A folder containing templates is not evidence that checks have passed. A check is complete only when the test implementation has run against the declared synthetic fixture, its result is reproducible, evidence is retained and the required review is recorded.
