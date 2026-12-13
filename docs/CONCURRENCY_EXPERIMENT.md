# Controlled concurrency protocol | December 12, 2026

Hypothesis: simultaneous tests may compete for PX4 instance 0. Use the existing pinned source and existing test binaries; no rebuilding, source edits or runtime lock deletion. Same 179-test inventory and exclusion filter. Three trials per requested concurrency 1, 2, 4, in counterbalanced order 1,2,4 / 4,1,2 / 2,4,1, followed by one serial recovery. This controls order partially, not all carryover. Record exact test names, JUnit, exit codes, wall counters and conflict signatures. CTest exit 8 is retained as a failed trial, not silently retried. Unexpected exits or active processes stop the sequence. The script lock only coordinates invocations of this script. Do not run other PX4/Gazebo jobs simultaneously. Requested concurrency is not measured actual overlap. Timing discrepancy remains unresolved.

Preflight (researcher transcript): 5/5 build and 16/16 test evidence checks passed; the initial CTest copy includes earlier records dated December 11. Source pinned and clean, no matching processes observed, 179 tests, 6.7 GiB available RAM, 45 GiB physical Windows disk available. Raw evidence and manifests remain local. No new concurrency results yet.

Run from research checkout:

    export PX4_DIR="$HOME/doctoral-research/px4/PX4-Autopilot"
    bash scripts/run_concurrency_experiment.sh

The ignored runs directory contains raw evidence; review before publication. Full hosted experiment not yet verified.

Execution completed December 12. See [results](CONCURRENCY_RESULTS_20261212.md). Preflight text above is retained as the original protocol checkpoint.
