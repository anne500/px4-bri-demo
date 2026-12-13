"""Verify disjoint partition coverage and summarize each trial."""
import csv
import json
import re
import sys
from pathlib import Path
import xml.etree.ElementTree as ET

def analyze(run):
    inventory = json.loads((run / "inventory.json").read_text())["tests"]
    expected = {t["name"] for t in inventory}
    if len(inventory) != 179 or len(expected) != 179:
        raise ValueError("Unexpected inventory")
    shared = {n for n in expected if re.search(r"^(sitl-|posix_|dyn$)", n)}
    partitions = {"serial": shared, "parallel": expected - shared}
    with (run / "trials.csv").open(newline="") as f:
        rows = list(csv.DictReader(f))
    if [(r["trial"], r["group"]) for r in rows] != [(t,g) for t in ("01","02","03") for g in ("parallel","serial")]:
        raise ValueError("Incomplete or duplicate trials")
    results = []
    for row in rows:
        label = f"trial-{row['trial']}-{row['group']}"
        root = ET.parse(run / f"{label}.xml").getroot()
        cases = root.findall(".//testcase")
        names = [c.attrib["name"] for c in cases]
        if len(names) != len(set(names)) or set(names) != partitions[row["group"]]:
            raise ValueError(f"Coverage mismatch: {label}")
        bad = [c.attrib["name"] for c in cases if any(c.find(t) is not None for t in ("failure","error","skipped"))]
        metrics = dict(s.split("=",1) for s in (run / f"{label}.metrics").read_text().splitlines())
        results.append(dict(trial=row["trial"],group=row["group"],total=len(cases),passed=len(cases)-len(bad),unsuccessful_names=bad,exit_code=int(row["exit_code"]),wall_seconds=int(metrics["wall_seconds"])))
    totals = []
    for trial in ("01","02","03"):
        parts = [r for r in results if r["trial"] == trial]
        totals.append(dict(trial=trial,passed=sum(r["passed"] for r in parts),total=sum(r["total"] for r in parts),wall_seconds=sum(r["wall_seconds"] for r in parts),success=all(not r["unsuccessful_names"] and r["exit_code"]==0 for r in parts)))
    summary = dict(partition_sizes={g:len(n) for g,n in partitions.items()},groups=results,trials=totals)
    (run / "summary.json").write_text(json.dumps(summary,indent=2)+"\n")
    print(json.dumps(summary,indent=2))
    if not all(t["success"] for t in totals):
        raise SystemExit("At least one partitioned trial failed")

if __name__ == "__main__":
    analyze(Path(sys.argv[1]))
