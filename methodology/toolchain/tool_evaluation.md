# Tool evaluation (preliminary, evidence from one run on 2027-01-01)

Reference environment: Ubuntu 24.04 x86_64, Python 3.13, no GPU, no GUI. "Used" means the tool ran in `workflows/run_all.sh`. Licences are as reported by the package metadata or project pages and have not been independently reviewed.

| Tool | Used | Result | Notes |
|---|---|---|---|
| CadQuery 2.8.0 (OpenCASCADE) | yes | Imported all three STEP files, checked solids, validity, volume and bounding box, round-tripped STEP (volume change under 2e-6, 355-solid assembly kept all 355 solids). Generated the verification beam. | Pure pip install. Replaces FreeCAD for scripted inspection. It has no GUI and no assembly constraint solver, so it does not cover interactive editing or kinematics. |
| FreeCAD | no | Not evaluated. | `apt-cache policy freecad` returned no candidate in the reference environment. Options for a later phase: conda-forge, AppImage or Flatpak, each needing an allowed download host. FreeCAD remains the likely choice for GUI editing and the Assembly workbench. |
| Gmsh 5.0.0 | yes | Reads STEP through OpenCASCADE, meshed all cases, reports element quality (SICN). | pip wheel needs `libglu1-mesa` on a bare Ubuntu image. Curved second-order elements produced a non-positive Jacobian in CalculiX on the arm at h=6 mm, so the workflow sets `Mesh.SecondOrderLinear=1` (straight-sided tet10). |
| CalculiX 2.21 | yes | Static and modal solves converged on all cases. Static beam tip deflection and first bending frequency match closed-form values (see the report). | apt package. Text `.inp` decks diff cleanly in git. |
| meshio 5.3.5 | yes | Wrote `.vtu` for ParaView. | |
| ParaView | no | `.vtu` files are produced but ParaView was not run. Images are simple Matplotlib projections. | apt candidate 5.11.2 exists. |
| Elmer FEM, OpenFOAM, Project Chrono | no | Not evaluated. | No thermal or airflow case was justified yet, and no kinematics case was attempted. |

Licence notes to verify before the tool list is final: Gmsh is GPL-2+ with an exception for linking; CalculiX is GPL-2+; CadQuery is Apache-2.0; OpenCASCADE is LGPL-2.1 with an exception.
