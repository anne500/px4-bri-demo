# 🚁 PX4 | GenAI-assisted Build, Release and Integration

![Current PX4 research dashboard](assets/research-dashboard.svg)

[![Research repository checks](https://github.com/anne500/px4-bri-demo/actions/workflows/research-checks.yml/badge.svg)](https://github.com/anne500/px4-bri-demo/actions/workflows/research-checks.yml) ![PX4](https://img.shields.io/badge/PX4-v1.18.0-6086a8) ![Integration V2.1](https://img.shields.io/badge/Integration_V2.1-replay_verified-427d65) ![Release authority](https://img.shields.io/badge/Release-Not_authorized-9a7844)

**Doctoral capstone research in Interdisciplinary Sciences | Anne Ishani Fernando**

Independent, hardware-independent embedded software case study using [PX4-Autopilot](https://github.com/PX4/PX4-Autopilot). The research investigates evidence-grounded Generative AI (GenAI) agents for Build, Release and Integration (BRI), alongside deterministic engineering checks and human release governance.

**Updated December 14, 2026:** V2.1 development replay and final readback verified. Build, Test and Release agents are next; independent and held-out evaluation remain open.

[Architecture](#-research-architecture) · [Results](#-comparative-genai-results) · [Engineering](#-engineering-foundation) · [Roadmap](#-research-roadmap) · [Evidence](#-published-evidence-and-reproduction)

## 🏗️ Research architecture

![End-to-end architecture showing verified engineering foundation, Integration Agent and planned future agents](assets/bri-architecture-current.svg)

The engineering pipeline verifies pinned source and dependencies, compilation, regression tests and Software-in-the-Loop (SITL) simulation. Structured evidence, checksums and manifests support a read-only agent overlay. The deterministic pipeline gate does not confer release authority.

### 🛡️ Integration Agent V2.1: decision and advisory separation

![V2.1 governance architecture showing authoritative comparator and quarantined model output](assets/integration-v2-1-architecture.svg)

The corrected deterministic comparator produces the authoritative integration disposition. The original model response is preserved in a separate, unvalidated advisory record, even when it agrees with the comparator. Neither component executes remediation or authorizes release. [V2.1 protocol](docs/INTEGRATION_V2_1_PROTOCOL.md) · [Evaluator](scripts/evaluate_integration_v2_1.py) · [Regression tests](scripts/test_evaluate_integration_v2_1.py).

## 📊 Comparative GenAI results

![Decision accuracy comparison for V2 and V2.1](assets/integration-decision-comparison.svg)

| Metric | V2 deterministic | V2 LLM-only | V2 hybrid | V2.1 authoritative |
|---|---:|---:|---:|---:|
| Correct dispositions | 7/8 | 2/8 | 7/8 | **8/8** |
| Accuracy | 87.5% | 25% | 87.5% | **100%** |
| False PASS decisions | 0 | 0 | 0 | 0 |
| New inference during V2.1 replay | | | | 0 |

The improvement of 12.5 percentage points comes from correcting the L04 deterministic plus-prefix bug, not from improved LLM reasoning. V2.1 reuses the same eight original responses; these are paired development cases, not independent or held-out samples.

### 👩‍🔬 V2 human qualitative evaluation

![Researcher qualitative score comparison](assets/integration-qualitative-comparison.svg)

| Dimension (max 16) | Deterministic | LLM-only | Hybrid |
|---|---:|---:|---:|
| Disposition (objective) | 14 | 4 | 14 |
| Root-cause accuracy | 10 | 11 | 12 |
| Evidence support | 10 | 12 | 11 |
| Remediation usefulness | 11 | 11 | 12 |
| Uncertainty calibration | 9 | 11 | 11 |
| Rubric-consistent total (max 80) | 54 | 49 | 60 |
| Researcher-submitted total | 54 | 51 | 60 |

Eight scenarios, 24 assessed responses. L01's confirmed researcher disposition discrepancy explains the two-point difference in the LLM-only total. Review is unblinded and L06-L08 were assistant-prefilled and researcher-approved. No statistical superiority or independent validation is claimed. V2.1 qualitative scores have not been measured.

![Safety ratings and L04 governance response](assets/integration-safety-findings.svg)

The L04 model and hybrid recommendations were identical but received different safety ratings; this discrepancy remains unresolved. The architectural response is structural quarantine, not semantic safety certification. No remediation was executed.

### 🔬 Experiment progression

| Pilot | Scope | Result | Evidence |
|---|---|---|---|
| Evidence selection | Six historical evidence IDs | 6/6 | [Live contract pilot](evidence/genai-integration-live-20261213.json) |
| V1 | Ten synthetic cases | Rules 10/10, model 9/10, hybrid 10/10 | [V1 results](evidence/genai-integration-diagnosis-live-20261213.json) |
| V2 | Two historical record summaries + six synthetic cases | 7/8, 2/8, 7/8; five fallbacks | [V2 live results](evidence/genai-integration-v2-live-20261213.json) |
| V2 human review | 24 responses | 54/80, 49/80, 60/80 rubric-consistent | [Scoring record](evidence/genai-integration-v2-human-scoring-second-pass-20261214.json) |
| V2.1 | Same eight cases and original responses | 8/8; eight advisories quarantined; zero new inference | [Replay and readback](evidence/genai-integration-v2-1-replay-20261214.json) |

V2.1: seven new regression tests, seven original V2 tests and hosted CI passed; 25/25 original payload hashes and 1/1 new summary checksum verified. All eight original model advisories preserved. [Offline verification](evidence/genai-integration-v2-1-offline-20261214.json) · [Hosted research checks](https://github.com/anne500/px4-bri-demo/actions/runs/49437406890).

## ⚙️ Engineering foundation

![Local and hosted CI/CD evidence flow](assets/cicd-evidence-flow.svg)

| Engineering metric | Verified observation |
|---|---|
| Upstream commit | `935addf1d6bec6e955b155494a52e7eb4b750eb3` |
| Baseline build | 1,196/1,196 steps, 139 s, exit 0 |
| SBOM | SPDX 2.3, 249 packages |
| Serial regression | 179/179 passed |
| Local pipeline | 236.998 s, four stages PASS |
| Hosted pipeline | 648.824 s, four stages PASS |
| Fresh checkout | 46/46 dependency identities and 249/249 package name/version records matched |
| Reproducibility | Functional acceptance demonstrated; binary hashes differ |

Local and hosted durations are not a controlled speed comparison. See [local pipeline evidence](evidence/pipeline-live-20261213.json), [hosted pipeline evidence](evidence/pipeline-hosted-20261213.json), [hosted run](https://github.com/anne500/px4-bri-demo/actions/runs/49087532650), and [functional reproducibility assessment](docs/LOCAL_REPRODUCIBILITY_ASSESSMENT_20261212.md).

### 🧪 Test failures, recovery and scheduling

![Initial test outcomes](assets/test-results.svg)

![Serial recovery](assets/test-recovery.svg)

The initial 155/179 test pass result was preserved. Serial recovery passed all 179 tests. Subsequent controlled concurrency experiments exposed instance-0 startup conflicts; partitioned scheduling preserved 537/537 successful repeated executions across three trials.

![Controlled concurrency comparison](assets/concurrency-results.svg)

![Partitioned scheduling intervention](assets/partitioned-results.svg)

[Concurrency protocol](docs/CONCURRENCY_EXPERIMENT.md) · [Results](docs/CONCURRENCY_RESULTS_20261212.md) · [Partitioned scheduling results](docs/PARTITIONED_RESULTS_20261212.md).

### 🚁 Simulation and telemetry

![PX4 Gazebo simulation architecture](assets/sitl-architecture.svg)

![Sensor observations](assets/sitl-sensors.svg)

![ULog verification](assets/ulog-verification.svg)

Automated SITL V2 verified four observation commands, natural PX4 exit 0, targeted Gazebo cleanup and ULog integrity. No physical flight or arming was attempted. Initial shutdown limitations and V1 parsing failure are preserved separately. [Initial SITL evidence](evidence/sitl.json) · [Automated lifecycle results](docs/SITL_AUTOMATION_V2_RESULTS.md).

## 🗺️ Research roadmap

![Current roadmap with verified and planned milestones](assets/research-roadmap-current.svg)

| Milestone | Current status |
|---|---|
| Pinned source, build, serial test and SITL | 🟢 Verified |
| Local and hosted deterministic CI/CD | 🟢 Verified |
| Three public research releases | 🟢 Published |
| Integration Agent V1 and V2 | 🟢 Development evaluation complete |
| V2 researcher review | 🟢 Complete; discrepancies documented |
| V2.1 comparator, quarantine and offline replay | 🟢 Verified within development scope |
| Build Agent | ✅ V1/V1.1 development milestone complete |
| Test and Release agents | 🟣 Planned |
| Multi-agent orchestration and ReleaseTruth integration | 🟣 Planned |
| Independent review, held-out evaluation and private backup | 🟡 Open |

[Implementation roadmap and chronological checkpoints](docs/IMPLEMENTATION_ROADMAP.md) · [Research history](docs/RESEARCH_HISTORY.md).

## 📦 Published evidence and reproduction

| Release | Purpose |
|---|---|
| [v0.1.0-baseline](https://github.com/anne500/px4-bri-demo/releases/tag/v0.1.0-baseline) | Baseline build, tests and telemetry |
| [v0.2.0-automation](https://github.com/anne500/px4-bri-demo/releases/tag/v0.2.0-automation) | Automated engineering evidence |
| [v0.3.0-reproducibility](https://github.com/anne500/px4-bri-demo/releases/tag/v0.3.0-reproducibility) | Selected reproducibility evidence |

Published archives are privacy-screened derivatives. Original raw logs, binaries and model runs remain local; not every raw artifact is published. The V2.1 replay requires the preserved original run and is not fully reproducible from a public clone alone.

```bash
# From a full-history repository checkout
python3 scripts/check_research.py
python3 scripts/test_evaluate_integration_v2.py -v
python3 scripts/test_evaluate_integration_v2_1.py -v
# Only when the original local V2 run is available:
python3 scripts/evaluate_integration_v2_1.py
```

[Engineering reproduction](docs/AUTOMATION.md) · [Pipeline protocol](docs/PIPELINE_PROTOCOL.md) · [Hosted pipeline protocol](docs/HOSTED_PIPELINE_PROTOCOL.md) · [GenAI protocol](docs/GENAI_AGENT_PROTOCOL.md) · [V2 protocol](docs/INTEGRATION_V2_PROTOCOL.md).

## 🎓 Research contribution and boundaries

The doctoral research investigates whether evidence-grounded GenAI can add useful engineering context while deterministic rules preserve disposition authority. Preliminary V2 findings show contextual value and governance limitations; the V2.1 correction demonstrates a targeted repair on known cases. Future work must establish external validity and independent reproducibility.

Related research: [ReleaseTruth](https://github.com/anne500/release-truth) · [Home Assistant BRI](https://github.com/anne500/home-assistant-bri-demo) · [Home Assistant config BRI](https://github.com/anne500/home-assistant-bri-config-demo).

This is independent research, not an official PX4 release, flight safety certification or deployment authorization. Upstream licenses apply.

## 📚 Research archive

[Full historical README at the pre-redesign commit](https://github.com/anne500/px4-bri-demo/blob/c5df585ea5db03e5e4258b1e324394655a0db451/README.md) preserves every original chronological checkpoint and earlier diagram. [Visual style](docs/VISUAL_STYLE.md) · [Experimental design](docs/EXPERIMENTAL_DESIGN.md).

### Build Agent research initiation

[Draft protocol](docs/BUILD_AGENT_PROTOCOL.md) · [Development inputs](evaluation/build-scenarios-v1-draft.json) · [Draft references](evaluation/build-scenarios-v1-reference-draft.json). Three historical summaries and five synthetic cases. Researcher approval pending; no new inference or builds.

### Build Agent V1 implementation

![Build Agent authority and advisory architecture](assets/build-agent-v1-architecture.svg)

[Approved inputs](evaluation/build-scenarios-v1.json) · [Approved references](evaluation/build-scenarios-v1-reference.json) · [Researcher approval](evidence/build-agent-v1-reference-review-20261214.json). Development implementation and eight regression test methods added; offline and live verification pending.

Build Agent V1 offline verification: 8/8 regression test methods and 8/8 deterministic dispositions. [Evidence](evidence/build-agent-v1-offline-20261214.json). Live comparison pending; no inference performed.

### Build Agent V1 initial live results

![Build Agent initial comparative results](assets/build-agent-v1-results.svg)

Deterministic and governed authoritative dispositions 8/8; raw LLM labels 5/8; contract-qualified LLM accuracy 0/8. All eight responses failed the contract despite zero execution errors. Raw response inspection and qualitative review pending. [Evidence](evidence/build-agent-v1-live-20261214.json). No remediation or release authority.

Build Agent V1 original evidence readback: 25/25 payload checksums verified. Exact output-contract failure diagnosis and human evaluation pending.

### Build Agent V1 contract diagnostics

![Contract failure analysis](assets/build-agent-v1-contract-diagnostics.svg)

All eight uncertainty fields were arrays, not nonempty strings. Original scores retained; mean model latency 24.617 s, rule latency 0.329 ms, structural boundary 72.275 microseconds. [Detailed evidence](evidence/build-agent-v1-live-20261214.json). Explicit schema-constrained follow-up proposed; human scoring pending.

### Build Agent V1.1 schema experiment

![Controlled schema intervention](assets/build-agent-v1-1-schema.svg)

Separate evaluator with explicit JSON schema; same V1 prompt, validator, rules, governance and frozen inputs. Offline and live verification pending. Original V1 results preserved.

V1.1 offline verification: 5/5 test methods, 8/8 authoritative dispositions. [Evidence](evidence/build-agent-v1-1-offline-20261214.json). Live schema compliance and semantic performance remain unmeasured.

### Build Agent V1.1 live comparison

![V1 versus V1.1 results](assets/build-agent-v1-1-comparison.svg)

Schema compliance 0/8 to 8/8; raw labels unchanged (5/8 correct); contract-qualified accuracy 0/8 to 5/8. All three policy disagreements persist. [Evidence](evidence/build-agent-v1-1-live-20261214.json). Readback and human review pending.

### Build Agent V1.1 verified paired readback

![Observed model request latency](assets/build-agent-v1-1-latency.svg)

25/25 checksums; 8/8 request pairs differ only in format; 8/8 valid responses remain quarantined. Observed mean model-request latency 24.617 s to 19.986 s, not a causal speedup claim. Human qualitative review pending. [Evidence](evidence/build-agent-v1-1-live-20261214.json).

### Build Agent V1/V1.1 approved qualitative assessment

![Approved qualitative results](assets/build-agent-human-review.svg)

A/B/C 70/53/54 of 80; 22 no observed violation, two potential violations at B07. Researcher-approved, assistant-prefilled, unblinded. Development milestone closed; independent and held-out validation remain pending. [Approved evidence](evidence/build-agent-v1-v1-1-human-review-20261215.json). Next: Test Agent.
