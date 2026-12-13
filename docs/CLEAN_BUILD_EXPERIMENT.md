# Clean-build feasibility pilot

Preserve the existing PX4 checkout and its two artifact hashes. Create a separate checkout from the local Git object database using --no-local, detach at the pinned source and initialize all submodules from upstream. Require a missing build directory, disable ccache, record environment and timing, build at four jobs, compare executable and SBOM hashes and counts, recheck original artifact hashes, and checksum the experiment evidence even on failure. This is a same-machine fresh compilation, not independent or bit-for-bit reproducibility. Different paths, timestamps and toolchain inputs may change hashes. Regression validation follows separately only after a successful compile. No deletion or overwrite of existing checkout. Minimum Windows free space 20 GiB is a conservative guard, not a guarantee. Network access to upstream submodules is required. Run while other PX4 jobs are idle.

`PX4_DIR=$HOME/doctoral-research/px4/PX4-Autopilot bash scripts/run_clean_build.sh $HOME/doctoral-research/px4/PX4-Autopilot-clean-20261212`

V1 stopped before compilation: 46/46 source identities matched after normalization; 11 descriptive labels differed, 11/11 evidence checksums and both baseline hashes passed. V2 canonical comparison rejects invalid states, duplicate paths, missing records and changed hashes. Explicit resume-prebuild mode creates a new evidence run, verifies prior checksums, compares prior source and baseline artifact hashes, verifies current clean source and absent build directory. No clone or submodule update in resume mode. V2 execution and regression testing pending.

Resume: `bash scripts/run_clean_build.sh "$HOME/doctoral-research/px4/PX4-Autopilot-clean-20261212" --resume-prebuild runs/clean-build-20261213T060837Z-HJAhFL`

## V2 outcome (December 12 PST)

Fresh compilation completed 1196/1196 Ninja steps, exit 0, after guarded prebuild resume. All 46 submodule identities matched and 11 prior evidence checksums passed. Both original artifact hashes remained unchanged. Both builds generated SBOMs with 249 packages; executable and SBOM hashes differ. See [V2 evidence](../evidence/clean-build-v2-20261212.json). Build duration 134 seconds; 19/19 V2 evidence checksums and 4/4 baseline/fresh artifact readbacks passed. All 249 name/version records matched, both SPDX-2.3 documents have the same namespace, and only creationInfo differs at the parsed JSON top level. Nested creationInfo comparison and executable difference diagnosis remain open. Functional validation pending. Same-machine clean compilation succeeded; bit-for-bit reproduction has not been demonstrated. No causal attribution of hash differences yet.

## Fresh-checkout regression

Run tests-20261213T063442Z-11gmfr: initial and serial regression CTest each passed 179/179 selected cases (95.57 s and 86.86 s respectively), automation exit 0. Fresh test target distinct from the default SITL binary. The excluded antlr4_tests_NOT_BUILT placeholder is outside the selected regression suite. Local evidence checksums, artifact preservation after testing and fresh default SITL lifecycle remain to be verified. [Regression evidence](../evidence/clean-build-regression-20261212.json).

Regression evidence readback: initial build-and-test invocation 430 s, regression invocation 86 s, both exit 0; 12/12 evidence checksums and 4/4 original/fresh default artifact hashes passed after tests. Fresh source remains pinned and clean. Reported checkout 9.8 GiB, test target 6.5 GiB, Windows free 35 GiB. Fresh default SITL runtime validation remains pending.

## Fresh default executable SITL

Run sitl-20261213T065355Z-NYDtAn passed controller V2, all four observation commands, natural PX4 exit 0 and acknowledged shutdown. One residual Gazebo process required targeted SIGTERM; none remained. The fresh executable SHA-256 matched the clean-build record. ULog: 3809145 bytes, 86 datasets, 0 dropouts, no corruption, 4181 sensor and 2091 position samples, 16.724 simulated seconds, 31.348 wall seconds. Local evidence readback and post-SITL artifact verification pending. See [runtime evidence](../evidence/clean-build-sitl-20261212.json). This is same-machine functional repeatability for selected observations, not flight readiness, binary reproducibility, or independent replication.

Final readback PASS: 47/47 clean-build phase evidence checksums, 4/4 original/fresh artifact hashes, original telemetry fingerprint matched. SITL manifest generated retrospectively. See [local assessment](LOCAL_REPRODUCIBILITY_ASSESSMENT_20261212.md).
