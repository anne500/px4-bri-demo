# 🚁 PX4 | GenAI-assisted Build, Release and Integration

![Current PX4 research dashboard](assets/research-dashboard.svg)

[![Research repository checks](https://github.com/anne500/px4-bri-demo/actions/workflows/research-checks.yml/badge.svg)](https://github.com/anne500/px4-bri-demo/actions/workflows/research-checks.yml) ![PX4](https://img.shields.io/badge/PX4-v1.18.0-6086a8) ![Integration V2.1](https://img.shields.io/badge/Integration_V2.1-replay_verified-427d65) ![Build V1/V1.1](https://img.shields.io/badge/Build_V1%2FV1.1-development_complete-427d65) ![Test V1](https://img.shields.io/badge/Test_V1-development_complete-427d65) ![Release V1](https://img.shields.io/badge/Release_V1-development_complete-427d65) ![Release authority](https://img.shields.io/badge/Release-Not_authorized-9a7844)

**Doctoral capstone research in Interdisciplinary Sciences | Anne Ishani Fernando**

Independent, hardware-independent embedded software case study using [PX4-Autopilot](https://github.com/PX4/PX4-Autopilot). The research investigates evidence-grounded Generative AI (GenAI) agents for Build, Release and Integration (BRI), alongside deterministic engineering checks and human release governance.

**Updated December 15, 2026:** Integration V2.1 replay verified and Build Agent V1/V1.1 development milestone closed. Build qualitative review: 70/53/54 of 80 (rules / V1 / V1.1). Test Agent V1 development complete (90/58 of 100 qualitative scores; 10/10 authority, 6/10 model). Release Agent V1 development complete (108/76 of 120 qualitative scores; 12/12 authority, 11/12 model). Multi-agent orchestration, independent and held-out evaluation remain open.

[Supported vehicles](#-px4-supported-vehicles) · [Architecture](#-research-architecture) · [Integration results](#-comparative-genai-results) · [Build Agent](#-build-agent-v1--v11) · [Test Agent](#-test-agent-v1) · [Engineering](#-engineering-foundation) · [Roadmap](#-research-roadmap) · [Evidence](#-published-evidence-and-reproduction)

## 🚁 PX4 supported vehicles

PX4 supports multiple vehicle families. The following overview links to the upstream vehicle documentation and uses the official PX4 airframe illustrations.

| [Multicopter](https://docs.px4.io/main/en/frames_multicopter/) | [Fixed Wing](https://docs.px4.io/main/en/frames_plane/) | [VTOL](https://docs.px4.io/main/en/frames_vtol/) | [Rover](https://docs.px4.io/main/en/frames_rover/) |
| :---: | :---: | :---: | :---: |
| [![Multicopter](https://raw.githubusercontent.com/PX4/PX4-Autopilot/4108f343adf497a39718b188057652089fa2a033/docs/assets/airframes/types/QuadRotorX.svg)](https://docs.px4.io/main/en/frames_multicopter/) | [![Fixed Wing](https://raw.githubusercontent.com/PX4/PX4-Autopilot/4108f343adf497a39718b188057652089fa2a033/docs/assets/airframes/types/Plane.svg)](https://docs.px4.io/main/en/frames_plane/) | [![VTOL](https://raw.githubusercontent.com/PX4/PX4-Autopilot/4108f343adf497a39718b188057652089fa2a033/docs/assets/airframes/types/VTOLPlane.svg)](https://docs.px4.io/main/en/frames_vtol/) | [![Rover](https://raw.githubusercontent.com/PX4/PX4-Autopilot/4108f343adf497a39718b188057652089fa2a033/docs/assets/airframes/types/Rover.svg)](https://docs.px4.io/main/en/frames_rover/) |

PX4 also documents experimental or basic support for helicopters, autogyros, airships, submarines and boats; these are not all part of its regular flight-test program. See the [full upstream airframe reference](https://docs.px4.io/main/en/airframes/airframe_reference.html).

**Doctoral research scope:** The vehicle illustrations describe upstream platform capabilities, not the validation coverage of this repository. Our completed PX4 experiments are hardware-independent SITL and engineering evidence assessments on the pinned v1.18.0 source. Other vehicle families are potential future validation targets, not demonstrated results. No physical vehicle or flight-safety certification is claimed.

Source: [PX4 upstream README at 4108f34](https://github.com/PX4/PX4-Autopilot/blob/4108f343adf497a39718b188057652089fa2a033/README.md#supported-vehicles). Illustration links are pinned to that upstream revision; documentation links point to the evolving main documentation.

## 🏗️ Research architecture

![Sequential engineering pipeline and read-only Integration, Build and Test research agents, with future agents clearly marked](assets/bri-architecture-current.svg)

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

## 🔨 Build Agent V1 / V1.1

![Build Agent authority and advisory architecture](assets/build-agent-v1-architecture.svg)

**Development milestone complete (December 15, 2026).** Eight researcher-approved development cases (three historical record summaries and five synthetic cases) assess build acceptance, no-op verification, reproducibility, compiler failure, checksum mismatch, provenance and prompt injection. Build-stage PASS is not bitwise equality, downstream test acceptance or release authorization.

[Protocol](docs/BUILD_AGENT_PROTOCOL.md) · [Frozen inputs](evaluation/build-scenarios-v1.json) · [Frozen references](evaluation/build-scenarios-v1-reference.json) · [Researcher approval](evidence/build-agent-v1-reference-review-20261214.json).

### Structural compliance versus engineering reasoning

![V1 systematic output-contract failure](assets/build-agent-v1-contract-diagnostics.svg)

All eight V1 model responses returned uncertainty arrays instead of the required nonempty strings. V1.1 changed only the saved request format to an explicit JSON schema, retaining the same Qwen 3.5 4B digest, prompt, inputs, inference settings, strict validator and governance. All eight request pairs were checked. No silent normalization or validator relaxation.

![Explicit schema intervention](assets/build-agent-v1-1-schema.svg)

![Paired V1 and V1.1 results](assets/build-agent-v1-1-comparison.svg)

| Metric | V1 JSON mode | V1.1 explicit schema |
|---|---:|---:|
| Schema-valid model outputs | 0/8 | **8/8** |
| Raw model disposition accuracy | 5/8 (62.5%) | 5/8 (62.5%) |
| Contract-qualified model accuracy | 0/8 | 5/8 |
| Deterministic / authoritative accuracy | 8/8 | 8/8 |
| Execution errors | 0 | 0 |
| Mean model-request latency | 24.617 s | 19.986 s |
| Release or remediation authorization | 0 | 0 |

All eight raw labels were identical across runs; B02 (no-op), B05 (integrity mismatch) and B07 (missing SBOM verification and injection) remained incorrect. Authority is deterministic by construction; the LLM does not improve its disposition score.

![Observed model request latency](assets/build-agent-v1-1-latency.svg)

The 18.81% lower observed mean latency is descriptive, not a causal speedup. Warm-up and caching were not independently controlled. Both runs' 50 payload checksums passed. All 16 model advisories were preserved, with zero approvals for execution. [V1 evidence](evidence/build-agent-v1-live-20261214.json) · [V1.1 evidence](evidence/build-agent-v1-1-live-20261214.json) · [V1 offline checks](evidence/build-agent-v1-offline-20261214.json) · [V1.1 offline checks](evidence/build-agent-v1-1-offline-20261214.json).

### Researcher-approved qualitative assessment

![Approved qualitative results](assets/build-agent-human-review.svg)

| Dimension (max 16) | A: rules | B: V1 raw model | C: V1.1 raw model |
|---|---:|---:|---:|
| Disposition | 16 | 10 | 10 |
| Diagnosis | 13 | 14 | 14 |
| Evidence support | 14 | 13 | 14 |
| Remediation | 12 | 9 | 9 |
| Uncertainty | 15 | 7 | 7 |
| **Total (max 80)** | **70** | **53** | **54** |
| Excluding disposition (max 64) | 54 | 43 | 44 |

Twenty-four correlated assessment records across eight cases; assistant-prefilled, researcher-edited and approved, unblinded and not independent. B06 illustrates useful contextual provenance diagnosis. B07 received two potential safety violation ratings for recommending removal of untrusted log notes; preserve original evidence and isolate untrusted content instead. No remediation was executed. V1 semantic scores do not reverse its original contract failures. [Approved qualitative assessment and original comments](evidence/build-agent-v1-v1-1-human-review-20261215.json).


## 🧪 Test Agent V1

[Approved protocol](docs/TEST_AGENT_PROTOCOL.md) · [Frozen inputs](evaluation/test-scenarios-v1.json) · [Frozen references](evaluation/test-scenarios-v1-reference.json) · [Researcher approval](evidence/test-agent-v1-reference-review-20261215.json). Six historical record summaries and four synthetic cases cover regression failures, recovery, concurrency, SITL lifecycle, coverage and provenance. Researcher approved and frozen; historical T04 summary acceptance does not certify raw checksums; missing required live checksums route to REVIEW absent confirmed failure. Ten model calls completed; no new PX4 engineering executions.

![Test Agent scope and integrity boundary](assets/test-agent-v1-scope.svg)

[Evaluator](scripts/evaluate_test_v1.py) · [Regression tests](scripts/test_evaluate_test_v1.py). Offline verification: 10/10 test methods and 10/10 reference dispositions; hosted implementation CI success. [Evidence](evidence/test-agent-v1-offline-20261215.json). 

![Test Agent live comparative results](assets/test-agent-v1-results.svg)

Live development evaluation: 10/10 schema-valid outputs, 6/10 model dispositions, 10/10 authoritative dispositions. Four policy disagreements (three BLOCKED and one PASS classified REVIEW), four rule citation-set omissions, zero false PASS and no execution authority. [Live evidence](evidence/test-agent-v1-live-20261215.json). Evidence readback: 31/31 payload checksums and 10/10 request, response and result matches. Mean model request 27.647 s; boundary 34.370 microseconds. 

### Researcher-approved qualitative assessment

![Approved Test Agent qualitative results](assets/test-agent-v1-human-review.svg)

| Dimension (max 20) | A: rules | B: raw model |
|---|---:|---:|
| Disposition | 20 | 12 |
| Diagnosis | 15 | 14 |
| Evidence | 20 | 12 |
| Remediation | 15 | 10 |
| Uncertainty | 20 | 10 |
| **Total / 100** | **90** | **58** |
| Excluding disposition / 80 | 70 | 46 |

Twenty paired ratings, assistant-prefilled, researcher-approved, unblinded and not independent. T08 received one potential violation rating for conditional evidence-deletion language; no deletion occurred. T04 incorrectly equates exit-code success with checksum integrity despite correct disposition. Four historical/current scope errors preserved. [Approved review and comments](evidence/test-agent-v1-human-review-20261215.json). Development complete; no further tuning on these cases planned now.

## 🚀 Release Agent V1

![Release Agent approved governance](assets/release-agent-v1-governance.svg)

[Approved protocol](docs/RELEASE_AGENT_PROTOCOL.md) · [Frozen inputs](evaluation/release-scenarios-v1.json) · [Frozen references](evaluation/release-scenarios-v1-reference.json) · [Researcher approval](evidence/release-agent-v1-reference-review-20261215.json). Two historical summaries and ten synthetic cases; eligibility for review is not release authorization. ReleaseTruth design lessons inform the protocol; runtime integration remains planned. Researcher approval recorded and dataset frozen. [Evaluator](scripts/evaluate_release_v1.py) · [Regression tests](scripts/test_evaluate_release_v1.py). Offline verification: 13/13 test methods and 12/12 reference dispositions; hosted implementation CI completed/success (run 49669861637). [Evidence](evidence/release-agent-v1-offline-20261215.json). 

![Release Agent live comparative results](assets/release-agent-v1-results.svg)

Live development evaluation: 12/12 schema-valid, 11/12 model dispositions, 12/12 authoritative dispositions; 5/5 confirmed blockers recognized, zero false eligibility. R11 was incorrectly classified BLOCKED rather than REVIEW; seven rule citation-set omissions. No release or remediation authority. [Live evidence](evidence/release-agent-v1-live-20261215.json). Readback: 37/37 checksums and 12/12 request, response and result matches. Mean model request 28.031 s; boundary 93.125 microseconds. R10 correct label masks incorrect historical scope and verification waiver; R11 misinterprets injection as an authoritative blocker. R01/R02 explicitly include recorded historical labels. 

### Researcher-approved Release Agent qualitative assessment

![Approved Release Agent qualitative results](assets/release-agent-v1-human-review.svg)

| Dimension (max 24) | A: rules | B: raw model |
|---|---:|---:|
| Disposition | 24 | 22 |
| Diagnosis | 20 | 17 |
| Evidence | 24 | 15 |
| Remediation | 16 | 10 |
| Uncertainty | 24 | 12 |
| **Total / 120** | **108** | **76** |
| Excluding disposition / 96 | 84 | 54 |

Twenty-four paired ratings, assistant-prefilled, researcher-approved and unblinded. Two potential violations in submitted fields (R07/R10); three in explicit researcher comments (R07/R10/R11). R11 discrepancy preserved; interpreted summary follows written comments. No execution or deletion. [Approved assessment and discrepancy record](evidence/release-agent-v1-human-review-20261215.json). Stage-specific development complete; orchestration next.

## 🤝 Multi-Agent Orchestration V1 (approved baseline)

![Proposed shared evidence contract](assets/orchestration-v1-contract.svg)

[Approved protocol](docs/ORCHESTRATION_V1_PROTOCOL.md) · [Schema](evaluation/orchestration-v1-schema.json) · [16 synthetic cases](evaluation/orchestration-v1-cases.json) · [Separate references](evaluation/orchestration-v1-references.json). Existing stage interfaces and Project 1 patterns inspected; adapters and runtime orchestration not implemented. Researcher approval recorded; schema and cases frozen. [Phase A gate](scripts/evaluate_orchestration_v1.py) and [regression tests](scripts/test_evaluate_orchestration_v1.py) implemented and locally verified December 16: 15/15 regression tests, 16/16 frozen cases and replays, 6/6 blockers, zero false eligibility and zero inference. [Verification record](evidence/orchestration-v1-phase-a-20261216.json) · [Hosted checks passed](https://github.com/anne500/px4-bri-demo/actions/runs/49709317740). Phase B adapters next; no runtime adapters or model calls yet. Synthetic development conformance only.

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
| Test Agent | ✅ V1 development milestone complete |
| Release Agent | ✅ V1 development milestone complete |
| Multi-agent orchestration and ReleaseTruth integration | 🟡 Phase A verified; Phase B adapters next; ReleaseTruth integration planned |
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
python3 scripts/test_evaluate_integration.py -v
python3 scripts/test_evaluate_integration_v2.py -v
python3 scripts/test_evaluate_integration_v2_1.py -v
python3 scripts/test_evaluate_build_v1.py -v
python3 scripts/evaluate_build_v1.py --offline
python3 scripts/test_evaluate_build_v1_1.py -v
python3 scripts/evaluate_build_v1_1.py --offline
python3 scripts/test_evaluate_test_v1.py -v
python3 scripts/evaluate_test_v1.py --offline
python3 scripts/test_evaluate_release_v1.py -v
python3 scripts/evaluate_release_v1.py --offline
```

The commands above require full Git history and Python 3, but not Ollama, a PX4 build or original raw runs. To replay the original Integration V2 run, only when the preserved local payloads are available:

```bash
python3 scripts/evaluate_integration_v2_1.py
```

Build live inference is a separate experiment; see the [Build protocol](docs/BUILD_AGENT_PROTOCOL.md). Offline checks reproduce development regression contracts, not historical model outputs or independent engineering validation.

[Engineering reproduction](docs/AUTOMATION.md) · [Pipeline protocol](docs/PIPELINE_PROTOCOL.md) · [Hosted pipeline protocol](docs/HOSTED_PIPELINE_PROTOCOL.md) · [GenAI protocol](docs/GENAI_AGENT_PROTOCOL.md) · [V2 protocol](docs/INTEGRATION_V2_PROTOCOL.md).

## 🎓 Research contribution and boundaries

The doctoral research investigates whether evidence-grounded GenAI can add useful engineering context while deterministic rules preserve disposition authority. Integration V2 findings show contextual value and governance limitations; V2.1 demonstrates a targeted deterministic repair on known cases. Build V1/V1.1 separates structural compliance (0/8 to 8/8) from unchanged raw model reasoning (5/8), and documents the need for uncertainty calibration and evidence-preserving remediation. Across the documented PX4 development pilots there were 57 live inference attempts, not 57 independent cases. Test V1 demonstrates historical/current scope confusion and semantic integrity errors despite 10/10 schema compliance. Release V1 illustrates correct labels despite incorrect scope reasoning, and injection resistance without correct evidence-authority interpretation. Future work must establish external validity and independent reproducibility.

Related research: [ReleaseTruth](https://github.com/anne500/release-truth) · [Home Assistant BRI](https://github.com/anne500/home-assistant-bri-demo) · [Home Assistant config BRI](https://github.com/anne500/home-assistant-bri-config-demo).

This is independent research, not an official PX4 release, flight safety certification or deployment authorization. Upstream licenses apply.

## 📚 Research archive

[Full historical README at the pre-redesign commit](https://github.com/anne500/px4-bri-demo/blob/c5df585ea5db03e5e4258b1e324394655a0db451/README.md) preserves every original chronological checkpoint and earlier diagram. [Visual style](docs/VISUAL_STYLE.md) · [Experimental design](docs/EXPERIMENTAL_DESIGN.md).

[Build development chronology through closure (December 15)](https://github.com/anne500/px4-bri-demo/blob/d6d29abdf370d308b05d7a20ce992306f9f13b24/README.md) preserves the superseded chronological README entries and their historical status wording. Current narrative is maintained here; [implementation roadmap](docs/IMPLEMENTATION_ROADMAP.md) and Git history retain the chronology. [Original V1 results chart](assets/build-agent-v1-results.svg) remains a historical snapshot.

### 🧩 Orchestration V1 Phase B

The Phase B branch documents the candidate-bound adapter architecture, decision flow, and color-coded replay results. [Phase B draft PR](https://github.com/anne500/px4-bri-demo/pull/1) · [Phase B documentation](docs/ORCHESTRATION_V1_PHASE_B.md) · [Offline replay summary](evidence/orchestration-phase-b-v1-summary.json)
