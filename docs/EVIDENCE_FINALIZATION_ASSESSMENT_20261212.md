# Shared evidence finalization assessment

December 12, 2026 (Pacific time)

## Results

- Local functional reproducibility: previously closed, 47/47 clean-build phase evidence checksums.
- Shared finalizer: eight Python tests, five EXIT handler tests, four complete wrapper fixtures passed locally. Eight comparator and four console tests also passed (29 test methods across successive revisions).
- Live success paths: build, two test runs and SITL; 40/40 automatic evidence records verified by Python and GNU sha256sum. Both test runs passed 716 repeated executions of 179 cases. SITL passed four observations and required telemetry presence; 85 of 86 prior dataset identities were present, with actuator_controls_status_0 instance 0 absent for unknown reasons.
- Controlled wrapper tests at 90cb21d: four scenarios, 36 synthetic checksums, 0.430 s, suite exit 0. Initial failure 8 remains failure 8 even after 179 synthetic passing regression cases; regression failure 8 and incomplete regression 1 also block progression. Success returns 0.

## Boundaries

The 208 cumulative live/historical checksum records include 40 automatically finalized live records. The 36 temporary synthetic checksums are excluded. The wrapper fixture substitutes Git, make and CTest, so it verifies control flow, not actual PX4 failure behavior or source authenticity. The finalizer verifies integrity relative to a manifest, not semantic truth, signatures, or immutable storage. Existing clean-build, concurrency and partitioned finalizers remain separate. Full CI/CD and GenAI agents are not yet implemented or evaluated. Local raw evidence remains to be packaged and privacy-reviewed. No additional live success-path reruns are required.

## Next steps

Package the eight new experimental runs separately from the existing releases (four clean-build phase runs with 47 records, four live finalization runs with 40 records). Verify exact inventories and hashes; retain historical failed runs and manifests; review before public release. Then implement the full deterministic CI/CD pipeline and its governance gate.

Source: researcher terminal transcripts and hosted CI metadata, not direct access to local evidence files.
