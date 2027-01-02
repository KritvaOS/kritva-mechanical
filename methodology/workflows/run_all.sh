#!/usr/bin/env bash
# Run every stage: model fetch, CAD inspection, static and modal FEA, manifest.
# Usage: run_all.sh [--skip-fetch]      RUN_ID=name to choose the results folder (default: latest)
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
PY="${METHODOLOGY_VENV:-$ROOT/.venv}/bin/python"   # override to rehearse a tool-version change
[[ -x "$PY" ]] || { echo "ERROR: run workflows/setup.sh first." >&2; exit 1; }
OUT="$ROOT/results/${RUN_ID:-latest}"
rm -rf "$OUT"; mkdir -p "$OUT/cad" "$OUT/structural"
[[ "${1:-}" == "--skip-fetch" ]] || bash "$ROOT/workflows/fetch_models.sh"
C="$ROOT/models/cache"
echo "== CAD inspection"
"$PY" -I "$ROOT/cad/scripts/inspect_step.py" "$C/SO-ARM100/STEP/SO101/Upper_arm_SO101.step" "$OUT/cad/so101_upper_arm.json" --roundtrip >/dev/null
"$PY" -I "$ROOT/cad/scripts/inspect_step.py" "$C/ODRI/mechanics/foot_contact_switch_v1/step_files/lower_leg_structure_base.STEP" "$OUT/cad/odri_lower_leg.json" --roundtrip >/dev/null
"$PY" -I "$ROOT/cad/scripts/inspect_step.py" "$C/ODRI/mechanics/biped_6dof_v1/cad_files/STEP/biped_6dof_v1.STEP" "$OUT/cad/odri_biped_assembly.json" --roundtrip >/dev/null
echo "== Structural and modal cases"
for c in beam_validation beam_modal_validation so101_upper_arm so101_upper_arm_modal odri_lower_leg; do
  echo "-- $c"
  "$PY" -I "$ROOT/simulation/structural/scripts/run_case.py" "$ROOT/simulation/structural/cases/$c.yaml" "$OUT/structural/$c"
done
"$PY" -I - "$ROOT" "$OUT" <<'PYEOF'
import hashlib, json, subprocess, sys, datetime, glob, os
root, out = sys.argv[1:3]
def sha(p): return hashlib.sha256(open(p, "rb").read()).hexdigest()
commit = subprocess.run(["git", "-C", root, "rev-parse", "HEAD"], capture_output=True, text=True).stdout.strip()
json.dump({"created_utc": datetime.datetime.now(datetime.timezone.utc).isoformat(),
           "repo_commit": commit,
           "input_hashes": {os.path.relpath(p, root): sha(p) for p in sorted(glob.glob(root + "/simulation/structural/cases/*.yaml"))
                            + [root + "/models/model_sources.yaml", root + "/toolchain/tool_versions.yaml", root + "/toolchain/requirements.txt"]}},
          open(out + "/run_manifest.json", "w"), indent=2)
PYEOF
echo "run_all OK -> $OUT"
