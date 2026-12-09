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

This is a bounded static review of the four P1 candidates and all six P2 candidates in section 5 of [SKILL_INTEGRATION.md](SKILL_INTEGRATION.md):

- `parametric-part-cad`
- `machine-element-sizing`
- `quick-fea`
- `linkage-synthesis`
- `tolerance-stackup`
- `dfm-review`
- `design-review-package`
- `material-selection`

The review inspected the upstream `SKILL.md` files and principal Python entry-point/source files at the exact commit above. It also inspected the linkage regression test source, the CAD defaults reference and repository-level README and MIT licence. For `dfm-review`, the bounded inspection covered its `SKILL.md`, process-selection reference and process-rules reference; for `design-review-package`, it covered the `SKILL.md`, table-generation script, example FMEA/BOM CSVs, FMEA rating reference and review checklist; for `material-selection`, it covered the `SKILL.md`, performance-index reference, ranking script and material-property CSV. Repository code search was used to look for skill-local tests. The source tree was enumerated to identify additional files and available tests.

**No upstream skill was installed or executed.** No dependency was installed, no CAD/FEA/solver tool was run, no geometry or engineering result was generated, and no test suite was run. Findings below are source-inspection observations, not dynamic test results, a complete security audit, a formula certification or engineering approval.

## 2. Upstream provenance and licence

The upstream repository README advertises 33 skills. The repository-level `LICENSE` at the reviewed commit is MIT and requires preservation of the copyright and permission notice in copies or substantial portions.

The MIT licence does not establish the licences or security posture of third-party packages, binaries, reference data, models or generated assets. The audited skill directories do not provide a pinned dependency lockfile in the reviewed paths. Their setup instructions use unpinned `pip install` commands:

- CAD: `cadquery`, with `build123d` as a fallback.
- FEA: `gmsh`, `scikit-fem`, `matplotlib`, plus operating-system libraries.
- Linkage: `numpy`, `scipy`, `matplotlib`.
- Machine-element sizing: Python standard library in the inspected calculator.
- Material selection: Python standard library for ranking; Matplotlib for the E–ρ chart, with no skill-specific version pin in the reviewed files.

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


### 3.7 `design-review-package`

**Disposition: STATIC REVIEW ONLY; its generated tables are not an engineering review, safety case, cost commitment or release decision.**

**Observed source behaviour**

- `SKILL.md` describes a workflow that assembles requirements traceability, DFMEA, multi-level BOM/cost roll-up, a 5×5 risk register and review-type checklists into a single review document. It asks the agent to rewrite vague requirements into measurable shall-statements and retain the original wording.
- `scripts/review_tables.py` provides CSV-to-CSV/Markdown table generation for BOM and FMEA data. It computes extended quantities/costs, Pareto contributors and a maximum individual lead-time row; for FMEA it computes RPN, a simplified action-priority classification and flags rows.
- `references/fmea_scales.md` describes itself as condensed AIAG-VDA 1–10 scales and gives a simplified action-priority rule. `references/review_checklist.md` supplies concept/SRR, PDR, CDR and production-readiness checklist bullets.
- The example FMEA and BOM CSVs provide illustrative rows. No test file was found in the expected `skills/design-review-package/tests/` location or in the bounded repository code-search results. No package-specific dependency lockfile was identified in the reviewed files; the table script itself imports only Python standard-library modules.
- The workflow says one source CSV should feed every table, but the implementation only combines the FMEA CSV and BOM CSV separately; requirements, risk register, checklist evidence and review decisions remain agent-authored document content.

**Static findings and integration risks**

1. **FMEA rating validation is absent.** The script converts S/O/D directly to integers but does not enforce the documented 1–10 range, reject malformed/blank/non-finite values in a controlled way, or validate the RPN threshold. Invalid ratings can generate meaningless RPN and action-priority output.
2. **Action-priority logic is explicitly simplified.** The script implements a few boolean conditions rather than a complete controlled AIAG-VDA action-priority table and the reference calls its scales condensed. Do not present its H/M/L values as a certified AIAG-VDA assessment without an approved method, edition, applicability review and independent validation. A single RPN threshold also cannot replace severity-based action priority.
3. **High-AP action governance is not enforced.** The skill requires an action, owner and due date for every High-AP row, but the CSV schema and script only carry an optional `action` field. They do not require or validate an accountable owner, due date, action status, closure evidence or residual S/O/D reassessment. The example's action text also has no owner/date fields.
4. **BOM cost semantics can double-count.** The script sums extended costs for every hierarchy row. Its comment allows parent rows to carry assembly-labour cost, but the input contract does not distinguish incremental assembly cost from a parent assembly price that already includes child components. Without a declared cost basis, the total can double-count embedded child cost.
5. **Unknown BOM cost is silently treated as zero.** Blank `unit_cost` becomes 0.0, making missing price data appear free and distorting unit cost, Pareto and program cost. There is no currency, quote date, supplier, validity, MOQ, tax/freight/overhead or source/provenance field.
6. **“Critical path” is overstated.** The script selects the row with the largest individual `lead_time_wk`; it does not model parallel/serial procurement, supplier capacity, predecessor dependencies, internal operations, buffers or schedule logic. This is a longest individual lead-time item, not a validated project critical path.
7. **BOM input/hierarchy validation is missing.** There are no explicit checks for positive quantities, valid/nonnegative hierarchy levels, valid root structure, duplicate part numbers, parent/child consistency, finite numeric values, sensible lead times or a positive build quantity. Malformed hierarchies and negative or missing quantities can yield plausible-looking totals.
8. **FMEA and BOM outputs lack robust document-safe serialization.** User-supplied text is written directly into Markdown table cells without escaping pipes/newlines, which can corrupt the table. CSV cells are not protected against spreadsheet formula injection when opened in spreadsheet software. Output prefixes are caller-controlled and can overwrite or target paths outside a dedicated workspace.
9. **Requirements traceability is procedural, not validated.** The workflow asks for measurable shall-statements, source links, verification methods, evidence and status, but no schema or checker verifies unique IDs, source provenance, verification closure, evidence existence, approved requirement baselines or the mapping from each requirement to an accepted verification result. Rewriting vague requirements can change intent unless original and proposed wording receive owner approval.
10. **Risk-register and checklist ratings are not governed.** The 5×5 likelihood/consequence method lacks defined scales, risk acceptance thresholds, residual-risk rules and escalation ownership. Checklist Ready/Gap/N/A states have no required evidence schema or gate logic; a completed-looking checklist is not proof that a PDR/CDR or production-readiness criterion is satisfied.
11. **Document consistency is not fully machine-enforced.** The “one source CSV feeds every table” instruction does not create a canonical source model for requirements, DFMEA, BOM, risks, checklist, actions and evidence. There is no package-level validator for cross-table IDs, stale references, duplicate actions, version alignment or missing decision authority.

**Required software-only controls**

- Define strict schemas for requirements, DFMEA, BOM, risks, checklist items, actions and evidence, with stable IDs, revisions, units, provenance and owner disposition.
- Validate S/O/D within the approved scale; use an owner-approved and versioned action-priority method. Require owner, due date, action status, closure evidence and residual ratings for every action-required item.
- Distinguish incremental assembly cost from rolled-up component cost. Treat unknown cost/lead time as UNKNOWN, not zero; record currency, source, supplier, quote date, validity and cost inclusions.
- Label the current lead-time output as the longest listed item unless a real dependency-based schedule model is implemented and validated.
- Add hierarchy, numeric-domain, output-path, Markdown escaping and spreadsheet-formula-injection controls. Write only to a fresh, isolated output directory.
- Add synthetic known-answer and negative tests for BOM hierarchy/cost roll-up, parent-cost semantics, missing prices, lead-time interpretation, FMEA score bounds/AP decisions, mandatory actions, malformed CSV, path traversal and output escaping.
- Require human review of requirement rewrites, risk acceptance, checklist evidence and the decision requested. A generated package must remain DRAFT / REVIEW_REQUIRED until the accountable review board records its disposition.
- Do not create or populate any Kritva BOM, cost estimate, DFMEA, risk register, design-review package or safety/release recommendation under the current D-003/D-052 boundaries.

**Disposition:** static review only. No upstream script, sample CSV, FMEA, BOM, risk scoring, cost roll-up, design-review document, dependency or test was executed or generated. The sample files were inspected but not processed. No Kritva engineering or commercial output was created. Any future use for Kritva design work requires separate authorization and accountable mechanical, safety and program review.


### 3.8 `material-selection`

**Disposition: STATIC REVIEW ONLY; the upstream database and rankings are screening aids, not approved material allowables or design recommendations.**

**Observed source behaviour**

- `SKILL.md` describes an Ashby-style workflow: define function, constraints, objective and free variable; select or derive a performance index; screen/rank a material database; then apply qualitative judgment for manufacturability, joining, corrosion, availability, fatigue, anisotropy and brittleness.
- `scripts/rank_materials.py` loads `references/materials.csv`, evaluates one of twelve hard-coded indices, applies optional temperature/strength/modulus/fracture-toughness/family filters, sorts candidates, and writes JSON plus an E–ρ PNG chart.
- `references/indices.md` provides index formulas and a short derivation example for a stiff beam. It says that minimum-cost selection can be handled by replacing density with density times material cost.
- `references/materials.csv` labels the database values as typical mid-range screening values in the skill instructions. The table includes nominal modulus, density, yield/strength, fracture toughness, cost/kg, conductivity, thermal expansion and maximum temperature values, but no per-row source citation, date, product form, heat treatment/temper, orientation, test method or statistical basis.
- The script uses Python standard-library modules for CSV/JSON and Matplotlib for plotting. No skill-local test file was found in the expected `skills/material-selection/tests/` path or in the bounded code-search results. The repository README lists Matplotlib among broad, unpinned dependencies; no skill-specific lockfile was identified in the reviewed files.

**Static findings and integration risks**

1. **Material-property provenance is insufficient for design use.** The CSV has no source, revision/date, supplier, specification/standard, product form, heat treatment/temper, processing route, test method, specimen orientation, temperature or statistical/allowable basis per property. A generic alloy/family label and a single nominal value cannot establish design allowables. The skill itself says supplier datasheets or MMPDS values are needed before final design.
2. **Property fields collapse important material state and direction.** The database uses one scalar E and strength value for each row. CFRP UD is annotated as fiber-direction data, but the model has no orientation/laminate definition or transverse/shear properties. Composite quasi-isotropic properties still need laminate, layup, environment and knockdown provenance. Similar grade/temper/product-form distinctions matter for metals and polymers.
3. **Ceramic strength is semantically misused by generic indices.** The database notes compressive strength for alumina and silicon carbide, but the script feeds the same `sy` field into tensile/tie, beam, panel, spring and flexure indices as if it were a generic yield strength. Brittle ceramics generally require flaw/statistics- and mode-specific strength/fracture treatment; compressive strength is not a tensile yield allowable.
4. **Cost optimization is applied too broadly.** `--minimize-cost` divides every performance index by cost/kg, although the correct cost index must be derived for the objective, free variable and cost basis. Replacing density by density×cost/kg is appropriate only for certain mass/cost forms; it is not a universal transformation for indices such as `sy²/E`, `KIC/sy`, `sy/E` or `k/alpha`. Zero cost also causes division by zero; negative or non-finite costs are not rejected.
5. **The damage-tolerance index has inconsistent units.** The loader converts `sy` from MPa to Pa but leaves `KIC` in MPa√m, then computes `KIC/sy`. This makes the reported index dimensionally inconsistent. Although the uniform scale mismatch may leave relative order unchanged for the current table, the absolute index is not meaningful and the implementation needs a unit-consistent definition and independent derivation.
6. **Thermal-expansion data is silently coerced.** The loader applies `max(alpha, 0.1)`, replacing zero and all negative expansion coefficients with 0.1. This silently changes source data and can distort the thermal-stability ranking, particularly for near-zero or negative-CTE materials. Units and sign convention also need to be explicit and validated.
7. **Temperature screening is one-sided and ambiguously named.** `--Tmin` is described as required service temperature and the code only rejects materials whose `Tmax` is below that threshold. It does not screen a minimum service temperature, low-temperature embrittlement or a full operating-temperature range. Material Tmax itself has no stated test/allowable basis in the CSV.
8. **The chart does not visualize the selected index.** The output always plots E against density, even when ranking by strength, fracture toughness, spring, thermal or cost indices. This can imply a visual basis that is not the ranking criterion and omits uncertainty/constraints.
9. **Numeric and database validation is missing.** CSV fields are converted directly to floats without checks for missing columns, malformed values, NaN/Inf, physically invalid negative values, zero cost or property-specific domains. `--top` is not constrained to a positive bounded integer; an empty or malformed database has no explicit BLOCKED/INSUFFICIENT_DATA outcome.
10. **Output paths are caller-controlled.** `--out` is used directly to write JSON and PNG files and can overwrite existing files or target paths outside a dedicated workspace. A future adapter must use an isolated, collision-safe output directory.
11. **Performance-index assumptions are not sufficiently guarded.** The table gives a short stiff-beam derivation but does not document derivation/shape factors, boundary conditions, geometric similarity, failure modes or applicability for every index. The damage-tolerance ratio alone does not establish leak-before-break; flaw size, geometry factor, loading, environment and a validated fracture criterion are needed. The thermal index similarly needs a defined thermal boundary/operating case.
12. **The ranking omits many hard service constraints.** The skill asks for qualitative consideration of fatigue, corrosion, availability, joining and brittleness, but the executable filters only family, Tmax, yield/strength, modulus and KIC. Creep, wear, chemical compatibility, fatigue life, fire/flammability, moisture, UV, electrical properties, joining/process restrictions and supply availability are not represented as structured constraints.

**Required software-only controls**

- Define a property schema with SI units, property meaning (yield, tensile ultimate, compressive, fatigue, etc.), source/revision/date, material specification, grade/temper, product form, processing route, test method, orientation, temperature, statistics/allowable basis and uncertainty.
- Model anisotropic and brittle materials explicitly; reject a material/index combination when the property type, direction or failure model does not match the selected index.
- Derive and version each cost-performance index from the declared objective and cost basis. Reject unsupported combinations; validate currency, price date, source and positive finite cost.
- Use unit-consistent formulas and dimensional checks. Do not silently floor, clamp or coerce source properties; missing/invalid values must produce BLOCKED or INSUFFICIENT_DATA.
- Replace ambiguous temperature filtering with explicit service-temperature minimum and maximum requirements and material property/allowable validity ranges.
- Validate all CSV columns and finite/domain-bounded values, index applicability, positive bounded `top`, empty result sets and family identifiers before ranking.
- Generate plots whose axes/labels correspond to the selected index and clearly identify filters, data revision and screening-only status; keep uncertainty visible.
- Restrict output to a new, isolated run directory with collision-safe filenames. Add synthetic known-answer and negative tests for each index, units, zero/negative/NaN/Inf values, cost transformations, ceramic/composite applicability, thermal-expansion sign, temperature ranges, empty databases and output-path traversal.
- Keep every result explicitly SCREENING_ONLY / REVIEW_REQUIRED. Supplier data, standards, material allowables and independent mechanical review are required before any engineering use.
- Do not rank materials for a Kritva subsystem, select a grade, set design allowables or create a Kritva material recommendation under D-003/D-052.

**Disposition:** static review only. No upstream ranking script, material database, dependency, chart, performance-index calculation or test was executed or generated. The material CSV was inspected but not processed. No Kritva material was selected and no engineering allowable or design output was produced. Any future use for Kritva design work requires separate authorization and accountable mechanical/safety review.


## 4. Cross-cutting controls

| Area | Static finding | Required integration control |
|---|---|---|
| Execution | CAD runner executes a supplied Python script; FEA evaluates user expressions | No upstream script execution in the D-223 mock harness; future execution needs an explicit owner decision and isolated allowlisted runtime |
| Dependencies | Setup commands are unpinned; no lockfile found in the audited skill directories | Pin exact versions and hashes; record platform and transitive dependencies; licence/security review |
| Inputs | CLI inputs and engineering assumptions are not uniformly schema-validated | Kritva-owned schemas, unit-bearing values, range checks, provenance and fail-closed handling |
| Outputs | Skills produce geometry, calculations, FEA results, mechanism coordinates, tolerance reports/plots, DFM recommendations/CAD edits, design-review/DFMEA/BOM/cost outputs or material rankings/charts | D-223 mocks must emit only synthetic test records; never label them engineering evidence |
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
| `skills/design-review-package/SKILL.md` | `743e879e0370af14935d52795142bcbb873da48b` | Inspected |
| `skills/design-review-package/scripts/review_tables.py` | `5c296fdc531d2b4365528d155048050d58e28784` | Inspected; NOT RUN |
| `skills/design-review-package/scripts/example_fmea.csv` | `e3470ba59fe16c90ce051aedc65c3582f0cfbb1f` | Inspected; NOT PROCESSED |
| `skills/design-review-package/scripts/example_bom.csv` | `bb77ea2a0f4cef968589c7bbdabed0fa9edabeec` | Inspected; NOT PROCESSED |
| `skills/design-review-package/references/fmea_scales.md` | `69a9c4828050b506be39e3544f4c4deda50702e4` | Inspected |
| `skills/design-review-package/references/review_checklist.md` | `b2dfecd571456214ca02ee9ada461dfa38ba05f5` | Inspected |
| `skills/material-selection/SKILL.md` | `b733ec2e38df3e71bfb9a287746ca4941eb86799` | Inspected |
| `skills/material-selection/scripts/rank_materials.py` | `8c3b1f7354236df7472418633ef031a27588e88d` | Inspected; NOT RUN |
| `skills/material-selection/references/materials.csv` | `bb03b8d94fa55c4ae7e7882945dc7cb2f249ca20` | Inspected; NOT PROCESSED |
| `skills/material-selection/references/indices.md` | `2dd9aa918485f4aa202f8d676e8e44d7b9a1920b` | Inspected |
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
| `design-review-package` | STATIC REVIEW ONLY; FMEA/BOM/risk/evidence validation gaps | Define synthetic-only package schemas and validators; no Kritva DFMEA, BOM, cost or review package |
| `material-selection` | STATIC REVIEW ONLY; property provenance, index semantics, unit and domain-validation gaps | Define synthetic-only property/index schemas and fail-closed validators; no Kritva material recommendation or allowables |
| `drawing-gdt-review` | STATIC REVIEW ONLY; standard selection, GD&T grammar, extraction confidence and traceability gaps | Define synthetic-only drawing-extraction/GD&T contracts and fail-closed validators; no Kritva drawing review or red-line |
| `engineering-calc-report` | STATIC REVIEW ONLY; dimensional checking does not establish method validity, provenance and output-control gaps | Define synthetic-only calculation-report schemas and fail-closed validators; no Kritva calculation/reporting or sign-off |

All six P2 static reviews (`tolerance-stackup`, `dfm-review`, `design-review-package`, `material-selection`, `drawing-gdt-review` and `engineering-calc-report`) are now recorded above. The recommended immediate software-only foundation has now been drafted in the earlier PR: machine-element-sizing request/result schemas, an adapter contract, synthetic fixtures, a fail-closed validator and unit tests. The validator and tests have not been executed, and the JSON Schemas have not yet been checked with an approved Draft 2020-12 meta-validator. This work does not run the upstream calculator or produce Kritva sizing results. Owner review is still required; any move beyond static review or mock-only tests needs a separate scope decision.

No task ID, milestone, baseline, weight, credit, gate, HOLD flag or generated status is created or changed by this report.


### 3.9 `drawing-gdt-review`

**Disposition: STATIC REVIEW ONLY; not an authoritative drawing inspection or standards-conformance checker.**

**Reviewed upstream source**

- `skills/drawing-gdt-review/SKILL.md` — blob SHA `30ca26f7f1ba1cace1e1caeba0129936bbe78a6c`.
- `skills/drawing-gdt-review/references/checklist.md` — blob SHA `6eaff1016a4c9d1e30b7eac33b3e1130467f0b5d`.
- Upstream commit: `119b1a946e2ea43784f5d045057b59757a1a7dd1`; tree SHA `647d43c8e88b720d2fb5ab8b67a15fbfa3aa6162`.

The skill instructs an agent to render PDF pages to PNG at 200+ dpi, inspect image/DXF views, infer whether ASME Y14.5-2018 or ISO GPS applies, infer part function, run a prose checklist, assign Critical/Major/Minor/Suggestion severities, and optionally add numbered red-line balloons to page images. The reviewed skill directory contains only the instruction file and checklist reference; no executable drawing parser, GD&T semantic engine, drawing test suite or structured output schema was present in that directory.

**Static findings and integration risks**

1. **Standard selection is not reliably determined by the stated cues.** The instructions suggest identifying ASME Y14.5-2018 or ISO 1101 / ISO 8015 from title-block text or a projection symbol. A projection symbol identifies projection convention, not by itself the governing dimensioning/GPS standard or edition. Drawings can invoke multiple standards or company supplements. A future contract must require an explicit controlled standard/edition and precedence declaration, with ambiguity reported as UNKNOWN rather than inferred.
2. **Standards rules are overgeneralized and need clause-level verification.** Rules such as “flatness or straightness tolerance must be tighter than the size tolerance,” the stated tolerance hierarchy, blanket treatment of ± dimensions on position, and the general statements about profile without datums are not safe as universal pass/fail rules without feature type, applicable standard/edition, rule applicability, modifiers and drawing context. The checklist's “no obsolete symbols” rule is specifically tied to Y14.5-2018 and cannot be applied indiscriminately to ISO GPS or legacy drawings. Require each automated finding to cite the exact normative clause and applicability conditions, and independently review interpretations.
3. **Datum establishment is not computable from the checklist alone.** “Physical, stable, and functional” and “primary datum should constrain 3 degrees of freedom” are engineering heuristics, not enough to validate a datum reference frame. The skill does not define datum-feature identification, simulator/contact constraints, degrees-of-freedom accounting, datum precedence parsing, datum targets, material-boundary modifiers or fixture/inspection context. Do not claim datum correctness from text matching.
4. **Feature-control-frame parsing is underspecified.** The checklist gives a token order but no grammar for symbol libraries, composite frames, multiple single-segment frames, projected tolerance zones, tangent-plane/unequal/boundary modifiers, datum-feature modifiers, free-state/restraint conditions, or standard-dependent syntax. No parser, grammar, validated symbol map or negative/positive test vectors are supplied.
5. **Basic dimensions and positional requirements need feature-context reasoning.** “Basic dimensions boxed for every positioned or profiled feature” and “position needs basic dimensions” require recognition of feature type, pattern, datum system, applicable standard and any permitted alternate dimensioning methods. The skill does not define how to distinguish basic dimensions from reference, theoretically exact or inspection dimensions across formats. Missing/ambiguous information must not be silently repaired.
6. **Tolerance hierarchy is not universally expressible as a single scalar ordering.** The proposed form/orientation/location/size hierarchy can be misleading across different characteristics, controls, feature types and standards. A structured validator must model the actual controlled characteristic and applicable rules rather than compare arbitrary numeric tolerances globally.
7. **Manufacturing feasibility references are external and context-sensitive.** The workflow borrows process limits from the separate `dfm-review` tables. Those tables were already identified as generic, incompletely sourced guidance. Drawing tolerances cannot be called unachievable/achievable without material, feature geometry, process route, supplier capability, measurement method and uncertainty. Avoid automatic feasibility verdicts.
8. **Input inspection is vulnerable to incomplete visual evidence.** The prescribed 200+ dpi rasterization and visual inspection do not define PDF page-box handling, vector/text extraction validation, raster scale/calibration, scan distortion, line-weight/overlap handling, image orientation, OCR confidence, font/symbol substitution or cross-view consistency. DXF entity enumeration is not specified for units, layers, blocks, xrefs, dimensions, model/paper space or annotation scaling. A future software boundary needs explicit file-type limits, untrusted-file isolation, units/scale checks and evidence coordinates; OCR or visual ambiguity must produce INSUFFICIENT_DATA.
9. **No confidence or uncertainty model exists.** Severity is defined by broad narrative categories, without confidence, evidence quality, rule applicability, reviewer escalation or an UNKNOWN/NOT_ASSESSED state. The proposed “Critical” label may overstate certainty when the system cannot read a symbol or dimension. Separate finding severity from extraction confidence and use REVIEW_REQUIRED for uncertain interpretation.
10. **No structured traceability contract is supplied.** Location is given as sheet/view/zone but no stable coordinate system, source-page hash, crop/region reference, entity ID, dimension/callout text, rule ID, standard clause, extractor version or reviewer disposition schema is defined. A red-line balloon must map unambiguously to an immutable finding ID and source revision; edits must never overwrite the original drawing.
11. **Red-line generation is an output/editing boundary.** The workflow proposes annotating page PNGs with PIL but specifies no coordinate transform, image DPI metadata, page rotation/crop transform, colour/contrast, annotation layer separation or output verification. A raster markup is not a controlled drawing revision and must not be represented as an approved drawing correction. No Kritva drawing annotation or derivative is authorized under D-003.
12. **No skill-local executable tests or machine-readable fixtures were found in the reviewed skill directory.** The checklist is a manual prompt, not evidence of parser accuracy or standards conformance. A future D-223 software-only prototype can use only synthetic, explicitly non-engineering fixtures to test extraction schemas, parser grammar, invalid/ambiguous states, source-coordinate traceability and fail-closed behaviour. It must not process Kritva drawings or generate drawing/red-line deliverables.

**Required software-only controls**

- Require explicit governing standard, edition, units, projection, revision and precedence; never infer the standard from projection alone.
- Build a versioned declarative grammar for each supported standard edition and supported drawing subset; unsupported symbols/modifiers return UNSUPPORTED / REVIEW_REQUIRED.
- Preserve raw extracted text/symbols, source file hash, page/view/region coordinates and extraction confidence; distinguish NOT_PRESENT from NOT_READABLE and NOT_ASSESSED.
- Require clause-level rule IDs, applicability predicates and traceable evidence for every standards finding; distinguish severity from extraction/interpretation confidence.
- Model datum reference frames, feature types, feature-control frames, modifiers and dimension relationships explicitly; prohibit blanket scalar tolerance-hierarchy checks.
- Treat PDFs, raster images and DXF files as untrusted inputs. Constrain parsing resources and file access; isolate any renderer/OCR/parser and validate outputs.
- Do not assert process capability without sourced process/supplier evidence and measurement uncertainty. Generic DFM tables remain advisory only.
- Use immutable source references and finding IDs. If a future owner-authorized mock renderer is developed, annotations must be separate derivatives with deterministic coordinate mapping and must never replace source documents.
- Synthetic known-answer and malformed/ambiguous tests must cover standard selection, dimensions, datums, feature-control frames, modifiers, composite frames, units, drawing transforms, missing symbols and confidence thresholds. Tests must not be described as standards qualification.

**Disposition:** static review only. No drawing, PDF, DXF, OCR, renderer, parser, CAD tool, GD&T calculation, checklist execution, annotation or test was run or generated. No Kritva drawing was reviewed or modified. D-003 and D-052 remain unchanged; this review does not authorize drawings with tolerances, red-lines, design corrections, inspection plans or manufacturing releases.



### 3.10 `engineering-calc-report`

**Disposition: STATIC REVIEW ONLY; report formatting and unit arithmetic do not establish engineering validity or sign-off readiness.**

**Reviewed upstream source**

- `skills/engineering-calc-report/SKILL.md` — blob SHA `d9a3bc299b742d05e87c2068a2a9634e56a028f3`.
- `skills/engineering-calc-report/references/report_structure.md` — blob SHA `9494f61c087046aa22898e4de57dcb2bd1e0abdd`.
- `skills/engineering-calc-report/scripts/calc_template.py` — blob SHA `6861eb933f8dc6351eeb326423b28ca49c021ab5`.
- Upstream commit: `119b1a946e2ea43784f5d045057b59757a1a7dd1`; tree SHA `647d43c8e88b720d2fb5ab8b67a15fbfa3aa6162`.

The skill instructs an agent to gather calculations from other skills or user files, recompute every number, use Pint for dimensional checks, generate a report with inputs/assumptions/method/results/margins/references, and leave sign-off fields blank for human reviewers. The skill directory contains one Python template and one report-structure reference; no dedicated tests, schema, sample report fixture or dependency lockfile was present in that directory at the pinned tree.

**Static findings and integration risks**

1. **Dimensional validity is not method validity.** Pint can detect incompatible units, but cannot establish that an equation is the correct physical model, assumptions are valid, boundary conditions apply, failure modes are complete, or selected allowables are appropriate. A dimensionally consistent calculation can still be unsafe or wrong. Every method needs an independently reviewed derivation, applicability envelope and governing source/edition.
2. **The example is not a validated general bolt design method.** The template models direct shear as equal load sharing across (n) bolts and a circular shank area, with a single shear plane. It does not account for bolt-circle distribution/eccentricity, joint geometry, prying, bearing, tear-out, net section, preload/slip, thread shear-plane area, fatigue, combined loading, stiffness/load sharing or installation/loosening. Its embedded strength conversion and material source statement are assumptions in an illustrative example, not verified universal allowables for every fastener context.
3. **Hard-coded sample inputs and safety factors can be mistaken for accepted data.** The example embeds a load specification, drawing number, bolt size, strength conversion and a factor of safety of 2.0. No machine-readable distinction exists between illustrative placeholder, user input, sourced value, derived value, approved allowable and verified datum. The sample references may look authoritative without source artefacts, revision/date, scope and qualification. Never reuse them as Kritva inputs or defaults.
4. **Margin-of-safety formula is applied without validating its domain or basis.** The code computes (MS = allowable/(applied \times FoS)-1) and declares PASS for (MS \geq 0), but it does not validate a positive finite FoS, positive applied demand, non-negative/finite allowable, failure-mode-specific demand/allowable pairing, limit/ultimate basis, load factors, resistance factors, code format or sign convention. Zero applied demand can divide by zero; negative inputs can produce a misleading PASS. The formula may be suitable for some scalar checks but is not a universal acceptance rule.
5. **Input/source/assumption completeness is a prose instruction, not enforced.** The template stores input symbol, rendered value and free-text source only. It does not require source URI/path, owner, document ID, revision, page/section, effective date, extraction method, units, uncertainty, status/maturity or approval. Assumptions are not represented in the script's data structure, so the prescribed “every assumption is used somewhere” check cannot be mechanically verified.
6. **The computation model is not reproducible as a controlled calculation package.** There is no schema for inputs, steps, checks, equation identifiers, method revisions, references, toolchain, Pint version, environment or run manifest. It does not record source hashes, script hash, deterministic run ID or dependency versions. Free-form LaTeX and reference strings are not parsed or cross-checked against the executable expression.
7. **The output representation loses precision and can hide discrepancies.** Step values are rounded to four significant digits and margins to three decimals in the JSON structure; no explicit precision/rounding policy or unrounded canonical result is preserved. The rendered summary could therefore differ from higher-precision calculations or a downstream report. Input quantities are formatted as strings, complicating independent machine validation.
8. **Validation and error states are absent.** No checks exist for missing inputs, malformed quantities, NaN/Inf, zero/negative counts, zero dimensions, invalid FoS, negative allowables, unsupported units, non-finite intermediate results, empty steps/checks or inconsistent report fields. There are no explicit BLOCKED / INVALID_INPUT / NOT_ASSESSED / REVIEW_REQUIRED result states.
9. **Output file safety and collision handling are weak.** The script writes fixed names `calc_steps.json` and `calc_steps.md` in the current working directory and overwrites existing files. The JSON write does not use a context manager or atomic replacement. There is no controlled output root, path allowlist, collision-safe run directory, source preservation or artifact hash.
10. **Report checklist does not ensure traceability.** The structure requests references, equations, source data and revision history but does not require a stable calculation/check ID, exact clause or equation reference, source revision, line/page, applicability statement, tool version, independent reviewer disposition, supersession relationship or evidence hash. A blank Prepared/Checked/Approved block is useful but does not mean the calculation has passed independent review.
11. **The script does not implement the full report workflow.** It only emits a narrow JSON/Markdown body from hard-coded sample data; the header, objective, assumptions, discussion, conclusions, references and appendices remain agent-authored. The self-check requirements are not automated.
12. **No skill-local tests or synthetic known-answer vectors were found.** No template run, package import, Pint dimensional test, output generation, or test suite was executed in this audit.

**Required software-only controls**

- Treat calculation method and dimensional checking as separate assurance dimensions. Require an independently reviewed method ID, equation/version, applicability limits, governing standard/edition and failure-mode coverage before any engineering use.
- Use a strict typed schema for inputs, derived quantities, assumptions, checks, allowables, factors and sources. Require source revision/date, unit, provenance state and approval maturity; reject free-text-only critical inputs.
- Keep illustrative examples in clearly isolated synthetic fixtures with conspicuously synthetic identifiers and no implied approved values. Never import sample numbers into Kritva work.
- Validate finite numeric domains, strictly positive factors of safety and demand where the formula requires them, allowable domains, quantity/count bounds, unit compatibility and result finiteness; fail closed on invalid or unsupported combinations.
- Preserve unrounded canonical numeric values and define presentation rounding separately. Cross-check every rendered number against canonical values and include an explicit precision policy.
- Record immutable input/source/script/dependency hashes, Pint version, execution environment, run ID, method revision, equation IDs, units and output hashes in a run manifest.
- Generate outputs only in a confined, unique run directory; prevent traversal and overwrite; use atomic writes and preserve prior run records.
- Make report-generation checks machine-readable: all required source fields present, every assumption referenced, every result linked to a calculation step, every conclusion supported, and summary/body values reconciled.
- Require explicit `NOT_ASSESSED` / `REVIEW_REQUIRED` states; a script-generated PASS is a numerical check result only, never engineering approval, safety acceptance or release.
- Add synthetic known-answer and negative tests for dimensional mismatch, correct conversion, zero/negative/NaN/Inf values, invalid FoS, zero demand, unsupported model, missing provenance, rounding consistency, output collisions and report-field reconciliation. These tests must never process Kritva engineering inputs under the present hold.

**Disposition:** static review only. No upstream script, Python package, Pint registry, calculation, output file, sample report or test was executed or generated. No Kritva calculation was reviewed or reproduced. D-003 and D-052 remain unchanged; this audit does not authorize engineering calculations, reports, recommendations, sign-off, design, procurement or physical work.
