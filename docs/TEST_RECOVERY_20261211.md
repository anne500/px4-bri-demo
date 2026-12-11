# 🔍 PX4 test diagnosis and recovery | 2026-12-11

Source: supplied local terminal transcripts and extracted CTest XML output. Upstream commit: `935addf1d6bec6e955b155494a52e7eb4b750eb3`.

| Run | Passed / total | CTest seconds | Exit |
|---|---:|---:|---:|
| Initial make tests | 155/179 | 27.44 | 2 (make) |
| Single serial retry | 1/1 | 0.29 | 0 |
| Selected serial retry | 24/24 | 33.99 | 0 |
| Complete serial regression | 179/179 | 88.64 | 0 |

All 24 original failures emitted `INFO [px4] PX4 server already running for instance 0` and process exit value 255. Inspection after the initial run found no active PX4 processes or reported sockets, but runtime lock and socket filesystem entries remained. No manual deletion, dependency change or source edit was needed. Serial retry succeeded. Actual concurrency and the underlying instance ownership mechanism remain unverified.

The numeric retry omitted the original exclusion filter, shifting test IDs by one. It covered 23 original failures plus sitl-dataman, omitting posix_wqueue_test. Full regression restored the original exclusion and verified all 24 original names. Select by name rather than positional ID.

```bash
ctest --test-dir build/px4_sitl_test -E antlr4_tests_NOT_BUILT -j1 --output-on-failure --output-junit regression.xml
```

## Original failed names, all passed in full regression

- sitl-file2
- sitl-float
- sitl-hrt
- sitl-int
- sitl-IntrusiveQueue
- sitl-IntrusiveSortedList
- sitl-List
- sitl-mathlib
- sitl-matrix
- sitl-param
- sitl-parameters
- sitl-perf
- sitl-search_min
- sitl-sleep
- sitl-versioning
- sitl-controllib_test
- sitl-lightware_laser_test
- sitl-rc_tests
- sitl-uorb_tests
- sitl-imu_filtering
- dyn
- posix_hrt_test
- posix_cdev_test
- posix_wqueue_test

## Provenance and limitations

Original XML reported SHA-256: `0895e71f08c36ef60357fbfb534c79ebfe9f2f377dd38f175dc7bb88ca30c23e`.

Extracted failure analysis reported SHA-256: `64a8865e2b15105734e55f1e79d7aac6c47ba71be200ef2d60cb4593d887753c`.

Raw XML, logs and JUnit evidence remain local. Regression CTest reports 88.64 s while shell wall counter reports 86 s; retain both and investigate clock discrepancy before performance benchmarking. Source tree reported clean. No automated GenAI evaluation, Gazebo runtime demonstration, CI validation, or release authorization is established. The observed recovery is not proof of causal isolation or flight safety.
