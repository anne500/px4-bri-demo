"""Validate research repository structure, JSON syntax, and SVG syntax.

This does not compile or test upstream PX4 or reproduce the experiments.
"""
import json
from pathlib import Path
import xml.etree.ElementTree as ET

root = Path(__file__).resolve().parents[1]
required = [
    "README.md", "docs/RESEARCH_HISTORY.md",
    "docs/COMPLETION_TRACKER_20261211.md",
    "docs/EVIDENCE_PUBLICATION_20261211.md",
    "evidence/baseline.json", "evidence/sitl.json",
]
for name in required:
    path = root / name
    if not path.is_file() or not path.stat().st_size:
        raise SystemExit(f"Missing or empty: {name}")
for path in sorted((root / "evidence").glob("*.json")):
    json.loads(path.read_text(encoding="utf-8"))
    print(f"PASS JSON: {path.relative_to(root)}")
for path in sorted((root / "assets").glob("*.svg")):
    ET.parse(path)
    print(f"PASS SVG: {path.relative_to(root)}")
print("PASS: research repository structural checks")
