"""Re-import the corrected STEP files in FreeCAD. Read-only. Run with freecadcmd.
Set REPO_ROOT and CONCEPTS (space separated) in the environment. Same checks as logs/scripts/fc_step.py."""
import os
import FreeCAD
import Part
print("FreeCAD", ".".join(FreeCAD.Version()[:3]), "OCC", Part.OCC_VERSION)
for c in os.environ["CONCEPTS"].split():
    s = Part.Shape()
    s.read(f"{os.environ['REPO_ROOT']}/feasibility/concepts/{c}/REV6_DESIGN/{c}_REV6_ASSEMBLY.step")
    b, bad = s.BoundBox, 0
    for x in s.Solids:
        try:
            x.check(True)
        except Exception:
            bad += 1
    print(c, "null", s.isNull(), "valid", s.isValid(), "solids", len(s.Solids), "solids failing BOP check", bad,
          "volume_mm3", round(sum(x.Volume for x in s.Solids), 1), "closed", all(x.isClosed() for x in s.Solids),
          "bbox", [round(v, 3) for v in (b.XMin, b.XMax, b.YMin, b.YMax, b.ZMin, b.ZMax)])
print("DONE")
