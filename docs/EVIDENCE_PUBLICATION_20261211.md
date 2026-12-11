# 📦 Evidence publication | December 11, 2026

Release: [v0.1.0-baseline](https://github.com/anne500/px4-bri-demo/releases/tag/v0.1.0-baseline), published 22:22:58 UTC. Target baseline: 62b7b6f809baf566c176417d274a1d1f0092b300.

32 original evidence files verified locally, including the copied SBOM and ULog. Publication: 24 selected evidence files, 2 derived telemetry CSV files (74,913 and 37,457 rows), 2 provenance manifests and reviewer guide. All 29 payload files passed checks, plus the checksum manifest itself is included in the archive (30 files total).

Original binary ULog and seven original checksum lists withheld. Targeted identifier and credential screening and anonymization applied. Manual full content review not independently confirmed. Original archive unchanged and retained locally; independent private backup pending.

| Asset | SHA-256 |
|---|---|
| px4-baseline-evidence-20261211.tar.gz | 2330476c7acec07fce334b027d3f639bf354d49d2ecfb307e5af55c3034708c2 |
| px4-baseline-evidence-20261211.tar.gz.sha256 | f5fd66fccfcb7dc1c7e793a36a47e693e39a0dc66f0caaf422ee913a88ba73c9 |

Both assets downloaded from draft and compared locally with exact hash matches, per supplied PowerShell transcript. Published GitHub metadata independently confirms both digests, draft=false, prerelease=false, immutable=false. Release is versioned but not immutable.

Reviewer: download both assets, run sha256sum -c px4-baseline-evidence-20261211.tar.gz.sha256, extract archive, enter 20261211-public and run sha256sum -c SHA256SUMS.txt. See included EVIDENCE_GUIDE.md. These checks establish integrity against recorded hashes, not independent experiment reproduction.
