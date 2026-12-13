#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
PIN="935addf1d6bec6e955b155494a52e7eb4b750eb3"
PX4_DIR="$(realpath -m "${PX4_DIR:-$ROOT/PX4-Autopilot}")"
export PATH="$HOME/.local/bin:$PATH"
export CCACHE_DISABLE=1
require_source() {
  [[ "$(git -C "$PX4_DIR" rev-parse HEAD)" == "$PIN" ]] || { echo "Wrong PX4 commit" >&2; return 1; }
  [[ -z "$(git -C "$PX4_DIR" status --porcelain --untracked-files=normal)" ]] || { echo "Source tree not clean" >&2; return 1; }
  local status
  status="$(git -C "$PX4_DIR" submodule status --recursive)"
  if grep -qE '^[-+U]' <<< "$status"; then echo "Submodule mismatch" >&2; return 1; fi
}
new_run() {
  mkdir -p "$ROOT/runs"
  RUN="$(mktemp -d "$ROOT/runs/$1-$(date -u +%Y%m%dT%H%M%SZ)-XXXXXX")"
  git -C "$PX4_DIR" rev-parse HEAD > "$RUN/source-commit.txt"
  git -C "$PX4_DIR" submodule status --recursive > "$RUN/submodules.txt"
  printf '%s\n' "$RUN"
}
record() {
  local label="$1"; shift
  local start end rc
  start="$(date +%s)"
  set +e
  "$@" 2>&1 | tee "$RUN/$label.log"
  local -a codes=("${PIPESTATUS[@]}")
  set -e
  rc="${codes[0]}"
  [[ "${codes[1]}" == 0 ]] || rc="${codes[1]}"
  end="$(date +%s)"
  printf 'exit_code=%s\nwall_seconds=%s\n' "$rc" "$((end-start))" > "$RUN/$label.metrics"
  return "$rc"
}

# Install only for new runs migrated to the shared finalizer.
enable_evidence_finalization() {
  EVIDENCE_KIND="$1"
  trap 'rc=$?; trap - EXIT; set +e; python3 "$ROOT/scripts/finalize_evidence.py" "$RUN" "$EVIDENCE_KIND" "$rc"; final_rc=$?; if (( rc != 0 )); then exit "$rc"; fi; exit "$final_rc"' EXIT
}
