# KMECH CIB-16 — KiCad Preliminary PCB Project

> **NOT FOR FABRICATION, POWER-UP OR CONNECTION.** Preliminary, unvalidated Rev6 baseline. The board fails DRC and has open Critical findings; see the Rev6 defect register in `verification/REV6/DEFECT_REGISTER.md`.

Files: `KMECH-CIB-16.kicad_pro`, `KMECH-CIB-16.kicad_pcb`, `KMECH-CIB-16.net`, `Kritva_Interfaces.pretty/`, schematic block SVG, board preview SVG, pinout and electrical design basis.

This is a **passive driver signal breakout**, not a motor power distribution board, controller, EtherCAT PHY, safety circuit or manufacturing release. Motor power remains off-board. Current ratings, protocol, connector mating parts, signal levels and EMC requirements are not fixed.

Open the `.kicad_pro` in the approved KiCad version; add the local footprint library `Kritva_Interfaces.pretty`; compare the board with the `.net` import; then run schematic/board checks and DRC. The netlist is supplied for board connectivity review. The schematic block diagram is supplied as editable SVG because KiCad CLI/libraries are not present in this build environment; no native Eeschema validation is claimed.
