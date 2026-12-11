# ❄️ Local baseline checkpoint | December 11, 2026

Scope frozen for IDS901-3 Fall 2026 final report: pinned PX4 source, local WSL2 build, original failed test execution, diagnostic recovery, full serial regression, headless X500 SITL smoke test, runtime telemetry and local artifact verification.

- Build: 139 seconds, 1,196 steps, exit 0; upstream SPDX SBOM 249 packages.
- Regression: 179/179 passing, 24/24 original failures recovered.
- SITL: runtime validated; disarmed, no flight; exit 130 following shutdown and Ctrl+C.
- ULog: 299.652 seconds of logged simulation time, 86 datasets, zero recorded dropout events, no parser-detected corruption; three simulation checksums matched locally.
- Published evidence: structured summaries and visualizations. Original raw artifacts remain local; selected logs, SBOM, XML and derived telemetry are published.

Limitations: single environment, no independent reproduction; underlying concurrency cause not established; graceful shutdown and flight readiness not established; no automated GenAI comparative results. Copied SBOM rehash passed. Independent private backup remains pending.

Future extensions: preserve an independent private backup, reproducible scripts and CI, controlled concurrency experiment, deterministic/model-only/guarded GenAI comparison, optional native Ubuntu validation. Preserve original failure evidence.

Publication: [v0.1.0-baseline](https://github.com/anne500/px4-bri-demo/releases/tag/v0.1.0-baseline). Both downloaded release assets matched local hashes. See [publication verification](EVIDENCE_PUBLICATION_20261211.md).
