#!/usr/bin/env bash
source "$(dirname "${BASH_SOURCE[0]}")/common.sh"
require_source
exec 9>"$ROOT/runs-concurrency.lock"
flock -n 9 || { echo "Experiment already active" >&2; exit 1; }
new_run partitioned
cd "$PX4_DIR"
testdir=build/px4_sitl_test
ctest --test-dir "$testdir" -E antlr4_tests_NOT_BUILT --show-only=json-v1 > "$RUN/inventory.json"
# Conservative partition: serialize all SITL, POSIX and dyn tests, not just observed failures.
shared='^(sitl-|posix_|dyn$)'
printf 'trial,group,exit_code\n' > "$RUN/trials.csv"
for trial in 01 02 03; do
  for group in parallel serial; do
    if pgrep -x px4 >/dev/null || pgrep -f '^gz sim( |$)' >/dev/null; then
      echo "Active runtime detected; stopping without killing it" >&2
      exit 1
    fi
    label="trial-$trial-$group"
    if [[ "$group" == parallel ]]; then
      args=(-E "antlr4_tests_NOT_BUILT|$shared" -j4)
    else
      args=(-R "$shared" -E antlr4_tests_NOT_BUILT -j1)
    fi
    rc=0
    record "$label" timeout --signal=TERM --kill-after=30s 600s ctest --test-dir "$testdir" "${args[@]}" --output-on-failure --output-junit "$RUN/$label.xml" || rc=$?
    printf '%s,%s,%s\n' "$trial" "$group" "$rc" >> "$RUN/trials.csv"
    [[ "$rc" == 0 || "$rc" == 8 ]] || exit "$rc"
    test -s "$RUN/$label.xml"
  done
done
python3 "$ROOT/scripts/analyze_partitioned.py" "$RUN"
