# 🚁 PX4 BRI Demo

![PX4 research overview](assets/overview.svg)

![PX4](https://img.shields.io/badge/PX4-v1.18.0-6086a8) ![Build](https://img.shields.io/badge/Local_build-PASS-427d65) ![Research](https://img.shields.io/badge/Research-in_progress-9a7844)

Doctoral capstone research in Generative AI-assisted Build, Release and Integration (BRI) engineering. This independent research repository uses [PX4-Autopilot](https://github.com/PX4/PX4-Autopilot) as an embedded software case study, with no physical flight controller required.

## 📊 Verified local baseline

![Baseline metrics](assets/metrics.svg)

| Metric | Observed value |
|---|---|
| Date | 2026-12-11 |
| Build target | `px4_sitl_default` |
| Upstream commit | `935addf1d6bec6e955b155494a52e7eb4b750eb3` |
| Duration | 139 seconds |
| Build steps | 1,196 / 1,196 |
| Exit code | 0 |
| Requested jobs | 4 |
| Compiler cache | Disabled |
| SBOM | SPDX 2.3, 249 packages |
| Executable size | 56 MiB (rounded) |
| SBOM size | 157 KiB (rounded) |

Single local execution, not a comparative benchmark. See [baseline protocol](docs/BASELINE.md), [verification report](docs/VERIFICATION_20261211.md) and [machine-readable metrics](evidence/baseline.json).

## 🧪 Baseline test execution #1

![Test outcomes](assets/test-results.svg)

155 of 179 tests passed (86.59%); 24 failed (13.41%). CTest reported 27.44 seconds of test execution time. The initial test gate was **FAIL**. All 24 failures reported the same instance-0 startup conflict. A successful compilation does not override failed tests.

See [test verification](docs/TEST_BASELINE_20261211.md).

## ✅ Serial regression recovery

![Recovery comparison](assets/test-recovery.svg)

All 179 tests passed in 88.64 seconds with serial CTest execution and the original exclusion filter. All 24 original failed test names recovered. No upstream source changes were made. The immediate startup conflict is identified; concurrency as the underlying cause remains a hypothesis. See [diagnosis and recovery](docs/TEST_RECOVERY_20261211.md).

## 🏗️ Architecture

![Architecture](assets/architecture.svg)

## 🛡️ Research contribution

Upstream PX4 provides its build system, simulation and SBOM generation. Our proposed contribution is evidence collection, grounded GenAI analysis, evaluation and deterministic release governance. No GenAI performance improvements have yet been measured on PX4.

## 🗺️ Roadmap

![Roadmap](assets/roadmap.svg)

| Milestone | Status |
|---|---|
| Environment and source integration | ✅ Verified |
| Compilation and artifact hash capture | ✅ Verified |
| Upstream tests | ✅ 179/179 passed in serial regression; initial failure preserved |
| Simulation | 🟡 Pending evidence |
| GitHub CI | ⬜ Planned |
| Agent overlay and policy evaluation | ⬜ Planned |

## 📚 Documentation

- [Reproduction protocol](docs/BASELINE.md)
- [Verification and limitations](docs/VERIFICATION_20261211.md)
- [Experimental design](docs/EXPERIMENTAL_DESIGN.md)
- [Visual style](docs/VISUAL_STYLE.md)

## 🙏 Acknowledgment

PX4 and Gazebo are upstream projects. Their respective licenses apply. This is independent research, not an official PX4 release or flight safety certification. Related research: [ReleaseTruth](https://github.com/anne500/release-truth).

Raw logs and original SBOM remain local pending review and publication. No production deployment or physical flight is authorized by this demonstration.
