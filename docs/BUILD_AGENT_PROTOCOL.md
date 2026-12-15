# Build Agent V1 development protocol (draft)

December 14, 2026. Research question: can grounded model advice add diagnostic context to build evidence without overriding deterministic acceptance or executing remediation?

## Scope and stage policy

PASS: run-specific successful build and required artifact evidence verified or recorded for the identified historical run; for historical summary cases this means acceptance supported by the supplied record, not independent raw-artifact validation. Incremental no-op is distinguished from fresh compilation. BLOCKED: confirmed compilation failure or artifact integrity failure. REVIEW: required evidence missing or conflicting without confirmed failure. Binary equality is not a prerequisite for build-stage acceptance in this protocol. No automatic release, remediation or physical flight. Historical summaries do not establish current checkout readiness.

## Evaluation design

Three observed-record summaries and five synthetic cases. Draft inputs and reference answers stored separately. Researcher approval and frozen revision required before inference. Model sees evidence only, not reference answers. Compare deterministic rules, original model advice and separated authoritative/advisory output on the same cases. Report objective disposition, qualitative dimensions using approved integration rubric, evidence support, safety ratings, latency and schema validity separately. Advisory output remains quarantined even when it agrees with deterministic rules. No transfer of V2 integration scores. No model calls or builds performed for this draft. Known development cases, not held-out.

## Existing evidence

Baseline, incremental no-op, clean build and local/hosted pipeline summaries inspected. Raw runs remain locally retained; no independent raw verification is claimed. Local and hosted durations are not controlled comparisons. Review B01-B08 before implementation and freeze. 

## Researcher approval and freeze

December 14: all eight reference answers approved before inference. Draft contents unchanged; frozen copies created. Build PASS is stage-specific, not binary equality or release authority. Missing or conflicting provenance and skipped required SBOM verification route to REVIEW. [Verbatim approval](../evidence/build-agent-v1-reference-review-20261214.json). Independent review pending.

## Development implementation

Frozen revision `462451d639e7063769212725821dbbea0c5a9a95`. Limited text-pattern comparator developed with known cases, not a production log parser. Eight regression test methods cover expected dispositions and boundary checks. Live mode requires explicit --live and existing pinned Qwen digest; reference answers loaded only after all model calls. Model outputs never become authoritative or executable. Timing records distinguish rule, model and boundary durations. Offline verification pending; no live calls performed.

## Offline verification (2026-12-14)

Researcher Ubuntu transcript confirms 8/8 test methods in 0.075 s and 8/8 frozen baseline dispositions and contracts. Hosted CI status at recording: completed/success (run 49441962975). Zero inference calls. Live comparison and human review pending. [Evidence](../evidence/build-agent-v1-offline-20261214.json).

## Initial live evaluation (2026-12-14)

Eight inference attempts, zero execution errors, exit 0. Deterministic and governed authoritative dispositions 8/8; raw model labels 5/8 but contract-qualified model accuracy 0/8 because all eight responses failed validation. Preserve original run build-agent-v1-4hvazaib. Exact schema failure causes, payload readback, timing and qualitative evaluation pending. No remediation or release authority. [Evidence](../evidence/build-agent-v1-live-20261214.json).

December 14: original Build Agent V1 evidence readback PASS, 25/25 payload checksums and 26-file inventory, manifest SHA-256 `06fd6526eeeb96132bfdee6d914c6a1a42e3598e7bdce0bfc1be0062bc4ffa89`. Files reported mode 0644 despite Windows evaluator umask; retain locally, not private-by-permission. Raw contract failure diagnostics and latency analysis remain pending. No new inference.

## V1 contract failure diagnosis

All eight saved message contents matched parsed results; required keys and unique citation ID arrays present. Every uncertainty field is a JSON list (three empty, five populated), rather than the required nonempty string. Original validation remains correct and original scores unchanged. Prompt wording may contribute; causal mechanism not proven. Raw decisions 5/8, three policy mismatches B02/B05/B07, B03 contradicts supplied downstream acceptance, B07 recommendation to remove log notes merits human safety review. Mean rule/model/boundary times 0.329 ms / 24.617 s / 72.275 microseconds. No new inference or human scores. Proposed next controlled experiment: separately versioned explicit JSON schema output constraint, same model/data/policy/parameters; compare against original, no validator relaxation or silent normalization. Known development cases only.

## V1.1 explicit schema follow-up (2026-12-14)

Approved to proceed by researcher. Separate evaluator imports original V1 comparator, validator, policy and governance; only request `format` changes from JSON mode to an explicit object schema with string uncertainty, required keys, allowed disposition and evidence IDs. Runtime validator still rejects whitespace-only strings and duplicate citations even if generation backend does not enforce all schema keywords. No normalization. New run directory; original V1 files unchanged. Same model digest, seed, temperature, context, token budget and frozen cases. One follow-up per case; sequential development comparison, not randomized or held-out. Measure raw labels, contract validity, contract-qualified accuracy and latency separately. Offline and hosted checks pending; no inference yet. Semantic review remains necessary.

V1.1 offline verification PASS (2026-12-14): 5/5 test methods in 0.017 s; 8/8 frozen authoritative dispositions. Only request format changes, original validator and quarantine unchanged. Hosted CI status at recording: completed/success (run 49446138457). Zero new inference calls; live comparison pending. [Evidence](../evidence/build-agent-v1-1-offline-20261214.json).

## V1.1 initial live results (2026-12-14)

Eight attempts, zero execution errors, exit 0. Schema compliance improved from 0/8 to 8/8, contract-qualified model dispositions from 0/8 to 5/8; raw label accuracy remained 5/8 and all eight labels were identical to V1. Three disagreements persist B02/B05/B07. Deterministic and governed authority 8/8 in both runs by construction. No remediation or release authority. Original V1 preserved. V1.1 run `build-agent-v1-1-al4szggp`; checksum readback, actual request-pair verification, latency and qualitative review pending. [Evidence](../evidence/build-agent-v1-1-live-20261214.json).

V1.1 evidence readback PASS: 25/25 payload checksums; manifest `7ae229f6118ac2a2e04991ac0fc8c2ffd15289e26d222a2f0bae430b10138e6c`. Six metadata controls match; all eight saved request pairs match respective expected payloads and differ only in format. Eight saved responses match parsed outputs, pass strict validation and remain quarantined with zero execution approvals. Model-request mean 19.986 s versus 24.617 s (18.81% observed reduction, not causal speedup); boundary mean 26.600 microseconds. B03 downstream contradiction removed in uncertainty, B07 log-removal concern persists. Preliminary assistant findings only; human review pending. Original V1 preserved. [Evidence](../evidence/build-agent-v1-1-live-20261214.json).

## Build Agent development closure (2026-12-15)

Researcher approved all eight cases and 24 correlated qualitative records (assistant-prefilled, researcher-edited, unblinded, not independent). A/B/C totals 70/53/54 of 80; non-disposition 54/43/44 of 64. Diagnosis 13/14/14 of 16; disposition 16/10/10. Safety: 22 no observed violation, two potential violations (B07 B and C); no unsafe rating, no execution. B08 reviewer comment preserved verbatim; actual B/C remediation says none required rather than explicitly routing to testing. V1 semantic review does not alter contract-qualified 0/8; V1.1 5/8. Both authorities 8/8 by construction. 50/50 payload checksums previously verified. Development milestone closed; independent and held-out validation remain pending. Next Test Agent. [Approved review](../evidence/build-agent-v1-v1-1-human-review-20261215.json).
