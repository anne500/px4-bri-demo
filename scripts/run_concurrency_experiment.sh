#!/usr/bin/env bash
source "$(dirname "${BASH_SOURCE[0]}")/common.sh"
require_source
test -d "$PX4_DIR/build/px4_sitl_test"
# Never launch two suites concurrently; only CTest controls parallelism.
exec 9>"$ROOT/runs-concurrency.lock"
flock -n 9 || { echo "Another experiment holds the lock" >&2; exit 1; }
new_run concurrency
cd "$PX4_DIR"
ctest --test-dir build/px4_sitl_test -E antlr4_tests_NOT_BUILT --show-only=json-v1 > "$RUN/inventory.json"
python3 - "$RUN/inventory.json" <<'PY'
import json,sys
assert len(json.load(open(sys.argv[1]))["tests"]) == 179, "Unexpected inventory"
PY
# Counterbalanced order, followed by serial recovery. No source edits or lock deletion.
printf 'trial,parallelism,exit_code\n' > "$RUN/trials.csv"
for spec in 01:1 02:2 03:4 04:4 05:1 06:2 07:2 08:4 09:1 10:1; do
  trial="${spec%:*}"
  jobs="${spec#*:}"
  label="trial-$trial-j$jobs"
  echo "===== $label ====="
  # Fail closed if a previous test left a matching active executable.
  if pgrep -x px4 >/dev/null || pgrep -f '^gz sim( |$)' >/dev/null; then
    echo "Active PX4/Gazebo process detected; stopping without killing it" >&2
    exit 1
  fi
  rc=0
  record "$label" timeout --signal=TERM --kill-after=30s 600s ctest --test-dir build/px4_sitl_test -E antlr4_tests_NOT_BUILT -j"$jobs" --output-on-failure --output-junit "$RUN/$label.xml" || rc=$?
  printf '%s,%s,%s\n' "$trial" "$jobs" "$rc" >> "$RUN/trials.csv"
  if [[ "$rc" != 0 && "$rc" != 8 ]]; then
    echo "Unexpected exit $rc; stopping experiment" >&2; exit "$rc"
  fi
  test -s "$RUN/$label.xml" || exit 1
done
python3 "$ROOT/scripts/analyze_concurrency.py" "$RUN"
