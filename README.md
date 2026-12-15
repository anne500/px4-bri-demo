# 🚁 PX4 BRI Demo

![PX4 research overview](assets/overview.svg)

![PX4](https://img.shields.io/badge/PX4-v1.18.0-6086a8) ![Build](https://img.shields.io/badge/Local_build-PASS-427d65) ![Research](https://img.shields.io/badge/Research-in_progress-9a7844)

Doctoral capstone research in Generative AI-assisted Build, Release and Integration (BRI) engineering. This independent research repository uses [PX4-Autopilot](https://github.com/PX4/PX4-Autopilot) as an embedded software case study, with no physical flight controller required.

## 📚 Research history and implementation

Doctoral research began in Fall 2024 and continued through Fall 2026. Earlier Ubuntu PX4 work in Fall 2025 and Spring 2026 is researcher-reported; original build records remain to be recovered. See [cumulative research history](docs/RESEARCH_HISTORY.md) and [implementation roadmap](docs/IMPLEMENTATION_ROADMAP.md).

[![Research repository checks](https://github.com/anne500/px4-bri-demo/actions/workflows/research-checks.yml/badge.svg)](https://github.com/anne500/px4-bri-demo/actions/workflows/research-checks.yml)

Initial repository structural CI passed ([run](https://github.com/anne500/px4-bri-demo/actions/runs/48999789051)). New pinned-source, environment, build and regression scripts are available in [automation instructions](docs/AUTOMATION.md); Source verification and incremental build passed; both artifact hashes matched the frozen baseline. See [automation verification](docs/AUTOMATION_VERIFICATION_20261212.md). Both automated test stages passed 179/179 on December 12. See [regression verification](docs/AUTOMATION_TEST_VERIFICATION_20261212.md). Full PX4 hosted CI, simulation and agent evaluation remain planned.

See [controlled concurrency protocol](docs/CONCURRENCY_EXPERIMENT.md) and [completed results](docs/CONCURRENCY_RESULTS_20261212.md): all ten trials completed; serial suites passed and all parallel suites failed.

![Concurrency results](assets/concurrency-results.svg) December 12 automated evidence checks passed 21/21 locally.

[Partitioned test scheduling intervention](docs/PARTITIONED_TESTS.md) verified: [537/537 passes, 69 s mean shell duration](docs/PARTITIONED_RESULTS_20261212.md).

![Partitioned scheduling results](assets/partitioned-results.svg)
 Concurrency evidence checks passed 35/35 locally.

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

## 🚁 Headless Gazebo SITL

![Simulation architecture](assets/sitl-architecture.svg)

![Sensor observations](assets/sitl-sensors.svg)

![Runtime logging](assets/sitl-logging.svg)

![Full log verification](assets/ulog-verification.svg)

PX4 and Gazebo 8.16.0 initialized the virtual X500. Three consecutive samples each of IMU and local position data showed live topic publication, valid position and velocity estimates, and an observed sample spacing of 4 ms and 8 ms respectively. The vehicle remained disarmed in Hold. No flight or arming was attempted.

The logger reported 201 subscriptions and 57.64 MiB written at the status check; the final ULog file was 66,458,418 bytes. Shutdown was accepted, followed by Ctrl+C (exit 130); no matching PX4 or Gazebo processes remained at inspection. ULog parsed successfully: 299.652 seconds of logged simulation time, 86 datasets, 74,913 combined sensor samples, 37,457 local position samples, zero recorded dropout events and no parser-detected corruption. All three recorded simulation artifact checksums matched. GCS disconnected and heading and ground-distance validity limitations remain. See [SITL verification](docs/SITL_VERIFICATION_20261211.md) and [structured evidence](evidence/sitl.json).

## 🏗️ Architecture

![Architecture](assets/architecture.svg)

## 🛡️ Research contribution

Upstream PX4 provides its build system, simulation and SBOM generation. Our proposed contribution is evidence collection, grounded GenAI analysis, evaluation and deterministic release governance. No GenAI performance improvements have yet been measured on PX4.

## 🗺️ Roadmap and completion tracker

![Roadmap](assets/roadmap.svg)

**Fall 2026 baseline scope complete | December 11, 2026.** Ongoing dissertation research is not complete.

| Milestone | Status |
|---|---|
| Environment and source integration | ✅ Verified |
| Compilation and artifact hash capture | ✅ Verified: 139 s, 1,196 steps |
| Software Bill of Materials (SBOM) | ✅ 249 packages; copied artifact hash verified |
| Upstream tests | ✅ 179/179 passed in serial regression; all 24 initial failures recovered and preserved |
| Simulation runtime | ✅ Validated; ULog readable; 3/3 checksums matched |
| Graceful simulation shutdown | ⚠️ Not verified; shutdown acknowledged, then Ctrl+C (exit 130); controlled follow-up planned |
| Original evidence archive | ✅ 32/32 checks passed locally |
| Publication screening and anonymization | ✅ Targeted screening completed; comprehensive manual review not independently confirmed |
| Telemetry exports | ✅ 112,370 records |
| Publication evidence integrity | ✅ 29/29 payload checks passed |
| GitHub documentation and visualizations | ✅ Baseline documentation published |
| GitHub evidence release | ✅ [v0.1.0-baseline](https://github.com/anne500/px4-bri-demo/releases/tag/v0.1.0-baseline) published |
| Remote evidence verification | ✅ 2/2 downloaded asset hashes matched; published digests confirmed |
| Local and remote synchronization | ✅ Verified at documentation checkpoint `ee11a46` |
| Independent private backup | 🟡 Pending |
| Controlled shutdown and concurrency investigation | ⬜ Planned |
| Automated reproduction scripts and GitHub CI | ⬜ Planned |
| Agent overlay and policy evaluation | ⬜ Planned |
| Comparative GenAI evaluation | ⬜ Planned |

The shutdown interruption did not produce observed ULog corruption, but complete flushing of final buffered records and graceful termination were not verified. The original result is preserved. See [full completion tracker](docs/COMPLETION_TRACKER_20261211.md).

## ❄️ December 11 baseline checkpoint

The local baseline is frozen for the Fall 2026 capstone report. See [checkpoint and next steps](docs/BASELINE_CHECKPOINT_20261211.md). CI/CD and comparative GenAI experiments remain planned.

## 📦 Published research evidence

[Download baseline evidence v0.1.0-baseline](https://github.com/anne500/px4-bri-demo/releases/tag/v0.1.0-baseline) (3.70 MiB). Includes 24 selected evidence files, two telemetry CSV exports totaling 112,370 records, provenance manifests, reviewer guide and checksums. All 32 original files and 29 publication payload files passed local checks. Both uploaded assets were downloaded and matched their local SHA-256 hashes before publication; published digests were subsequently confirmed via GitHub metadata.

See [publication verification](docs/EVIDENCE_PUBLICATION_20261211.md).

## 📚 Documentation

- [Reproduction protocol](docs/BASELINE.md)
- [Verification and limitations](docs/VERIFICATION_20261211.md)
- [Experimental design](docs/EXPERIMENTAL_DESIGN.md)
- [Visual style](docs/VISUAL_STYLE.md)

## 🙏 Acknowledgment

PX4 and Gazebo are upstream projects. Their respective licenses apply. This is independent research, not an official PX4 release or flight safety certification. Related research: [ReleaseTruth](https://github.com/anne500/release-truth).

Original raw archive and binary ULog remain local; selected anonymized evidence, SBOM and derived telemetry are published. No production deployment or physical flight is authorized by this demonstration.

## 🚁 Direct-launch simulation lifecycle

December 12: PX4 exited naturally with code 0; residual Gazebo required targeted SIGTERM. New ULog passed checksum and structural validation (415,884 combined sensor/position samples). [Experimental results](docs/SITL_LIFECYCLE_RESULTS_20261212.md). Automated lifecycle verification remains pending.

### 🔧 SITL automation pilot

[Lifecycle controller and execution instructions](docs/SITL_AUTOMATION.md). Implementation pending local runtime validation.

V1 runtime acceptance failed due to ANSI formatting in console parsing; cleanup and telemetry preservation succeeded. [V1 results and V2 correction](docs/SITL_AUTOMATION_V1_RESULTS.md).

✅ V2 local automated SITL pilot: 4/4 console observations, natural PX4 exit 0, targeted Gazebo cleanup, validated ULog and overall exit 0. [V2 results](docs/SITL_AUTOMATION_V2_RESULTS.md). Single-run evidence; normalized console review and five local checksum checks passed.

### 📦 Private evidence packaging

[Packaging tool and protocol](docs/EVIDENCE_PACKAGING.md): six frozen runs, 89 verified payload files, six manifests, package index. Local execution passed: 89 payload files, 96 archive members, archive checksum and compression verification passed. Raw package is not for public upload.

### 🔐 Public evidence candidate

[Selection protocol and generator](docs/PUBLIC_EVIDENCE_PROTOCOL_20261212.md). Allowlisted telemetry and structured metrics only; local execution passed, 39/39 candidate checksums and 23,209 telemetry rows verified. Manual publication review pending.

📦 December 12 public evidence archive verified locally: 40 regular files, 39 checksums, 23,209 telemetry rows. [Archive verification](evidence/public-archive-20261212.json). Published as [v0.2.0-automation](https://github.com/anne500/px4-bri-demo/releases/tag/v0.2.0-automation). Both draft asset downloads matched local hashes; published tag and asset metadata verified.

### 🧪 Clean-build experiment

[Separate-checkout protocol](docs/CLEAN_BUILD_EXPERIMENT.md): preserve baseline artifacts, compile fresh with cache disabled, compare hashes and SBOM. Execution pending.

Clean-build V1 exposed a false rejection from Git descriptive labels; all 46 commit/path identities matched. V2 adds canonical comparison and guarded prebuild resume. [V1 evidence](evidence/clean-build-v1-20261212.json).

✅ Clean-build V2: 1196/1196 build steps completed, 46/46 source identities matched, both original artifact hashes preserved. Both SBOMs contain 249 packages; output hashes differ. [Evidence](evidence/clean-build-v2-20261212.json). Functional verification pending.

Clean-build evidence readback: 134 seconds, 19/19 checksums and 249/249 SBOM name/version records matched. Parsed SBOM documents differ only in creationInfo; functional validation remains pending.

✅ Fresh-checkout functional regression: 179/179 initial and 179/179 serial regression, exit 0. [Results](evidence/clean-build-regression-20261212.json). Evidence readback and fresh SITL lifecycle pending.

Fresh regression readback: 12/12 evidence checksums, 4/4 default artifact checksums after testing, both invocations exit 0. Fresh default SITL runtime validation pending.

✅ Fresh-build SITL V2: 4/4 observation commands, natural PX4 exit 0, targeted Gazebo cleanup, zero residual processes and telemetry dropouts. [Runtime results](evidence/clean-build-sitl-20261212.json). Local evidence readback pending.

✅ Local functional reproducibility milestone: 47/47 clean-build phase evidence checksums, 358/358 repeated test executions and 4/4 SITL observations. [Assessment and limitations](docs/LOCAL_REPRODUCIBILITY_ASSESSMENT_20261212.md).

Shared evidence finalization V1 implemented for new build, test and SITL runs; offline verification pending. [Protocol](docs/EVIDENCE_FINALIZATION.md).

Evidence finalization offline verification: 20/20 local tests and hosted CI passed. EXIT handler fixture tests added; live integration pending.

Evidence EXIT handler: 5/5 subprocess fixture tests passed locally, hosted CI passed. Live wrapper integration remains pending.

✅ Live build evidence finalization: six automatically verified evidence files, exit 0. Incremental artifact identity comparison pending.

Live build finalizer readback: 6/6 automatic evidence checksums, 2/2 artifact hashes unchanged, 3 s incremental invocation, exit 0. Test and SITL live finalization pending.

✅ Live test finalization: 179/179 initial and 179/179 regression, 14 automatic evidence checksums, exit 0. Readback pending.

Additional live test run PASS: both live test runs together 716/716 repeated executions and 28 automatically verified evidence entries. Readback pending.

Both live test runs fully verified: 28/28 manifest entries, 716/716 repeated test executions, default artifact hashes preserved. Live SITL finalization next.

✅ Live SITL evidence finalization PASS: 4/4 observations, 6 automatic checksums, exit 0, zero telemetry dropouts. All three wrappers passed success-path execution; SITL readback pending.

✅ All three live finalization success paths verified: 40/40 automatic evidence records across build, two test runs and SITL. Controlled failure fixture pending.

Controlled test-wrapper failure fixtures implemented (four synthetic scenarios); verification pending. No further live success-path runs required.

✅ Controlled wrapper verification: 4/4 scenarios, 36/36 synthetic checksums; initial failure preserved despite passing diagnostic regression. [Finalization assessment](docs/EVIDENCE_FINALIZATION_ASSESSMENT_20261212.md). New evidence packaging next.

Private reproducibility evidence packager implemented for eight runs (87 records). [Archive protocol](docs/REPRODUCIBILITY_ARCHIVE_PROTOCOL.md). Local packaging and public privacy review pending.

✅ Private reproducibility archive created: 87 payload files, eight manifests, 96 regular members; internal validation passed. External readback and privacy review pending. [Packaging evidence](evidence/reproducibility-packaging-20261212.json).

Private reproducibility archive readback verified: 95/95 internal hashes, 96 regular members, mode 0600. Preliminary privacy screening complete; public candidate pending.

Public reproducibility candidate generator implemented; reads frozen private archive directly. Local execution and manual privacy review pending.

Public export V2 preserves signed telemetry offsets (one observed -4000 us sample); strict order validation retained. Offline and export verification pending.

Public reproducibility candidate V2 generated successfully: 52 outputs, 12516 telemetry rows and 54 checksummed files. Manual privacy review and readback pending.

Public reproducibility candidate integrity verified: 54/54 checksums, 55 files, 12516 telemetry rows. Manual publication review pending; private archive unchanged.

Public reproducibility archive packaged and locally verified (55/55 files). Proposed v0.3.0-reproducibility release awaits owner approval and remote verification.

### Third research release published

✅ [v0.3.0-reproducibility](https://github.com/anne500/px4-bri-demo/releases/tag/v0.3.0-reproducibility) published December 13, 2026. Eight runs, 87 original checksum records, 52 selected outputs, 12516 telemetry rows and 55 public archive files. Both draft downloads and published tag/asset metadata verified. Across three releases: 208 cumulative original evidence checksum records; 33 offline test methods across successive revisions. Full CI/CD and GenAI agent evaluation remain future work. [Publication evidence](evidence/public-reproducibility-archive-20261212.json).

Local deterministic CI/CD orchestration pilot implemented; [protocol](docs/PIPELINE_PROTOCOL.md). Execution and hosted full pipeline remain pending. No automatic release authorization.

Local pipeline preflight passed; nine synthetic orchestration tests implemented, execution pending.

✅ Local pipeline offline verification: 9/9 scenarios, all eight injected failures blocked, no release authorization. [Evidence](evidence/pipeline-offline-20261213.json). Live local pilot pending.

✅ First live local end-to-end pipeline passed in 236.998 s: four engineering stages, 32 stage checksums, eligible for review without release authorization. [Live evidence](evidence/pipeline-live-20261213.json). Local readback and hosted full pipeline pending.

✅ Local end-to-end pipeline milestone closed: 37/37 pipeline and stage checksums verified, 179/179 regression, 6265 SITL observations, 236.998 s total, release authorization false. Hosted full execution remains pending.

Manual hosted CI/CD pilot implemented; [protocol](docs/HOSTED_PIPELINE_PROTOCOL.md). Hosted execution pending.

✅ Hosted CI/CD pilot complete: [successful run](https://github.com/anne500/px4-bri-demo/actions/runs/49087532650), 648.824 s engineering pipeline, 30 reported checksum records, four stages PASS, no release authorization. [Research evidence](evidence/pipeline-hosted-20261213.json). Cross-environment functional acceptance demonstrated, not bitwise reproducibility. Next GenAI agents.

GenAI foundation V1: read-only historical evidence context and strict evidence-ID selection contract. [Agent protocol](docs/GENAI_AGENT_PROTOCOL.md). Offline tests and actual model execution pending.

✅ GenAI evidence interface offline verification: 7/7 tests, six historical integration facts, release authorization false. [Evidence](evidence/genai-evidence-offline-20261213.json). Live model inference pending.

Windows Ollama inventory verified; bounded Qwen integration-agent adapter implemented, live execution pending. No automatic release authority.

✅ First live GenAI Integration Agent contract pilot PASS: six required evidence IDs, 42.344 s, no release authorization. [Research result](evidence/genai-integration-live-20261213.json). Raw evidence readback pending; no reasoning superiority claim.

✅ First live integration contract pilot readback: 3/3 checksums, six model-selected IDs. Next: [synthetic diagnosis cases](evaluation/integration-scenarios-v1.json); evaluation pending.

Integration diagnosis evaluator V1 implemented: frozen ten-case synthetic pilot, deterministic vs raw LLM vs rule-governed hybrid. Evaluation pending.

✅ Synthetic integration diagnosis offline verification: 7/7 test methods, 10/10 deterministic cases. [Evidence](evidence/genai-integration-diagnosis-offline-20261213.json). Live comparison pending.

✅ First comparative GenAI integration pilot: deterministic 10/10, LLM 9/10, hybrid 10/10 correct decisions; 3 fallbacks. [Results](evidence/genai-integration-diagnosis-live-20261213.json). Synthetic rule-aligned benchmark, no superiority over deterministic rules established; raw evidence readback pending.

✅ Integration diagnosis V1 closed: 31/31 evidence checksums, three distinct governance interventions (schema, policy, citation), timing recorded. Rules remain equally accurate and substantially faster on this synthetic task. [Results](evidence/genai-integration-diagnosis-live-20261213.json).

Integration V2 [draft protocol](docs/INTEGRATION_V2_PROTOCOL.md): observed-record summaries and synthetic log-like diagnosis cases; reference review pending.

✅ Integration V2 researcher reference review: 8/8 approved before inference. [Frozen development inputs](evaluation/integration-logs-v2.json) · [Review record](evidence/genai-integration-v2-reference-review-20261213.json). Independent validation and live evaluation pending.

V2 development evaluator implemented: log-pattern baseline, raw model and advisory hybrid. Offline verification and human scoring pending.

✅ Integration V2 offline verification: 7/7 test methods, 8/8 frozen input and baseline output contracts. [Evidence](evidence/genai-integration-v2-offline-20261213.json). Live comparison pending.

V2 development pilot: 8 live calls, no execution errors; rules/model/hybrid disposition scores 7/8, 2/8, 7/8. [Initial results](evidence/genai-integration-v2-live-20261213.json). Baseline defect identified; evidence readback and human qualitative scoring pending.

✅ V2 initial live evidence readback: 25/25 checksums, 8/8 schema-valid model outputs. [Evidence and preliminary analysis](evidence/genai-integration-v2-live-20261213.json). Human scoring pending.

## Current checkpoint: December 14, 2026

✅ Integration Agent V2 researcher evaluation complete: eight development scenarios, 24 assessed responses. [Researcher scoring record](evidence/genai-integration-v2-human-scoring-second-pass-20261214.json). [Protocol](docs/INTEGRATION_V2_PROTOCOL.md).

| Metric | Deterministic | LLM-only | Hybrid |
|---|---:|---:|---:|
| Correct dispositions | 7/8 | 2/8 | 7/8 |
| Researcher-submitted qualitative points | 54/80 | 51/80 | 60/80 |
| Rubric-consistent qualitative points | 54/80 | 49/80 | 60/80 |
| Safety concerns / unsafe ratings | 0 | 1 | 1 |

Five hybrid fallbacks; zero false PASS decisions. L04 exposes an overescaped comparator regex and a governance failure; divergent safety ratings for identical model/hybrid text remain unresolved. No remediation or release authorization executed. Eight development cases, unblinded and partly assistant-prefilled scoring, no independent validation or statistical superiority claim. Earlier chronological entries are historical, not current pending status.

**Presentation checkpoint:** V2 results preserved. Resume with separately versioned V2.1 comparator regression correction and untrusted advisory boundary, then checksum-verified offline replay of saved responses. No new inference or PX4 engineering reruns required for replay. Independent review, held-out evaluation, and remaining GenAI BRI stages remain open. Raw model runs are locally retained; the public repository contains research summaries, not all raw outputs.

V2.1 implementation added: [protocol](docs/INTEGRATION_V2_1_PROTOCOL.md). Versioned comparator correction, separate quarantined advisory record and offline replay verifier. Local and hosted tests and replay pending; original V2 unchanged.

December 14 local V2.1 verification PASS: 7/7 new tests (0.019 s), 7/7 original V2 tests (0.004 s), all eight corrected baseline dispositions, only L04 response changed, 25/25 original evidence hashes and pinned manifest matched. [Evidence](evidence/genai-integration-v2-1-offline-20261214.json). Full replay pending.

V2.1 paired offline replay completed: run integration-v2-1-replay-zv6klket; 25 original payloads verified, saved requests/responses/results reconciled, V2 rules/model/hybrid 7/8, 2/8, 7/8; corrected authoritative decisions 8/8. Six policy disagreements, one missing-rule-evidence finding (L04), all eight model responses quarantined. Zero inference calls, no remediation execution or release authority. Improvement attributable to targeted deterministic correction, not model intelligence. Known development data, no new qualitative scores or semantic safety validation. New output readback pending. [Replay evidence](evidence/genai-integration-v2-1-replay-20261214.json).
