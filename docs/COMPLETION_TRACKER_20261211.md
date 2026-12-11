# 🚁 PX4 BRI completion tracker

**December 11, 2026 | IDS901-3 Fall 2026**

![Research roadmap](../assets/roadmap.svg)

| Milestone | Status |
|---|---|
| Environment and source integration | ✅ Verified |
| Compilation and artifact hash capture | ✅ Verified: 139 s, 1,196 steps |
| Software Bill of Materials (SBOM) | ✅ 249 packages; copied artifact hash verified |
| Upstream tests | ✅ 179/179 passed in serial regression; all 24 initial failures recovered and preserved |
| Simulation runtime | ✅ Validated; ULog readable; 3/3 checksums matched |
| Graceful simulation shutdown | ⚠️ Not verified; shutdown acknowledged, then Ctrl+C (exit 130); controlled follow-up planned |
| Original evidence archive | ✅ 32/32 checks passed locally |
| Publication screening and anonymization | ✅ Targeted screening completed; comprehensive manual review not independently confirmed |
| Telemetry exports | ✅ 112,370 records |
| Publication evidence integrity | ✅ 29/29 payload checks passed |
| GitHub documentation and visualizations | ✅ Baseline documentation published |
| GitHub evidence release | ✅ [v0.1.0-baseline](https://github.com/anne500/px4-bri-demo/releases/tag/v0.1.0-baseline) published |
| Remote evidence verification | ✅ 2/2 downloaded asset hashes matched; published digests confirmed |
| Local and remote synchronization | ✅ Verified at documentation checkpoint `ee11a46` |
| Independent private backup | 🟡 Pending |
| Controlled shutdown and concurrency investigation | ⬜ Planned |
| Automated reproduction scripts and GitHub CI | ⬜ Planned |
| Agent overlay and policy evaluation | ⬜ Planned |
| Comparative GenAI evaluation | ⬜ Planned |

## Scope and limitations

The conventional local baseline and selected evidence publication are complete for this term. No additional experimental runs were performed for this tracker update. Graceful shutdown was not verified; a separate controlled experiment is planned rather than replacing the original evidence. The public archive is a selected, anonymized derivative, not the full original archive. The original ULog remains private. The GitHub release is versioned but not immutable. Independent reproduction, independent private backup, CI and comparative GenAI evaluation remain outstanding.

## References

- [Frozen baseline](https://github.com/anne500/px4-bri-demo/commit/62b7b6f809baf566c176417d274a1d1f0092b300)
- [Baseline checkpoint](BASELINE_CHECKPOINT_20261211.md)
- [Simulation verification](SITL_VERIFICATION_20261211.md)
- [Evidence publication verification](EVIDENCE_PUBLICATION_20261211.md)
