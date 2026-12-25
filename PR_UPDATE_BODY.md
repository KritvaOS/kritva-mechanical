## Summary

Adds a Rev6 preliminary design package covering four parametric concept assemblies (DA-01, QR-02, DA-04, QR-04) and a shared 16-channel passive driver signal-interface PCB (KMECH-CIB-16).

Mechanical deliverables per concept include editable CadQuery source, STEP assembly, STL review mesh, coloured preview, model configuration, part register, detailed joint-cartridge placeholder geometry, joint-frame register, mechanical-interface register, harness/connector register, channel map, electrical integration note and verification matrix. Shared CAD build tooling and validation reports are included.

Electrical deliverables include the KiCad PCB/project, XML netlist, local footprint library, connector pinout, board BOM, PCB placement preview, logical signal schematic SVG, system wiring architecture, power-tree CSV, unpopulated electrical load schedule and fail-closed first-order power/voltage-drop calculator.

## Task / governance mapping

The existing ROB-MECH-044 task is a paper feasibility task and explicitly excludes CAD; ROB-MECH-018 covers wiring/service-access space reservations only. The package therefore includes `governance/TASK_REGISTRATION_PROPOSAL.md` with proposed task/acceptance criteria for owner registration before merge. Suggested new IDs 053/054 are proposals only and must be checked against the authoritative task register.

The owner stated authorization to develop the designs in chat on 2026-12-25. `governance/D-003_DESIGN_SCOPE_AMENDMENT_PROPOSAL.md` supplies the matching limited-scope D-003 amendment proposal. This repository PR does not change `kritva-program`, task status, baseline, gate or acceptance records.

## CAD checks

- CadQuery 2.8.x sources executed and STEP/STL assemblies generated for all four concepts.
- All four STEP files re-imported into CadQuery and report valid solids.
- Measured bounds (X forward, Y left, Z up):
  - DA-01: 300 × 910 × 400 mm (lateral span exceeds 700 mm concept target by 210 mm).
  - QR-02: 520 × 480 × 476.5 mm (plan envelope matches printed leg-extension target; vertical target not defined).
  - DA-04: 574 × 1,320 × 1,200 mm (lateral span exceeds 1,200 mm concept target by 120 mm).
  - QR-04: 620 × 520 × 819.5 mm (plan envelope matches printed target; vertical target not defined).
- Source/STEP bounds and solid counts are in `repo/verification/REV6/CAD_EXPORT_VALIDATION.csv`.

## PCB / electrical checks

- Board S-expression parentheses balanced; XML netlist and `.kicad_pro` JSON parse.
- 16 output channels and 96 signal-pin rows checked across all connector maps.
- PCB BOM and local footprint library included.
- Power-budget utility compiles and returns a non-zero `INPUT INCOMPLETE` result for blank inputs, rather than inventing an aggregate rating.
- KiCad CLI unavailable in the build environment: ERC/DRC, unconnected-item report, Gerber generation, CAM/DFM and current/thermal checks NOT RUN.

## Design maturity / limitations

The models are static parametric concept assemblies, not kinematic/motion-validated or manufacturing-ready. Joint-cartridge geometry includes motor/gearcase, bearing, output flange and shaft placeholders; their dimensions are scaled visualization assumptions, not selected component interfaces. Materials, bearing/fastener/shaft standards, tolerances, fit, load ratings, collision/swept-volume, cable sweep, mass properties, FEA, thermal, fatigue and physical validation remain open.

CIB-16 is a passive low-voltage signal carrier; motor power remains external. CMD_P/CMD_N are generic names, not a selected EtherCAT/CAN/RS-485/PWM interface. Logic current, connector ratings, wire sizes, trace/via capacity, fuses, battery/BMS/driver ratings, power sequencing, isolation, EMC and safety performance are not established. E-stop monitor is passive continuity only, not a safety function. The SVG is a logical schematic view; KiCad ERC/DRC and a native schematic capture are not supplied as verified outputs.

No procurement, fabrication, live-hardware connection, energization, prototype or physical testing is included or authorized by this package.
