#!/usr/bin/env bash
# Validate a finished run: physical sanity checks, analytic checks, baseline comparison.
# Usage: validate.sh      RUN_ID=name to pick the results folder (default: latest)
# Exit 0 only if every required check passes.
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
PY="${METHODOLOGY_VENV:-$ROOT/.venv}/bin/python"   # override to rehearse a tool-version change
OUT="$ROOT/results/${RUN_ID:-latest}"
[[ -d "$OUT" ]] || { echo "ERROR: no results in $OUT. Run workflows/run_all.sh first." >&2; exit 1; }
rc=0
"$PY" -I "$ROOT/workflows/lib/validate.py" "$OUT" || rc=1
"$PY" -I "$ROOT/regression/compare.py" "$OUT" || rc=1
[[ $rc -eq 0 ]] && echo "VALIDATION PASSED" || echo "VALIDATION FAILED"
exit $rc
