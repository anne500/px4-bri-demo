# Clean-build feasibility pilot

Preserve the existing PX4 checkout and its two artifact hashes. Create a separate checkout from the local Git object database using --no-local, detach at the pinned source and initialize all submodules from upstream. Require a missing build directory, disable ccache, record environment and timing, build at four jobs, compare executable and SBOM hashes and counts, recheck original artifact hashes, and checksum the experiment evidence even on failure. This is a same-machine fresh compilation, not independent or bit-for-bit reproducibility. Different paths, timestamps and toolchain inputs may change hashes. Regression validation follows separately only after a successful compile. No deletion or overwrite of existing checkout. Minimum Windows free space 20 GiB is a conservative guard, not a guarantee. Network access to upstream submodules is required. Run while other PX4 jobs are idle.

`PX4_DIR=$HOME/doctoral-research/px4/PX4-Autopilot bash scripts/run_clean_build.sh $HOME/doctoral-research/px4/PX4-Autopilot-clean-20261212`

V1 stopped before compilation: 46/46 source identities matched after normalization; 11 descriptive labels differed, 11/11 evidence checksums and both baseline hashes passed. V2 canonical comparison rejects invalid states, duplicate paths, missing records and changed hashes. Explicit resume-prebuild mode creates a new evidence run, verifies prior checksums, compares prior source and baseline artifact hashes, verifies current clean source and absent build directory. No clone or submodule update in resume mode. V2 execution and regression testing pending.

Resume: `bash scripts/run_clean_build.sh "$HOME/doctoral-research/px4/PX4-Autopilot-clean-20261212" --resume-prebuild runs/clean-build-20261213T060837Z-HJAhFL`

## V2 outcome (December 12 PST)

Fresh compilation completed 1196/1196 Ninja steps, exit 0, after guarded prebuild resume. All 46 submodule identities matched and 11 prior evidence checksums passed. Both original artifact hashes remained unchanged. Both builds generated SBOMs with 249 packages; executable and SBOM hashes differ. See [V2 evidence](../evidence/clean-build-v2-20261212.json). Build duration, V2 manifest readback, package identity comparison and functional validation remain pending. Same-machine clean compilation succeeded; bit-for-bit reproduction has not been demonstrated. No causal attribution of hash differences yet.
