#!/usr/bin/env bash
# Create the Python environment and verify all tool versions. Fetching models is a
# separate step (fetch_models.sh). Usage: setup.sh [--install-system]
#   --install-system  apt-get install the system packages (needs root, Ubuntu/Debian)
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
VENV="$ROOT/.venv"

if [[ "${1:-}" == "--install-system" ]]; then
  [[ $EUID -eq 0 ]] || { echo "ERROR: --install-system needs root (run with sudo)." >&2; exit 1; }
  apt-get update -qq
  apt-get install -y calculix-ccx libglu1-mesa libxrender1 libxcursor1 libxft2 libxinerama1 libfontconfig1
fi

command -v python3 >/dev/null || { echo "ERROR: python3 not found. Install Python 3.11 or newer." >&2; exit 1; }
python3 -c 'import sys; sys.exit(0 if sys.version_info >= (3, 11) else 1)' \
  || { echo "ERROR: Python 3.11+ required, found $(python3 -V)." >&2; exit 1; }
[[ -d "$VENV" ]] || python3 -m venv "$VENV"
"$VENV/bin/pip" install -q --timeout 120 --retries 10 -r "$ROOT/toolchain/requirements.txt"

if ! command -v ccx >/dev/null; then
  echo "ERROR: CalculiX 'ccx' not found. Manual step: sudo apt-get install calculix-ccx (or rerun with --install-system as root)." >&2
  exit 1
fi
"$VENV/bin/python" -I "$ROOT/workflows/lib/check_versions.py" "$ROOT/toolchain/tool_versions.yaml" \
  || { echo "ERROR: tool versions differ from toolchain/tool_versions.yaml. See README section 6 for upgrades." >&2; exit 1; }
echo "setup OK (platform: $(uname -sm), python: $("$VENV/bin/python" -V))"
