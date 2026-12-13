# Shared evidence finalization V1

New build, tests and SITL runs install an EXIT trap after run creation. The finalizer preserves execution status, checks required nonempty records on success, creates a SHA-256 manifest without overwriting existing records, and verifies exact inventory and digests. Missing required records block success. Failed runs retain available evidence. Existing manifests and historical runs are unchanged. This is a local integrity mechanism, not cryptographic authentication or immutable storage. Abrupt process termination, disk failure and concurrent mutation can prevent complete finalization. Offline fixtures test inventory integrity, not semantic validity of PX4 output. Clean-build, concurrency and partitioned scripts retain their existing finalizers until separately migrated.

Run `python3 scripts/test_finalize_evidence.py`. Runtime integration remains unverified until a new experiment is executed.

Offline V1 verification: 20/20 tests passed locally and GitHub Actions run 49079788469 succeeded for 034f39c. Added five subprocess tests of the production Bash EXIT trap. Corrected run_tests.sh to return a nonzero initial invocation status even after successful diagnostic regression. New behavioral tests and live integration pending. No previous run modified.

EXIT handler verification: all five subprocess fixture tests passed (0.250 s), all eight finalizer tests passed again (0.028 s), and hosted CI run 49079938526 succeeded at 63706fd. Live build/test/SITL wrapper integration remains pending. The fixture tests exercise the EXIT handler directly, not the initial-make-failure branch of run_tests.sh.

Live build integration: run build-20261213T070716Z-Qw5cjg returned exit 0 and automatically verified six evidence files. Target switch from px4_sitl_test to px4_sitl_default triggered incremental linking. Artifact identity comparison and independent manifest readback pending; do not assume the earlier clean-build executable is unchanged. Live test and SITL wrapper validation remain pending.

Live build readback PASS: six automatic manifest entries verified by both the shared verifier and GNU sha256sum; both current artifact hashes match the earlier fresh-build hashes and pass readback. Incremental invocation 3 s, SBOM 249 packages, no missing required files, execution and effective exit 0. Pinned source clean. This demonstrates incremental artifact preservation for this run, not independent bit-for-bit reproduction.

Live test wrapper integration: tests-20261213T070947Z-XNzYjM, initial 179/179 (CTest 88.62 s), regression 179/179 (88.41 s), 14 automatic evidence checksums, effective and wrapper exit 0. Manifest readback pending. The initial failure followed by successful regression branch remains unverified.

Additional live test execution tests-20261213T071542Z-x6a5rh: 179/179 initial (85.80 s), 179/179 regression (88.46 s), 14 automatically verified evidence records, exit 0. Unplanned repeat; preserved separately. Across both live test runs 716 repeated executions passed and 28 evidence entries were automatically verified; both manifest readbacks pending.

Both live test runs completed manifest readback: 28/28 entries verified with the Python verifier and GNU sha256sum. Initial/regression wrapper wall times 88/87 and 84/87 seconds respectively; retain separately from CTest durations. Both default artifact hashes reverified, pinned source clean, no matching simulation processes detected. Live SITL and controlled initial failure branch remain pending.

Live SITL finalization PASS: sitl-20261213T072304Z-6WBt0l, controller V2, 4/4 observations, natural PX4 exit 0, targeted Gazebo SIGTERM, no remaining processes, 6 automatically verified evidence entries, wrapper exit 0. ULog 3791887 bytes, 85 datasets (prior runs 86; difference unexplained), zero corruption/dropouts, 4162 sensor and 2082 position samples, 16.644 simulated seconds, 30.950 wall seconds. Manifest readback and dataset inventory comparison pending. All three live wrapper success paths executed successfully; controlled failure scenario remains open.

Final SITL readback PASS: 6/6 manifest entries and original telemetry fingerprint verified. Dataset inventory comparison: 85 common, previous-only actuator_controls_status_0 instance 0, no current-only datasets. Both required datasets present; cause of variation not established. All three live wrapper success paths verified, 40 automatic evidence records across four runs. Controlled initial failure fixture remains pending.

Controlled wrapper fixture implemented: copies production scripts into a temporary directory, uses synthetic Git/make/CTest executables, verifies four outcomes (success, initial failure with passing regression, regression failure, incomplete regression), and checks all nine evidence entries for each fixture. Synthetic records are temporary and excluded from live experimental totals. No production source or historical run modified. Execution pending.

Controlled wrapper fixtures PASS: 4/4, 36/36 synthetic checksums, 0.430 s, suite exit 0. All scoped live success paths and controlled failure paths verified. See [assessment](EVIDENCE_FINALIZATION_ASSESSMENT_20261212.md). Raw evidence packaging next.
