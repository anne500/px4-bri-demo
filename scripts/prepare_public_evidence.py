"""Prepare a restricted public evidence candidate; never upload automatically."""
import csv
import json
import math
import os
from pathlib import Path
import re
import shutil
import sys
import tempfile
from package_evidence import RUNS, PIN, inventory, digest

SENSOR = ["gyro_rad[0]", "gyro_rad[1]", "gyro_rad[2]",
          "accelerometer_m_s2[0]", "accelerometer_m_s2[1]", "accelerometer_m_s2[2]"]
POSITION = ["x", "y", "z", "vx", "vy", "vz", "xy_valid", "z_valid",
            "v_xy_valid", "v_z_valid", "heading_good_for_control", "dist_bottom_valid"]
EXPECTED = {"sitl-20261213T045742Z-ihcOOz": (11304, 5653),
            "sitl-20261213T050736Z-djNrIg": (4167, 2085)}
PRIVATE_HASH = "87b3aa8d62a79076129b2250d95618499ad83f11f03406d142edbb6f52516463"
# Only structured text with a defined research purpose; free-form logs remain private.
SUSPECT = re.compile(r"ishani|desktop-2k6ovdm|/home/(?!researcher/)|/mnt/c/Users/|api[_-]?key|access[_-]?token|authorization:|password\s*[:=]|BEGIN.*PRIVATE KEY", re.I)

def selected(rel):
    p = Path(rel)
    return len(p.parts) == 1 and (
        rel in {"source-commit.txt", "submodules.txt", "trials.csv"}
        or p.suffix == ".metrics")

def main():
    from pyulog import ULog
    root = Path(__file__).resolve().parents[1]
    out = Path(sys.argv[1]).expanduser().resolve()
    if out == root or root in out.parents or out.exists():
        raise ValueError("Output must be a new directory outside repository")
    private = Path(sys.argv[2]).expanduser().resolve()
    if digest(private) != PRIVATE_HASH:
        raise ValueError("Private archive fingerprint mismatch")
    out.parent.mkdir(parents=True, exist_ok=True)
    stage = Path(tempfile.mkdtemp(prefix=".public-candidate-", dir=out.parent))
    records, withheld = [], []
    total_rows = 0
    try:
        for run, count in RUNS.items():
            directory = root / "runs" / run
            if directory.is_symlink():
                raise ValueError("Symlinked run directory")
            entries = inventory(directory, count)
            dest = stage / "runs" / run
            dest.mkdir(parents=True)
            for rel, h in sorted(entries.items()):
                original = directory / rel
                if selected(rel):
                    raw = original.read_text(encoding="utf-8")
                    if SUSPECT.search(raw):
                        raise ValueError("Selected text requires review: " + run + "/" + rel)
                    target = dest / rel
                    shutil.copyfile(original, target)
                    if digest(target) != h:
                        raise ValueError("Copied evidence hash mismatch")
                    records.append({"source": run + "/" + rel, "source_sha256": h,
                                    "output": target.relative_to(stage).as_posix(),
                                    "output_sha256": digest(target), "transform": "unchanged"})
                elif rel != "telemetry.ulg":
                    withheld.append({"source": run + "/" + rel, "source_sha256": h,
                                     "reason": "outside structured-text allowlist"})
            if run in EXPECTED:
                original = directory / "telemetry.ulg"
                ulog = ULog(str(original))
                if ulog.file_corruption or ulog.dropouts:
                    raise ValueError("ULog integrity check failed")
                origin = int(ulog.start_timestamp)
                for idx, (topic, fields) in enumerate([
                        ("sensor_combined", SENSOR), ("vehicle_local_position", POSITION)]):
                    data = ulog.get_dataset(topic, 0).data
                    ts = data["timestamp"]
                    n = len(ts)
                    if n != EXPECTED[run][idx] or any(len(data[f]) != n for f in fields):
                        raise ValueError("Unexpected telemetry shape")
                    target = dest / (topic + ".csv")
                    with target.open("w", newline="", encoding="utf-8") as f:
                        writer = csv.writer(f)
                        writer.writerow(["elapsed_sim_us"] + fields)
                        previous = None
                        for i, timestamp in enumerate(ts):
                            elapsed = int(timestamp) - origin
                            if elapsed < 0 or (previous is not None and elapsed <= previous):
                                raise ValueError("Invalid telemetry timestamp order")
                            previous = elapsed
                            vals = [data[field][i].item() for field in fields]
                            if not all(math.isfinite(v) for v in vals):
                                raise ValueError("Non-finite selected telemetry")
                            writer.writerow([elapsed] + vals)
                    records.append({"source": run + "/telemetry.ulg",
                                    "source_sha256": entries["telemetry.ulg"],
                                    "output": target.relative_to(stage).as_posix(),
                                    "output_sha256": digest(target),
                                    "transform": "allowlisted instance-0 CSV; relative to ULog start",
                                    "fields": ["elapsed_sim_us"] + fields, "rows": n})
                    total_rows += n
                withheld.append({"source": run + "/telemetry.ulg",
                                 "source_sha256": entries["telemetry.ulg"],
                                 "reason": "binary original private; selected CSV derivatives provided"})
            # Detect changes during preparation.
            if inventory(directory, count) != entries:
                raise ValueError("Original evidence changed during preparation")
        if total_rows != 23209:
            raise ValueError("Unexpected total telemetry rows")
        manifest = {"classification": "PUBLIC CANDIDATE; manual review required",
                    "source_commit": PIN, "private_archive_sha256": PRIVATE_HASH,
                    "runs": RUNS, "records": records, "withheld": withheld,
                    "telemetry_rows": total_rows,
                    "limitations": ["Selected structured evidence only",
                                    "Raw logs, XML, inventories and ULogs withheld",
                                    "Pattern screening is not a comprehensive privacy audit",
                                    "No publication approval implied"]}
        (stage / "PUBLIC_MANIFEST.json").write_text(json.dumps(manifest, indent=2)+"\n")
        (stage / "EVIDENCE_GUIDE.md").write_text(
            "# PX4 December 12 selected evidence candidate\n\n"
            "Six experiments; source revision and original hashes in PUBLIC_MANIFEST.json.\n"
            "CSV times are relative to each ULog start, in microseconds. Gyro rad/s, "
            "acceleration m/s^2, local position m and velocity m/s. "
            "Validity fields are logged flags, not proof of flight readiness. "
            "Original ULogs and free-form evidence are withheld. Review before publication.\n")
        files = sorted(p for p in stage.rglob("*") if p.is_file())
        for p in files:
            if SUSPECT.search(p.read_text(encoding="utf-8")):
                raise ValueError("Candidate screening match: " + p.name)
        (stage / "SHA256SUMS.txt").write_text("".join(
            digest(p) + "  " + p.relative_to(stage).as_posix() + "\n" for p in files))
        if out.exists():
            raise FileExistsError("Output appeared during preparation")
        stage.rename(out)
        print(json.dumps({"status": "PASS", "publication_approved": False,
                          "selected_outputs": len(records), "telemetry_rows": total_rows,
                          "withheld_records": len(withheld), "checksummed_files": len(files),
                          "output": str(out)}, indent=2))
    finally:
        if stage.exists():
            shutil.rmtree(stage)

if __name__ == "__main__":
    main()
