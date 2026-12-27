# Proposed Task Registration — Rev6 Concept CAD and Electrical Design

**Status:** Draft for Owner review; no task IDs are registered by this file.  
**Reason:** The existing INTERN-01 task ROB-MECH-044 is a paper feasibility-assessment task and its notes explicitly exclude CAD/BOM. ROB-MECH-018 covers wiring/service-access space reservation only, not detailed electrical design. The Rev6 CAD/PCB package therefore needs task scope and acceptance criteria that match the actual deliverables.

## Proposed local task A — Concept parametric CAD

**Suggested next available ID:** ROB-MECH-053 (confirm this ID against the current owner-controlled task register before use).  
**Title:** Create and review preliminary parametric concept assemblies for DA-01, QR-02, DA-04 and QR-04.

**Dependencies:** Owner-recorded limited D-003 design-scope decision; approved geometry/datum inputs; source-controlled actuator envelope data where available.  
**Evidence:** CadQuery source, STEP assembly, part register, joint-frame register, interface register, assumptions, static envelope report and review record.

**Proposed acceptance criteria:**
1. Every model regenerates from clean, pinned dependencies and exports STEP.
2. STEP is re-imported and solid validity/bounds are reported with units and coordinate convention.
3. Concept target comparisons use matching datums/poses; conflicts remain open rather than redefined by inference.
4. Joint origins/axes are traceable to owner inputs or explicitly labelled assumptions; zero/ranges are not invented.
5. Part/interface registers identify all unknown materials, fasteners, bearings, loads, tolerances, service access and cable envelopes.
6. Independent mechanical review records disposition and unresolved findings.
7. No production, fabrication, FEA, strength or safety claim is made without additional evidence.

## Proposed local task B — Passive driver-interface PCB and electrical definition

**Suggested next available ID:** ROB-MECH-054 (confirm this ID against the current owner-controlled task register; electrical ownership may instead require a separate electrical workstream).  
**Title:** Define the CIB-16 passive signal-interface PCB and concept electrical interfaces.

**Dependencies:** Owner-recorded limited D-003 design-scope decision; confirmed controller/driver interface requirements; nominated electrical design reviewer.  
**Evidence:** KiCad schematic/board source, netlist, pinout, connector BOM, PCB validation reports, electrical load schedule, power tree, harness register and safety boundary.

**Proposed acceptance criteria:**
1. Schematic and PCB describe the same source-revision-controlled nets and pinout.
2. KiCad ERC/DRC complete with no unexplained violations; all exceptions are reviewed and recorded.
3. Connector pin-1 orientation, mating parts, logic levels, protocol, current and source/sink direction are confirmed by datasheets.
4. High-current motor power is kept off the passive CIB-16 board unless separately designed and rated.
5. Power/load calculations cover continuous, peak, startup/stall, simultaneous operation and regeneration with justified duty/correlation factors.
6. Connector, trace, via, conductor, fuse, thermal, insulation, grounding and EMC ratings are verified against source data and applicable requirements.
7. Safety disable/E-stop/STO architecture is independent of the passive monitor board and reviewed by the safety owner.
8. No board fabrication, hardware connection, energization, procurement or physical test is authorized by task acceptance alone.

## Registration and governance notes

- Confirm task IDs against `planning/TASKS.md` and the programme's task registry before committing them.
- Add task rows, acceptance criteria and an append-only `planning/CHANGELOG.md` entry in a dedicated governance PR.
- Update the programme baseline/weights only through `kritva-program`; this package does not alter them.
- Do not set ROB-MECH-044, ROB-MECH-018, ROB-MECH-020 or ROB-MECH-022 to COMPLETE or ACCEPTED from this package.
