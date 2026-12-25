# Proposal for Owner Record — Limited Preliminary CAD and Electrical Design Scope

**Date prepared:** 2026-12-25  
**Decision authority:** Dinesh / programme owner  
**Existing decision:** kritva-program D-003, Mechanical work on HOLD  
**Status:** PROPOSAL ONLY — not an accepted programme decision until the owner records it in `KritvaOS/kritva-program`.

## Proposed limited authorization

The owner has stated in chat on 2026-12-25 that the owner authorizes creation of the Rev6 concept CAD and electrical design package. To make that authorization auditable against D-003, record a limited stage that authorizes the following in `KritvaOS/kritva-mechanical`:

1. Preliminary parametric static CAD assemblies and neutral STEP exports for DA-01, QR-02, DA-04 and QR-04.
2. CAD source, part/interface/joint-frame registers, assembly packaging, digital interface documentation, and software-only geometry validation.
3. Preliminary electrical architecture, connector/pinout definition, passive signal-interface PCB capture/layout and associated netlist/board files.
4. Paper electrical load, power-tree and harness calculations/documentation using controlled owner/vendor source data, with unknown data left explicitly TBD.
5. Non-energized software checks of CAD exports and PCB/netlist files.

## Explicit exclusions retained under D-003

This proposed authorization does not itself authorize:

- Actuator, battery, BMS, driver, sensor or component procurement/commitment.
- Final product BOM, supplier quotations, external commitments or spending.
- Fabrication, PCB manufacture, assembly, soldering, integration or hardware modification.
- Energizing the PCB or connecting it to live robot/actuator hardware.
- Prototype construction, physical testing, loaded testing or customer demonstrations.
- Structural, thermal, EMC, safety or compliance pass claims without the required independent evidence and reviews.
- Design freeze, production release or manufacturing release.

Any further lift requires a separate owner decision with its own scope and exclusions.

## Conditions of the proposed stage

- The four generated models remain concept-level and not for manufacture until owner and independent mechanical review is recorded.
- The CIB-16 board remains a passive signal carrier; motor-bus current is external to the board. The signal protocol, voltage levels, source/sink current and connector parts must be reconciled to controller/driver data sheets.
- E-stop/STO must be an independent risk-assessed hardware function; the board's monitor connector is not a safety circuit.
- No task is marked COMPLETE or ACCEPTED merely because an artifact is committed or merged.
- Existing unknowns, target discrepancies and failed/not-run verification items remain visible.

## Suggested programme decision row (draft wording)

> D-003 is amended only for a preliminary digital design stage covering parametric concept CAD and STEP export for DA-01, QR-02, DA-04 and QR-04, plus preliminary electrical architecture and passive signal-interface PCB design in kritva-mechanical. This scope permits non-energized digital design and software-only file checks. All D-003 restrictions on procurement, quotes, spending, fabrication, assembly, physical testing, prototype, design freeze and production release remain active. Actuator/battery/driver/connector selections and live hardware connections are not authorized by this amendment. The scope is limited to the named concepts and repositories; any extension requires another owner decision.

**Owner action:** Review, edit and commit the final decision text in `kritva-program` before treating this proposal as the durable programme gate record. This proposal does not edit or supersede D-003.
