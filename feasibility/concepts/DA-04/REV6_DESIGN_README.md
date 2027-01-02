# DA-04 Rev6 Design Files

> **Preliminary, unvalidated Rev6 baseline.** Not approved for fabrication or any physical activity. Open findings are in `verification/REV6/DEFECT_REGISTER.md`.

This folder contains the parametric assembly and its supporting design records.

## Quick start

1. Install CadQuery 2.8.x in a compatible Python environment.
2. Open and run `REV6_DESIGN/model.py` to regenerate the assembly. The current exported files are versioned in this folder.
3. Open the STEP file in FreeCAD, Fusion, SolidWorks, Creo or another STEP-capable CAD tool. Use the STL only for fast mesh review.
4. Review the generated envelope and all assumptions in `REV6_DESIGN_SPEC.md` before editing dimensions.

## Key results

- Static STEP bounds: X=574.0, Y=1320.0, Z=1200.0 mm.
- Joint ranges, materials, fits, actuator products, load ratings and manufacturing definitions remain unresolved.
- This static assembly is not kinematically constrained and does not contain motion/collision validation.

See the concept directory for the joint-frame, mechanical-interface, harness, channel-map and verification records.
