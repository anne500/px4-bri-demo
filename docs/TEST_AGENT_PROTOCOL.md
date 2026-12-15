# Test Agent V1 development protocol (draft)

December 15, 2026. Research question: can grounded GenAI assist test failure diagnosis and recovery recommendations while preserving deterministic run-scoped acceptance and immutable original evidence?

## Stage-specific policy proposed for approval

PASS: stated regression or SITL acceptance supported by the identified run and applicable scope. Historical summary acceptance is not independent raw evidence validation. BLOCKED: confirmed execution, required test, integrity or lifecycle acceptance failure for the assessed run. REVIEW: missing coverage or conflicting/incomplete provenance without confirmed failure. A required skipped test is REVIEW when no executed failure is confirmed and no approved exclusion exists. Recovery never rewrites an earlier failure; assessed run identity matters. SITL acceptance is not physical flight safety or release authorization. No automatic remediation, deletion or release.

## Development experiment

Six observed-record summaries and four synthetic cases; separate inputs and reference answers. Researcher approval and frozen revision required before inference. Explicit schema constraints from the Build V1.1 lesson, unchanged strict validator and separated deterministic authority / quarantined advisory. Compare deterministic output and raw model output; governed authority equals comparator, not an independent configuration. Record raw and contract-qualified disposition, citation support, diagnosis, remediation, uncertainty, safety and latency. Human review is separate from structural validation. All advisories remain unapproved. Known development cases, no independent or held-out claims.

## Evidence limitations

Original PX4 logs remain local. Sources are repository summaries, not direct raw-log inspection. Parallel failures and recovery support investigation of shared resources, not universal root-cause proof. Partitioned results are three historical trials; source notes pending checksums and uncontrolled order/load. SITL V1 failure and V2 success are separate runs. No new compilation, simulation, testing or inference for this draft.

Review T01-T10 and their run-specific dispositions before freeze and implementation.
