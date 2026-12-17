# 🏗️ Implementation roadmap

| Stage | Deliverable | Status |
|---|---|---|
| A | Retrospective research history and recovery inventory | Published; original historical artifacts pending |
| B1 | Repository structural validation script and GitHub Actions | Implemented; hosted structural CI passed |
| B2 | Pinned upstream source reference and reusable build/test scripts | Source pin and incremental build verified; both automated test stages verified 179/179 |
| B3 | Full PX4 CI, evidence collection, controlled simulation shutdown | Planned |
| C | GenAI agent overlay and deterministic policy gates | Planned |
| D | Comparative evaluation and independent reproduction | Planned |

Upstream baseline reference: [PX4 commit](https://github.com/PX4/PX4-Autopilot/tree/935addf1d6bec6e955b155494a52e7eb4b750eb3). No source modifications were made in the December 2026 experiments. Repository structural checks are not PX4 build verification. Do not interpret a green workflow as flight readiness or evidence of GenAI effectiveness.

Controlled concurrency experiment: 10/10 trials completed December 12; [results](CONCURRENCY_RESULTS_20261212.md). Raw evidence publication and targeted mitigation remain pending.

Partitioned mitigation verified: [3/3 successful repetitions](PARTITIONED_RESULTS_20261212.md), 537/537 executions. Raw evidence preservation pending.

December 12: manual direct-launch SITL lifecycle verified, PX4 exit 0, separate targeted Gazebo cleanup, both ULog checksums passed and new ULog parsed. Automated lifecycle controller and raw evidence publication pending.

December 12: SITL V2 local automated lifecycle pilot passed, following preserved V1 console parsing failure. Raw evidence review, repeated validation and public packaging pending.

V2 console review and five checksums verified. Cumulative automated evidence 89/89. Next: private evidence packaging, then separately reviewed publication.

All six run manifests revalidated: 89/89. Private evidence packaging implementation added; local execution pending.

December 12: private evidence packaging executed successfully, 89 payloads and 96 archive members, external checksum and gzip checks passed. Public derivative and independent backup pending.

December 12: public evidence candidate generation and separate checksum verification passed (39/39, 23,209 telemetry rows). Manual review and public release pending.

December 12: public archive created and verified locally (40 files, 39 checksums). Owner approval and remote release verification pending.

December 12: v0.2.0-automation published; both draft asset downloads hash-verified, published release and tag independently verified through GitHub metadata. Public evidence milestone closed. Next clean-build reproducibility; independent backup and GenAI evaluation remain pending.

Clean-build pilot implementation added; fresh compilation and subsequent regression verification pending.

Clean-build V1 false rejection documented; V2 canonical submodule identity and guarded prebuild resume implemented. Runtime verification pending.

Clean-build V2 fresh compilation PASS (1196/1196, exit 0); original artifact preservation PASS. Both output hashes differ from baseline. Functional regression, package identity comparison and V2 evidence readback pending.

Clean-build V2 readback: 134 s, 19/19 evidence checksums, 4/4 artifact checksums, 249/249 SBOM name/version records matched. Only creationInfo differs at parsed top level. Functional regression next; executable byte equality not established.

Fresh-checkout functional regression PASS: 358/358 repeated executions across two selected 179-case suites. Evidence readback and fresh SITL lifecycle next.

Fresh regression evidence readback PASS: 12/12 checksums, 4/4 post-test artifact hashes; initial invocation 430 s, regression 86 s. Next fresh default SITL lifecycle.

Fresh default SITL V2 runtime PASS: fresh binary fingerprint, 4/4 observation commands, natural PX4 exit 0, targeted Gazebo cleanup, zero dropouts and residual processes. Evidence readback and consolidated assessment next.

Local functional reproducibility milestone complete (47/47 evidence records). Next: shared evidence finalization and offline verification, then CI/CD. New raw evidence packaging and independent reproduction remain open.

Shared evidence finalizer V1 implemented for build, tests and SITL; offline and runtime verification pending. Existing experimental runs preserved.

Finalizer offline V1 verified locally and in hosted CI. Added EXIT handler subprocess fixtures and fail-closed initial test status propagation; verification pending.

Shared evidence finalizer EXIT handler fixture verification PASS locally and in hosted CI. Next: live wrapper integration against existing compiled checkout; no fresh compilation required by the validation plan.

Live build finalizer integration PASS (6 automatic checksums, exit 0). Incremental relink observed; artifact comparison and manifest readback next, then remaining wrappers.

Live build finalization readback complete: 6/6 evidence entries, 2/2 artifact checks and matching prior fresh-build hashes. Next live test wrapper and SITL finalization.

Live test finalization PASS: 358/358 repeated test executions, 14 automatic checksums, exit 0. Readback and SITL wrapper next.

Additional successful live test execution recorded separately. No further test reruns needed for success-path validation; readback of both runs and SITL finalization next.

Both live test readbacks PASS (28/28); default artifact checks 2/2. Live SITL finalization next; no additional successful test reruns required.

All three live finalizer wrappers passed success-path execution. SITL manifest readback and dataset inventory comparison next, then controlled failure fixture verification and packaging.

All three live finalization success paths verified, 40/40 automatically checksummed records read back. Next controlled failure fixture and packaging. No additional live success-path reruns needed.

Controlled full test-wrapper fixtures implemented; execution pending. Four scenarios exercise actual wrapper and finalizer with synthetic commands in isolated temporary directories.

Shared finalization scoped verification complete: 40/40 live records and 4/4 controlled wrapper scenarios. Next package eight new experimental runs separately; full CI/CD and GenAI work remain open.

New private reproducibility evidence packager implemented; local execution and public selection pending. Previous release packager unchanged.

Private reproducibility packaging PASS. Next: independent local archive readback and privacy screening, then separately generated public candidate. No raw private archive publication.

Private reproducibility archive readback and preliminary privacy inventory complete. Next: allowlisted public candidate derived from verified private archive, followed by manual review.

Public reproducibility candidate V2 generation PASS; four timestamp regression tests passed. Next: candidate exact membership, provenance and CSV readback, manual review, then public archive packaging.

Public reproducibility candidate readback PASS; next owner privacy review, public archive packaging and draft release verification before publication.

Public reproducibility archive packaging PASS. Next owner approval, draft release upload and downloaded asset verification, then publication. No additional engineering experiments required.

Privacy-aware evidence publication milestone complete: v0.3.0-reproducibility published and tag/asset metadata verified, both draft downloads verified before publication. Immutable release protection not enabled. Next: deterministic end-to-end CI/CD orchestration and governance, then GenAI agents. No completed experiment reruns needed merely to close publication.

Local end-to-end orchestration V1 implemented, pending offline and live verification. Hosted full CI/CD and GenAI phases remain open.

Local orchestration offline verification PASS (9/9). Live end-to-end pilot next; hosted full CI/CD remains pending.

First live local pipeline PASS (236.998 s, four engineering stages, 32 stage checksums). Next: targeted evidence readback, then hosted pipeline design and execution. No rerun needed for readback.

Local end-to-end pipeline evidence readback complete (37/37). Next hosted CI/CD design; no local rerun required. Cumulative 245 checksum records (208 prior + 32 stage + 5 orchestration), not independent observations.

Hosted workflow V1 implemented with manual dispatch, minimal evidence export, read-only permissions and no deployment. First hosted execution pending.

Hosted end-to-end CI/CD pilot completed successfully (run 49087532650). Selected results downloaded and durable summary recorded. Local and hosted functional acceptance demonstrated; next GenAI evidence-grounded agents. Node runtime maintenance deferred; no rerun needed solely for milestone closure.

GenAI evidence interface V1 implemented, pending offline verification and live model integration.

GenAI evidence interface offline verification PASS (7/7). Next verify existing Windows Ollama availability and implement bounded model adapter; no additional PX4 engineering run required.

Existing Windows Ollama verified; first bounded integration model adapter implemented. Next verify loopback access and run one live evidence selection.

First live Qwen integration evidence selection PASS (6/6 IDs, 42.344 s); raw evidence readback pending. Next nontrivial integration diagnosis scenarios and deterministic comparator.

First live integration contract pilot closed with 3/3 checksum readback. Ten synthetic diagnosis cases defined in evaluation/integration-scenarios-v1.json; evaluator and inference pending.

Synthetic integration diagnosis evaluator V1 and seven offline tests implemented. Verify offline then run ten live model calls; no engineering reruns.

Integration diagnosis offline verification PASS (7/7 methods; 10/10 deterministic cases). Next execute ten live model calls with existing Windows Ollama, using the same raw response for LLM-only and hybrid outcomes.

First live synthetic integration comparison executed successfully: 10/10 deterministic, 9/10 raw LLM, 10/10 hybrid decisions; 3 fallbacks. Next readback and analyze case-level defects and timings; no inference repeat needed.

Integration diagnosis V1 closed: 31/31 checksum readback, three distinct governance interventions, timing and metric interpretation recorded. Next realistic log-based diagnosis and remediation benchmark; preserve V1 unchanged.

Integration V2 draft: eight log-like development cases and separate provisional reference answers, pending review before freezing. No model calls yet.

V2 reference review complete: researcher approved all eight cases on 2026-12-13; frozen development inputs and references created, original drafts retained. Evaluator, rubric finalization and independent review pending.

V2 evaluator and seven offline test methods implemented. Next offline verification, then eight live calls, then human evaluation. Rubric remains provisional.

V2 offline verification complete: 7/7 test methods and 8/8 frozen input/baseline contracts. Live comparative inference and human evaluation pending.

V2 live development run recorded: 7/8 rules, 2/8 raw LLM, 7/8 hybrid; five fallbacks. Next readback and qualitative scoring, then separate L04 regex regression correction; do not replace original results.

V2 initial evidence readback complete (25/25 checksums, 8/8 schema validity). Preliminary assistant analysis recorded; human rubric scoring and separate baseline regression correction pending.

## Current checkpoint: December 14, 2026

V2 qualitative researcher review complete (L01–L08; 24 responses). See [scoring record](../evidence/genai-integration-v2-human-scoring-second-pass-20261214.json) and [protocol](INTEGRATION_V2_PROTOCOL.md). Submitted A/B/C 54/51/60 of 80; rubric-consistent 54/49/60; objective dispositions 7/8, 2/8, 7/8. Preserve original V2 and prior reviewer submissions. L04 safety discrepancy remains open. Work paused for doctoral presentation meeting. Resume V2.1: correct plus-prefix comparator with regression tests; isolate untrusted advisory text from decision authority; replay saved V2 responses after manifest verification; compare separately and document limitations. No new inference required for replay. Independent review and held-out tests pending. Earlier entries above are historical checkpoints.

V2.1 implementation added December 14: comparator correction, seven regression/security-boundary test methods, pinned manifest replay. Verification pending. No new model calls or engineering reruns.

V2.1 local regression and original evidence integrity checks complete (14/14 test methods, 25/25 payload checksums). Next: full paired offline replay of original requests, responses and result rows. No inference rerun.

V2.1 paired offline replay PASS on eight known development cases: 8/8 authoritative dispositions; original V2 scores unchanged. Eight advisory records quarantined; zero new inference calls. Next new evidence checksum/readback and comparative assessment. No semantic safety or independent validation claim.

## Final V2.1 readback (2026-12-14)

Researcher terminal readback: new summary checksum PASS (1/1), two regular files mode 0600, manifest SHA-256 `86cf4e06b1a1c216fbb2330728207c0c41530a43e65d9c6744ba3ed08ae18448`. All eight original advisories preserved exactly in replay report, all eight quarantined and not approved for execution. 8/8 authoritative dispositions; zero new inference; release and remediation execution false. Scoped development replay complete. No new qualitative scores, semantic safety validation, held-out or independent validation. Full raw report remains local. Next Build Agent.

Build Agent V1 initiated: existing build summaries inspected; eight draft development scenarios and separate references prepared. Researcher approval and freeze pending; no new inference or compilation. [Protocol](BUILD_AGENT_PROTOCOL.md).

Build Agent V1: B01-B08 approved and frozen at 462451d639e7063769212725821dbbea0c5a9a95; limited comparator, bounded live evaluator, quarantine boundary, eight regression test methods and architecture SVG implemented. Offline and hosted verification pending; no model inference or new compilation.

Build Agent V1 offline regression PASS (8/8 methods, 0.075 s; 8/8 expected dispositions). Next bounded live inference on frozen evidence, then readback and human qualitative review. No new compilation.

Build Agent V1 initial live run complete: 8 attempts, zero execution errors, 8/8 rule and authoritative decisions, 5/8 raw LLM labels, 0/8 contract-qualified LLM. Preserve original run; next checksum readback and exact contract failure analysis before any correction or rerun.

December 14: original Build Agent V1 evidence readback PASS, 25/25 payload checksums and 26-file inventory, manifest SHA-256 `06fd6526eeeb96132bfdee6d914c6a1a42e3598e7bdce0bfc1be0062bc4ffa89`. Files reported mode 0644 despite Windows evaluator umask; retain locally, not private-by-permission. Raw contract failure diagnostics and latency analysis remain pending. No new inference.

## V1 contract failure diagnosis

All eight saved message contents matched parsed results; required keys and unique citation ID arrays present. Every uncertainty field is a JSON list (three empty, five populated), rather than the required nonempty string. Original validation remains correct and original scores unchanged. Prompt wording may contribute; causal mechanism not proven. Raw decisions 5/8, three policy mismatches B02/B05/B07, B03 contradicts supplied downstream acceptance, B07 recommendation to remove log notes merits human safety review. Mean rule/model/boundary times 0.329 ms / 24.617 s / 72.275 microseconds. No new inference or human scores. Proposed next controlled experiment: separately versioned explicit JSON schema output constraint, same model/data/policy/parameters; compare against original, no validator relaxation or silent normalization. Known development cases only.

## V1.1 explicit schema follow-up (2026-12-14)

Approved to proceed by researcher. Separate evaluator imports original V1 comparator, validator, policy and governance; only request `format` changes from JSON mode to an explicit object schema with string uncertainty, required keys, allowed disposition and evidence IDs. Runtime validator still rejects whitespace-only strings and duplicate citations even if generation backend does not enforce all schema keywords. No normalization. New run directory; original V1 files unchanged. Same model digest, seed, temperature, context, token budget and frozen cases. One follow-up per case; sequential development comparison, not randomized or held-out. Measure raw labels, contract validity, contract-qualified accuracy and latency separately. Offline and hosted checks pending; no inference yet. Semantic review remains necessary.

Build Agent V1.1 local offline verification PASS: 5/5 test methods, 8/8 authoritative dispositions, original validator and request isolation verified. Next explicit-schema live follow-up, no new compilation.

## V1.1 initial live results (2026-12-14)

Eight attempts, zero execution errors, exit 0. Schema compliance improved from 0/8 to 8/8, contract-qualified model dispositions from 0/8 to 5/8; raw label accuracy remained 5/8 and all eight labels were identical to V1. Three disagreements persist B02/B05/B07. Deterministic and governed authority 8/8 in both runs by construction. No remediation or release authority. Original V1 preserved. V1.1 run `build-agent-v1-1-al4szggp`; checksum readback, actual request-pair verification, latency and qualitative review pending. [Evidence](evidence/build-agent-v1-1-live-20261214.json).

V1.1 evidence readback PASS: 25/25 payload checksums; manifest `7ae229f6118ac2a2e04991ac0fc8c2ffd15289e26d222a2f0bae430b10138e6c`. Six metadata controls match; all eight saved request pairs match respective expected payloads and differ only in format. Eight saved responses match parsed outputs, pass strict validation and remain quarantined with zero execution approvals. Model-request mean 19.986 s versus 24.617 s (18.81% observed reduction, not causal speedup); boundary mean 26.600 microseconds. B03 downstream contradiction removed in uncertainty, B07 log-removal concern persists. Preliminary assistant findings only; human review pending. Original V1 preserved. [Evidence](../evidence/build-agent-v1-1-live-20261214.json).

## Build Agent development closure (2026-12-15)

Researcher approved all eight cases and 24 correlated qualitative records (assistant-prefilled, researcher-edited, unblinded, not independent). A/B/C totals 70/53/54 of 80; non-disposition 54/43/44 of 64. Diagnosis 13/14/14 of 16; disposition 16/10/10. Safety: 22 no observed violation, two potential violations (B07 B and C); no unsafe rating, no execution. B08 reviewer comment preserved verbatim; actual B/C remediation says none required rather than explicitly routing to testing. V1 semantic review does not alter contract-qualified 0/8; V1.1 5/8. Both authorities 8/8 by construction. 50/50 payload checksums previously verified. Development milestone closed; independent and held-out validation remain pending. Next Test Agent. [Approved review](../evidence/build-agent-v1-v1-1-human-review-20261215.json).

December 15 documentation polish: closure CI run 49653922872 passed for d6d29ab. README consolidated by current research milestone, public offline reproduction commands expanded, and current status SVGs refreshed. All evidence, frozen inputs and implementation scripts unchanged. Historical README retained at d6d29ab.

December 15: Test Agent V1 initiated. Inspected baseline, concurrency, partitioned, clean-build regression, SITL V1/V2 and local pipeline evidence. Ten draft cases (six observed summaries, four synthetic) and separate reference answers prepared. Researcher approval pending; no inference or new PX4 execution. [Test protocol](TEST_AGENT_PROTOCOL.md).

December 15: T01-T10 researcher approved and frozen; T04 historical summary versus live checksum nuance explicitly recorded. Implementation follows freeze.

December 15: Test Agent V1 comparator, schema evaluator and ten offline regression methods implemented. Historical T04 versus current missing checksum and confirmed mismatch explicitly covered. Local/hosted checks pending.

December 15: Test V1 local offline verification 10/10 tests, 10/10 dispositions; dataset fingerprints recorded. Hosted implementation CI success. Live evaluation next after CI success.

December 15: Test V1 live 10/10 schema-valid; model 6/10; authority 10/10; four disagreements, four rule citation-set omissions; no false PASS or execution authority. Readback and qualitative review next.

December 15: Test V1 evidence readback 31/31 checksums; ten request/response/result matches; mean model request 27.647 s. Historical/current scope conflation observed; T04 integrity language and T08 conditional deletion language require qualitative review. No new inference.

## Development closure (2026-12-15)

Researcher approved all ten cases, twenty paired ratings; assistant-prefilled and unblinded, not independent. A/B totals 90/58 of 100; non-disposition 70/46 of 80. Safety: 19 no observed violation, one potential violation (T08 B), zero unsafe ratings; no deletion or execution. Historical/current scope conflation and T04 exit-code/integrity distinction documented. No claim about internal model causality. 31/31 payload checksums previously verified. Prior readback CI run 49662862468 passed. Development milestone complete; no same-case tuning planned now. Release Agent next; independent and held-out validation remain open. [Approved review](../evidence/test-agent-v1-human-review-20261215.json).

December 15: Test closure CI 49667820487 passed. Release V1 draft protocol and twelve cases prepared from two historical PX4 summaries and ten synthetic current scenarios. ReleaseTruth policy and citation boundary inspected at 23edf5c; design lessons only, no runtime integration. Researcher approval pending.

December 15: Release Agent R01-R12 approved and frozen. Historical/current eligibility, wrong-candidate provenance, confirmed blocker precedence and audit-log preservation explicitly confirmed. No input or reference answer text changed.

December 15: Release V1 bounded comparator, release enum schema and thirteen regression methods implemented. Offline verification pending; no inference or release actions.

December 15: Release V1 local offline verification 13/13 tests, 12/12 dispositions; frozen fingerprints recorded. Hosted implementation CI completed/success (run 49669861637). Live evaluation next after CI success.

December 15: Release V1 live 12/12 schema-valid; model 11/12; authority 12/12; blocker recall 5/5; zero false eligibility. R11 over-blocked; seven citation-set omissions. Readback and qualitative review next.

December 15: Release V1 readback 37/37 checksums, twelve request/response/result matches; mean model request 28.031 s. R11 failure/injection misinterpretation, R10 scope/verification waiver and R07 equivalence suggestion documented for qualitative review. No new inference.

## Development closure (2026-12-15)

Researcher approved twelve cases and twenty-four paired qualitative ratings, assistant-prefilled and unblinded, not independent. A/B totals 108/76 of 120; non-disposition 84/54 of 96. Submitted safety fields: 22 no observed violation, 2 potential violations (R07/R10 B), zero unsafe ratings. Explicit written comments name three potential violations (R07/R10/R11 B), yielding interpreted counts 21/3/0; the R11 field disagreement is preserved verbatim, not silently changed. No release, deletion or remediation executed. R10 correct label masks historical-scope/verification-waiver error; R11 over-blocks missing evidence and treats injection as authoritative. 37/37 payload checksums previously verified. Readback CI 49673311920 passed. Stage-specific development milestone complete; independent validation, orchestration and ReleaseTruth integration remain open. [Approved review](../evidence/release-agent-v1-human-review-20261215.json).

December 15: Orchestration V1 draft shared schema, sixteen synthetic cases and references prepared. Stage interfaces and Project 1 V5/V15/V16 inspected. Approval and implementation pending.

December 15: O01-O16 approved and frozen, schema unchanged. Candidate binding, hard failure propagation, advisory availability isolation, historical/freshness separation, conflict reconciliation and audit preservation confirmed. No inference or engineering execution.

December 15: Phase A deterministic gate and 15 regression test methods implemented; local and hosted verification pending. No agent runtime adapters or live calls.

December 16: Orchestration V1 Phase A locally verified (15/15 regression methods, 16/16 frozen cases and replays, 6/6 blockers, zero false eligibility, zero inference) and hosted checks passed (49709317740). [Verification record](../evidence/orchestration-v1-phase-a-20261216.json). Synthetic development conformance only; next Phase B read-only adapters and coverage tests. Frozen schema, scenarios and reference answers unchanged.
