# Automated source and build verification | December 12, 2026

Implementation: `e70e7e4`. Run: `build-20261212T234310Z-Tv2b55`. Source pin verified against existing checkout; no dependency reinstall. All four Bash syntax checks, two JSON files and ten SVG files passed local checks before execution.

```bash
export PX4_DIR=/path/to/existing/PX4-Autopilot
bash scripts/setup_environment.sh
bash scripts/build_baseline.sh
```

| Metric | Observed |
|---|---|
| Exit code | 0 |
| Wall seconds | 1 |
| Ninja | no work to do |
| SBOM packages | 249 |
| Existing artifact hashes | 2/2 match December 11 baseline |

See [structured evidence](../evidence/automation-build-20261212.json). Five local evidence files: build.log, build.metrics, build-artifacts.sha256, source-commit.txt, submodules.txt. Results transcribed from supplied terminal output; raw files not independently retrieved. This is an incremental no-op, not a cold build, speedup, or independent reproducibility demonstration. Next: automated regression. Original release unchanged.
