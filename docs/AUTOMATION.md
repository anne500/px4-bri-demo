# Conventional BRI automation | December 12, 2026

The scripts reconstruct the observed December 11 commands. They are new implementation, not historical artifacts. Hosted structural CI passed on commit 5addbf1 ([run](https://github.com/anne500/px4-bri-demo/actions/runs/48999789051)); source verification and incremental no-op build passed on December 12; both automated test stages subsequently passed 179/179; dependency installation remains unverified. See [regression verification](AUTOMATION_TEST_VERIFICATION_20261212.md). See [verification](AUTOMATION_VERIFICATION_20261212.md).

Use the existing clean pinned checkout to avoid another multi-gigabyte clone. Set PX4_DIR to its absolute path, then run:

```bash
bash scripts/setup_environment.sh
bash scripts/build_baseline.sh
bash scripts/run_tests.sh
```

Use setup_environment.sh --install-deps only when dependencies need installation; it runs upstream setup and may change the system. Fresh checkout is needed for cold-build measurements. The existing checkout may reuse build artifacts even with compiler cache disabled.

Each execution writes a unique ignored runs/ directory. Initial test output is preserved before serial regression. Default test concurrency is 1, unlike the original failed run; TEST_PARALLEL=4 is an explicit experimental variation, not a reproduction claim. Inspect logs before publishing. No automatic remediation, flight, simulation or release is performed. The source pin is enforced by scripts instead of introducing a duplicate submodule checkout. Full CI and agent integration remain pending.
