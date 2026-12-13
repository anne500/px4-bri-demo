"""Create a restricted public candidate directly from the frozen private archive."""
import csv
import hashlib
import json
import math
import os
from pathlib import Path
import re
import shutil
import sys
import tarfile
import tempfile
import xml.etree.ElementTree as ET
from package_reproducibility_evidence import RUNS, PIN, digest

SENSOR = ["gyro_rad[0]", "gyro_rad[1]", "gyro_rad[2]",
          "accelerometer_m_s2[0]", "accelerometer_m_s2[1]", "accelerometer_m_s2[2]"]
POSITION = ["x", "y", "z", "vx", "vy", "vz", "xy_valid", "z_valid",
            "v_xy_valid", "v_z_valid", "heading_good_for_control", "dist_bottom_valid"]

EXPECTED = {"sitl-20261213T065355Z-NYDtAn": (4181, 2091),
            "sitl-20261213T072304Z-6WBt0l": (4162, 2082)}
PRIVATE_HASH = "8fab66beff57f7549273437d9082d8f6480bdd35cbba76181bc875060361dc78"
SUSPECT = re.compile(r"/home/|/mnt/c/|DESKTOP-|[A-Z]:\\Users\\|api[_-]?key|access[_-]?token|authorization:|password\s*[:=]|BEGIN.*PRIVATE KEY|gh[pousr]_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{20,}|AKIA[A-Z0-9]{16}|sk-[A-Za-z0-9_-]{20,}", re.I)
METRICS = {"checkout-pin.metrics", "checkout.metrics", "submodules.metrics",
           "clean-build.metrics", "prior-integrity.metrics", "prior-source-identity.metrics",
           "source-identity.metrics", "initial.metrics", "regression.metrics", "build.metrics"}
ARTIFACTS = {"baseline-artifacts.sha256", "clean-artifacts.sha256", "build-artifacts.sha256"}

def relative_times(timestamps, origin):
    """Preserve signed offsets and reject non-increasing sample order."""
    values = [int(t) - int(origin) for t in timestamps]
    if any(b <= a for a, b in zip(values, values[1:])):
        raise ValueError("Invalid telemetry timestamp order")
    return values

def main():
    from pyulog import ULog
    os.umask(0o077)
    root = Path(__file__).resolve().parents[1]
    out = Path(sys.argv[1]).expanduser().resolve()
    private = Path(sys.argv[2]).expanduser().resolve()
    if out == root or root in out.parents or out.exists():
        raise ValueError("Require new output directory outside repository")
    if digest(private) != PRIVATE_HASH:
        raise ValueError("Private archive fingerprint mismatch")
    out.parent.mkdir(parents=True, exist_ok=True)
    stage = Path(tempfile.mkdtemp(prefix=".repro-public-", dir=out.parent))
    records, withheld = [], []
    total_rows = 0
    try:
        with tarfile.open(private, "r:gz") as tar:
            members = tar.getmembers()
            names = [m.name for m in members]
            meta = json.load(tar.extractfile("PACKAGE_MANIFEST.json"))
            index = meta["sha256"]
            if (len(names) != 96 or len(set(names)) != 96 or
                not all(m.isfile() for m in members) or
                set(names) != set(index) | {"PACKAGE_MANIFEST.json"} or
                meta["run_counts"] != RUNS or meta["source_commit"] != PIN or len(index) != 95):
                raise ValueError("Archive inventory mismatch")
            def read(name):
                raw = tar.extractfile(name).read()
                if hashlib.sha256(raw).hexdigest() != index[name]:
                    raise ValueError("Archived digest mismatch")
                return raw
            for name in index:
                read(name)
            for run, count in RUNS.items():
                prefix = "runs/" + run + "/"
                entries = [n for n in index if n.startswith(prefix)]
                if len(entries) != count + 1:
                    raise ValueError("Run inventory mismatch")
                dest = stage / "runs" / run
                dest.mkdir(parents=True)
                def emit(rel, output, raw, transform):
                    target = dest / output
                    target.write_bytes(raw)
                    records.append({"source":run+"/"+rel,"source_sha256":index[prefix+rel],
                                    "output":target.relative_to(stage).as_posix(),
                                    "output_sha256":digest(target),"transform":transform})
                for name in sorted(entries):
                    rel = name[len(prefix):]
                    if rel == "source-commit.txt":
                        raw = read(name)
                        if raw.decode().strip() != PIN:
                            raise ValueError("Source mismatch")
                        emit(rel,rel,raw,"unchanged")
                    elif rel in {"submodules.txt","clean-submodules.txt"}:
                        rows = []
                        for line in read(name).decode().splitlines():
                            m = re.fullmatch(r" ([0-9a-f]{40}) ([A-Za-z0-9_./-]+)(?: \(.*\))?",line)
                            if not m:
                                raise ValueError("Unexpected submodule record")
                            rows.append(m[1]+"  "+m[2])
                        if len(rows)!=46 or len(set(rows))!=46:
                            raise ValueError("Unexpected dependency inventory")
                        emit(rel,rel,("\n".join(sorted(rows))+"\n").encode(),"canonical hash/path; descriptions omitted")
                    elif rel in METRICS or rel=="outcome.txt":
                        raw = read(name)
                        if not all(re.fullmatch(r"[a-z_]+=-?[0-9]+",line) for line in raw.decode().splitlines()):
                            raise ValueError("Unexpected metric format: "+rel)
                        emit(rel,rel,raw,"unchanged numeric records")
                    elif rel in ARTIFACTS:
                        raw = read(name)
                        if not all(re.fullmatch(r"[a-f0-9]{64}  build/px4_sitl_default/(?:bin/px4|px4_sitl_default\.sbom\.spdx\.json)",line) for line in raw.decode().splitlines()):
                            raise ValueError("Unexpected artifact record")
                        emit(rel,rel,raw,"unchanged artifact fingerprints")
                    elif rel=="finalization.json":
                        obj=json.loads(read(name))
                        clean={k:obj[k] for k in ("kind","execution_exit_code","effective_exit_code","missing_or_empty_required")}
                        if clean["kind"] not in ("build","tests","sitl") or clean["missing_or_empty_required"]!=[] or any(type(clean[k]) is not int for k in ("execution_exit_code","effective_exit_code")):
                            raise ValueError("Unexpected finalization result")
                        emit(rel,rel,(json.dumps(clean,indent=2)+"\n").encode(),"selected outcome fields")
                    elif rel=="regression.xml":
                        cases=ET.fromstring(read(name)).findall(".//testcase")
                        bad=sum(any(c.find(t) is not None for t in ("failure","error","skipped")) for c in cases)
                        if len(cases)!=179 or bad:
                            raise ValueError("Unexpected regression result")
                        emit(rel,"regression-counts.json",(json.dumps({"cases":len(cases),"passed":len(cases)-bad,"unsuccessful":bad},indent=2)+"\n").encode(),"aggregate XML results; raw XML withheld")
                    elif rel=="telemetry.ulg":
                        continue
                    else:
                        withheld.append({"source":run+"/"+rel,"source_sha256":index[name],"reason":"outside public allowlist"})
                if run in EXPECTED:
                    with tempfile.TemporaryDirectory(prefix="px4-private-") as temp:
                        original=Path(temp)/"telemetry.ulg"
                        original.write_bytes(read(prefix+"telemetry.ulg"))
                        ulog=ULog(str(original))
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
                        offsets = relative_times(ts, origin)
                        target = dest / (topic + ".csv")
                        with target.open("w", newline="", encoding="utf-8") as f:
                            writer = csv.writer(f)
                            writer.writerow(["elapsed_sim_us"] + fields)
                            for i, elapsed in enumerate(offsets):
                                vals = [data[field][i].item() for field in fields]
                                if not all(math.isfinite(v) for v in vals):
                                    raise ValueError("Non-finite selected telemetry")
                                writer.writerow([elapsed] + vals)
                        records.append({"source": run + "/telemetry.ulg",
                                        "source_sha256": index[prefix+"telemetry.ulg"],
                                        "output": target.relative_to(stage).as_posix(),
                                        "output_sha256": digest(target),
                                        "transform": "allowlisted instance-0 CSV; relative to ULog start",
                                        "fields": ["elapsed_sim_us"] + fields, "rows": n,
                                        "negative_relative_timestamps": sum(t < 0 for t in offsets),
                                        "minimum_relative_us": min(offsets),
                                        "maximum_relative_us": max(offsets)})
                        total_rows += n

                    withheld.append({"source":run+"/telemetry.ulg","source_sha256":index[prefix+"telemetry.ulg"],"reason":"raw binary withheld; selected CSV derived"})
        if total_rows != 12516 or digest(private)!=PRIVATE_HASH:
            raise ValueError("Telemetry count or archive identity mismatch")
        manifest={"classification":"PUBLIC CANDIDATE; manual review required","source_commit":PIN,
                  "private_archive_sha256":PRIVATE_HASH,"runs":RUNS,"records":records,"withheld":withheld,
                  "telemetry_rows":total_rows}
        (stage/"PUBLIC_MANIFEST.json").write_text(json.dumps(manifest,indent=2)+"\n")
        (stage/"EVIDENCE_GUIDE.md").write_text(
            "# PX4 reproducibility evidence candidate\n\nEight experiments. Original hashes and transformations in PUBLIC_MANIFEST.json. "
            "CSV elapsed_sim_us is a signed offset in microseconds from each ULog start; negative values are retained. The finalizer position dataset has one sample at -4000 us. No rows are dropped or reordered. Gyro rad/s, acceleration m/s^2, local position m, velocity m/s. "
            "Validity flags are observations, not flight readiness. Raw logs, XML and binary ULogs remain private. "
            "Regression counts describe repeated executions, not unique tests. Manual review required.\n")
        files=sorted(p for p in stage.rglob("*") if p.is_file())
        for f in files:
            if SUSPECT.search(f.read_text()):
                raise ValueError("Candidate privacy pattern match: "+f.name)
        (stage/"SHA256SUMS.txt").write_text("".join(digest(f)+"  "+f.relative_to(stage).as_posix()+"\n" for f in files))
        if out.exists():
            raise FileExistsError("Output already exists")
        stage.rename(out)
        print(json.dumps({"status":"PASS","publication_approved":False,"selected_outputs":len(records),
                          "withheld_records":len(withheld),"telemetry_rows":total_rows,
                          "checksummed_files":len(files)},indent=2))
    finally:
        if stage.exists():
            shutil.rmtree(stage)

if __name__=="__main__":
    main()
