# Local deterministic CI/CD pilot

Sequential integration, build, test and SITL wrappers. Fresh run directories only; verify stage checksums, finalization, regression counts, pinned source and artifact continuity. A failed stage blocks later stages. Pipeline result ELIGIBLE_FOR_REVIEW is not release authorization; no upload or deployment. Pipeline lock excludes other pipeline invocations, not direct wrapper invocations: do not run other PX4 jobs concurrently. Private logs remain local. Hosted full CI/CD, independent reproduction and GenAI integration are not established. First implementation awaiting verification.

Run `python3 scripts/run_pipeline.py` only after offline checks and with no other PX4 jobs running. Logs are written to the new pipeline directory rather than streamed. The pilot uses the existing local build cache and does not require a new clone.
