# Rev6 Design Package — Validation Status

> **Historical record.** These are the author's own checks from 25 December 2026, before submission. They were followed by the 28 December 2026 validation, in which KiCad DRC was run and the CIB-16 board failed. For the current status, see `DEFECT_REGISTER.md`. The board remains NOT FOR FABRICATION, POWER-UP OR CONNECTION. The package manifest and apply helper named below were removed when the files moved to their repository paths. See `BASELINE_PROVENANCE.md`.

## CAD export checks — PASS

All four parametric CadQuery models were executed and their STEP exports re-imported. The imported shapes report valid solids. Bounding-box values and solid/part counts are in `CAD_EXPORT_VALIDATION.csv`.

| Concept | STEP X × Y × Z bounds (mm) | Solids/parts |
|---|---:|---:|
| DA-01 | 300 × 910 × 400 | 44 |
| QR-02 | 520 × 480 × 476.5 | 78 |
| DA-04 | 574 × 1,320 × 1,200 | 65 |
| QR-04 | 620 × 520 × 819.5 | 75 |

The bounds describe the generated static assemblies only. They are not conformance results, load ratings or source-model measurements from the Rev3 deck.

## PCB file checks — PARTIAL PASS

- KiCad board S-expression parentheses are balanced.
- The XML netlist parses successfully.
- The `.kicad_pro` JSON parses successfully.
- All 16 channel maps enumerate six signal pins each.
- Footprint library files are included.
- `kicad-cli` was not available in the build environment. ERC, DRC, unconnected-net reports, fabrication outputs/Gerbers and CAM checks are NOT RUN.

## Electrical calculation check — PASS (fail-closed behaviour)

The power-budget calculator compiles. When executed against the unpopulated load schedule, it exits with code 2 and reports missing values rather than producing an aggregate rating. No current, fuse, wire, connector, BMS, battery or thermal rating is asserted.

## Not performed

No hardware assembly, energization, bench test, motor test, thermal test, EMC/ESD test, isolation test, safety validation or physical testing was performed.

## Package integrity checks

- Repository file inventory: 85 files, 29,788,521 bytes, SHA-256 recorded in package-root `MANIFEST.json`.
- Relative Markdown links: PASS (0 unresolved).
- CSV and JSON parsing: PASS (0 errors).
- Apply helper: PASS; copied 85 files into an isolated temporary Git repository.
- Required CAD/PCB deliverables: PASS (0 missing).
