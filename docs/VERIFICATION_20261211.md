# ✅ Verification checkpoint | 2026-12-11

Source: user-provided terminal output from local WSL2 execution. Build started at 12:12:28 PST and completed at 12:14:47 PST. Final link of bin/px4 and all 1,196 reported build steps completed. Exit code 0.

Artifact hashes recorded locally:

- Executable: `b0e53b65ade638d9805686340a8fedff596af90058f0da52644505a87533d3ac`
- SBOM: `58e7f774fd16305bebe053d7a023c746e42fc66654347a16561c286121436c0b`

The SBOM was parsed as SPDX-2.3 with 249 packages. Git status was empty after moving the setup log. Java was not detected; pybind11 metadata warning did not block compilation. Copied SBOM checksum verification passed; selected publication artifacts are available in the evidence release. These are reported hashes, not independently rehashed by this repository.

Test run #1: 155 passed and 24 failed out of 179; 27.44 seconds reported CTest runtime. See [test baseline](TEST_BASELINE_20261211.md). No CI results, vulnerability assessment, repeat-build reproducibility or GenAI results are claimed.

Complete serial regression: 179/179 passed, CTest 88.64 s, exit 0. See [recovery report](TEST_RECOVERY_20261211.md). Initial failure remains part of the experimental record.

SITL runtime subsequently validated; see [SITL verification](SITL_VERIFICATION_20261211.md). Shutdown interrupted; ULog parsing succeeded with no detected corruption and all three simulation artifact checksums matched locally.

[Evidence publication verification](EVIDENCE_PUBLICATION_20261211.md).
