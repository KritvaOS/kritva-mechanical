# Amar Rev6 — Parametric CAD, PCB and Electrical Design Package

This PR-ready package provides preliminary static concept assemblies for DA-01, QR-02, DA-04 and QR-04; per-concept mechanical/electrical interface registers; and a shared 16-channel passive controller-to-driver signal carrier (KMECH-CIB-16).

## Included files

- `repo/feasibility/concepts/<ID>/REV6_DESIGN/`: editable CadQuery source, STEP assembly, STL review mesh, preview image, model config and part register.
- `repo/feasibility/concepts/<ID>/REV6_*`: joint frame, mechanical interface, harness/connector, electrical integration, channel mapping and verification records.
- `repo/engineering/electrical/KMECH-CIB-16/`: KiCad PCB/project, XML netlist, local footprints, board preview, pinout, board BOM, power tree, electrical load schedule, wiring architecture and power-budget tool.
- `repo/tools/rev6/`: CAD build helper and dependency list.
- `repo/verification/REV6/`: re-import/geometry validation and status report.
- `governance/`: draft D-003 scope amendment and task registration proposal for Owner action in authoritative records.
- `PR_UPDATE_BODY.md`: suggested PR body.
- `MANIFEST.json`: SHA-256 inventory of repository-targeted files.

## Apply the repository files

```bash
unzip Amar_Rev6_Design_Package.zip
./Amar_Rev6_Design_Package/apply_rev6_package.sh /path/to/kritva-mechanical
```

The script copies only the `repo/` subtree to its intended repository paths. Governance proposals stay in the package root because they belong in `kritva-program` / task-register review, not in the mechanical implementation tree. Review `git status`, `git diff --check` and the full diff before committing on a feature branch.

## Rebuild CAD

```bash
python -m pip install -r tools/rev6/requirements.txt
python tools/rev6/build_all_cad.py
```

Each concept source can also be run individually. CadQuery 2.8.x regenerates STEP and STL exports. STEP files were re-imported and solid-validity/bounds checked; see `repo/verification/REV6/`.

## Electrical package boundaries

KMECH-CIB-16 is a passive 16-channel low-voltage signal carrier. Motor DC bus current remains on a separate external power distribution network. Generic `CMD_P/CMD_N` labels do not select a fieldbus PHY. The current logical SVG is not a rule-checkable native KiCad schematic. KiCad CLI was unavailable: ERC/DRC, Gerbers, CAM/DFM and current/thermal checks have NOT RUN. Review `KMECH-CIB-16_ELECTRICAL_SPEC.md` before interpreting the board.

## Key design findings

| Concept | Generated STEP bounds (X × Y × Z, mm) | Finding |
|---|---:|---|
| DA-01 | 300 × 910 × 400 | Lateral full-span is 210 mm above 700 mm concept target. |
| QR-02 | 520 × 480 × 476.5 | Plan envelope matches printed leg-extension target; no full-robot Z target. |
| DA-04 | 574 × 1,320 × 1,200 | Lateral full-span is 120 mm above 1,200 mm concept target. |
| QR-04 | 620 × 520 × 819.5 | Plan envelope matches printed target; no vertical target. |

These are software measurements of this static generated geometry, not original native model readings or conformance verdicts. All assumptions and unresolved interfaces remain in the concept design specifications.

## Owner and programme records

Owner direction to develop the designs was stated in chat on 2026-12-25. The package does not silently edit the authoritative programme D-003 decision or assign/accept tasks. `governance/` contains draft owner proposals to reconcile D-003 scope and register matching CAD/electrical tasks. Keep procurement, fabrication, live hardware, physical tests and production release separate unless additionally authorized in authoritative records.
