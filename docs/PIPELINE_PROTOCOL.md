# Local deterministic CI/CD pilot

Sequential integration, build, test and SITL wrappers. Fresh run directories only; verify stage checksums, finalization, regression counts, pinned source and artifact continuity. A failed stage blocks later stages. Pipeline result ELIGIBLE_FOR_REVIEW is not release authorization; no upload or deployment. Pipeline lock excludes other pipeline invocations, not direct wrapper invocations: do not run other PX4 jobs concurrently. Private logs remain local. Hosted full CI/CD, independent reproduction and GenAI integration are not established. First implementation awaiting verification.

Run `python3 scripts/run_pipeline.py` only after offline checks and with no other PX4 jobs running. Logs are written to the new pipeline directory rather than streamed. The pilot uses the existing local build cache and does not require a new clone.

Preflight at f68ff60 passed locally (21 JSON, 12 SVG, Python syntax); Windows host reported 33 GB available. Nine synthetic orchestration tests implemented, awaiting execution. Tests replace source checks and stage subprocesses, but exercise actual orchestration, finalizer and evidence verification. Synthetic data is not PX4 evidence. No new checkout required.

December 13 offline verification PASS: 9/9 tests, 8/8 injected failure scenarios blocked, one eligible-for-review success, release authorization false throughout, 0.158 s. Late modification of earlier stage evidence is detected at final review, not necessarily before subsequent stages execute. Mocked source checks and synthetic stage commands do not establish real PX4 behavior. Live local pipeline pilot next; reuse existing checkout, no concurrent engineering commands. [Offline evidence](../evidence/pipeline-offline-20261213.json).

December 13 live local pilot PASS: pipeline-u8xr09c4, 236.998 s, integration/build/tests/SITL passed, 32 stage checksum records, original baseline binary and SBOM fingerprints retained. ELIGIBLE_FOR_REVIEW, release_authorized false, exit 0. Local readback pending. Counts include historical copied CTest records, not independent observations. [Live evidence](../evidence/pipeline-live-20261213.json).
