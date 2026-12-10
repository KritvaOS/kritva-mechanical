# Engineering Skill Integration Specification

| Property | Value |
|---|---|
| Document ID | KOS-MECH-ENGINEERING-SKILL-INTEGRATION |
| Repository | `KritvaOS/kritva-mechanical` |
| Document Type | Engineering architecture specification |
| Status | PROPOSED — owner review required |
| Version | 0.2.0 |
| Owner | Dinesh (program owner) |
| Reviewer / Approver | Owner; independent mechanical reviewer not yet identified (PD-007 pending) |
| Upstream project | [BaratiLab/mechanical-engineering-skills](https://github.com/BaratiLab/mechanical-engineering-skills) |
| Upstream pin reviewed | `119b1a946e2ea43784f5d045057b59757a1a7dd1` (2026-11-03 commit) |
| Related policy | [CAD_WORKFLOW.md](../docs/CAD_WORKFLOW.md), [AGENTS.md](../AGENTS.md), [SANITY_PLAN.md](../verification/SANITY_PLAN.md), [REGRESSION_PLAN.md](../verification/REGRESSION_PLAN.md), [D-223 software-only scope](https://github.com/KritvaOS/kritva-program/blob/main/v2/DECISIONS.md) |
| Authority | Proposed integration policy only; does not amend program decisions, task baselines, safety gates or the CAD workflow policy |

## 1. Purpose

Define how Kritva Mechanical may evaluate and integrate reusable AI-agent mechanical-engineering skills while retaining ownership of robot requirements, interfaces, design data, verification evidence and release decisions.

The upstream project is a capability source, not an engineering authority for Kritva. Its skills may provide reusable workflows, scripts, reference data and tests. Kritva-specific wrappers, contracts and acceptance rules must govern their use on Kritva work.

The objective is not to make an agent an autonomous mechanical design authority. The objective is a reproducible, auditable engineering assistant whose outputs are traceable and independently reviewable.

## 2. Current authority and implementation boundary

**D-223 is accepted (2026-12-09).** It authorizes a bounded software-only engineering-capability scope while D-003 remains active. For this integration, the permitted scope is:

- static review of upstream source, requirements, licences, dependency metadata and security characteristics;
- software architecture, interface and schema definitions, adapters, orchestration, validators, manifests, evidence packaging and documentation;
- Kritva-owned mock/synthetic fixtures and unit/contract tests with fail-closed behaviour.

This approval does **not** authorize upstream engineering-skill execution or any tool run that produces Kritva mechanical engineering outputs. In particular, it does NOT authorize:

- installing or running upstream CAD, FEA, simulation, sizing, linkage-synthesis or geometry-generation skills for Kritva work;
- creation, modification or release of Kritva geometry, including demonstration or training geometry, or production of manufacturing drawings;
- CAD-derived mass, centre-of-gravity or inertia values, FEA or design simulation, or machine-element sizing/selection for Kritva designs;
- actuator, linkage or structural design; component selection; final BOMs; supplier quotations; procurement; fabrication; prototypes; physical tests; or design freeze;
- treating mock/synthetic outputs as mechanical, safety, simulation or physical-test evidence.

Software-only tests may execute Kritva-owned adapter, validator and mock-harness code against synthetic fixtures, provided they cannot invoke upstream engineering scripts or CAD/FEA tools and cannot write engineering design outputs. Any failure or missing authorization must fail closed. D-003 remains the controlling hold for design execution and physical realisation. D-052 applies only to its named actuator workstreams and is not changed or expanded by this specification.

This specification does not register the `ROB-MECH` namespace, create task IDs, alter the task register, or confer program credit. The local task IDs remain provisional until registered by `kritva-program`.

## 3. Design principles

1. **Kritva owns engineering intent.** Requirements, approved interfaces, design baselines, safety limits and release decisions remain in Kritva repositories and program governance.
2. **Upstream skills are replaceable dependencies.** No upstream prompt, script, model, reference table or default is automatically authoritative for Kritva.
3. **Pinned and reproducible.** Every evaluation records the exact upstream commit, skill directory, source-file hashes, tool versions, dependency lock and execution environment.
4. **Deterministic calculations where possible.** The agent may plan and explain; deterministic scripts perform numerical work. Stochastic model proposals must be identified as such and cannot bypass deterministic checks.
5. **Fail closed.** Missing, stale, ambiguous or unapproved inputs produce BLOCKED / NOT_RUN, not guessed values or a successful result.
6. **Evidence before claims.** Every result identifies its inputs, assumptions, method, tool versions, checks and output hashes.
7. **Human engineering authority.** Automated checks do not approve designs, safety, fabrication or release.
8. **No cross-repository ownership transfer.** Actuator internals remain in the actuator repositories; Kritva Mechanical consumes only approved, versioned interface data.

## 4. Proposed integration architecture

The integration has four layers:

| Layer | Responsibility | Authority |
|---|---|---|
| Upstream skill library | Reusable skill instructions, scripts, references and upstream tests | Upstream project only |
| Kritva skill adapter | Pin, allowed entry points, input/output contract, dependency policy, guardrails and provenance | Kritva Mechanical |
| Engineering evidence pipeline | Run manifests, deterministic checks, reports, artifact hashes and review records | Kritva Mechanical |
| Governance and release | Owner decisions, safety gates, task acceptance, baseline and release authorization | `kritva-program` and designated owners |

A skill adapter must not change an upstream result silently. Kritva-specific changes are maintained as explicit patches or wrapper logic, with a documented reason and test.

### 4.1 Proposed repository organization

Software-only paths for schemas, adapters, validators, manifests and mock tests may be created under D-223. Paths or tools that produce engineering outputs remain blocked by D-003. Do not create empty scaffolding without a concrete implementation need.

```text
engineering/
  SKILL_CATALOG.md
  SKILL_INTEGRATION.md
  UPSTREAM_PROVENANCE.md
  TOOLCHAIN.md
  standards/
  schemas/
skills/
  <skill-id>/
    SKILL.md                 # Kritva adapter / invocation contract
    adapter/
    tests/
    references/
results/
  <task-id>/<design-revision>/<run-id>/
    run-manifest.json
    inputs/
    reports/
    plots/
    checksums.sha256
```

This specification itself is stored at `engineering/SKILL_INTEGRATION.md`. The catalog, provenance record, schemas and wrappers are separate follow-up deliverables.

## 5. Initial skill shortlist

The upstream project currently advertises 33 skills. The following shortlist is based on their published skill instructions and is a candidate evaluation order, not an approval to install or execute them.

| Skill | Proposed Kritva use | Important limitation / gate | Initial priority |
|---|---|---|---|
| `parametric-part-cad` | Parametric brackets, plates, mounts, enclosures and fixtures | Geometry generation is prohibited for Kritva while D-003 is active; CAD tool choice remains governed by CAD_WORKFLOW.md | P1 |
| `machine-element-sizing` | Bolts, shafts, bearings, springs, welds and spur-gear screening | Confirm formulas, standards, units and applicability; gear output is Lewis screening, not final AGMA/ISO design | P1 |
| `quick-fea` | Linear-static and modal screening of parts | Linear elastic, small displacement, isotropic material; no contact/preload/plasticity; hand calculation and mesh convergence required; not safety qualification | P1 |
| `linkage-synthesis` | Planar path-generation mechanisms for selected mechanisms | Planar, revolute-only, single-crank rigid-link assumptions; not a general humanoid kinematics/dynamics solver | P1 |
| `tolerance-stackup` | Worst-case, RSS and Monte Carlo dimensional stack-ups | Needs approved datums, tolerance sources and distributions; statistical assumptions must be explicit | P2 |
| `dfm-review` | Machining, sheet-metal, molding and additive-manufacturing review | Advice must be checked against actual supplier/process capability; does not authorize manufacture | P2 |
| `design-review-package` | Requirements matrix, DFMEA, BOM roll-up, risk register and PDR/CDR checklist | Generated ratings and cost data require accountable human review and sourced inputs | P2 |
| `material-selection` | Rank candidate materials against requirements | Data source, temper/grade, environment, availability and design allowables must be validated | P2 |
| `drawing-gdt-review` | Drawing completeness and GD&T review | Must use Kritva-approved drawing and datum standards; cannot infer missing design intent | P2 |
| `engineering-calc-report` | Standardized calculation report generation | Report formatting does not validate the underlying method or inputs | P2 |

No skill is yet APPROVED, INSTALLED, QUALIFIED or RELEASED for Kritva design work. Priority describes evaluation order only.

## 6. Upstream provenance and dependency control

### 6.1 Pinning

The initial paper-review baseline is upstream commit:

```text
Repository: BaratiLab/mechanical-engineering-skills
Commit:     119b1a946e2ea43784f5d045057b59757a1a7dd1
Reviewed:   2026-12-09
```

This is a review pin, not an endorsement that every skill at that commit has been audited or tested. Before any future executable integration:

- resolve and record the commit's full tree SHA and the SHA-256 of every included skill file;
- record the selected skill directories and exclude unrelated skills;
- inspect every selected `SKILL.md`, script, reference, test, downloaded asset and external command;
- review transitive dependencies, licences, network access, file-system access and subprocess behaviour;
- pin Python and external tool versions and use a reproducible environment/lock file;
- do not use an unpinned branch such as `main` as an execution dependency;
- review every upstream update as a new change, with diff, regression tests and explicit approval.

The upstream pin may be advanced only through a reviewed provenance update. A moving upstream branch must never change Kritva results implicitly.

### 6.2 Vendoring strategy

Preferred initial strategy: keep upstream code external and version-pinned; maintain thin Kritva-owned adapters and provenance records. Do not copy all 33 skills into Kritva.

If a selected skill must later be vendored, preserve its original licence and copyright notices, record the upstream commit and source hashes, identify every local modification, and retain a patch or reproducible import procedure. Do not assume the upstream MIT licence changes the licence of Kritva-owned files or resolves all third-party dependency licences.

### 6.3 Supply-chain review

Before execution is permitted, review:

- package and binary provenance, pinned versions and known vulnerabilities;
- scripts that download models, datasets or other executable assets;
- subprocess invocation, shell interpolation and path traversal risks;
- outbound network calls and telemetry;
- file writes, overwrite behaviour and cleanup;
- untrusted content in CAD files, PDFs, CSVs, images and generated prompts;
- licence compatibility for code, reference data, models, weights and generated outputs.

The skill runtime must use a least-privilege workspace, no secrets, no production data, no unrestricted network and no write access to authoritative source inputs. Any required network retrieval must be declared, pinned, checksummed and reviewed.

## 7. Kritva input contract

A skill may run on a Kritva design only when the applicable inputs are available, current and authorized. The authoritative engineering input schema is a future deliverable; the D-223 machine-element-sizing mock request schema is a software-test contract only and is not an approved design-input schema. The following fields are normative requirements for any future engineering run.

| Input group | Required fields |
|---|---|
| Work identity | Kritva task ID, subsystem, design baseline ID, design revision |
| Requirement basis | Requirement IDs, limits, verification intent and source references |
| Geometry | Source file reference, format, units, coordinate frame, datum definition and checksum (only after CAD authorization) |
| Interface dependencies | Upstream repository, approved interface revision, source commit, maturity and owner |
| Loads and environment | Load case ID, forces, moments, speed, duty cycle, temperature, environment and units |
| Materials | Exact grade/temper, property values, source, temperature basis and allowable/uncertainty |
| Assumptions | Explicit value, unit, rationale, source/default, confidence and approval state |
| Toolchain | Skill ID/version, upstream commit, script hash, runtime, dependency versions and platform |
| Authorization | Applicable owner decision, hold state and permitted activity scope |

### 7.1 Actuator interface inputs

For actuator-related robot design, consume a controlled interface package from the owning actuator repository. At minimum it should identify:

- approved STEP geometry or an approved geometry reference and checksum;
- mechanical datums, coordinate frame, mounting-hole pattern and fastener specification;
- mass, centre of gravity and inertia, with method and revision;
- continuous and peak torque, speed, duty cycle and mechanical travel limits;
- radial, axial and moment load limits and their reference locations;
- thermal envelope, operating temperature and heat-rejection assumptions;
- connector, cable-exit and routing envelopes where relevant;
- interface revision, owner, maturity (PRELIMINARY / APPROVED / SUPERSEDED) and approval evidence.

A preliminary or superseded interface is not silently promoted to approved. If any required interface datum is missing, the dependent skill run is BLOCKED or explicitly limited to a paper-only sensitivity study.

### 7.2 Units and coordinate frames

Use the accepted CAD workflow convention: SI-based values with units on every quantity; right-handed X forward, Y left, Z up; positive rotations by the right-hand rule; documented robot base, support and joint frames. Calculations may use consistent m or mm and rad/rad/s, with explicit conversions. Do not infer joint axes, zero positions or datums from artwork.

## 8. Execution contract

D-223 permits execution of Kritva-owned software adapters, validators and mock harnesses against synthetic fixtures only. It does not permit invoking upstream engineering scripts or CAD/FEA/solver tools. The following sequence is a future contract for any engineering-skill execution after a separate scope-specific owner decision lifts the applicable hold; it is not an execution authorization:

When execution is eventually authorized, every skill adapter must follow this sequence:

1. **Preflight:** verify authorization, hold state, task scope, inputs, revisions, units, provenance and environment.
2. **Input freeze:** create a read-only snapshot of all inputs and record checksums.
3. **Assumption declaration:** list missing values, defaults and idealizations. Ask for essential missing design inputs; never silently invent loads, material allowables, interface dimensions or safety factors.
4. **Plan:** identify the skill, exact scripts and checks to run. No tool invocation outside the adapter allowlist.
5. **Execute:** run in an isolated, least-privilege environment with resource limits and captured logs.
6. **Validate:** run upstream tests plus Kritva known-answer, dimensional, interface and plausibility checks relevant to the skill.
7. **Independent check:** perform a hand calculation, alternative method, convergence check or independent review as applicable.
8. **Package:** emit report, plots, native editable source, neutral export where authorized, run manifest and checksums.
9. **Review:** submit for the required mechanical and safety review. No automatic design approval.
10. **Record:** preserve the immutable result and link it to the exact design revision and review disposition.

A failed preflight or required check must prevent a PASS result. A retry creates a new run ID; it must not overwrite the earlier evidence.

## 9. Output and evidence contract

Each completed run must produce a machine-readable manifest and human-readable report. The manifest must include:

- run ID, UTC timestamp, task ID, subsystem, design baseline and revision;
- exact input file references and SHA-256 checksums;
- requirement and interface revision references;
- skill ID, adapter revision, upstream commit, script hashes and dependency/tool versions;
- command or structured invocation, parameters, units and environment;
- assumptions, defaults, exclusions and unresolved questions;
- each check ID, result, tolerance, measured value and evidence location;
- output file paths, media types, sizes and SHA-256 checksums;
- execution identity, reviewer disposition and approval references when available.

### 9.1 Result vocabulary

Use the following technical result vocabulary in skill reports:

| Result | Meaning |
|---|---|
| PASS | All defined checks for the declared scope passed |
| FAIL | One or more checks failed |
| BLOCKED | Required input, authorization or dependency is missing |
| NOT_RUN | The skill or check was not executed |
| NOT_APPLICABLE | The check does not apply, with reason |
| REVIEW_REQUIRED | Automated checks completed but human engineering disposition remains open |

Do not collapse these results into a single green status. A skill report may say PASS for a narrow calculation while the design remains REVIEW_REQUIRED.

### 9.2 Evidence classes

Every claim identifies its evidence type and scope. Reuse the repository/program evidence vocabulary where defined; do not create a new program status schema. At minimum distinguish:

- S — static/document inspection;
- C — calculation or analytical evidence;
- Sim — simulation evidence;
- T — controlled physical test evidence;
- R — human review record.

A simulation or calculation is not physical-test evidence. A generated report is not itself proof that its calculations are correct.

## 10. Skill-specific validation obligations

| Skill | Minimum validation before any result can be relied on |
|---|---|
| Parametric CAD | Parameter and unit audit; valid single-solid/assembly checks; bounding-box and datum checks; source-to-export traceability; visual inspection; round-trip interoperability test when approved |
| Machine-element sizing | Formula and standard review; unit tests and known-answer cases; material-property provenance; hand estimate; failure criterion and safety factor stated; load spectrum suitability |
| Quick FEA | Explicit idealization; material and boundary-condition review; equilibrium check; hand-calculation comparison; mesh-convergence study; singularity treatment; independent engineering review |
| Linkage synthesis | Topology and DOF validation; full-cycle kinematic checks; branch-defect detection; link ratio, footprint and transmission-angle review; scaled CAD and strength checks before hardware use |
| Tolerance stack-up | Datum chain review; tolerance-source traceability; worst-case and RSS assumptions; distribution justification for Monte Carlo; sensitivity and contributor review |
| DFM review | Process and supplier assumptions stated; critical features and tolerances reviewed; tooling, finish, inspection and assembly constraints identified |
| Design review package | Requirement traceability; FMEA scale/source review; action owners and due dates; BOM source and price basis; risk ownership; review checklist and open decisions |
| Material selection | Property source/grade/temper/orientation and temperature basis; dimensional consistency and index derivation; cost-objective validity; brittle/anisotropic material applicability; supplier allowables and uncertainty |

The upstream skill's own documented limits must be repeated in every relevant output. In particular, quick-fea is linear elastic, small-deflection analysis and does not model contact, preload or plasticity; machine-element gear sizing is screening only; linkage-synthesis is planar and revolute-only. No output may be represented as a qualified safety analysis solely because the script completed.

## 10.1 Software-only qualification plan under D-223

**Status: PROPOSED; no skill qualification or engineering execution is authorized by this plan.** This section defines a sequence for qualifying Kritva-owned software contracts, validators and mock orchestration only. It does not qualify upstream engineering methods, mechanical outputs, design data or safety evidence.

### Qualification boundary

Permitted work is limited to static source review, software schemas, adapters, manifest/evidence packaging, documentation and tests against Kritva-owned synthetic fixtures. Mock inputs must be obviously synthetic and must not represent Kritva geometry, loads, materials, tolerances, mechanisms, drawings, supplier data or engineering requirements.

Explicitly prohibited under the current scope: invoking upstream skill scripts, installing/running CAD/FEA/solver/OCR/drawing-analysis tools for Kritva, processing Kritva design inputs, producing geometry/drawings/BOM/engineering calculations or engineering reports, selecting materials/components, procurement, fabrication, prototypes, physical tests or design release. Synthetic test results are software evidence only.

### Work packages and sequence

| Order | Work package | Deliverables | Software exit evidence | Restrictions |
|---|---|---|---|---|
| Q0 | Establish baseline and source inventory | Pinned upstream commit/tree; audited skill list and file hashes; dependency/licence/security inventory; explicit scope record | Provenance record is reproducible and all ten static audit sections are linked | No upstream code execution or installation |
| Q1 | Common contract vocabulary | Versioned status/result vocabulary, provenance model, source-reference schema, assumption model, error model, immutable run-manifest schema | Schema examples validate; missing/unknown states fail closed; schemas identify their own version and compatibility | Do not create a program status schema or update generated status |
| Q2 | Machine-element-sizing mock completion | Complete request/result contract; synthetic fixtures; fail-closed validator; validator unit tests; JSON Schema 2020-12 meta-validation evidence | **Completed 2026-12-10:** 15/15 Kritva-owned tests passed; exact command and versions recorded; Owner disposition ACCEPTED and Q2 execution CLOSED. See [Q2 run record](qualification/evidence/Q2_MACHINE_ELEMENT_SIZING_TEST_RUN.md). Package provenance and source/fixture hashes are recorded as evidence limitations accepted by the Owner. | Never invoke upstream sizing code; no Kritva sizing or recommendations |
| Q3 | Cross-skill static contracts | Candidate input/output contracts for CAD, FEA, linkage, tolerance, DFM, design review/FMEA, material, drawing/GD&T and calculation-report workflows | **Drafted; test implementation added 2026-12-10:** nine candidate metadata-level contracts and a Draft 2020-12 catalog schema are in [engineering/contracts/](contracts/README.md). Kritva-owned schema/semantic tests and synthetic positive/negative metadata descriptors are in `engineering/contracts/tests/` and `engineering/contracts/fixtures/`. The tests have not been executed; validation evidence capture and Owner disposition remain pending. | Define interfaces only; do not run upstream tools or process design artefacts |
| Q4 | Evidence packaging and report consistency | Synthetic manifest builder, source/output hashing, report reconciliation and evidence index | Repeated synthetic run is deterministic; all displayed values trace to canonical structured values and immutable inputs | No real engineering report or evidence |
| Q5 | Integration and negative testing | CI checks for schemas, validators, manifest rules, path safety, dependency boundary and regression | CI demonstrates fail-closed behaviour when authorization, inputs, schemas, provenance or dependencies are absent | All test fixtures synthetic; no external engineering packages/tools |
| Q6 | Owner review and disposition | Qualification summary, deviations, unresolved risks, proposed next decision | Owner explicitly accepts/rejects software-only qualification results | Owner approval does not lift D-003 or authorize engineering execution |

### Required contract fields

Every software-only request/result contract should account for:
- contract ID, semantic version and schema URI/version;
- explicit mode (`MOCK_ONLY` for the current permitted test work);
- skill identifier, upstream commit, audited source-file hashes and adapter revision;
- synthetic fixture identity and provenance label;
- input fields with type, unit, allowed domain and validation rule;
- assumptions with explicit status and owner-approved versus unapproved distinction;
- requested operation and declared exclusions;
- result state, structured errors, warnings and unsupported/unknown conditions;
- evidence class and clear statement that synthetic outputs are not engineering evidence;
- deterministic run ID, UTC timestamp, tool/runtime versions and command identity;
- immutable input/output hashes, output media types and confined run-directory identity;
- reviewer status, approval reference and supersession relation (left unset unless actually recorded).

### Mandatory fail-closed outcomes

| Condition | Required outcome |
|---|---|
| Mode missing or not `MOCK_ONLY` | BLOCKED; no execution |
| Upstream entry point or engineering tool requested | BLOCKED; do not import, spawn or invoke |
| Kritva design data or ambiguous fixture provenance supplied | REJECTED / BLOCKED |
| Missing required input, schema version or source provenance | INVALID_INPUT / BLOCKED |
| Unknown method, unsupported unit or domain | UNSUPPORTED / REVIEW_REQUIRED |
| Non-finite number, overflow, divide-by-zero or invalid domain | INVALID_INPUT; no partial PASS |
| Output path escapes the dedicated run root or already exists | REJECTED; do not overwrite |
| Test completes successfully | SOFTWARE_TEST_PASS only; never engineering PASS or design acceptance |
| Human engineering disposition or authorization absent | REVIEW_REQUIRED / BLOCKED for engineering use |

### Minimum synthetic test matrix

Tests must include positive known-answer fixtures and negative cases for:
1. schema version and unknown-field rejection;
2. missing, null, malformed, non-finite and out-of-range numeric values;
3. unit dimensional mismatch and explicit unit conversion;
4. provenance missing, stale, unpinned or incorrectly attributed;
5. unsupported operation, method, standards edition or modifier;
6. mode bypass, upstream import/invocation and subprocess/network attempts;
7. path traversal, absolute paths, symlink escape and output overwrite;
8. deterministic identifiers, canonical numeric values and rounding consistency;
9. summary/report-to-canonical-data reconciliation;
10. missing evidence hash, duplicate run ID and invalid supersession links;
11. fail-closed result states and prevention of partial success;
12. dependency allowlist and runtime boundary enforcement.

Tests that probe blocked upstream invocation must do so using inert mocks/stubs or static assertions; they must not call the upstream entry points.

### Qualification evidence package

For each package, retain:
- reviewed contract/schema versions and SHA-256 hashes;
- synthetic fixture IDs and hashes;
- exact test commands, runtime versions, timestamps and exit codes;
- machine-readable test results and relevant logs;
- list of skipped tests with reason;
- known limitations, deviations and open risks;
- reviewer and Owner disposition, if recorded.

A passing software qualification is scoped to the Kritva-owned software artefacts and their synthetic test set. It is not upstream-skill qualification, engineering-method validation, material/design approval, mechanical evidence, safety evidence or authorization under D-003/D-052.

## 10.3 Q3 cross-skill static contract definitions

The nine candidate interface contracts are maintained in [`engineering/contracts/cross-skill-static-contracts.v0.1.0.json`](contracts/cross-skill-static-contracts.v0.1.0.json), with a structural schema at [`engineering/schemas/cross-skill-static-contract-catalog.schema.json`](schemas/cross-skill-static-contract-catalog.schema.json) and scope/interpretation rules in [`engineering/contracts/README.md`](contracts/README.md).

These are metadata-level interface proposals only. They do not accept real engineering payloads and do not define executable wrappers. Synthetic fixture descriptors may be used in later software-only tests; no Kritva design artefacts, engineering values, CAD/FEA inputs, drawings, material data or supplier information may be processed.

Each contract is explicitly `MOCK_ONLY`, initially `NOT_RUN`, with missing authorization mapped to `BLOCKED`, ambiguous or unsupported cases to `REVIEW_REQUIRED`, invalid metadata to `INVALID_INPUT`, and future successful software checks limited to `SOFTWARE_TEST_PASS`. All contracts require `engineering_result: NOT_RUN`, `upstream_invoked: false` and `engineering_evidence: false`.

The source identifiers are Git blob SHA-1 values from the pinned upstream tree, not SHA-256 file checksums. No upstream source was executed and no engineering artefact was processed. Q3 remains DRAFTED, not accepted, until catalog validation, synthetic negative-case testing, evidence capture and Owner review are complete.

## 10.2 Qualification mock/sample templates

The starter mock/sample template set is located at [`engineering/qualification/templates/`](qualification/templates/README.md). It contains:
- a reusable qualification-case template;
- a run-manifest template;
- a per-test evidence-record template;
- a synthetic test matrix covering all twelve minimum test groups in section 10.1;
- nine fail-closed scenario definitions;
- a human-readable qualification summary template.

The matrix is a coverage specification, not an executed test report. Every row starts as `NOT_RUN`. The existing machine-element-sizing request/result schemas, validator, tests and synthetic fixtures remain the Q2 implementation target; the new templates do not replace them. The statement that no adapter tests or schema meta-validation were claimed as passed refers to the template-addition change itself. A subsequent Q2 execution passed 15/15 tests; its Owner disposition and evidence limitations are recorded in [the Q2 run record](qualification/evidence/Q2_MACHINE_ELEMENT_SIZING_TEST_RUN.md).

Copy templates into a unique run directory rather than editing them in place. Replace placeholders only with verified software-test metadata and synthetic fixture references. Retain exact commands, runtime versions, exit codes, logs and hashes. A successful test must be recorded as `SOFTWARE_TEST_PASS`, never engineering `PASS`.

The Owner approved `jsonschema==4.26.0` with Draft 2020-12 for the
machine-element-sizing schema checks. The controlled environment must have this
exact version pre-provisioned; the test harness does not install packages or
access the network. The tests are in
[`engineering/adapters/machine-element-sizing/tests/test_schemas.py`](adapters/machine-element-sizing/tests/test_schemas.py),
and the toolchain record is
[`engineering/qualification/TOOLCHAIN.md`](qualification/TOOLCHAIN.md).
This approval is limited to software schema/fixture validation and does not
authorize upstream skill execution or engineering qualification.

## 11. Design review, safety and acceptance boundaries

Three decisions remain separate:

1. **Tool execution result:** did the skill run and did its defined checks pass?
2. **Engineering disposition:** does a competent reviewer accept the assumptions, method, results and design implications?
3. **Program acceptance:** has `kritva-program` accepted the registered task against its approved criteria and evidence?

The skill agent may recommend a disposition but cannot approve its own output, close safety gates, change accepted requirements, accept tasks, or release hardware.

For load-bearing or human-interacting robot components, the applicable safety reviewer must review load cases, failure modes, margins, material allowables, fatigue, fasteners, pinch/crush hazards, failure consequences and physical validation requirements. Where an independent reviewer is required but unavailable, the result remains REVIEW_REQUIRED / BLOCKED.

Fabrication, procurement, assembly and physical testing require their own explicit authorizations and controlled procedures. No CAD/FEA skill can lift D-003 or any other safety hold.

## 12. Integration stages and exit criteria

| Stage | Scope | Exit evidence | Current state |
|---|---|---|---|
| E0 — Paper specification | Define integration boundary, shortlist, contracts and risks | Owner-reviewed specification; no skill execution | Proposed; D-223 boundary accepted |
| E1 — Static upstream audit | Inspect selected source, tests, licences, dependency metadata and security without running skill code | Per-skill static audit records, file hashes and pinned provenance | Four P1 candidates and all six P2 candidates (tolerance-stackup, dfm-review, design-review-package, material-selection, drawing-gdt-review, engineering-calc-report) statically reviewed at the pinned commit |
| E2 — Software-only mock qualification | Test Kritva-owned adapters, schemas, validators and manifests against synthetic fixtures; no upstream skill scripts or engineering tools | Reproducible mock tests, fail-closed tests and evidence package | Q2 machine-element-sizing mock tests and Draft 2020-12 schema checks passed (15/15) and were Owner-accepted with recorded evidence limitations; broader E2 remains open for Q3–Q5 contracts, packaging, integration and negative testing |
| E3 — Controlled engineering pilot | Apply approved skills to one explicitly authorized subsystem | Frozen inputs, engineering calculations/CAD evidence, independent review | Blocked by D-003; separate owner decision required |
| E4 — Workflow integration | Integrate software-only manifests, validators, CI checks, regression and review packages | Passing software gates and traceable mock evidence | Permitted only within D-223 software-only boundary; not started |
| E5 — Release operation | Use qualified skills in approved mechanical lifecycle | Release records, maintenance and periodic requalification | Blocked pending separate engineering authorization |

A stage cannot be declared complete by elapsed time or by creating files. Its exit evidence must be reviewed and accepted by the owner under the applicable governance process.

## 13. Proposed first pilot (future, not authorized)

Once robot-level work is explicitly reopened, the recommended first pilot is one actuator-to-robot joint subsystem, such as a knee or shoulder mounting assembly. The subsystem must be selected by the owner; this specification does not choose a robot concept or joint architecture.

The controlled pilot would exercise the following chain:

1. consume an approved actuator interface package;
2. trace measurable subsystem requirements and load cases;
3. create a parametric mounting component;
4. size fasteners and relevant machine elements;
5. perform a bounded structural analysis with hand calculation and mesh convergence;
6. check critical clearances and tolerance stack-up;
7. perform a DFM review;
8. assemble a requirements, calculation, risk and design-review package.

The pilot is successful only if the complete evidence chain is reproducible and independently reviewed. It does not authorize fabrication or imply the subsystem is safe for use.

## 14. Maintenance and change control

- The owner maintains this specification and approves changes to integration policy.
- Each upstream pin update requires a provenance diff, licence/dependency review, impacted-skill regression and owner disposition.
- Each Kritva adapter change requires tests and a documented compatibility statement.
- Changes to requirements, interfaces, materials, loads, units, datums or accepted tolerances require the applicable owner decision and revision history.
- Results are immutable. Corrected results create a new run and explicitly supersede the old one.
- Do not overwrite accepted evidence or edit generated manifests by hand.
- Any safety issue or suspected malicious upstream behaviour is escalated to the Security Owner; do not suppress a finding with an allowlist.

## 15. Open decisions for owner review

| ID | Decision | Recommendation | State |
|---|---|---|---|
| SI-D1 | Accept upstream project as a candidate source, not a Kritva authority | Accept this boundary | Pending |
| SI-D2 | Approve the initial ten-skill evaluation order | Accept P1/P2 shortlist in section 5 | Pending |
| SI-D3 | Choose vendoring/submodule/commit-pinned external source strategy | Start with external commit pin plus Kritva adapters; no bulk vendoring | Pending |
| SI-D4 | Approve execution environment and toolchain | Defer until upstream audit and CAD toolchain policy permit evaluation | Pending |
| SI-D5 | Define machine-readable run-manifest and input schemas | Draft authoritative engineering run-manifest/input schemas after this specification is reviewed; the current D-223 mock request/result schemas do not resolve SI-D5 | Pending |
| SI-D6 | Select the first pilot subsystem | Defer; no concept or joint selected here | Pending |
| SI-D7 | Permit any CAD/FEA skill execution on Kritva data | No; requires explicit D-003 reopening decision | Hold |
| SI-D8 | Independent mechanical and safety reviewers | Resolve through program governance; PD-007 remains pending | Pending |

Owner decisions must be recorded in the authoritative program decision record where required. This document alone does not record acceptance.

## 16. References

- [BaratiLab Mechanical Engineering Skills](https://github.com/BaratiLab/mechanical-engineering-skills)
- [Pinned upstream commit](https://github.com/BaratiLab/mechanical-engineering-skills/commit/119b1a946e2ea43784f5d045057b59757a1a7dd1)
- [Agent Skills format](https://agentskills.io/)
- [Kritva Program D-223 software-only scope](https://github.com/KritvaOS/kritva-program/blob/main/v2/DECISIONS.md)
- [Kritva Mechanical CAD workflow](../docs/CAD_WORKFLOW.md)
- [Kritva Mechanical agent instructions](../AGENTS.md)
- [Kritva Mechanical sanity plan](../verification/SANITY_PLAN.md)
- [Kritva Mechanical regression plan](../verification/REGRESSION_PLAN.md)
- [Kritva Program acceptance standard](https://github.com/KritvaOS/kritva-program/blob/main/v2/planning/ACCEPTANCE_STANDARD.md)

---

**Document status:** PROPOSED. Documentation only. D-003 and all existing program gates remain unchanged.

### Q3 test implementation boundary

The Q3 test suite imports only Python standard-library modules and
`jsonschema`; it reads the Kritva-owned catalog, schema and synthetic
metadata descriptors. It does not import upstream skill packages or invoke
CAD, FEA, linkage, tolerance, DFM, material, drawing, OCR, solver or other
engineering tools. It must run offline with dependencies pre-provisioned.
A test pass can establish software metadata/contract invariants only; it
cannot establish engineering correctness or authorize any engineering work.
