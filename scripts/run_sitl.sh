#!/usr/bin/env bash
set -euo pipefail
source "$(dirname "${BASH_SOURCE[0]}")/common.sh"
require_source
exec 9>"$ROOT/runs-concurrency.lock"
flock -n 9 || { echo "Another experiment holds the lock" >&2; exit 1; }
new_run sitl
enable_evidence_finalization sitl
python3 "$ROOT/scripts/sitl_lifecycle.py" "$PX4_DIR" "$RUN"
require_source
