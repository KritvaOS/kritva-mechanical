# Upstream Engineering Skill Static Audit

| Property | Value |
|---|---|
| Document ID | KOS-MECH-UPSTREAM-SKILL-STATIC-AUDIT |
| Repository | `KritvaOS/kritva-mechanical` |
| Status | WORKING — static source review only; owner review required |
| Review date | 2026-12-09 |
| Upstream repository | [BaratiLab/mechanical-engineering-skills](https://github.com/BaratiLab/mechanical-engineering-skills) |
| Upstream commit | `119b1a946e2ea43784f5d045057b59757a1a7dd1` |
| Upstream tree | `647d43c8e88b720d2fb5ab8b67a15fbfa3aa6162` |
| Authority boundary | Kritva Program D-223 permits static source review and software-only mock work; D-003 continues to prohibit Kritva mechanical design execution and physical realisation |

## 1. Scope and method

This is a bounded static review of the four P1 candidates and the first two P2 candidates in section 5 of [SKILL_INTEGRATION.md](SKILL_INTEGRATION.md):

- `parametric-part-cad`
- `machine-element-sizing`
- `quick-fea`
- `linkage-synthesis`
- `tolerance-stackup`
- `dfm-review`

The review inspected the upstream `SKILL.md` files and principal Python entry-point/source files at the exact commit above. It also inspected the linkage regression test source, the CAD defaults reference and repository-level README and MIT licence. For `dfm-review`, the bounded inspection covered its `SKILL.md`, process-selection reference and process-rules reference; repository code search was used to look for skill-local scripts and tests. The source tree was enumerated to identify additional files and available tests.

**No upstream skill was installed or executed.** No dependency was installed, no CAD/FEA/solver tool was run, no geometry or engineering result was generated, and no test suite was run. Findings below are source-inspection observations, not dynamic test results, a complete security audit, a formula certification or engineering approval.

## 2. Upstream provenance and licence

The upstream repository README advertises 33 skills. The repository-level `LICENSE` at the reviewed commit is MIT and requires preservation of the copyright and permission notice in copies or substantial portions.

The MIT licence does not establish the licences or security posture of third-party packages, binaries, reference data, models or generated assets. The four audited skill directories do not provide a pinned dependency lockfile. Their setup instructions use unpinned `pip install` commands:

- CAD: `cadquery`, with `build123d` as a fallback.
- FEA: `gmsh`, `scikit-fem`, `matplotlib`, plus operating-system libraries.
- Linkage: `numpy`, `scipy`, `matplotlib`.
- Machine-element sizing: Python standard library in the inspected calculator.

No packages were installed and no third-party licence compatibility was established. A future import must retain the upstream MIT notice, separately inventory and pin dependencies, and review their licences and vulnerabilities.

## 3. Candidate findings

### 3.1 `parametric-part-cad`

**Disposition: NOT APPROVED for execution.**

**Observed source behaviour**

- The skill instructs the agent to create a CadQuery script, fill unspecified dimensions from a defaults table, and export STEP, STL, preview and a properties report.
- `scripts/build_part.py` imports and uses `runpy.run_path(a.script, ...)` to execute the supplied Python part script in-process. This is arbitrary Python execution, not a restricted CAD-only interpreter.
- The runner writes files under a caller-supplied output prefix and reports volume, surface area, bounding box, centre of mass and, when density is supplied, mass.
- The reference defaults include hole clearances, edge distances, minimum wall thickness, fillets, chamfers and fit/tolerance suggestions.

**Integration risks / required controls**

1. Do not call or wrap `build_part.py` as an executable adapter under the current D-003 hold. Its output is geometry and CAD-derived engineering data.
2. Treat arbitrary Python execution and file writes as a high-risk boundary. If a later owner decision authorizes a CAD pilot, require an isolated disposable runtime, no secrets, no unrestricted network, strict path allowlists, resource limits and a controlled output directory.
3. Do not silently adopt the defaults table. Each value needs a source/standard edition, process/material applicability, units and engineering approval.
4. A generated solid, preview or mass-property report is not proof of functional correctness, manufacturability or safety.

**Disposition:** static review only; execution NOT APPROVED. The current D-003 hold prohibits Kritva geometry generation, including demonstration/training geometry.

### 3.2 `machine-element-sizing`

**Disposition: STATIC REVIEW ONLY.**

**Observed source behaviour**

- The calculator is a Python-standard-library CLI with bolt, shaft, bearing, spring, weld and spur-gear commands.
- It uses embedded lookup tables for bolt grades, stress areas, surface factors, reliability factors, spring-wire properties, Lewis tooth-form factors and electrode strengths.
- It emits JSON containing inputs, intermediate values, checks and a method label.
- The gear path explicitly describes itself as Lewis bending screening and directs users to AGMA 2001 / ISO 6336 for final design.

**Integration risks / required controls**

1. The source has no central numeric-domain validation layer. Examples include zero/negative dimensions or loads, zero bolt count, invalid joint stiffness, zero bearing load or speed, zero spring dimensions/coils, zero weld throat/length and invalid gear dimensions. Such inputs can cause division-by-zero, invalid results or misleading checks.
2. The Lewis-factor interpolation clamps values outside the tabulated tooth-count range to an endpoint rather than rejecting an out-of-range input. An adapter must reject unsupported ranges explicitly.
3. Embedded material and strength values need source-row, grade/condition, temperature and standard-edition provenance. The materials reference says its values are typical minimums and must be confirmed against supplier certificates; a method string alone is not sufficient evidence.
4. The shaft routine computes its endurance limit internally as `0.5 × Sut` (capped at 700 MPa) and exposes no CLI input for design-life fatigue strength. The bundled materials reference explicitly says aluminium and titanium have no true endurance limit and calls for fatigue strength at the design life. The current shaft path therefore cannot implement that documented non-ferrous guidance; a future adapter must reject non-ferrous fatigue inputs until a separately validated calculation path exists.
5. The skill instructions direct users to the defaults reference for missing shaft stress-concentration factors, but the CLI defaults `Kf` and `Kfs` to `1.0`. A wrapper must require explicit values or an explicit, sourced assumption rather than silently inheriting those CLI defaults. Similar defaults for bearing factors, spring material and weld electrode need explicit provenance.
6. Each calculation family needs independent known-answer tests, dimensional tests, boundary/invalid-input tests and an independently reviewed formula basis before it can be relied upon.
7. A calculator PASS is not design approval. Gear output remains screening-only as the upstream instructions themselves state.

**Disposition:** useful candidate for a later software-only adapter contract and synthetic unit-test design. No sizing calculation may be run for a Kritva mechanical design under D-003.

### 3.3 `quick-fea`

**Disposition: NOT APPROVED for execution.**

**Observed source behaviour**

- The skill runs linear-static and optional modal FEA on STEP geometry using Gmsh and scikit-fem.
- Its stated assumptions are linear elastic, small displacement, isotropic material; it excludes contact, preload and plasticity.
- The source evaluates the user-supplied `--fix` and `--load` expressions using Python `eval`.
- It writes a JSON report and a von-Mises/deflection plot. The skill instructions ask the agent to perform a hand calculation and mesh-convergence rerun; those are workflow instructions and are not enforced as a single automated acceptance gate by the script.

**Integration risks / required controls**

1. The `eval` use is a critical code-execution risk: the expression is not parsed by a safe expression grammar, and Python's built-ins remain available to `eval`. Replace it with a constrained declarative selector schema (for example, axis-aligned plane, tolerance and face-selection mode) before any future execution.
2. STEP parsing and meshing must be treated as untrusted-input processing in an isolated runtime.
3. Validate material constants, Poisson ratio, density, mesh size, force-vector shape, boundary selections and output paths before computation.
4. Make equilibrium, reaction balance, mesh convergence, hand-check comparison and singularity review explicit machine-readable gates; do not infer them from the existence of a report.
5. Even a numerically successful run cannot qualify a design or safety case by itself.

**Disposition:** static review only; execution NOT APPROVED. D-003 prohibits Kritva FEA and design simulation.

### 3.4 `linkage-synthesis`

**Disposition: STATIC REVIEW ONLY.**

**Observed source behaviour**

- The skill implements a planar, revolute-only, rigid-link, single-crank mechanism representation and 200-angle forward-kinematic validation.
- The public trained diffusion model is not bundled; `synth.py` substitutes optimization-driven proposals using SciPy differential evolution and Nelder–Mead.
- The synthesis workflow writes mechanism JSON and path CSV outputs. The included regression test calls synthesis and checks recovery of a four-bar path.
- The skill explicitly states that dynamics are not modelled and transmission angle is not optimized.

**Integration risks / required controls**

1. Do not run synthesis or create linkage geometry/coordinates for a Kritva design under D-003. Synthetic presets do not create an exception to the geometry/design hold.
2. The optimizer's output is a planar kinematic candidate only. It does not establish loads, strength, fatigue, actuator compatibility, dynamics, transmission-angle acceptability or safety.
3. Add a strict input schema and bounds for node indices, graph edges, coordinate finiteness, mechanism size and resource limits before any future software-only harness accepts mechanism-shaped test data.
4. Treat generated mechanism JSON and CSV as untrusted inputs/outputs; enforce workspace path and size limits.
5. The included regression test exercises an actual synthesis path. It was inspected but not executed.

**Disposition:** static review only; execution NOT APPROVED for Kritva mechanical work. The planar-only assumptions make it unsuitable as a general humanoid joint/robot kinematics or dynamics solver.


### 3.5 `tolerance-stackup`

**Disposition: STATIC REVIEW ONLY; implementation risks require remediation before any future qualification.**

**Observed source behaviour**

- `SKILL.md` describes 1-D linear tolerance chains with worst-case, RSS and Monte Carlo analysis, contributor ranking and reject-rate estimation. It instructs the agent to convert GD&T to ± equivalents and permits sensitivity coefficients for linearized 2-D/3-D cases.
- `scripts/stackup.py` reads a CSV, computes nominal/mean gap, worst-case and RSS ranges, Monte Carlo samples, percentile bounds and contributor percentages. It writes JSON plus contributor and histogram PNG files.
- The script imports NumPy at module load and Matplotlib in the plotting path. No per-skill dependency lockfile or test file was identified in the reviewed paths. The repository README lists NumPy and Matplotlib among unpinned packages.
- `scripts/example_chain.csv` supplies one example chain. No code was executed and the example was not processed.

**Static findings and integration risks**

1. **Input validation is absent.** CSV rows are converted directly to floats. There are no explicit checks for finite nominal/tolerance/direction/CPk values, non-negative tolerances, a non-empty chain, valid distribution names, or valid specification limits. Negative plus/minus values are silently converted with `abs()`; unknown distribution names silently fall through to the normal branch.
2. **Cpk handling needs mathematical review.** For normal distributions the implementation uses `sigma = average_half_tolerance / (3 * cpk)`, where average half-tolerance is `(plus + minus)/2`. If `cpk` is intended to mean conventional process capability for an asymmetric tolerance, the nearest-side distance (the smaller of plus/minus, measured from the shifted mean) governs Cpk, not the average half-range. The current formula can therefore imply a capability different from the supplied Cpk. The intended statistical definition must be documented and independently reviewed before any future use.
3. **Degenerate chains can fail.** An empty chain or a chain whose effective tolerances are all zero makes RSS equal zero; contributor calculation divides by `rss ** 2`. There is no guard for this case.
4. **Monte Carlo sample count is not bounded or validated.** The CLI accepts arbitrary `--n`; zero/negative values can fail in NumPy statistics/percentile operations, while excessively large values can consume substantial memory. No explicit upper resource limit exists.
5. **Direction and numeric domain are not constrained.** The script accepts any float as a direction/sensitivity coefficient, including non-finite values. The skill documentation allows sensitivity coefficients, so a future schema should distinguish ordinary ±1 chain signs from explicitly declared linearized sensitivity coefficients and reject non-finite values.
6. **Specification consistency is unchecked.** There is no rejection of `lsl > usl`, and non-finite limits can enter the analysis.
7. **Output writes are caller-controlled.** The output prefix is not confined to a dedicated workspace and JSON/PNG outputs can overwrite existing files at the supplied paths. A future adapter must enforce an allowlisted output directory and collision-safe run directory.
8. **The Monte Carlo model needs explicit validation.** The code uses a symmetric triangular distribution around the shifted mean for asymmetric plus/minus limits, and an unbounded normal distribution. The distribution choice, process-capability interpretation, tail treatment and reject-rate confidence/uncertainty are not validated by the script. A point estimate from 200,000 samples is not itself a tolerance or process-qualification decision.
9. **No skill-local tests were found at the expected `skills/tolerance-stackup/tests/` paths during this bounded review.** This is not a claim that no tests exist elsewhere in the repository. Known-answer, invalid-input, asymmetric-tolerance, zero-variance, sample-count and reproducibility tests are required before software qualification.

**Required software-only controls**

- Define a strict CSV/request schema with finite-number checks, explicit units, non-negative plus/minus tolerances, valid distributions and Cpk rules, non-empty rows, bounded sample count and ordered finite LSL/USL.
- Define whether direction is a sign or a sensitivity coefficient; require an explicit mode and finite nonzero coefficient where applicable.
- Fail closed on unknown distributions, invalid Cpk, zero-variance/degenerate chains and unsupported assumptions; do not silently coerce invalid input.
- Prevent output path traversal and overwrite by writing only to a new, isolated run directory.
- Add deterministic synthetic known-answer and negative tests for worst-case, RSS, mean shift, asymmetric tolerances, each distribution, invalid values, zero RSS, invalid sample counts, invalid limits and fixed-seed reproducibility.
- Review the statistical model independently. These are software contract requirements, not approval to calculate or allocate tolerances for Kritva designs.

**Disposition:** static review only. No upstream script, dependency, test, tolerance calculation or Kritva engineering output was executed or generated. Any future use for Kritva design work remains blocked by D-003 and requires separate authorization.


### 3.6 `dfm-review`

**Disposition: STATIC REVIEW ONLY; do not use its generic guidance as a Kritva manufacturing release or supplier instruction.**

**Observed source behaviour**

- `SKILL.md` defines a qualitative DFM/DFA workflow for CNC machining, sheet metal, injection molding, casting and additive manufacturing. It requests process, annual volume, material and critical functions; asks the agent to measure STEP geometry with CadQuery or read dimensions from drawings/images; applies a rule table; ranks cost drivers; and proposes geometry changes.
- The workflow directs the agent to create a violations table containing feature, rule, measured value, limit, impact and proposed fix. It may provide before/after sketches or CadQuery edits.
- `references/process_select.md` provides a rough process-selection matrix by annual volume and broad geometry class, plus tooling-cost ranges for selected molding, casting and stamping processes.
- `references/rules.md` contains typical numeric guidelines for CNC, sheet metal, injection molding, die/sand casting and FDM/SLA/SLS/MJF/metal-LPBF. It begins with the caveat “typical; confirm with your supplier”.
- No skill-local executable script or test file was located in the bounded search of the named skill paths and repository code-search results. The skill nevertheless instructs an agent to use CadQuery for geometry measurements. No CadQuery workflow, measurement implementation or automated acceptance test is supplied by the reviewed skill files.
- The upstream repository README lists CadQuery among the broader package set, but the reviewed DFM skill files do not pin a CadQuery version or provide a skill-specific dependency lockfile.

**Static findings and integration risks**

1. **Rules are generic guidance, not controlled process specifications.** The tables do not consistently identify the applicable standard, edition, material grade/temper, resin grade, stock form, tool class, machine capability, feature size range or supplier capability basis. A single numeric guideline can be unsuitable across different alloys, polymers, machines, tooling, orientations and suppliers. The opening caveat does not itself define a verification process.
2. **Process-selection inputs are incomplete.** The matrix uses annual volume and broad geometry categories, but does not explicitly model part envelope, material/process compatibility, dimensional capability, surface/finish requirements, tooling amortization, lead time, certification, supply-chain geography, scrap/yield or supplier-specific constraints. It is suitable only as a conversation starter, not as a process decision.
3. **Tooling-cost ranges lack provenance.** The reviewed table gives dollar ranges but no source, date, geography, currency basis, tooling scope, cavity count, material, life, complexity assumptions or quote validity. They must not be presented as current estimates, cost commitments or procurement evidence.
4. **Geometry measurement is underspecified.** “Sample with ray casts or offset tests” does not define sampling density, adaptive refinement, convergence, geometric-kernel tolerance, STEP import healing, unit handling or uncertainty. A finite sampling strategy can miss a local minimum wall or small feature. Hole depth, internal radii, face normals, undercuts and setup directions also need explicit geometric definitions and validation against model topology.
5. **Drawing/image inputs have unbounded measurement uncertainty.** The instructions say to list what could not be measured, but do not require image scale/calibration, drawing revision, projection interpretation, dimension-source traceability, uncertainty bounds or a rule preventing inferred values from being reported as measured facts.
6. **No machine-readable rule provenance or applicability schema exists in the reviewed skill.** A rule needs an ID, source/edition, process, material, feature class, units, applicability limits, exception conditions and supplier confirmation record. Without these, the agent can apply an inapplicable rule while still producing a confident-looking violation table.
7. **DFA index is not reproducible as specified.** The expression `3 × N_min / total assembly time estimate` depends on a subjective theoretical minimum part count and an undefined assembly-time estimate. The time unit, assumed ideal handling/insertion time represented by the factor 3, task breakdown, source method and treatment of automated/manual assembly are not specified in the reviewed instructions. The score should not be compared across assemblies without a controlled method.
8. **Function preservation is asserted, not verified.** The workflow says suggestions must keep function and asks for critical functions, but does not define requirement traceability or a check that each proposed change preserves interfaces, loads, thermal behaviour, sealing, serviceability, safety or regulatory constraints. Fastener-to-snap-fit and part-consolidation suggestions can alter load paths, retention, creep, fatigue, service access and failure modes.
9. **Geometry-edit suggestions cross the current boundary.** The skill permits before/after sketches or CadQuery edits. Those are design/geometry outputs, not merely static documentation. They must not be generated for Kritva designs while D-003 remains active; D-223 does not authorize upstream execution or CAD modification.
10. **Verdict and confidence handling are underspecified.** The three verdicts (manufacturable as-is / with changes / wrong process) do not provide a structured UNKNOWN / INSUFFICIENT_DATA state, confidence, unmeasured-feature list, or explicit escalation rule when supplier capability and critical requirements are unavailable. An agent must not turn missing information into an “as-is” conclusion.

**Required software-only controls**

- Treat every rule as advisory until it has an approved source, revision, material/process applicability and supplier capability confirmation. Preserve source references and units with each rule.
- Require controlled input provenance: drawing/model revision and checksum, units, material grade/condition, process, annual volume, critical functions, tolerance/GD&T basis, finish, inspection and supplier identity/capability evidence.
- Separate measured geometry from drawing-read values, assumptions and unknowns. Record measurement method, kernel/version, tolerances, sampling strategy and uncertainty; never label sampled minima as proven global minima without a justified method.
- Define deterministic, synthetic-only schemas and tests for rule applicability, units, missing data, unsupported process/material combinations, measurement uncertainty, cost-estimate provenance and DFA time basis. Do not process Kritva geometry.
- Make UNKNOWN / INSUFFICIENT_DATA and REVIEW_REQUIRED explicit outcomes; no automatic “manufacturable” verdict or manufacturing instruction from unverified rules.
- Block geometry edits, drawings, supplier recommendations, quotes, procurement, fabrication and manufacturing release under the current D-003/D-052 boundaries.

**Disposition:** static review only. No CadQuery, CAD, CAM, geometry measurement, manufacturing process analysis, supplier lookup, quote, cost model, upstream script, dependency or test was executed. No manufacturing recommendation or geometry change was generated for a Kritva design. Any future DFM use for Kritva work requires separate authorization and accountable mechanical/supplier review.


## 4. Cross-cutting controls

| Area | Static finding | Required integration control |
|---|---|---|
| Execution | CAD runner executes a supplied Python script; FEA evaluates user expressions | No upstream script execution in the D-223 mock harness; future execution needs an explicit owner decision and isolated allowlisted runtime |
| Dependencies | Setup commands are unpinned; no lockfile found in the four audited skill directories | Pin exact versions and hashes; record platform and transitive dependencies; licence/security review |
| Inputs | CLI inputs and engineering assumptions are not uniformly schema-validated | Kritva-owned schemas, unit-bearing values, range checks, provenance and fail-closed handling |
| Outputs | Skills produce geometry, calculations, FEA results, mechanism coordinates, tolerance reports/plots or DFM/manufacturing recommendations and possible CAD edits | D-223 mocks must emit only synthetic test records; never label them engineering evidence |
| Evidence | Upstream workflows describe checks, but not all checks are enforced by the scripts | Explicit check IDs, known-answer fixtures, negative tests, immutable manifests and reviewer disposition |
| Authority | Upstream skill instructions can suggest defaults or recommendations | Kritva requirements, interfaces, owner decisions and human engineering review remain authoritative |

## 5. File inventory and reviewed hashes

All hashes below are Git blob SHAs from the reviewed upstream tree at commit `119b1a946e2ea43784f5d045057b59757a1a7dd1`; they are not SHA-256 file checksums.

| Skill / file | Blob SHA | Review coverage |
|---|---|---|
| `skills/parametric-part-cad/SKILL.md` | `7bac4aeee7ed2af69aa25ec43e312217a9367cab` | Inspected |
| `skills/parametric-part-cad/scripts/build_part.py` | `f8cd441482a669021923400eb6f86c4586a1121c` | Inspected |
| `skills/parametric-part-cad/references/design_defaults.md` | `25afe11bdf02abe46fcaaf952ab6cc9eabd25794` | Inspected |
| `skills/machine-element-sizing/SKILL.md` | `5bd871438582021e435f4a0b58e142048ce2b996` | Inspected |
| `skills/machine-element-sizing/scripts/me_sizing.py` | `55c6d7f0a6b33c47f6740ae98e2efa7e677f4508` | Inspected |
| `skills/machine-element-sizing/references/defaults.md` | `9ec435aee1ada62f3463d67730504f2d5cb5ed14` | Inspected |
| `skills/machine-element-sizing/references/materials.md` | `d709e2b9867fb88a9fd59419094337b5583b30a0` | Inspected |
| `skills/machine-element-sizing/references/weld_groups.md` | `4f2b19baa31e88c082c0fe07273fdc8e03fce5d6` | Inspected |
| `skills/quick-fea/SKILL.md` | `2192876bc4655a970331a62cb70a458699d88dce` | Inspected |
| `skills/quick-fea/scripts/fea.py` | `6476f4e994a30ef2d0c54f0f901891e15883bcb2` | Inspected |
| `skills/linkage-synthesis/SKILL.md` | `9762287a04cb87b5a651888dc55449a86fad10d6` | Inspected |
| `skills/linkage-synthesis/scripts/linkage.py` | `e3908a8122c048d04015dc89b3f1e1d14a34f0d7` | Inspected |
| `skills/linkage-synthesis/scripts/synth.py` | `ea20284ddb8f3b42567d550a4f6e586bc5530e3c` | Inspected |
| `skills/linkage-synthesis/tests/test_linkage.py` | `ec11f1c6dd01f437a2a4f52397d43e142e7bd1d4` | Inspected; NOT RUN |
| Upstream `LICENSE` | `811b884241b77b3433de4d4917937b00da58b3eb` | Inspected |
| `skills/tolerance-stackup/SKILL.md` | `947977853d016eb6c1e2ecc0b7508f5b14880f41` | Inspected |
| `skills/tolerance-stackup/scripts/stackup.py` | `3da66aaa06a898ec7831440e1d4fee690a05873f` | Inspected; NOT RUN |
| `skills/tolerance-stackup/scripts/example_chain.csv` | `f3d945a09b401b32b0df2a75d5d36b92a9d0621e` | Inspected; NOT PROCESSED |
| `skills/dfm-review/SKILL.md` | `4f216a8cb0a175e3749dcf3a52c979c163e88492` | Inspected |
| `skills/dfm-review/references/process_select.md` | `2fdc068f027a995aab5663d9832a9a7033eed246` | Inspected |
| `skills/dfm-review/references/rules.md` | `adb51fc656e8726e679e4f9acc0f3226901e56a5` | Inspected |
| Upstream `README.md` | `e268617131ae950de9f23fc9acdc9dc0753271c6` | Inspected for project claims and install instructions |

Other files were identified in the recursive tree but were not fully reviewed in this pass, including quick-fea hand-calculation notes, linkage example data and the CAD example part. This report is therefore not a complete per-skill audit.

## 6. Disposition and next software-only work

| Candidate | Static disposition | Permitted next action |
|---|---|---|
| `parametric-part-cad` | NOT_APPROVED for execution | Define a non-executing adapter contract; keep geometry-producing entry point blocked |
| `machine-element-sizing` | NOT_APPROVED for Kritva design calculations | Draft schema and synthetic known-answer/invalid-input test plan; formula validation remains outstanding |
| `quick-fea` | NOT_APPROVED for execution | Specify safe declarative boundary-selector schema; do not call FEA |
| `linkage-synthesis` | NOT_APPROVED for Kritva mechanism design | Define only a synthetic graph-schema contract; do not synthesize a Kritva mechanism |
| `tolerance-stackup` | STATIC REVIEW ONLY; input/statistical/output controls required | Define a D-223 synthetic request/result contract and tests only; do not analyse Kritva tolerances or allocate dimensions |
| `dfm-review` | STATIC REVIEW ONLY; generic rule provenance and measurement method gaps | Define only synthetic rule-applicability and provenance contracts; no Kritva geometry, process recommendations or manufacturing outputs |

The first two P2 static reviews (`tolerance-stackup` and `dfm-review`) are now recorded above. The recommended immediate software-only foundation has now been drafted in the earlier PR: machine-element-sizing request/result schemas, an adapter contract, synthetic fixtures, a fail-closed validator and unit tests. The validator and tests have not been executed, and the JSON Schemas have not yet been checked with an approved Draft 2020-12 meta-validator. This work does not run the upstream calculator or produce Kritva sizing results. Owner review is still required; any move beyond static review or mock-only tests needs a separate scope decision.

No task ID, milestone, baseline, weight, credit, gate, HOLD flag or generated status is created or changed by this report.
