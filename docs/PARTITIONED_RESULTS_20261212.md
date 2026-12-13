# Partitioned scheduling results | December 12, 2026

Run: `partitioned-20261213T040401Z-Ax03WO` (UTC December 13). Implementation: `1f6cfe8`.

Three repetitions passed all 179 cases, totaling 537/537 executions, zero unsuccessful cases and six zero exit codes. The analyzer validated disjoint exact test-name coverage. 151 unit/functional tests ran with requested jobs=4, followed by 28 SITL/POSIX/dyn tests with jobs=1. No upstream changes were required.

| Trial | Parallel passes | Serial passes | Shell seconds | Sum of CTest seconds |
|---|---:|---:|---:|---:|
| 1 | 151/151 | 28/28 | 69 | 69.11 |
| 2 | 151/151 | 28/28 | 69 | 69.26 |
| 3 | 151/151 | 28/28 | 69 | 69.14 |

![Scheduling comparison](../assets/partitioned-results.svg)

Compared with the original three serial controls (98, 106, 101 shell seconds; mean 101.67), the new mean of 69 shell seconds is an observed 32.13% reduction (1.47x). This is descriptive, not a causal or statistically established speedup. Earlier parallel trials had 45/537 and 60/537 failures at jobs 2 and 4 respectively. Order, load and timing measurement limitations remain. The partition is name-based, not proof of resource independence. No independent reproduction or GenAI effectiveness claim.

[Structured evidence](../evidence/partitioned-20261212.json) derives from supplied transcript and JUnit-derived summary. The directory listing contains 23 raw files; checksums and public privacy review pending. December 11 release unchanged.

Next: preserve raw evidence, simulation lifecycle automation, hosted PX4 CI and agent evaluation. Use this deterministic intervention as an additional conventional comparison baseline.

Subsequent local SHA-256 verification passed 23/23 files. Cumulative December 12 evidence verification: 79/79. Original files remain local; public review pending.
