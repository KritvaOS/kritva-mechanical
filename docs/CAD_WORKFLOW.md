# Kritva Mechanical CAD Workflow

Status: ACCEPTED (documentation policy; digital CAD and analysis authorized by kritva-program D-255, effective on its merge)
Implementation Gate: DIGITAL ENGINEERING PERMITTED; physical execution remains gated
Owner Approval: Accepted by the owner (Dinesh, chat, 2026-12-04), recorded as kritva-program D-194 for revision v4 at commit cb5871fe258fd7b0241820438094eb8edeccf9ce; open items recorded in D-193, units and axis convention in D-192
Revision: v4.1, 2026-12-06 (header only: Status and Owner Approval now record D-194; the body is identical to v4, the revision D-194 accepts). Earlier: v4, 2026-12-04 (adds section 16 change control, states that the evaluation weights stay proposed, and adds the licence of Kritva's own CAD files as an open decision; no change to status, gate or any recorded decision. v3 corrected the unverified DA-02 frame statement in section 7 and updated open decisions after owner acceptance in chat)
Intended path: `docs/CAD_WORKFLOW.md` in KritvaOS/kritva-mechanical
Maintenance: owner-maintained. This is not an intern deliverable (INTERN_ASSIGNMENTS section 5 bars interns from editing common documents).

## 1. Purpose and Scope

Describe the CAD methodology Kritva intends to follow if and when CAD is authorized, so that no tool, convention or format is decided by accident before then. The policy is independent of which of the six dual-arm (DA-01..06) and six quadruped (QR-01..06) concepts is eventually shortlisted. It is not a decision about which architecture to implement.

## 2. Current Governance Constraints

D-003 is clarified by kritva-program D-249 and D-255. D-255 explicitly permits robot-level digital mechanical engineering, including Kritva CAD geometry and assemblies, CAD-derived analysis, engineering calculations, FEA/modal simulation, design-review drawings and draft BOMs, when performed under registered, owner-cleared tasks with required criteria and reviews. This permission does not authorize manufacturing drawing release, quotations, spending, procurement, fabrication, PCB manufacture, prototype build, assembly, installation, hardware connection, energization, physical/loaded testing, deployment or design freeze; each remains subject to separate written owner authorization and qualified reviews. V2-M6 LAB & ROBOT remains HOLD. D-052 continues to govern the actuator workstreams separately.

| Activity | Current status |
|---|---|
| Documentation and paper analysis | Permitted within study scope |
| Reading public CAD tool documentation | Permitted |
| Comparing tool capabilities from public documentation | Permitted |
| CAD geometry generation and assembly modelling | PERMITTED under registered, owner-cleared tasks and review controls (D-255) |
| CAD toolchain evaluation and non-production exercises | PERMITTED when task-scoped; do not use unlicensed third-party geometry or imply design validation |
| CAD-derived mass, inertia or CoM | PERMITTED as analytical evidence; assumptions and source maturity must be stated |
| FEA and CAD-based simulation | PERMITTED as simulation evidence; not physical or safety validation |
| Actuator, bearing, slip-ring selection | Paper analysis only; no selection or commitment |
| Draft engineering BOM and candidate component analysis | PERMITTED for design review; no quotes or purchasing commitments |
| Procurement, fabrication, prototypes and physical tests | HOLD; separate written authorization required |

Feasibility evidence stays paper-based. Mass estimates (CP3-07) and major component categories (CP3-08) are satisfied by paper estimates and categories, not CAD properties or final selections. Week-4 plans that mention CAD mass properties, component selection or FEA are paper-only analysis while the hold is in force.

## 3. CAD Engineering Principles

1. Tool independence: no single CAD application is mandatory for contributors.
2. Native source ownership: the originating tool's native file is authoritative for that component.
3. Neutral exchange: exchange files carry geometry between tools; they never replace the source.
4. Traceability: every released component has an identity, revision, source and approval status.
5. Human review: automated checks never substitute for engineering review. A model that renders is not evidence of feasibility or safety.

## 4. Supported CAD Ecosystem (candidates; none selected)

| Tool | Possible role | Status |
|---|---|---|
| OpenSCAD | Simple scripted CSG parts | Optional auxiliary tool only; not a supported production tool and never an authoritative source. Any Kritva geometry must follow D-255 task, review and provenance controls |
| CadQuery | Python parametric solids, STEP export | Candidate for evaluation |
| build123d | Python parametric solids on OpenCascade, STEP export | Candidate for evaluation |
| FreeCAD (GUI and Python API) | Integration, assemblies, drawings; possible native modelling | Candidate |
| KiCad | PCB and electronics, STEP/IDF mechanical export | Candidate |
| SolidWorks, Creo, NX, CATIA | External or consultant work via neutral exchange | Accepted for collaboration |

## 5. CAD Tool Selection Policy

No primary code-CAD tool is selected, and OpenSCAD is not assumed as the default. A detailed weighted comparison belongs in a separate follow-up document (`docs/CODE_CAD_TOOL_EVALUATION.md`), not in this PR, and is paper-based using public documentation. It must not become a reason to assign CAD exercises to interns.

Three capabilities are kept distinct and not treated as interchangeable:

1. Exact solid geometry generation.
2. Assembly hierarchy and component positioning.
3. Mechanical mate/constraint solving and kinematic simulation.

| Capability | OpenSCAD | CadQuery | build123d | FreeCAD |
|---|---|---|---|---|
| Parametric source | Yes | Yes | Yes | Yes |
| Native STEP export | No | Yes | Yes | Yes |
| Assembly hierarchy and positioning | Limited | Yes | Yes | Yes |
| Mechanical constraint solver | No | Positional constraint solver (constrain, solve) | Joints that place parts once; no solver documented | Assembly workbench (1.0 and later, Ondsel solver) |
| Kinematic simulation | No | Not documented | Not documented | Assembly Simulation (animation) tool from 1.1; engineering validity not assessed |
| Git-friendly source | Excellent | Excellent | Excellent | Limited (binary document) |
| Headless automation | Yes | Yes | Yes | Possible; version/workbench dependent |

Tool-specific qualifications (checked against public documentation on 2026-12-04; behaviour is version dependent and has not been tested in a Kritva toolchain). Table rows not covered by a bullet below (OpenSCAD assembly depth, Git-friendliness, FreeCAD headless operation) are authoring judgments and remain unverified:

- CadQuery: documentation confirms STEP export for solids and assemblies. In the default assembly export, colours are preserved but assigned names are not (names are auto-generated); names, colours and layers can be attached through the subshape metadata mechanism, and the documentation describes names being kept in the FUSED export mode, which may be slow and may change faces. CadQuery assemblies also have a constraint solver (constrain and solve, eight constraint types) that positions parts statically; kinematic motion is not documented. None of this validates a Kritva assembly workflow.
- build123d: documentation confirms STEP export of shapes and assemblies with labels and colours (export_step; unit default mm). It does not state what import_step reads back (labels, colours, structure, units) or any round-trip fidelity. Its joints (rigid, revolute, linear, cylindrical, ball) position parts once and do not bind them; no constraint or kinematic solver is documented.
- FreeCAD: STEP carries solid geometry, not the source tool's modelling history; the FreeCAD manual describes STEP export and re-import as a way to drop history. Whether sketches and constraints of a source tool survive a given exchange is not established and must be tested once authorized. Its OpenSCAD workbench works from OpenSCAD's CSG output: variable names are discarded, loops expanded and expressions evaluated, so parametric behaviour is lost (a third-party add-on that keeps the .scad source as an object was not assessed). A mesh converted with Part ShapeFromMesh gives a shape in which every triangle becomes a face (faceted, not the original analytic features); planar regions may be merged afterwards with Refine. FreeCAD 1.0 added a built-in Assembly workbench with a solver, and 1.1 added a Simulation (animation) tool.
- OpenSCAD: no native STEP export. The manual lists STL, OFF, AMF, 3MF, DXF, SVG, PNG and CSG exports (newer releases add others, for example PDF), and notes that FreeCAD can convert CSG to STEP within the limits of its import.

Future evaluation criteria and weights (proposed for owner review, not approved): STEP fidelity and interoperability 20%; parametric modelling and reusable components 15%; assembly structure, positioning and constraints 15%; Git review-friendliness and reproducibility 10%; headless/CI support 10%; FreeCAD and commercial-CAD interoperability 10%; modelling capability and maturity 10%; intern learning curve and documentation 5%; licensing and dependencies 5%. Mandatory pass/fail checks apply regardless of score: exports a valid STEP solid, exchanges units correctly, preserves required assembly structure, reproduces geometry from a clean environment, acceptable open-source licence, fits the approved toolchain. A weighted score cannot compensate for a failed pass/fail check. These weights and checks stay proposed until the evaluation document exists and the owner approves them; accepting this document does not approve them.

## 6. Authoritative Source and Exchange Formats

| Item | Policy |
|---|---|
| Native source (.scad, Python script, .FCStd, .SLDPRT/.SLDASM, KiCad project) | MUST be retained; authoritative |
| Neutral solid exchange | STEP (proposed) |
| STEP application protocol | OWNER-TBD pending interoperability tests |
| AP242 | Candidate for evaluation; not mandated |
| AP214 | Compatibility candidate |
| STL | Mesh only; MUST NOT be an authoritative solid source |
| 3MF | Mesh-based manufacturing exchange |
| DXF | 2D profiles |
| PDF | Released drawings |
| IDF | PCB mechanical exchange, subject to KiCad workflow validation |

A tool supporting STEP does not imply support for all AP242 capabilities (FreeCAD issue #19795, "Support STEP AP242 ed1/ed2/ed3/ed4", is a feature request reporting that editions 2 and 3 are unsupported and edition 1 only partly supported, with metadata, PMI and kinematics missing; its open or closed state was not retrievable on 2026-12-04, so it evidences a reported limitation, not the state of any particular FreeCAD version). Before selecting a profile, a future paper-first test plan would cover CadQuery to FreeCAD, build123d to FreeCAD, FreeCAD to SolidWorks and back, and FreeCAD to Creo or NX where available, checking geometry, assembly hierarchy, names, colours, units and placements separately. Do not claim PMI, feature history, constraints or kinematics survive because a STEP file imports. Source-to-export traceability (each exchange file names source file, tool, version and revision) is required once CAD is authorized; the manifest format is deferred.

## 7. Engineering Units and Coordinate Systems

Status of this section: the convention below is recorded as D-192 in kritva-program v2/DECISIONS.md (owner, chat, 2026-12-04). D-255 separately authorizes digital CAD and analysis; the coordinate convention remains a documentation convention and does not authorize physical work. The coordinate inventory is done and the migration of DA-02, DA-03 and QR-01 to this convention was merged in kritva-mechanical PR #66; the other concepts state no frame and adopt the convention when geometry or joint records are first created.

Confirmed in the repository: before PR #66 the three concepts with a mass budget (DA-02, DA-03, QR-01) stated the same frame orientation in their MASS_BUDGET.md (X right, Y forward, Z up); they now state X forward, Y left, Z up, with the previous values kept beside each changed value. Origins differ (DA-02: centre of the base-plate underside; DA-03: ground at the centre of the base; QR-01: ground at the centre of the support rectangle). DA-01, DA-04, QR-02 and QR-04 state no frame and have no mass estimate. DA-05, DA-06, QR-03, QR-05 and QR-06 have only a README. Joint axis directions are assumed or TBD in every concept. This section does not rely on any claim about differing views in the DA-02 sheets; that was not verified in a repository file.

Accepted convention (D-192; applied to DA-02, DA-03 and QR-01 in PR #66):

- Units: SI-based. Documents use mm, degree, kg, N, N·m and deg/s or rpm (rpm for motor and gearbox datasheet ratings); calculations prefer rad, rad/s and consistent m or mm. Gravity is the declared nominal 9.81 m/s2. A unit accompanies every number. Cost records state currency (INR), price date, tax and shipping basis, estimate or sourced price, and the original foreign quote and conversion basis where relevant. The existing hardware cost ceiling is unchanged; this is not a budget approval.
- Axes: right-handed, X forward, Y left, Z up (ROS REP-103), positive rotations by the right-hand rule. Moving from the current X right, Y forward, Z up means X_new = Y_old and Y_new = -X_old; every position, centre of mass, joint axis, force, moment and contact point must be transformed together, with the original values and equation preserved. Document units and software-interface units are kept distinct, with explicit conversions.
- Frames: one robot-fixed base frame B per concept at a documented mechanical datum; a separate support frame F where needed (supporting plane or nominal stance, not interchangeable with B on mobile or legged robots); per-joint frames.
- Joints: each joint records joint ID, parent and child link, joint frame, axis direction, zero position, positive direction, range (or UNKNOWN) and evidence. Zero positions are defined per joint, not by one universal pose. Axes stay ASSUMED until the owner confirms them and are never inferred from artwork. QR-06's Hip Yaw and Knee Pitch names are kept, with axes and limits unresolved. A blank record template is in `docs/JOINT_FRAME_RECORD_TEMPLATE.md`; no concept records are pre-filled. A frame name head_pan is reserved for the optional DA-02 head with no geometry, and it is not part of the baseline actuator count.
- Migration: the coordinate inventory across all twelve concepts is done and the paper-only migration of DA-02, DA-03 and QR-01 is merged (PR #66). Only those three held numeric frame-dependent content. No CAD, geometry or new engineering analysis was involved.
- Unresolved items (joint axes, zero positions, per-joint records, the DA-03 slope direction, the QR-01 hip-angle sign, and whether the DA-02 side and top views use different frames) remain OWNER-TBD or UNKNOWN until confirmed.

## 8. Component Identification and Revision

Reuse the existing A0/A1 hardware-version and P0/P1 phase conventions unchanged. A component ID format and revision scheme are not approved; any examples used in discussion are illustrative only.

## 9. Multi-CAD Exchange Workflow (future, not authorized)

1. Contributor works in their own tool and keeps native source.
2. Contributor exports STEP (and DXF/PDF as needed) with a source reference.
3. Integrator imports for inspection without overwriting the contributor's source.
4. A reviewer checks re-import fidelity; feature history is not expected to survive exchange.
5. Electrical/mechanical fit uses KiCad STEP or IDF exports reviewed by both disciplines.

## 10. Engineering Review and Verification

These controls apply to digital engineering as it is undertaken under D-255. They do not imply implementation has started or that any design is available for review or acceptance. Checks cover geometry validity, interface and dimension conformance, interoperability, unit and frame conformance, and traceability. Human engineering review is mandatory. Future automated validation cannot authorize or approve a design, and structural, clearance, actuator-compatibility and manufacturing judgments remain with engineers.

## 11. CAD Implementation Gate

- Digital CAD and analysis are permitted under D-255, once that program decision is merged and the applicable task prerequisites and CAD/file-storage conventions are satisfied.
- Feasibility checkpoint results, a merged repository PR, an intern recommendation, a passing CI run or a tool evaluation do not constitute design acceptance or physical authorization.
- Tasks ROB-MECH-020 and ROB-MECH-022 to ROB-MECH-027 are unblocked for digital engineering and remain NOT_STARTED until their prerequisites are met. Their outputs require engineering review and remain non-released.
- Manufacturing release, quotations, spending, procurement, fabrication, prototype build, assembly, installation, hardware connection, energization, physical/loaded testing, deployment and design freeze remain HOLD pending separate written owner authorization and qualified reviews.
- V2-M6 LAB & ROBOT remains HOLD. ROB-MECH-052 is not a substitute for the program decision; D-255 is the controlling digital-scope clarification.
- Decisions needed for the specifically authorized scope must be resolved or explicitly accepted as TBD. Unrelated decisions need not be closed first.

## 12. Repository and GitHub Workflow

Existing rules apply unchanged and are not restated or replaced here: AGENTS.md, `.github/PULL_REQUEST_TEMPLATE.md` (which already prohibits starting CAD under the hold) and `scripts/security/check_commit_format.py` (conventional commit, one Task/Tasks footer, no Claude-Session trailer). No parallel enforcement infrastructure is introduced.

## 13. Programme Governance

kritva-program is authoritative for decisions, approvals and gate records. This document links to them and creates no competing approval or task register.

## 14. Open Decisions

| Decision | Status |
|---|---|
| Primary code-CAD tool (CadQuery, build123d, other) | NOT SELECTED. Trigger: decide only after the gate is explicitly lifted enough for controlled hands-on evaluation. CP4 and G4 may review readiness but do not trigger selection |
| Role of OpenSCAD | Optional future auxiliary tool only (D-193); not a supported production tool |
| FreeCAD integration workflow | PROPOSED; not a committed workflow until toolchain, formats and ownership are decided |
| STEP application protocol profile | NOT SELECTED. Trigger: decide after authorized interoperability tests with the intended toolchain |
| Supported CAD tool versions | NOT SELECTED; same trigger as the STEP profile |
| Interoperability test requirements | PROPOSED |
| Standard units | Recorded as D-192 (section 7); a unit audit of the concept files has not been done |
| Axis convention (REP-103) | Recorded as D-192 (section 7); applied to DA-02, DA-03 and QR-01 in PR #66 |
| Dual-arm and quadruped base and support frames, joint axes and zero positions | OWNER-TBD per concept; to be defined when joint records are created |
| Tool familiarization with generated geometry | PERMITTED under D-255 when tied to a registered task and licence/provenance controls; it does not establish design validation or authorize physical work |
| External CAD-file licensing | OPEN: permitted licences, attribution, redistribution and commercial-use checks before importing or committing third-party files |
| Licence of Kritva's own CAD sources and exports | OPEN: the design-file licence, contributor rights and attribution, decided before any CAD file is committed; the repository's existing licence is not assumed to cover design files |
| External model provenance | OPEN: record source, revision or date, format, licence and usage limits, and whether the model is verified or approximate |
| Vendor actuator STEP models | OPEN: separate controlled input. D-052's actuator scope does not authorize using vendor models in robot-level mechanical design; check licence, source, revision and permitted use first |
| Mass-property evidence | CAD-derived values may be generated under D-255; retain source dimensions, material/density assumptions, method, uncertainty and limits |
| Configuration and release control | OPEN: native-source ownership, revision control, neutral-export checks and release approval, defined once CAD is authorized |
| Digital CAD implementation | PERMITTED under D-255 and task controls; physical release remains HOLD |

Interns may give feedback on this document; policy ownership and approval stay with the owner.

Deferred until separately authorized: component manifest and schema, CODEOWNERS, new GitHub Actions or validation scripts, intern training documents and exercises, cad/ and integration/ directories. A follow-up `docs/CODE_CAD_TOOL_EVALUATION.md` is planned after this policy is reviewed.

## 15. References

- Repo: AGENTS.md, feasibility/STUDY_PLAN.md (sections 3 and 14), feasibility/INTERN_ASSIGNMENTS.md, feasibility/EVALUATION_CRITERIA.md, feasibility/reviews/CP3_ENGINEERING_REVIEW.md, PR template, scripts/security/check_commit_format.py.
- kritva-program: [v2/DECISIONS.md](https://github.com/KritvaOS/kritva-program/blob/main/v2/DECISIONS.md), rows D-003 (mechanical restrictions), D-052 (actuator scope), D-053 (commit format), D-192 (units and axis convention), D-193 (CAD workflow open items) and D-255 (robot-level digital engineering authorization).
- Repo: CONTRIBUTING.md, planning/TASKS.md (ROB-MECH-020 and ROB-MECH-022 to ROB-MECH-027 are NOT_STARTED and unblocked for digital engineering under D-255; ROB-MECH-028 onward retain their separate restrictions).
- Public documentation to source-check before merge: OpenSCAD manual, CadQuery assembly/STEP docs, build123d import/export docs, FreeCAD OpenSCAD workbench and import/export docs, FreeCAD issue #19795, KiCad 3D export docs, SolidWorks STEP docs, prostep AP242 overview.

## 16. Change Control

After this document is accepted by a kritva-program decision, the accepted revision is the one that decision names. Later changes follow these rules.

- Editorial and clarifying changes (typos, wording, links, status text that records a decision already made elsewhere, and corrections of unsupported statements) go through a normal pull request approved by the owner, with a revision bump and a one-line change note in the Revision header.
- A change to the implementation gate or any restriction in sections 2 or 11, the permitted-activity table, a tool, STEP profile or tool-version selection, the units or axis convention in section 7, or the open-decision statuses in section 14 needs a kritva-program decision recorded before or together with the pull request. It does not take effect through this document alone.
- Section 14 follows kritva-program. If the two disagree, kritva-program is authoritative and this document is corrected.
- Interns may propose changes and supply evidence; only the owner approves a change.
- The revision named in an acceptance decision is not rewritten. Later revisions are new revisions and are covered by these rules.
