#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd "$(dirname "$0")" && pwd)"
REPO="${1:-.}"
if [[ ! -d "$REPO/.git" ]]; then echo "Usage: $0 /path/to/kritva-mechanical-clone" >&2; exit 2; fi
cp -a "$ROOT/repo/." "$REPO/"
echo "Rev6 files copied. Inspect git status, run repository checks, then commit on a new branch."
