#!/usr/bin/env bash
source "$(dirname "${BASH_SOURCE[0]}")/common.sh"
require_source
new_run tests
enable_evidence_finalization tests
cd "$PX4_DIR"
# Preserve initial test invocation even if it fails; never overwrite failure evidence.
initial=0
record initial env CTEST_PARALLEL_LEVEL="${TEST_PARALLEL:-1}" make -j"${JOBS:-4}" tests || initial=$?
printf 'initial_exit_code=%s\n' "$initial" > "$RUN/outcome.txt"
if [[ -d build/px4_sitl_test/Testing ]]; then
  cp -a build/px4_sitl_test/Testing "$RUN/initial-ctest"
fi
record regression ctest --test-dir build/px4_sitl_test -E antlr4_tests_NOT_BUILT -j1 --output-on-failure --output-junit "$RUN/regression.xml"
python3 - "$RUN/regression.xml" <<'PY'
import sys, xml.etree.ElementTree as ET
cases = ET.parse(sys.argv[1]).getroot().findall(".//testcase")
bad = [c for c in cases if any(c.find(t) is not None for t in ("failure","error","skipped"))]
if len(cases) != 179 or bad:
    raise SystemExit(f"Expected 179 passing tests, found {len(cases)} cases, {len(bad)} unsuccessful")
print("179/179 regression cases passed")
PY

# A passing diagnostic regression must not erase an initial invocation failure.
exit "$initial"
