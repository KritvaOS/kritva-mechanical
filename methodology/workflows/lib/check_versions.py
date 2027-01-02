#!/usr/bin/env python3
"""Compare installed tool versions with toolchain/tool_versions.yaml. Exit 1 on mismatch."""
import subprocess, sys, yaml
import importlib.metadata as md

cfg = yaml.safe_load(open(sys.argv[1]))
bad = 0
def check(name, got, want):
    global bad
    ok = got == want
    print(("ok   " if ok else "FAIL ") + f"{name}: installed {got}, pinned {want}")
    bad += not ok
for pkg, dist in (("gmsh", "gmsh"), ("cadquery", "cadquery"), ("meshio", "meshio"), ("numpy", "numpy")):
    want = cfg["python_tools"][pkg]["version"]
    try:
        check(pkg, md.version(dist), want)
    except md.PackageNotFoundError:
        check(pkg, "NOT INSTALLED", want)
try:
    out = subprocess.run(["ccx", "-v"], capture_output=True, text=True).stdout.split()
    got = out[-1] if out else "NOT INSTALLED"
except FileNotFoundError:
    got = "NOT INSTALLED"
check("calculix ccx", got, cfg["system_tools"]["calculix_ccx"]["version"])
sys.exit(1 if bad else 0)
