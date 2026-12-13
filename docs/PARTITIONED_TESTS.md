# Partitioned test scheduling intervention

After the December 12 concurrency experiment, test a conservative two-stage scheduler. All tests named sitl-*, posix_* or dyn are serialized; other tests execute with requested CTest parallelism 4. This is a name-based candidate partition, not proof of resource independence. Run three repetitions. Each repetition must cover the same 179 distinct test names exactly once, with no skipped tests and zero exits. Preserve all failed results. Compare summed shell wall counters with original shell counters, not CTest durations; no speedup claim until timing comparability is established. Sequential groups do not overlap. No upstream edits, lock deletion or automatic process killing except timeout of the launched test command. Do not run competing PX4 jobs. The original experiment remains unchanged.

Run: bash scripts/run_partitioned_tests.sh with PX4_DIR set to the existing checkout.

Status: implementation committed; execution pending. Original concurrency evidence integrity: 35/35 checks passed locally, plus earlier 21/21. Supplied JUnit-derived summary confirms 90 distinct failed test executions bearing the exact already-running signature (12+15+16+14+14+19). Other signature counts remain transcript-derived. Raw files not independently retrieved or publicly released.

Execution verified: [results](PARTITIONED_RESULTS_20261212.md). All three repetitions passed. Original protocol retained.
