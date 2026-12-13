# December 12 public evidence preparation

Preliminary researcher screening found machine-specific metadata in text logs, XML and JSON records. Selected credential patterns returned no matches; binary files were excluded from that text screening. Two ULogs remain private (10,129,225 and 3,805,456 bytes). Private archive SHA-256: 87b3aa8d62a79076129b2250d95618499ad83f11f03406d142edbb6f52516463.

## Publication policy

- Preserve frozen originals and private package; never edit or upload them.
- Prepare a separate derivative directory. Prefer explicitly selected structured metrics and sanitized evidence rather than indiscriminate copying.
- Withhold raw ULogs, original checksum manifests, and historical CTest records copied into the regression run unless separately reviewed.
- Export selected relative-time sensor and local position fields; exclude geographic references, binary metadata and identifiers.
- Record original and derivative hashes, selection and transformation rules, and limitations.
- Review all derivative files before release. Pattern scanning is not a comprehensive secret or privacy audit.
- Generate new checksum manifest, verify compressed archive, then publish separately from the December 11 frozen release and verify remote download.

Publication and derivative generation remain pending.

## Candidate generator V1

The two ULogs exposed all requested fields, 13 information keys each, no corruption flag and zero recorded dropouts. Expected CSV rows: 11304, 5653, 4167, 2085 (23209 total). Conservative V1 selects source/submodule records, metrics and trials CSV; free-form logs, XML, inventories and summaries stay private. Published research summaries already exist in repository evidence records. The generator verifies original manifests and the private archive hash, exports allowlisted telemetry relative to ULog start, records provenance and screens the candidate. It does not upload or approve publication. Local execution and manual review pending.

Run `python3 scripts/prepare_public_evidence.py NEW_OUTPUT_DIR PRIVATE_ARCHIVE_PATH` with `umask 077`.

## Verified candidate generation

December 12 local: generator exit 0, 37 selected outputs (33 unchanged and four derived CSVs), 62 withheld records, 39/39 separate checksum checks passed, 40 files including checksum manifest. CSV data rows 23,209 (23,213 lines with four headers), matching expected per-topic counts. Candidate disk usage reported 3.5M. See [machine-readable results](../evidence/public-candidate-20261212.json). Candidate remains unapproved for publication until manual review. No raw ULogs included.

## Candidate review output

Researcher supplied all 19 metrics files, two trial CSV schemas and sample rows, four telemetry schemas and sample rows, manifest summary and negative selected-pattern screening. No raw ULog, log or XML files listed. Results agree with prior recorded evidence. Archive preparation may proceed; owner approval and final local review of the actual candidate are required before upload. No comprehensive privacy audit or independent byte inspection is claimed. Preserve the original candidate manifest as historical preparation evidence; document any release approval separately.

## Public archive verification

December 12 local: public archive creation exit 0, 40 regular files, 39 candidate checksums verified before packaging and after extraction, external SHA-256 and gzip integrity passed. Reported compressed size 1.4M. SHA-256 `0e593c15612c7b771d0c8af5fd10d40ec4d332389b45c39c50f1af5dc6cc2827`. See [archive verification record](../evidence/public-archive-20261212.json). Owner approval, release publication and remote download verification pending. Original candidate and private evidence remain separate.

## Published release

Owner executed final publication after verifying both downloaded draft assets against local SHA-256 hashes. GitHub API confirmed `v0.2.0-automation` published 2026-12-13 05:38:26 UTC (December 12 21:38:26 PST), draft false, prerelease false, tag points directly to `a0a49dd481170f97784659382a2d9cd06022f9da`. Both published asset sizes and digests match the verified draft. Archive 1,392,900 bytes; checksum file 113 bytes. Baseline release remains published with original target and asset hashes. Neither release has immutable-release enforcement enabled; do not move tags or replace evidence assets. Post-publication binary download not performed. Private originals remain local. [Release](https://github.com/anne500/px4-bri-demo/releases/tag/v0.2.0-automation).
