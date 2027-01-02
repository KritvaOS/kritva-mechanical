# Robot Mechanical Task Register

| Property | Value |
|---|---|
| Document ID | KOS-MECH-TASKS |
| Repository | `KritvaOS/kritva-mechanical` |
| Document Type | Plan |
| Status | PROPOSED, PLANNING_ONLY (the `ROB-MECH` prefix and workstream `ROB_MECH` are registered in kritva-program by D-249, 2026-12-29; no task is baselined, weighted or credited) |
| Owner | Dinesh (program owner) |
| Reviewer / Approver | Dinesh; independent mechanical reviewer not yet identified (program decision PD-007 pending) |
| Version | 0.1.9 |
| Last Updated | 2027-01-02 |
| Authority | AUTHORITATIVE for this repository's local task records (role, not approval). INPUT to `status/status.json` once that exists. Not the program baseline. |
| Related Tasks / Milestones | ROB-MECH-001 to ROB-MECH-056; ROB-M0 to ROB-M5; alignment batch B3 |
| Related Documents | [MILESTONE.md](MILESTONE.md), [README.md](../README.md); kritva-program [acceptance standard](https://github.com/KritvaOS/kritva-program/blob/main/v2/planning/ACCEPTANCE_STANDARD.md) |

## Purpose

This is the single canonical local task register for the robot mechanical work. It lists every task, its order, its dependencies and what it must produce. It is read by whoever plans, performs, reviews or reports the work.

It is a planning inventory. Every task here is PROPOSED. A task has no program weight and earns no program credit until it is added to the approved baseline through the program's approval process. The `ROB-MECH` prefix is registered (D-249), and registration is not credit. A task being listed, started, committed or marked complete locally does not make it accepted progress.

## 1. Rules for this register

1. **One register.** This file is the only local task database. Do not keep a second list in a spreadsheet, issue tracker or other file; derived views are generated from here.
2. **Stable IDs.** An ID has the form `ROB-MECH-NNN` and is never renumbered or reused. A retired task keeps its ID with status CANCELLED and a reason in the changelog.
3. **Existing IDs are untouched.** Actuator task IDs (`ACT-INT`, `ACT-EMB`, `ACT-S`, `ACT-M`, `ACT-L`) and all frozen program IDs are preserved and not reused here.
4. **Every commit names a task.** A commit that belongs to no task here needs a task created first (see `GIT_COMMIT_STEP.md`). Only a docs or chore commit that implements no task may use `Tasks: None (reason)`.
5. **Local status is a fact report, not acceptance.** Status values below describe implementation. Acceptance is decided by the program.
6. **Apply the staged authorization.** D-255 (2027-01-01) clarifies that robot-level CAD, assemblies, engineering calculations, FEA/modal simulation, design-review drawings and draft BOMs are permitted digital engineering under registered, owner-cleared tasks. Tasks 020 and 022 to 027 are therefore changed to NOT_STARTED, not COMPLETE or accepted. Procurement, manufacturing release, fabrication, prototype/assembly and physical testing remain separately gated; tasks 028 onward retain their existing blocked status until the required decision.
7. **Evidence type is always stated.** S software check, C calculation, Sim simulation, B bench measurement, P independently accepted physical test. Software, calculation and simulation evidence is never reported as physical verification.

## 2. Status vocabulary

| Column | Values | Meaning |
|---|---|---|
| Execution | NOT_STARTED, IN_PROGRESS, IMPLEMENTED, VERIFICATION_PENDING, BLOCKED, COMPLETE, CANCELLED | IMPLEMENTED means the document, CAD or code exists but is not accepted. COMPLETE means local acceptance criteria are met and the required review is recorded. |
| Review | NOT_REVIEWED, IN_REVIEW, CHANGES_REQUESTED, REVIEWED | Review state against the closing commit. |
| Acceptance | NOT_RUN, PASS, FAIL, WAIVED | Result of the task's criteria. WAIVED needs a structured approval record and is never reported as PASS. |
| Git | NOT_COMMITTED, COMMITTED, SYNCED | SYNCED means pushed and the commit SHA is recorded on the task. |

All tasks below start at NOT_STARTED / NOT_REVIEWED / NOT_RUN / NOT_COMMITTED unless a Notes entry says BLOCKED.

## 3. Task register

Owners are UNASSIGNED until the owner assigns them. "Gate" names what limits the task beyond planning (see [MILESTONE.md](MILESTONE.md) section 5).

### 3.1 Setup (alignment batch B3, needed before milestone work can be reported)

| ID | Task | Depends on | Owner | Execution | Review | Acceptance | Git | Notes |
|---|---|---|---|---|---|---|---|---|
| ROB-MECH-001 | Prepare the registration proposal for the mechanical workstream, task prefix and ROB- naming for kritva-program | none | UNASSIGNED | IMPLEMENTED | NOT_REVIEWED | NOT_RUN | SYNCED | Proposal only; this repository does not edit the program baseline. Owner decision needed. Draft in [REGISTRATION_PROPOSAL.md](REGISTRATION_PROPOSAL.md); implemented, not accepted. Pushed and merged to main by pull request #3: merge commit `9f27147626f2a92bc28d57f8eb743963e54533cf`. 2026-12-29: owner decision recorded in kritva-program as D-249, merge commit `d059f8fdd4e3806ef0c708ee123612746bb25f33`; acceptance review still pending. |
| ROB-MECH-002 | Add repository governance files: `AGENTS.md`, `SECURITY.md`, `CONTRIBUTING.md`, `.github/CODEOWNERS`, `.github/PULL_REQUEST_TEMPLATE.md` | none | UNASSIGNED | IMPLEMENTED | NOT_REVIEWED | NOT_RUN | SYNCED | No secrets; real license only. Drafts in place; implemented, not accepted. Owner confirmed the CODEOWNERS login (@dineshannayya) on 2026-10-29; the security route is still to be confirmed. Pushed and merged to main by pull request #4 and #5; the last merge is recorded: merge commit `c84f03b6ee49336b9c283d7b553b0928f3c5915c`. |
| ROB-MECH-003 | Add CI workflows `secret-scan` and `commit-message-check` | 002 | UNASSIGNED | IMPLEMENTED | NOT_REVIEWED | NOT_RUN | SYNCED | Do not add allowlist entries to silence the scan. Workflows, `.gitleaks.toml`, vendored checker and unit tests drafted; no CI run yet, so AC-003-01 to AC-003-03 are NOT_RUN. Implemented, not accepted. Pushed and merged to main by pull request #6 and #7; the last merge is recorded: merge commit `2311449b67cd0d87e0547bca4e29386bf974b0de`. |
| ROB-MECH-004 | Add a Makefile exposing the standard gate targets, each unimplemented one exiting with code 3 `NOT_IMPLEMENTED` | 002 | UNASSIGNED | IMPLEMENTED | NOT_REVIEWED | NOT_RUN | SYNCED | An unimplemented gate is never a pass. Makefile, `scripts/gate.sh` and tests drafted; make exits 2 while the script exits 3 (open item); implemented, not accepted. Pushed and merged to main by pull request #8: merge commit `ebdae26642ca5949654af1c0797ec2b849b1728a`. |
| ROB-MECH-005 | Generate `status/status.json` (schema 2.0) from this register and validate it | 001, 004 | UNASSIGNED | IMPLEMENTED | NOT_REVIEWED | NOT_RUN | NOT_COMMITTED | Exact 40-character source commit; no unrecognised fields. `status/status.json` was generated and published by pull request #111; AC-005-01 to AC-005-04 results are not recorded. Implemented, not accepted. |
| ROB-MECH-006 | Register the status source in kritva-program and run the source refresh and consolidation check | 001, 005 | UNASSIGNED | IMPLEMENTED | NOT_REVIEWED | NOT_RUN | SYNCED | Source registered by the owner in kritva-program pull request #364, merge `061c7b132e32251d660090a29e0db593e4b1fce5` (D-256). Registration grants no credit. Not accepted; AC-006-01 and AC-006-03 await a review record. |

### 3.2 ROB-M0 Requirements baseline

| ID | Task | Depends on | Owner | Execution | Review | Acceptance | Git | Notes |
|---|---|---|---|---|---|---|---|---|
| ROB-MECH-007 | Define the ROB-A0 configuration and numeric targets | 052 | UNASSIGNED | NOT_STARTED | NOT_REVIEWED | NOT_RUN | NOT_COMMITTED | Owner confirms intent first, after the concept decision in 052 |
| ROB-MECH-008 | Write mechanical requirements with stable IDs, units, verification methods and program traceability | 007 | UNASSIGNED | NOT_STARTED | NOT_REVIEWED | NOT_RUN | NOT_COMMITTED | |
| ROB-MECH-009 | Define load cases with inputs, sources and result checks | 007 | UNASSIGNED | NOT_STARTED | NOT_REVIEWED | NOT_RUN | NOT_COMMITTED | |
| ROB-MECH-010 | Inventory actuator inputs (S, M, L, embedded) and label the maturity of each value | 007 | UNASSIGNED | NOT_STARTED | NOT_REVIEWED | NOT_RUN | NOT_COMMITTED | Placeholder or unverified values stay labelled |
| ROB-MECH-011 | Draft robot-to-actuator interface control document v0.1 | 008, 009, 010 | UNASSIGNED | NOT_STARTED | NOT_REVIEWED | NOT_RUN | NOT_COMMITTED | |
| ROB-MECH-012 | Create the initial risk and dependency register | 008, 010 | UNASSIGNED | NOT_STARTED | NOT_REVIEWED | NOT_RUN | NOT_COMMITTED | |
| ROB-MECH-013 | ROB-M0 review and completion record | 007 to 012 | UNASSIGNED | NOT_STARTED | NOT_REVIEWED | NOT_RUN | NOT_COMMITTED | Independent reviewer needed |

### 3.3 ROB-M1 Architecture

| ID | Task | Depends on | Owner | Execution | Review | Acceptance | Git | Notes |
|---|---|---|---|---|---|---|---|---|
| ROB-MECH-014 | Write the frame, torso, limb and joint architecture | 013 | UNASSIGNED | NOT_STARTED | NOT_REVIEWED | NOT_RUN | NOT_COMMITTED | |
| ROB-MECH-015 | Joint axis and load-path study | 014 | UNASSIGNED | NOT_STARTED | NOT_REVIEWED | NOT_RUN | NOT_COMMITTED | Calculation evidence only |
| ROB-MECH-016 | Mass budget and centre-of-mass target | 014 | UNASSIGNED | NOT_STARTED | NOT_REVIEWED | NOT_RUN | NOT_COMMITTED | |
| ROB-MECH-017 | Interface definitions v1.0 candidate, agreed with the actuator repositories | 011, 014 | UNASSIGNED | NOT_STARTED | NOT_REVIEWED | NOT_RUN | NOT_COMMITTED | Cites the commit of each source |
| ROB-MECH-018 | Wiring and service-access envelopes (space reservation only) | 014 | UNASSIGNED | NOT_STARTED | NOT_REVIEWED | NOT_RUN | NOT_COMMITTED | Not the electrical design |
| ROB-MECH-019 | Prepare the CAD tool, file format, revision and artifact-storage convention for owner decision | 014 | UNASSIGNED | NOT_STARTED | NOT_REVIEWED | NOT_RUN | NOT_COMMITTED | |
| ROB-MECH-020 | Create the CAD skeleton (reference geometry only) | 017, 019 | UNASSIGNED | NOT_STARTED | NOT_REVIEWED | NOT_RUN | NOT_COMMITTED | Digital CAD permitted under D-255; prerequisites 017 and 019 still apply; no design freeze or manufacturing release |
| ROB-MECH-021 | ROB-M1 review and completion record | 014 to 020 | UNASSIGNED | NOT_STARTED | NOT_REVIEWED | NOT_RUN | NOT_COMMITTED | CAD skeleton is no longer deferred by the blanket hold; completion still requires all ROB-M1 evidence and review |

### 3.4 ROB-M2 Detailed design (digital design tasks unblocked by D-255; all remain NOT_STARTED until prerequisites are met)

| ID | Task | Depends on | Owner | Execution | Review | Acceptance | Git | Notes |
|---|---|---|---|---|---|---|---|---|
| ROB-MECH-022 | Part and assembly CAD | 021 | UNASSIGNED | NOT_STARTED | NOT_REVIEWED | NOT_RUN | NOT_COMMITTED | Digital CAD permitted under D-255; no fabrication or assembly authorization |
| ROB-MECH-023 | Drawings with tolerances | 022 | UNASSIGNED | NOT_STARTED | NOT_REVIEWED | NOT_RUN | NOT_COMMITTED | Design-review drawings only; manufacturing release remains prohibited without separate authorization |
| ROB-MECH-024 | Bill of materials with unique part identifiers | 022 | UNASSIGNED | NOT_STARTED | NOT_REVIEWED | NOT_RUN | NOT_COMMITTED | Draft engineering BOM only; no supplier commitment, quote, purchase or procurement |
| ROB-MECH-025 | Engineering calculations covering every load case | 009, 022 | UNASSIGNED | NOT_STARTED | NOT_REVIEWED | NOT_RUN | NOT_COMMITTED | Analytical work permitted under D-255; assumptions and input maturity must be traceable |
| ROB-MECH-026 | Mass properties report and interference and clearance check | 022 | UNASSIGNED | NOT_STARTED | NOT_REVIEWED | NOT_RUN | NOT_COMMITTED | CAD-derived mass properties and digital clearance analysis permitted under D-255 |
| ROB-MECH-027 | ROB-M2 design review and completion record | 022 to 026 | UNASSIGNED | NOT_STARTED | NOT_REVIEWED | NOT_RUN | NOT_COMMITTED | Digital design review only; no design freeze or manufacturing release |

### 3.5 ROB-M3 Fabrication readiness (all BLOCKED by the mechanical hold and procurement authority)

| ID | Task | Depends on | Owner | Execution | Review | Acceptance | Git | Notes |
|---|---|---|---|---|---|---|---|---|
| ROB-MECH-028 | Manufacturing package and process selection | 027 | UNASSIGNED | BLOCKED | NOT_REVIEWED | NOT_RUN | NOT_COMMITTED | Hold |
| ROB-MECH-029 | Procurement list and supplier options | 024, 028 | UNASSIGNED | BLOCKED | NOT_REVIEWED | NOT_RUN | NOT_COMMITTED | No quotes without written authority |
| ROB-MECH-030 | Inspection plan with instruments, accuracy and acceptance limits | 023, 028 | UNASSIGNED | BLOCKED | NOT_REVIEWED | NOT_RUN | NOT_COMMITTED | Hold |
| ROB-MECH-031 | Assembly procedure draft | 028, 030 | UNASSIGNED | BLOCKED | NOT_REVIEWED | NOT_RUN | NOT_COMMITTED | Includes assembly hazard record |
| ROB-MECH-032 | Fabrication authorisation request for the owner | 029, 030, 031 | UNASSIGNED | BLOCKED | NOT_REVIEWED | NOT_RUN | NOT_COMMITTED | A request, never an authorisation |
| ROB-MECH-033 | ROB-M3 review and completion record | 028 to 032 | UNASSIGNED | BLOCKED | NOT_REVIEWED | NOT_RUN | NOT_COMMITTED | Hold |

### 3.6 ROB-M4 Assembly and inspection (all BLOCKED by fabrication authority and open safety gates)

| ID | Task | Depends on | Owner | Execution | Review | Acceptance | Git | Notes |
|---|---|---|---|---|---|---|---|---|
| ROB-MECH-034 | Receiving inspection of parts | 033 | UNASSIGNED | BLOCKED | NOT_REVIEWED | NOT_RUN | NOT_COMMITTED | Physical work |
| ROB-MECH-035 | Assemble the authorised prototype | 034 | UNASSIGNED | BLOCKED | NOT_REVIEWED | NOT_RUN | NOT_COMMITTED | Physical work |
| ROB-MECH-036 | As-built record and deviation register | 035 | UNASSIGNED | BLOCKED | NOT_REVIEWED | NOT_RUN | NOT_COMMITTED | |
| ROB-MECH-037 | Mechanical integration fit with the actuators | 035 | UNASSIGNED | BLOCKED | NOT_REVIEWED | NOT_RUN | NOT_COMMITTED | Needs actuator gate state recorded |
| ROB-MECH-038 | ROB-M4 review and completion record | 034 to 037 | UNASSIGNED | BLOCKED | NOT_REVIEWED | NOT_RUN | NOT_COMMITTED | |

### 3.7 ROB-M5 Mechanical verification (all BLOCKED by fixture and safety review)

| ID | Task | Depends on | Owner | Execution | Review | Acceptance | Git | Notes |
|---|---|---|---|---|---|---|---|---|
| ROB-MECH-039 | Test plan, procedures and controlled fixture | 038 | UNASSIGNED | BLOCKED | NOT_REVIEWED | NOT_RUN | NOT_COMMITTED | Safety review of the plan |
| ROB-MECH-040 | Execute mechanical tests and record results per revision | 039 | UNASSIGNED | BLOCKED | NOT_REVIEWED | NOT_RUN | NOT_COMMITTED | Physical work |
| ROB-MECH-041 | Defect closure | 040 | UNASSIGNED | BLOCKED | NOT_REVIEWED | NOT_RUN | NOT_COMMITTED | |
| ROB-MECH-042 | Independent acceptance and ROB-M5 completion record | 040, 041 | UNASSIGNED | BLOCKED | NOT_REVIEWED | NOT_RUN | NOT_COMMITTED | |

### 3.8 Robot feasibility study (paper only; added 2026-10-30, PROPOSED)

Tasks 043 to 052 cover the dual-arm versus legged comparative feasibility study described in [../feasibility/STUDY_PLAN.md](../feasibility/STUDY_PLAN.md). They are paper work (calculation evidence C): the study creates no CAD or BOM, and no quotes, procurement, fabrication or physical test. Milestone association: 043 to 052 under ROB-M0, approved by the owner on 2027-01-01. The owner's decision recorded in 052 feeds the ROB-A0 definition (task 007).

| ID | Task | Depends on | Owner | Execution | Review | Acceptance | Git | Notes |
|---|---|---|---|---|---|---|---|---|
| ROB-MECH-043 | Establish the feasibility study baseline documentation package | none | UNASSIGNED | IMPLEMENTED | NOT_REVIEWED | NOT_RUN | NOT_COMMITTED | ROB-M0. Study plan, assignments, guidelines, criteria, registers, templates, review records and concept stubs under `feasibility/`; implemented, not accepted. Paper study only; D-003 stays in effect. |
| ROB-MECH-044 | Complete INTERN-01 concept feasibility assessments (DA-01, QR-02, DA-04, QR-04) | 043 | AmDeep | IN_PROGRESS | NOT_REVIEWED | NOT_RUN | COMMITTED | ROB-M0. Paper assessments in `feasibility/concepts/`; no CAD or BOM. Submissions: [INTERN-01](../feasibility/interns/INTERN-01/submissions/README.md). |
| ROB-MECH-045 | Complete INTERN-02 concept feasibility assessments (QR-01, DA-02, DA-03, QR-05) | 043 | Divagar | IN_PROGRESS | NOT_REVIEWED | NOT_RUN | COMMITTED | ROB-M0. Paper assessments in `feasibility/concepts/`; no CAD or BOM. Submissions: [INTERN-02](../feasibility/interns/INTERN-02/submissions/README.md). |
| ROB-MECH-046 | Complete INTERN-03 concept feasibility assessments (DA-05, QR-03, DA-06, QR-06) | 043 | Nishant | IN_PROGRESS | NOT_REVIEWED | NOT_RUN | COMMITTED | ROB-M0. Paper assessments in `feasibility/concepts/`; no CAD or BOM. Submissions, including the QR-03 report missing at the 2026-11-28 review: [INTERN-03](../feasibility/interns/INTERN-03/submissions/README.md). Not reviewed. |
| ROB-MECH-047 | Complete the CP2 architecture review | 044 to 046 | UNASSIGNED | NOT_STARTED | NOT_REVIEWED | NOT_RUN | NOT_COMMITTED | ROB-M0. Record in `feasibility/reviews/CP2_ARCHITECTURE_REVIEW.md`. |
| ROB-MECH-048 | Complete the CP3 engineering review | 047 | UNASSIGNED | NOT_STARTED | NOT_REVIEWED | NOT_RUN | NOT_COMMITTED | ROB-M0. Record in `feasibility/reviews/CP3_ENGINEERING_REVIEW.md`. Calculation evidence only. |
| ROB-MECH-049 | Complete the CP4 final feasibility review | 048 | UNASSIGNED | NOT_STARTED | NOT_REVIEWED | NOT_RUN | NOT_COMMITTED | ROB-M0. Record in `feasibility/reviews/CP4_FINAL_REVIEW.md`. A PASS does not authorise implementation. |
| ROB-MECH-050 | Complete the comparative design, actuator and cost assessments | 048 | UNASSIGNED | NOT_STARTED | NOT_REVIEWED | NOT_RUN | NOT_COMMITTED | ROB-M0. Scorecards, hard gates and weight sensitivity per `feasibility/EVALUATION_CRITERIA.md`. Costs are estimates, not quotations. |
| ROB-MECH-051 | Prepare the final feasibility recommendation and shortlist | 049, 050 | UNASSIGNED | NOT_STARTED | NOT_REVIEWED | NOT_RUN | NOT_COMMITTED | ROB-M0. Two dual-arm and two legged candidates, or a documented shortfall. Recommendation only. |
| ROB-MECH-052 | Record the owner decision on any CAD or BOM follow-up | 051 | UNASSIGNED | NOT_STARTED | NOT_REVIEWED | NOT_RUN | NOT_COMMITTED | ROB-M0. Recording a decision is planning work and is not the controlling authority. D-255 in kritva-program authorizes digital CAD and draft BOM work; tasks 020 and 022 to 027 are NOT_STARTED under that decision. Physical and manufacturing restrictions remain. |

### 3.9 Rev6 package and corrective engineering (PLANNING_ONLY; added 2026-12-29)

Tasks 053 and 054 correct the Rev6 preliminary digital package ([pull request #95](https://github.com/KritvaOS/kritva-mechanical/pull/95)). Their subjects come from section 6 of the program's [merged reopening proposal](https://github.com/KritvaOS/kritva-program/blob/d059f8fdd4e3806ef0c708ee123612746bb25f33/v2/planning/MECHANICAL_WORKSTREAM_REOPENING_PROPOSAL.md) and from issues [#96](https://github.com/KritvaOS/kritva-mechanical/issues/96) to [#100](https://github.com/KritvaOS/kritva-mechanical/issues/100). Workstream `ROB_MECH`. Milestone association: 053, 054 and 055 under ROB-M0 as study evidence, approved by the owner on 2027-01-01 (053 and 054 were under ROB-M1 from 2026-12-31). The four assemblies are feasibility concepts and D-249 selects no architecture. None of the three is required for ROB-M0 to close.

All three tasks are **PLANNING_ONLY**, with no program weight, baseline entry or credit. The label means no weight and no credit, and it stays on a task after work starts. The activation conditions in section 4.6 were met on 2026-12-31 for 053 and 054, which have started.

Task 055 records the original package those two correct. It was registered after the design was made: pull request #93 states that the owner authorized the development in chat on 2026-12-25, no `ROB-MECH` task covered it then, and the program decision covering it (D-244) is dated 2026-12-28. Registration backdates no authorization, completion or credit. The CAD is supplementary evidence: it adds nothing to a concept's score, because the other eight concepts have none, and the KMECH-CIB-16 board is outside concept scoring.

| ID | Task | Depends on | Owner | Execution | Review | Acceptance | Git | Notes |
|---|---|---|---|---|---|---|---|---|
| ROB-MECH-053 | Correct the Rev6 mechanical assemblies (DA-01, DA-04, QR-02, QR-04) | 001 | AmDeep | IN_PROGRESS | NOT_REVIEWED | NOT_RUN | NOT_COMMITTED | PLANNING_ONLY. ROB-M0. Started 2026-12-31 (section 4.6). Issues #97 and #98, the mechanical inputs in #100, and REV6-V-02 and V-04 in #96. Digital work only (D-244, D-249). |
| ROB-MECH-054 | Correct the Rev6 KMECH-CIB-16 signal board design | 001 | AmDeep | IN_PROGRESS | NOT_REVIEWED | NOT_RUN | NOT_COMMITTED | PLANNING_ONLY. ROB-M0. Started 2026-12-31 (section 4.6). Issue #99, REV6-I-02 in #100, REV6-V-01 in #96, and the CIB-16 load-schedule edit in #98. Digital work only (D-244, D-249). NOT FOR FABRICATION, POWER-UP OR CONNECTION. |
| ROB-MECH-055 | Record the preliminary Rev6 package (DA-01, DA-04, QR-02, QR-04 and KMECH-CIB-16) as study evidence | 043 | AmDeep | IN_PROGRESS | NOT_REVIEWED | NOT_RUN | COMMITTED | PLANNING_ONLY. ROB-M0. Author AmDeep (pull request #93, `49410b3`); repository layout and validation records in pull request #95 (`b5428f58c01bf71f08e3549790ac47fbe9d33349`), not yet merged. Unvalidated. NOT FOR FABRICATION, POWER-UP OR CONNECTION. |

### 3.10 Open-source mechanical workflow methodology (PLANNING_ONLY; added 2027-01-02)

Task 056 establishes a reproducible, scripted open-source mechanical workflow (CAD inspection, meshing, static and modal FEA, regression checks) and validates it on third-party open models only. It uses no Kritva robot geometry. Workstream `ROB_MECH`, milestone ROB-M0 as methodology evidence. The task is **PLANNING_ONLY**: no program weight, baseline entry or credit.

The task was registered after the work ran: pull request [#108](https://github.com/KritvaOS/kritva-mechanical/pull/108) implemented and ran the workflow on 2027-01-01 before any task covered it. Registration backdates no authorization, completion or credit (section 4.7).

| ID | Task | Depends on | Owner | Execution | Review | Acceptance | Git | Notes |
|---|---|---|---|---|---|---|---|---|
| ROB-MECH-056 | Establish and validate a reproducible open-source mechanical workflow on third-party models | 001 | Intern1 | IMPLEMENTED | CHANGES_REQUESTED | NOT_RUN | SYNCED | PLANNING_ONLY. ROB-M0. Pull request #108 merged by the owner on 2027-01-02 as `971c6db7d5babdafd2f71d8839a3c6268af0c332` (head `39244a8ddbcca26667b9919e39a16fc9adbebb39`); the last recorded review is the owner's CHANGES_REQUESTED on `c91ac2c6`, and no approving review is recorded. Its commits predate the task and carry `Tasks: None`. Local run on the owner's machine passed 51 checks (AC-056-04 pending owner decision); AC-056-05 open. Third-party models only. Results use placeholder materials and loads and are not design evidence. Owner authorization recorded 2027-01-02 (section 4.7). |

## 4. Task definitions

Each task is done only when the program definition of done holds (stable ID, testable criteria in [ACCEPTANCE_CRITERIA.md](ACCEPTANCE_CRITERIA.md), merged through the required review, required checks passed on the exact closing commit, reviews recorded against that commit, documentation updated, evidence pointing at immutable references). The tables give the specifics. Criteria IDs are written in `ACCEPTANCE_CRITERIA.md` in the form `AC-NNN-nn`, where NNN is the task number.

### 4.1 Setup

| Task | Deliverable | Evidence type | Reviewer | Gate |
|---|---|---|---|---|
| 001 | A short proposal naming the workstream, the `ROB-MECH` prefix, the `ROB-` namespace and the dependency on the actuator workstreams | S | Owner | Owner decision |
| 002 | The five governance files, consistent with the program's required files list | S | Owner | None |
| 003 | Two workflows that run on every push and pull request | S (workflow run) | Owner | None |
| 004 | A Makefile where each standard target runs or exits 3 | S | Owner | None |
| 005 | A generator and a schema-valid report that matches this register | S | Owner | Needs registration for credit |
| 006 | A merged program change registering the source; consolidation check passes | S | Owner | Program change process |

### 4.2 ROB-M0

| Task | Deliverable | Evidence type | Reviewer | Gate |
|---|---|---|---|---|
| 007 | ROB-A0 configuration document with numeric targets, units and sources | S, review | Owner | None |
| 008 | `requirements/` set with IDs, units, methods and traces | S, review | Owner and independent reviewer | None |
| 009 | Load-case document | C, review | Independent reviewer | None |
| 010 | Table of actuator inputs with source repository, commit and maturity label | S, review | Actuator repository owners where applicable | None |
| 011 | Interface control document v0.1 | S, review | Owner and independent reviewer | None |
| 012 | Risk and dependency register with owners and responses | S, review | Owner | None |
| 013 | Approved completion record | Review | Owner and independent reviewer | None |

### 4.3 ROB-M1

| Task | Deliverable | Evidence type | Reviewer | Gate |
|---|---|---|---|---|
| 014 | Architecture documents under `architecture/` | S, review | Independent reviewer | None |
| 015 | Load-path study with stated assumptions | C | Independent reviewer | None |
| 016 | Mass budget with margin and CoM target | C | Independent reviewer | None |
| 017 | Versioned interface definitions with actuator commit references | S, review | Owner and actuator owners | None |
| 018 | Envelope definitions for harness and service access | S, review | Independent reviewer | None |
| 019 | Convention proposal and decision record request | S | Owner | Owner decision |
| 020 | CAD skeleton parsing cleanly, matching interface documents | S | Independent reviewer | Registered, owner-cleared task (D-255) |
| 021 | Approved completion record | Review | Owner and independent reviewer | None |

### 4.4 ROB-M2 to ROB-M5

| Task | Deliverable | Evidence type | Reviewer | Gate |
|---|---|---|---|---|
| 022 | Released CAD with revision identifiers or checksums | S, Sim | Independent reviewer | Registered, owner-cleared task (D-255) |
| 023 | Released drawings | S, review | Independent reviewer | Registered, owner-cleared task (D-255) |
| 024 | BOM with unique identifiers and sources | S | Independent reviewer | Registered, owner-cleared task (D-255) |
| 025 | Calculation set with margins | C | Independent reviewer | Registered, owner-cleared task (D-255) |
| 026 | Mass properties and interference report | S, Sim | Independent reviewer | Registered, owner-cleared task (D-255) |
| 027 | Approved completion record | Review | Owner and independent reviewer | Registered, owner-cleared task (D-255); no design freeze or manufacturing release |
| 028 | Manufacturing package | S, review | Independent reviewer | Hold |
| 029 | Procurement list | S, review | Owner | Hold; quote and procurement authority |
| 030 | Inspection plan | S, review | Independent reviewer | Hold |
| 031 | Assembly procedure and hazard record | S, review | Independent and safety reviewers | Hold |
| 032 | Request document for fabrication authority | Review | Owner | Owner decision |
| 033 | Approved completion record | Review | Owner and independent reviewer | Hold |
| 034 | Receiving inspection records | B | Independent reviewer | Fabrication authority |
| 035 | Assembly record | B, review | Independent reviewer | Fabrication authority; safety gates |
| 036 | As-built record and deviation register | B, review | Independent reviewer | Fabrication authority |
| 037 | Fit records and actuator gate state | B, review | Independent reviewer | Actuator gates |
| 038 | Approved completion record | Review | Owner and independent reviewer | Fabrication authority |
| 039 | Approved test plan and fixture record | S, review | Independent and safety reviewers | Safety review |
| 040 | Immutable per-run results with manifest, environment, log, summary and checksums | B, P | Independent reviewer | Safety gates |
| 041 | Defect register with dispositions | B, review | Independent reviewer | Safety gates |
| 042 | Independent acceptance record and completion record | P, review | Independent mechanical and safety reviewers | Safety gates |

### 4.5 Feasibility study (tasks 043 to 052)

| Task | Deliverable | Evidence type | Reviewer | Gate |
|---|---|---|---|---|
| 043 | The `feasibility/` package: study plan, intern assignments, design guidelines, evaluation criteria, requirements and risk registers, templates, review records, concept stubs | S, review | Owner | None (paper only) |
| 044 | Four concept assessments for INTERN-01, each with architecture, DOF, joint requirements, mass and cost assumptions and risks | C, review | Independent reviewer | None (paper only) |
| 045 | Four concept assessments for INTERN-02, same content | C, review | Independent reviewer | None (paper only) |
| 046 | Four concept assessments for INTERN-03, same content | C, review | Independent reviewer | None (paper only) |
| 047 | CP2 review record with criteria CP2-01 to CP2-09 and all 12 concepts | Review | Owner and independent reviewer | None |
| 048 | CP3 review record with criteria CP3-01 to CP3-11 and all 12 concepts | C, review | Owner and independent reviewer | None |
| 049 | CP4 review record with criteria CP4-01 to CP4-12, hard gates HG-01 to HG-04 and outstanding owner decisions | Review | Owner and independent reviewer | None |
| 050 | Design, actuator and cost comparison records with scorecards that show NOT SCORED criteria and a weight sensitivity check | C, review | Independent reviewer | None |
| 051 | Recommendation document naming candidates and evidence limits; no approval claimed | Review | Owner | Owner decision |
| 052 | Owner decision record on any CAD or BOM follow-up | Review | Owner | Owner decision; any CAD or BOM work needs a registered, owner-cleared task (D-255) |

### 4.6 Rev6 corrective engineering (tasks 053 and 054, PLANNING_ONLY)

| Task | Deliverable | Evidence type | Reviewer | Gate |
|---|---|---|---|---|
| 053 | Corrected CAD source, STEP, STL, previews, configurations, registers and specifications for the four assemblies, with a disposition for each assigned finding | S, C, review (Sim only if used, and labelled) | Dinesh for the pull request (D-244); qualified independent mechanical reviewer, not yet named | Activation conditions below; D-249 activity limits |
| 054 | Native schematic, corrected board, matching netlist, pinout, footprints and documents, with a disposition for each assigned finding | S, C, review | Dinesh for the pull request (D-244); qualified independent electrical reviewer, not yet named | Activation conditions below; D-249 activity limits |
| 055 | The package at its repository paths with provenance and validation records, open findings listed | S, review | Dinesh for the pull request; independent reviewer, not yet named | None; merging records evidence and accepts no design |

**Objective.**
- 053: make the CAD, joint registers and specifications of the four assemblies agree with each other and with recorded design decisions, so each assigned finding can be closed on evidence.
- 054: produce a board design whose schematic, netlist, pinout and layout agree and which has no unexplained rule violation, so each assigned finding can be closed on evidence.

**Findings assigned.** All 33 Rev6 findings have one task. The issues hold the "Done when" line for each.

| Task | Findings | Count |
|---|---|---|
| 053 | REV6-A-01, A-02, N-01 to N-06 (#97); REV6-Q-01 to Q-06, I-04 (#98); REV6-I-05, I-06, V-03 (#100); REV6-V-02, V-04 (#96) | 20 |
| 054 | REV6-B-01 to B-07, N-07, N-08, I-01, I-03 (#99); REV6-I-02 (#100); REV6-V-01 (#96) | 13 |

The leg-name edit in the CIB-16 load schedule belongs to finding REV6-Q-01 (053) but is committed under 054.

**Out of scope for both.** Quotes, procurement, spending, manufacturing drawings or release, Gerbers for manufacture, fabrication, PCB manufacture, prototype build, assembly, installation, hardware connection, energization, physical or loaded testing, deployment, design freeze and architecture selection. Selection studies commit to no supplier or part.

**Dependencies outside this register.**
- Both: the preliminary Rev6 package that the corrections apply to. The owner named its reference commit under condition 3; pull request #95 itself is not merged by that.
- 053: the owner's decisions in #100 on robot front, joint signs, wrist motion and the DA-04 arm layout. REV6-V-02 (baseline CAD rebuild) comes before the models change. Final checks on REV6-Q-03 need the actuator envelopes from REV6-I-06.
- 054: REV6-V-01 (repeat of the design-rule check with an official KiCad package) comes before the board changes. Connector data, 5V limits and loads from REV6-I-02 are needed for REV6-B-05, B-06 and the 5V trunk width in B-02. The leg names come from 053.

**Activation conditions.** All must hold before work on either task starts:
1. This register change is merged after owner review of the definitions and criteria AC-053-01 to AC-054-08.
2. kritva-program pins the merged `planning/TASKS.md` in its planning inventory, with both IDs as PLANNING_ONLY. Section 7 of the merged proposal treats the IDs as registered only after this step.
3. Pull request #95 is merged, or the owner names another baseline commit.
4. The qualified independent reviewer for the task is named, or the owner records that work may start with the role open. Section 6 of the merged proposal lists this review among the conditions for starting. In every case a Critical or High finding stays Fixed, not Verified, until that reviewer, who did not make the correction, records the check.
5. The owner gives the instruction to start, recorded in issue #96 or in a changelog entry.

**Owner exception to condition 4 (2026-12-31).** Work on ROB-MECH-053 and ROB-MECH-054 may start while the independent mechanical and electrical reviewer roles are open.

| Field | Value |
|---|---|
| Decided by | Dinesh (owner), in chat, 2026-12-31: "Record exception", answering a question that asked for the independent mechanical and electrical reviewers or an exception |
| Scope | Condition 4 only, for ROB-MECH-053 (mechanical reviewer) and ROB-MECH-054 (electrical reviewer) |
| Still required | Both roles stay open and still have to be filled. The person who makes a correction does not verify it. A Critical or High finding stays Fixed, not Verified, until a qualified independent reviewer records the check. No criterion is waived, AC-053-07 and AC-054-08 included, and neither task is COMPLETE without the reviews its criteria and the table above require |
| Not covered | Conditions 3 and 5, the merge or acceptance of pull request #95, and every activity that D-244 and D-249 leave unauthorized |
| Rationale | Not stated by the owner |
| Expiry or review condition | Not stated by the owner |

**Activation record (2026-12-31).** All five conditions are met, and both tasks have started.

| Condition | How it is met |
|---|---|
| 1 | Pull request #101, merged by the owner as `caa1996cd33d80fa0082951db66323262299002a` |
| 2 | kritva-program pull request #353, merged as `10eadb667c70c9ed138d731e5ffe62bade99b56a`; both IDs are PLANNING_ONLY |
| 3 | The owner names `b5428f58c01bf71f08e3549790ac47fbe9d33349`, the head of pull request #95, as the technical reference for the corrections. It is a reference point only. It does not merge, accept, validate or approve pull request #95, and it is not an approved design baseline |
| 4 | The owner exception above, pull request #102, merged as `51c2d4b4084fe25098ef81dc9bc48952b9fa44b9` |
| 5 | Dinesh (owner), in chat, 2026-12-31: "Yes, start both", confirming the [direction on issue #96](https://github.com/KritvaOS/kritva-mechanical/issues/96#issuecomment-8242205881) as the go-ahead. That direction starts both tasks once condition 2 is met |

The same direction sets these limits. Work is digital and analytical engineering within D-244 and D-249. Both reviewer roles stay open. A Critical or High finding is Fixed and awaiting independent review, and is not marked Verified or Closed, until a qualified independent reviewer who did not make the correction records the check. Nothing in section 4.6 listed as out of scope is authorized, and V2-M6 stays on HOLD.

**Why these are not duplicates.**

| Existing task | Difference |
|---|---|
| 044 | Paper feasibility assessments of the same four concepts, with no CAD. 053 corrects digital models |
| 018 | Reserves space for wiring and service access and says it is not the electrical design. 054 corrects a board design |
| 020 | CAD skeleton of the selected ROB-M1 architecture. No architecture is selected |
| 022 to 026 | ROB-A0 detailed design after ROB-M1 closes. 053 and 054 correct preliminary concept data and release nothing |

**Scope note for the owner.** [MILESTONE.md](MILESTONE.md) section 2 lists electronics as out of scope for this repository, and the README says it does not absorb electrical design. D-244 and the merged proposal place the KMECH-CIB-16 correction here. Task 054 is limited to that board and changes neither statement.

### 4.7 Open-source mechanical workflow methodology (task 056, PLANNING_ONLY)

| Task | Deliverable | Evidence type | Reviewer | Gate |
|---|---|---|---|---|
| 056 | `methodology/` with the proposal, pinned toolchain, model manifest (pinned commits, SHA-256, licence evidence), setup, fetch, run and validate scripts, structural and modal cases, regression baselines and tolerances, and a methodology report with a validation matrix | S, C, Sim (labelled), review | Dinesh for the pull request; independent reproduction by a person other than the author | Owner authorization below; D-255 activity limits |

**Objective.** Show that mechanical CAD inspection and analysis can be done with open-source tools in a scripted, version-controlled and reproducible way, and leave a workflow later Kritva tasks can reuse.

**In scope.** Third-party open models fetched at pinned commits and not redistributed; CAD import, inspection and STEP round trip; Gmsh meshing; CalculiX static and modal analysis; closed-form verification cases; regression baselines and tolerances; reproduction on a clean machine; one controlled tool-version upgrade comparison.

**Out of scope.** Kritva robot geometry, design values drawn from the third-party results, material or load values presented as measured, redistribution of model files, manufacturing drawings or release, procurement, spending, fabrication, prototype build, assembly, hardware connection, energization, physical or loaded testing, deployment and design freeze. Changes to the `make` gates or CI workflows are governance changes and need a separate owner decision.

**Owner authorization (2027-01-02).**

| Field | Value |
|---|---|
| Decided by | Dinesh (owner), in a Claude Code session, 2027-01-02: "work on #3 and locally validated the workflow and update #1", where item 1 of the review of pull request #108 was registering a task and recording approval of the third-party model study |
| Scope | Task 056 as defined above: the third-party model study in pull request #108 and its completion under criteria AC-056-01 to AC-056-07 |
| Covers retroactively | The workflow runs in pull request #108 made on 2027-01-01 before this record. This records the owner's approval of that work; it does not accept it, and no criterion is met by the registration |
| Still required | Owner review of pull request #108, the criteria in section 3.11 of [ACCEPTANCE_CRITERIA.md](ACCEPTANCE_CRITERIA.md), and kritva-program pinning the merged register before the ID is treated as registered in the program inventory |
| Not covered | Kritva robot geometry and every activity listed as out of scope above |

**Why this is not a duplicate.**

| Existing task | Difference |
|---|---|
| 053 | Corrects Kritva Rev6 CAD. 056 uses only third-party models and produces a reusable workflow, not Kritva design |

## 5. Dependencies and critical path

```text
Setup:   001 -> 005 -> 006            002 -> 003 / 004 -> 005
M0:      052 -> 007 -> 008, 009, 010 -> 011 -> 013      (012 after 008, 010)
M1:      013 -> 014 -> 015, 016, 018 ; 011 + 014 -> 017 ; 014 -> 019 ; 017 + 019 -> 020 -> 021
M2:      021 -> 022 -> 023, 024, 026 ; 009 + 022 -> 025 -> 027
M3:      027 -> 028 -> 029, 030 -> 031 -> 032 -> 033
M4:      033 -> 034 -> 035 -> 036, 037 -> 038
M5:      038 -> 039 -> 040 -> 041 -> 042
Study:   043 -> 044, 045, 046 -> 047 -> 048 -> 049, 050 -> 051 -> 052 -> 007   (study is paper only)
Rev6:    043 -> 055 (original package) ; 001 -> 053, 054   (PLANNING_ONLY; 053 and 054 started 2026-12-31, section 4.6)
```

The critical path runs through the feasibility study (043 to 052), then 007 to 011 to 013. It is document and calculation work only. Setup tasks 001 to 006 run in parallel and are needed before any of this progress can be reported to kritva-program.

External dependencies, owned elsewhere: actuator data and interface agreement (actuator repositories, supply to 010, 011, 017, 037), program registration (kritva-program, tasks 001 and 006), and owner decisions on fabrication and physical-test authority and reviewer roles.

## 6. Task record format

A task here is a row. When a task needs more than a row, its detail goes into `tasks/ROB-MECH-NNN/TASK.md` and `ACCEPTANCE_CRITERIA.md` beside it, created only when the task is approved to start; no empty folders or placeholder tasks. A task record carries these fields:

| Field | Meaning |
|---|---|
| id | The stable task ID |
| title | One line outcome |
| workstream | The registered program workstream: `ROB_MECH` (D-249) |
| milestone | ROB-M0 to ROB-M5, or B3 for setup |
| status | The four columns in section 2 |
| owner | A named person, or UNASSIGNED |
| dependencies | Task IDs |
| acceptance criteria | The `AC-NNN-nn` IDs |
| verification | Sanity and regression tests that apply, and review requirements |
| evidence | Immutable references: commit SHAs and CI run IDs, never branch names |
| implementation commit | The 40-character SHA, once committed |
| review status | Review result and the commit reviewed |

This is a description of the fields, not a second database. The generator reads this register and the per-task files; nothing is maintained twice.

## 7. Reporting to kritva-program

The repository and workstream are registered (D-249), and the status source is registered in kritva-program pull request #364, merge `061c7b132e32251d660090a29e0db593e4b1fce5`. Under D-256 the program shows these reports as information only: no weight, approval, accepted progress, credit or gate effect. The status schema has no PLANNING_ONLY value, so a generated report would not show that 053 and 054 carry no credit; the program planning inventory carries that label.

`status/status.json` reports the facts of each task in the program schema 2.0: implementation state, source commit, timestamps and evidence references. Hardware version and milestone association is carried in the approved task mapping or baseline metadata, not in unrecognised status fields. Program credit follows the program's rule: approved baseline task, passing evidence, recorded review, evidence commit and passing CI where applicable. A reported completion is not accepted progress.

## 8. Changes to this register

Add a task by taking the next unused number and giving it a milestone, dependencies, deliverable, evidence type and reviewer before work begins. Cancel a task by marking it CANCELLED with a reason. Record every change in [CHANGELOG.md](CHANGELOG.md). Do not alter the task list silently, and do not change a task's meaning after it has been accepted.
