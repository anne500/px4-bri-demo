# ❄️ Local baseline checkpoint | December 11, 2026

Scope frozen for IDS901-3 Fall 2026 final report: pinned PX4 source, local WSL2 build, original failed test execution, diagnostic recovery, full serial regression, headless X500 SITL smoke test, runtime telemetry and local artifact verification.

- Build: 139 seconds, 1,196 steps, exit 0; upstream SPDX SBOM 249 packages.
- Regression: 179/179 passing, 24/24 original failures recovered.
- SITL: runtime validated; disarmed, no flight; exit 130 following shutdown and Ctrl+C.
- ULog: 299.652 seconds of logged simulation time, 86 datasets, zero recorded dropout events, no parser-detected corruption; three simulation checksums matched locally.
- Published evidence: structured summaries and visualizations. Raw logs, ULog, SBOM and test XML remain local.

Limitations: single environment, no independent reproduction; underlying concurrency cause not established; graceful shutdown and flight readiness not established; no automated GenAI comparative results. Copied SBOM rehash remains pending.

Future extensions: archive reviewed raw artifacts, reproducible scripts and CI, controlled concurrency experiment, deterministic/model-only/guarded GenAI comparison, optional native Ubuntu validation. Preserve original failure evidence.
