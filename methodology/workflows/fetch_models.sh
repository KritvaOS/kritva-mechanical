#!/usr/bin/env bash
# Fetch the pinned third-party model revisions into models/cache/ and verify SHA-256.
# Fails closed on any mismatch. Needs network; analysis and validation do not.
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
PY="${METHODOLOGY_PYTHON:-$ROOT/.venv/bin/python}"
exec "$PY" -I "$ROOT/workflows/lib/fetch_models.py" "$ROOT/models/model_sources.yaml" "$ROOT/models/cache"
