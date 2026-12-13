# Private automation evidence package

Six frozen December 12 local runs contain 89 payload files and six checksum manifests. The packager validates exact manifest coverage, pinned source, file types and digests before archiving; then revalidates every archived member without extraction. The package includes a JSON index (96 total members). It refuses existing output names and requires an output directory outside the repository. Run while experiments are idle, with `umask 077` and `python3 scripts/package_evidence.py ~/doctoral-research/px4/archive/20261212-automation-private`. Raw logs and ULogs may contain sensitive metadata. Do not upload this private package. Manual lifecycle ULog and December 11 archives are separate, not duplicated here. Same-drive archive is not independent backup. Local execution passed on December 12.

## Verified execution results

Packaging exit 0; six runs, 89 payload files, six run manifests, one package index, 96 total members. Compressed archive 5,285,171 bytes. Internal readback, separate SHA-256 check and gzip integrity passed; separate tar listing counted 96 members. Archive and checksum mode 0600. See [machine-readable verification](../evidence/packaging-20261212.json). Private archive remains local; independent backup and reviewed public release pending.

Preliminary publication screening completed; see [public evidence protocol](PUBLIC_EVIDENCE_PROTOCOL_20261212.md). Private package remains unchanged.
