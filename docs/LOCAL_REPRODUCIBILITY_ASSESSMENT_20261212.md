# Local functional reproducibility assessment

December 12, 2026 (Pacific time). Pinned PX4 revision 935addf1d6bec6e955b155494a52e7eb4b750eb3.

| Experiment | Result | Evidence checksums |
|---|---|---:|
| V1 clean build | False rejection before compilation; descriptive Git labels differed | 11 |
| V2 clean build | 1196/1196 build steps, 134 s, exit 0 | 19 |
| Fresh regression | 179/179 initial and 179/179 regression, both exit 0 | 12 |
| Fresh default SITL | 4/4 observations, natural PX4 exit 0, targeted Gazebo SIGTERM, zero residual processes | 5 |

All 47 checksums passed in the final researcher terminal transcript. Both original and fresh executable and SBOM hashes passed readback after simulation. Both source trees reported the pinned revision and clean status. No matching simulator processes remained. Structural checks passed for 16 JSON records and 12 SVG files before this documentation update.

The SITL manifest was generated retrospectively; the telemetry fingerprint was independently compared with the previously reported controller output. Regression manifest was also generated retrospectively. These checks establish current file integrity relative to recorded hashes, not continuous custody.

## Scope and limitations

Same-machine fresh compilation and repeatability of selected regression and disarmed simulation observations are demonstrated. Both SBOMs have 249 matching name/version records and parsed top-level content differs only in creationInfo. Binary and raw SBOM hashes differ. No independent environment replication, universal behavioral equivalence, flight readiness, or GenAI effectiveness has been established. The 358 executions repeat the selected 179-case suite; the unbuilt ANTLR placeholder is excluded. The two individual clean-build timing observations do not establish a speed improvement.

## Next

Implement shared fail-closed evidence finalization with offline tests before CI/CD pipeline execution. Preserve historical manifests and failed runs. Package the new clean-build records separately from existing published releases, after privacy review. Then evaluate GenAI agents against the deterministic baseline.

Source: researcher-supplied terminal outputs, not direct access to local experimental files.
