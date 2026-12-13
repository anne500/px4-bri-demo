# Controlled concurrency results | December 12, 2026

Run: `concurrency-20261213T004508Z-fGv2lJ` (UTC date December 13). Implementation: `f78b31d986938f906f161ed2ee1e151c161dd8cc`.

All ten trials completed, with 1,685/1,790 successful executions, 105 failed and zero skipped. Final serial recovery passed 179/179. All six parallel suites failed; all four serial suites passed.

| Trial | Requested jobs | Passed | Failed | CTest seconds | Shell seconds | Exit |
|---|---:|---:|---:|---:|---:|---:|
| 1 | 1 | 179 | 0 | 97.54 | 98 | 0 |
| 2 | 2 | 165 | 14 | 45.53 | 46 | 8 |
| 3 | 4 | 160 | 19 | 26.70 | 26 | 8 |
| 4 | 4 | 159 | 20 | 26.55 | 27 | 8 |
| 5 | 1 | 179 | 0 | 105.93 | 106 | 0 |
| 6 | 2 | 163 | 16 | 44.17 | 44 | 8 |
| 7 | 2 | 164 | 15 | 43.87 | 44 | 8 |
| 8 | 4 | 158 | 21 | 26.51 | 27 | 8 |
| 9 | 1 | 179 | 0 | 100.82 | 101 | 0 |
| 10 | 1 | 179 | 0 | 99.54 | 99 | 0 |

![Concurrency pass rates](../assets/concurrency-results.svg)

The three experimental blocks (excluding final recovery) yielded 537/537, 492/537 and 477/537 passes for jobs 1, 2 and 4. Mean CTest duration was 101.43, 44.52 and 26.59 seconds respectively. Faster failing runs are not successful speedups.

Transcript signature counts: 90 instance-0 already-running messages, 8 lock acquisition errors, 34 socket connection-refused messages and 2 symlink creation errors. Counts are message occurrences, not independent failures. Shared instance and runtime resource contention is strongly supported; exact ownership and causal mechanisms still require instrumentation. No upstream changes or lock deletion. Test order changed under CTest scheduling; same binary identity was not independently hashed before and after these trials. Single environment and three repetitions per group limit generalization.

See [structured per-trial evidence](../evidence/concurrency-20261212.json), including failed names. Derived from the researcher-supplied transcript; original JUnit, logs, inventory and summary remain local pending preservation and publication review. The December 11 release is unchanged.

Next: checksum new raw evidence, inspect JUnit classification, test targeted resource serialization as a separate intervention, then simulation lifecycle automation. No GenAI efficacy or flight readiness claim.

Local checksum verification subsequently passed 35/35 files. The JUnit-derived summary confirmed all trial counts and 90 failed executions with the exact instance-0 already-running signature. Raw evidence publication remains pending.
