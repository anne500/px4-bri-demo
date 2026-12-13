"""Analyze CTest JUnit outcomes without treating missing data as passes."""
import csv
import json
import sys
from pathlib import Path
import xml.etree.ElementTree as ET

def analyze(run):
    inventory = json.loads((run / "inventory.json").read_text())
    expected = {t["name"] for t in inventory["tests"]}
    if len(expected) != 179:
        raise ValueError("Unexpected inventory")
    results = []
    with (run / "trials.csv").open(newline="") as stream:
        for row in csv.DictReader(stream):
            label = f"trial-{row['trial']}-j{row['parallelism']}"
            root = ET.parse(run / f"{label}.xml").getroot()
            cases = root.findall(".//testcase")
            names = [c.attrib["name"] for c in cases]
            if len(names) != len(expected) or set(names) != expected:
                raise ValueError(f"Incomplete or mismatched test inventory: {label}")
            failed = []
            skipped = []
            conflicts = []
            for case in cases:
                name = case.attrib["name"]
                if case.find("skipped") is not None:
                    skipped.append(name)
                elif any(case.find(t) is not None for t in ("failure", "error")):
                    failed.append(name)
                    if "PX4 server already running for instance 0" in " ".join(case.itertext()):
                        conflicts.append(name)
            log = (run / f"{label}.log").read_text(errors="replace")
            metrics = dict(line.split("=", 1) for line in (run / f"{label}.metrics").read_text().splitlines())
            results.append(dict(trial=row["trial"], parallelism=int(row["parallelism"]),
                exit_code=int(row["exit_code"]), total=len(cases), passed=len(cases)-len(failed)-len(skipped),
                failed=len(failed), skipped=len(skipped), failed_names=failed,
                instance_conflict_names=conflicts, conflict_log_occurrences=log.count("PX4 server already running for instance 0"),
                wall_seconds=int(metrics["wall_seconds"]), recovery=row["trial"]=="10"))
    (run / "summary.json").write_text(json.dumps(results, indent=2)+"\n")
    for r in results:
        print(f"Trial {r['trial']} j={r['parallelism']}: {r['passed']}/{r['total']} passed; {r['failed']} failed; {r['skipped']} skipped; {r['wall_seconds']}s; exit={r['exit_code']}")
    if len(results) != 10:
        raise SystemExit("Incomplete experimental sequence")
    if results[-1]["passed"] != 179 or results[-1]["exit_code"] != 0:
        raise SystemExit("Final serial recovery did not pass")
if __name__ == "__main__":
    analyze(Path(sys.argv[1]))
