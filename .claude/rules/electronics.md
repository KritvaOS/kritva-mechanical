# Embedded Electronics and KiCad Boundary

Apply these rules only to explicitly assigned embedded/electronics work in this repository.

## Ownership and scope

- KiCad is the tool for assigned schematic and PCB artefacts. Mechanical CAD tools remain the source for robot structure and mechanical interfaces.
- Do not assume this repository owns general electrical power, compute, sensing, firmware, or actuator-embedded design. Check the task and owning repository before editing.
- Keep board-level work limited to the explicitly assigned board and task scope. Do not silently expand it into system wiring, firmware, power architecture, or other boards.
- Record interface inputs from their owning repository with exact revision, units, maturity, and approval status.

## KiCad workflow

- Preserve native KiCad project, schematic, PCB, library, and configuration sources as appropriate; do not rely only on screenshots or exported fabrication files.
- Record KiCad version and project settings used for ERC/DRC.
- Run ERC and DRC where the required source files and design inputs exist. Report missing schematic, library, constraints, or configuration as blocked rather than passing.
- Review net names, connectivity, clearances, footprints, pin mapping, power flags, board outline, mounting holes, connector orientation, and mechanical keep-outs as applicable.
- A DRC/ERC result is a design-rule result, not proof of electrical safety, correct function, or manufacturability.
- Do not suppress errors, alter design rules, or add exceptions solely to obtain a green report. Explain every justified exception and obtain required review.

## Hardware safety

- Never order or manufacture a PCB, release Gerbers/drill files, procure components, connect a board, apply power, energise, or perform physical testing without separate written owner authorisation and applicable qualified reviews.
- Preserve required warnings such as `NOT FOR FABRICATION, POWER-UP OR CONNECTION` where specified by the current task or owner decision.
- Treat any short, power-rail fault, unsafe connector/pinout, or unresolved Critical/High electrical finding as an open blocker. Do not recommend power-up.
- Do not mark electrical findings Verified based solely on edits or self-generated ERC/DRC output. Apply the repository's independent-review and acceptance requirements.
