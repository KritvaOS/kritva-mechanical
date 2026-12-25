#!/usr/bin/env python3
"""Rebuild the four Rev6 parametric concept STEP/STL assemblies."""
from pathlib import Path
import importlib.util
import cadquery as cq

REPO = Path(__file__).resolve().parents[2]
CONCEPTS = REPO / "feasibility" / "concepts"
BUILDERS = {
    "DA-01": "build_da01",
    "QR-02": "build_qr02",
    "DA-04": "build_da04",
    "QR-04": "build_qr04",
}


def main() -> None:
    for concept, function in BUILDERS.items():
        model_dir = CONCEPTS / concept / "REV6_DESIGN"
        source = model_dir / "model.py"
        spec = importlib.util.spec_from_file_location(f"rev6_{concept.replace('-', '_')}", source)
        if spec is None or spec.loader is None:
            raise RuntimeError(f"Cannot load CAD source for {concept}: {source}")
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        assembly, _parts = getattr(module, function)()
        step = model_dir / f"{concept}_REV6_ASSEMBLY.step"
        stl = model_dir / f"{concept}_REV6_ASSEMBLY.stl"
        assembly.save(str(step), exportType="STEP")
        solids = [obj.obj for obj in assembly.objects.values() if obj.obj is not None]
        if not solids:
            raise RuntimeError(f"No solids generated for {concept}")
        cq.exporters.export(cq.Compound.makeCompound(solids), str(stl), exportType="STL")
        print(f"{concept}: wrote {step.name} and {stl.name}")


if __name__ == "__main__":
    main()
