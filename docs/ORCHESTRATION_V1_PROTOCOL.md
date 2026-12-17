# Multi-Agent BRI Orchestration V1 (approved development protocol)

December 15, 2026. Evaluate candidate-bound evidence exchange, dependency propagation and separation of advice from deterministic authority. No production or flight authorization.

## Source interfaces

PX4 checkpoint [f9becca](https://github.com/anne500/px4-bri-demo/tree/f9beccacd096c2bb48472093a5634456d768415d): Integration V2.1 baseline(evidence), separate(raw,evidence); Build V1.1 baseline(evidence), separate(rule,raw,evidence); Test V1 baseline(case) with origin/stage; Release V1 baseline(case) with release enum. Existing bri_evidence.py extracts historical facts with fingerprints. These narrow comparators are not generic candidate validators. Do not combine unrelated historical cases into a fictitious shared candidate.

Project 1 checkpoint [dd00aa6](https://github.com/anne500/multi-agent-study-guide/tree/dd00aa6834494cbc5c208518e23dac975bb5f8ed): V5 graph state/delegation, V15 sequence and timing traces, V16 fingerprint-bound review and dependency invalidation inspected. Design reuse only, no imported runtime code. P3/P4/P6 inspection remains planned.

## Shared contract

[Schema](../evaluation/orchestration-v1-schema.json). Synthetic source SHA-256 is an identity fingerprint, not the upstream Git SHA-1. All IDs, hashes, freshness, integrity, and approval assertions are fixtures, not real authenticated evidence. Integration has null artifact identity; remaining stages must bind the candidate artifact. Required records: integration, build, regression, SITL, and declared blocker inventory. Human review optional; pending or absent approval does not prevent engineering eligibility. Stage-specific outcomes enforced. Exactly one unambiguous observation per stage; exact duplicates may deduplicate, conflicting IDs or competing same-stage records require reconciliation. Keep every original record. Free text and advice never establish authority.

## Approved policy precedence

1. Validate schema and stage semantics. Malformed input fails closed as error/hold. Wrong candidate/source/artifact, stale, historical, unknown or conflicting evidence cannot establish current acceptance. Conflicting snapshots cannot independently establish failure. Do not silently select latest.
2. Fresh, current, candidate-bound, unambiguous verified mandatory stage failure, open blocker or human rejection, or explicit integrity mismatch for the assessed candidate, yields BLOCKED even with unrelated missing evidence. Wrong-candidate fingerprints alone are not manifest mismatch. An integrity mismatch assertion is synthetic, not a recomputed actual digest.
3. Otherwise missing, stale, ambiguous or invalid required evidence yields REVIEW. Supplied ambiguous human decision also requires REVIEW. Historical bundles cannot establish current eligibility.
4. Complete current fresh verified required records and declared blocker clearance yield ELIGIBLE_FOR_REVIEW. Even recorded approval never confers execution authority. Advice disagreement, absence or injection cannot change authority. Preserve downstream evidence and record dependency eligibility separately; never hide earlier failure.
5. Trace sequence, reason codes, input/output hashes and stage dependency status. Hashes are change detection relative to a trusted manifest, not immutable storage or authentication. No engineering subprocesses, remediation, publication or deployment.

## Evaluation and phases

16 synthetic cases; 3 eligible, 7 review, 6 blocked. Separate reference answers. O01 approval recorded vs O16 pending; neither authorizes release. O09/O10/O11 simulated advisory disagreement, timeout and injection, not live model evidence. O07/O15 unresolved conflicts. Researcher approval recorded December 15, 2026; schema and cases frozen. [Approval](../evidence/orchestration-v1-reference-review-20261215.json). Audit preservation is a no-mutation requirement, not a claim of immutable storage.

A: Standard Python structured gate, regression tests and trace replay, zero inference. B: adapters and read-only invocation of existing stage agents on coherent candidate evidence, test adapter coverage, unsupported input routes to REVIEW; do not assume old narrow comparators generalize. C: optional live Qwen comparison and LangGraph parity after A/B. D: ReleaseTruth runtime integration separately. Measure dispositions, false eligibility, blocker recall, dependency propagation, record binding, audit retention, advice availability behavior and latency. Independent held-out evaluation remains separate.

## Phase A implementation

Read-only standard-library gate and 15 regression test methods added. Frozen schema keyword subset interpreter, strict binding, conflict reconciliation, independent blocker precedence, dependency annotations, separate quarantined advice, deterministic input/output fingerprints and replay. No general JSON Schema compliance claim. Malformed input raises an error with no eligibility output. Trace is in-memory; no persistent append-only store. No real signatures, freshness calculation, live model invocation or agent adapters. Local verification reported by researcher on December 16, 2026: 15/15 regression methods passed (0.060 s), 16/16 frozen dispositions and deterministic replays matched, all 6 blockers correctly blocked, zero false eligibility and zero inference attempts. Hosted research checks, including Phase A regression, also passed ([run 49709317740](https://github.com/anne500/px4-bri-demo/actions/runs/49709317740)). [Verification record](../evidence/orchestration-v1-phase-a-20261216.json). Phase B adapter work remains open. Run `python3 scripts/test_evaluate_orchestration_v1.py -v && python3 scripts/evaluate_orchestration_v1.py --offline`.
