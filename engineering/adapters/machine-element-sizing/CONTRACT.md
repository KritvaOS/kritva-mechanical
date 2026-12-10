# Machine-Element-Sizing Adapter Contract

| Property | Value |
|---|---|
| Contract | KOS-MECH-MES-ADAPTER |
| Version | 0.1.0 |
| Status | PROPOSED — software-only mock contract |
| Authority | Kritva Program D-223; D-003 remains active |
| Upstream pin | `BaratiLab/mechanical-engineering-skills@119b1a946e2ea43784f5d045057b59757a1a7dd1` |

## 1. Purpose

Define a Kritva-owned, machine-readable boundary for future integration of the upstream `machine-element-sizing` skill. This version is for schema validation and mock/synthetic contract tests only.

**This contract is not an engineering calculator.** It does not call the upstream `me_sizing.py` script, reproduce its formulas, recommend a component or produce a sizing result. Every mock result must state `engineering_result: NOT_RUN`, `upstream_invoked: false` and `engineering_evidence: false`.

## 2. Authority and execution boundary

D-223 permits software architecture, schemas, adapters, validators, manifests, evidence packaging, documentation and mocked/synthetic tests. This contract stays inside that boundary.

Prohibited in this stage:

- importing, installing, invoking or wrapping the upstream calculator;
- running bolt, shaft, bearing, spring, weld or gear calculations for a Kritva design;
- selecting or recommending materials, grades, fasteners, bearings, springs, welds or gears;
- treating synthetic fixtures or mock PASS values as calculation, mechanical, safety or physical-test evidence;
- writing to upstream source, CAD data, design baselines or authoritative task registers.

D-003 continues to prohibit Kritva mechanical design execution and physical realisation. D-052 is unchanged.

## 3. Request envelope

The request schema is [machine-element-sizing-request.schema.json](../../schemas/machine-element-sizing-request.schema.json), JSON Schema Draft 2020-12.

Every request must include:

- contract version, request ID and skill ID;
- an explicit operation: `bolt`, `shaft`, `bearing`, `spring`, `weld` or `gear`;
- `execution_mode: MOCK_ONLY`;
- an operation-specific input object with explicit units encoded in field names;
- upstream repository, immutable commit, skill path and adapter revision;
- an assumptions array. An assumption is explicitly unapproved for engineering unless separately dispositioned by the authorised process.

No silent defaults are permitted. The schema requires explicit numeric values for the fields used by each operation and rejects unknown properties. This is a data-shape contract only; it does not assert that the values are physically sufficient or engineering-valid.

## 4. Operation-specific constraints

- **Bolt:** explicit size/grade, load, bolt count, tensile stress area, proof strength, preload fraction, joint stiffness and target factor. The wrapper must reject a zero/negative bolt count and values outside the declared fractions.
- **Shaft:** explicit alternating/mean bending and torque, (K_f), (K_{fs}), strengths, fatigue strength, fatigue-strength basis and reliability. Non-ferrous inputs require `fatigue_strength_basis: DESIGN_LIFE`. The upstream calculator currently has no design-life fatigue-strength input and computes (S'_e) from (S_{ut}); therefore no non-ferrous shaft request may be forwarded to it. No operation may be forwarded in this mock-only version.
- **Bearing:** explicit equivalent load, dynamic rating, speed, target life, reliability and application factor; do not silently use upstream defaults for (X), (Y) or application factor.
- **Spring:** explicit wire/coil dimensions, active coils, force, shear modulus, ultimate strength, shear-yield fraction and target factor; no implicit material default.
- **Weld:** explicit force, leg size, total weld length, electrode strength and target factor. If a bending moment is present, unit second moment and extreme-fibre distance are required.
- **Gear:** explicit module, tooth count, face width, torque, speed, yield strength, manufacturing profile and target factor. The upstream Lewis factor is tabulated/interpolated over a finite tooth-count range and its output is screening only; this mock contract does not perform that calculation.

These constraints are intended to prevent ambiguous request shapes. They do not validate standards applicability, supplier data, load cases, fatigue life, joint assumptions or engineering adequacy.

## 5. Result envelope

The result schema is [machine-element-sizing-mock-result.schema.json](../../schemas/machine-element-sizing-mock-result.schema.json).

A mock result reports only whether the software contract fixture was accepted, rejected, blocked or not run. It must always carry:

- `execution_mode: MOCK_ONLY`;
- `engineering_result: NOT_RUN`;
- `upstream_invoked: false`;
- `engineering_evidence: false`.

A contract-level `PASS` means only that the mock request satisfied the schema/validator under test. It is not an engineering PASS and must never be promoted to one.

## 6. Required mock test cases

The current fixture set is deliberately synthetic:

1. `fixtures/valid-bolt-request.json` — structurally valid bolt request;
2. `fixtures/invalid-bolt-zero-count.json` — `n_bolts: 0`;
3. `fixtures/invalid-shaft-nonferrous-basis.json` — non-ferrous shaft with a non-`DESIGN_LIFE` fatigue basis;
4. `fixtures/invalid-gear-tooth-count.json` — tooth count below the declared range;
5. `fixtures/invalid-bolt-unknown-field.json` — undeclared input property;
6. `fixtures/invalid-bolt-missing-load.json` — missing required input;
7. `fixtures/mock-result-contract-pass.json` — example contract-level PASS with engineering result still NOT_RUN.

The test plan must additionally cover unsupported operations, invalid fractions, non-positive dimensions/loads, and result-envelope assertions that prohibit upstream invocation and engineering evidence.

The test harness must use only Kritva-owned schema/validator/mock code and synthetic fixture data. It must not import or invoke upstream Python modules, execute shell commands, install packages, access the network or read/write outside its fixture and temporary test directories.

## 7. Acceptance boundary

The software-only implementation artifacts now exist: `validator.py`, `tests/test_validator.py`, both JSON Schemas and the synthetic fixtures. Before this contract can be called validated or accepted:

- validate both schemas against the declared Draft 2020-12 meta-schema using an approved validator;
- run the fail-closed request-validator unit tests;
- test every positive and negative fixture;
- prove the mock result always reports `NOT_RUN` and `upstream_invoked: false`;
- capture tool/version information and hashes for the schema, fixtures and test code;
- obtain owner review of the contract.

No repository CI, local gate or test pass is claimed by creating these documents. The current state is a proposed interface contract only.

## 8. Approved schema-validation toolchain

The Owner approved `jsonschema==4.26.0` with JSON Schema Draft 2020-12 for
D-223 software-only qualification on 2026-12-09. The controlled environment must
pre-provision this exact version; the test harness must not install packages or
access the network. The repository test suite checks the package version and
uses `Draft202012Validator.check_schema` for both schemas, then validates the
synthetic fixtures and protected mock-result fields. See
[the approved toolchain record](../../qualification/TOOLCHAIN.md).

A successful schema/unit test is software contract evidence only. It does not
validate standards applicability, engineering methods, material data, load
cases, design adequacy, safety, or physical performance.
