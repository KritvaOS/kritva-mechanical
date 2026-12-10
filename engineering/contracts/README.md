# Cross-Skill Static Contract Set

| Property | Value |
|---|---|
| Contract set | `KMECH-CROSS-SKILL-STATIC-CONTRACTS` |
| Version | 0.1.0 |
| Status | PROPOSED — Q3 definition draft; validation and Owner review pending |
| Authority | D-223 software-only scope |
| Upstream pin | `119b1a946e2ea43784f5d045057b59757a1a7dd1` |
| Execution mode | `MOCK_ONLY` |
| Upstream invocation | Prohibited |
| Kritva design-data processing | Prohibited |
| Engineering outputs/evidence | Prohibited |

## Purpose

This directory defines candidate software interfaces for the nine remaining shortlisted upstream skill families after the machine-element-sizing Q2 mock work. These are static contract definitions, not adapters, engineering input schemas, executable wrappers or qualification evidence.

The machine-readable catalog is [cross-skill-static-contracts.v0.1.0.json](cross-skill-static-contracts.v0.1.0.json). Its structural schema is [cross-skill-static-contract-catalog.schema.json](../schemas/cross-skill-static-contract-catalog.schema.json).

## Contract coverage

| Contract | Skill | Candidate software boundary |
|---|---|---|
| KMECH-CSC-001 | `parametric-part-cad` | Static source/fixture metadata assessment only; no geometry or CAD-derived properties |
| KMECH-CSC-002 | `quick-fea` | Inert selector/property metadata validation only; no STEP, mesh or solver |
| KMECH-CSC-003 | `linkage-synthesis` | Abstract synthetic graph-envelope validation only; no coordinates or synthesis |
| KMECH-CSC-004 | `tolerance-stackup` | Synthetic contributor/policy metadata validation only; no stack-up or statistical calculation |
| KMECH-CSC-005 | `dfm-review` | Synthetic rule provenance/applicability metadata only; no measurement or process recommendation |
| KMECH-CSC-006 | `design-review-package` | Synthetic review/package completeness metadata only; no DFMEA, BOM or risk rating |
| KMECH-CSC-007 | `material-selection` | Synthetic property/index provenance metadata only; no ranking or allowables |
| KMECH-CSC-008 | `drawing-gdt-review` | Synthetic token/standard metadata only; no drawing, OCR, GD&T interpretation or red-line |
| KMECH-CSC-009 | `engineering-calc-report` | Synthetic calculation/report metadata consistency only; no calculation, margins or sign-off |

## Common envelope and state rules

Every contract records:
- contract ID and semantic version;
- upstream repository, exact commit/tree, audit section and reviewed source-file Git blob identifiers;
- candidate input/output artifact classes and required metadata;
- known static risks and mandatory blockers;
- `MOCK_ONLY` execution mode and an explicit no-execution guard;
- initial `NOT_RUN`, missing-authorization `BLOCKED`, detected `UNSUPPORTED` conditions escalated to `REVIEW_REQUIRED`, and invalid-input `INVALID_INPUT` handling;
- `SOFTWARE_TEST_PASS` as the only permitted future successful software-test state;
- `engineering_result: NOT_RUN`, `upstream_invoked: false` and `engineering_evidence: false`.

The source identifiers in the catalog are Git blob SHA-1 identifiers from the pinned upstream tree. They are **not** SHA-256 file checksums. Do not relabel or use them as SHA-256 evidence.

## Interpretation and limits

1. Candidate input/output descriptions are metadata-level interface proposals. They do not define or accept real engineering payloads.
2. Synthetic fixtures, if added later, must be clearly synthetic and must not encode Kritva dimensions, geometry, loads, materials, tolerances, drawings, mechanisms, supplier data or requirements.
3. A future mock adapter may validate contract metadata only. It must not import, spawn, wrap, invoke or otherwise reach an upstream entry point or engineering tool.
4. A contract/schema validation success means only that the software metadata conforms to the declared contract. It is not a mechanical calculation, design review, standards check, safety assessment or engineering approval.
5. Any missing authorization, Kritva design data, source ambiguity, unsupported operation or attempted engineering execution must fail closed.
6. CAD/FEA/solver, geometry, drawing/OCR, material ranking, tolerance calculation, DFM recommendation, DFMEA/BOM, engineering calculation and sign-off remain outside the D-223 boundary.

## Current Q3 disposition

- Nine candidate contracts drafted and linked to the static audit.
- Catalog schema drafted.
- Q3 tests have been authored under [tests/](tests/README.md), including schema meta-validation and synthetic negative metadata mutations. They have NOT been executed; no test pass, adapter execution, upstream execution or engineering processing is claimed.
- All nine contracts remain `NOT_RUN`; engineering-use disposition remains `BLOCKED`; interpretation requiring a human decision remains `REVIEW_REQUIRED`.
- Q3 is **DRAFTED — NOT YET ACCEPTED** pending structural validation, negative-case design, evidence capture and Owner review.

## Next software-only steps

1. Run the authored tests against the catalog in the approved controlled toolchain.
2. Review and resolve any test failures without weakening no-execution or provenance invariants.
3. Capture exact commands, tool versions, full output and SHA-256 hashes for the catalog, schema, test and fixture files in a Q3 evidence package.
4. Record package provenance and reviewer/Owner disposition.
5. Obtain Owner disposition before marking Q3 complete.

No task IDs, milestones, baselines, weights, credit, gates, HOLD flags or generated status are created or changed by this contract set. D-003 and D-052 remain unchanged.
