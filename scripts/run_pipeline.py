#!/usr/bin/env python3
"""Local sequential CI/CD research pilot; never publishes or deploys."""
import fcntl
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import tempfile
import time
import xml.etree.ElementTree as ET
from finalize_evidence import verify

ROOT = Path(__file__).resolve().parents[1]
PIN = "935addf1d6bec6e955b155494a52e7eb4b750eb3"
STAGES = (("build", "build_baseline.sh"), ("tests", "run_tests.sh"), ("sitl", "run_sitl.sh"))

def digest(path):
    with path.open("rb") as f:
        return hashlib.file_digest(f, "sha256").hexdigest()

def require(condition, message):
    if not condition:
        raise ValueError(message)

def integration(source, env):
    subprocess.run(["bash", "-c", 'source "$1"; require_source', "bash",
                    str(ROOT/"scripts/common.sh")], env=env, check=True)
    raw = subprocess.check_output(["git","-C",str(source),"submodule","status","--recursive"], text=True)
    rows = {}
    for line in raw.splitlines():
        m = re.fullmatch(r" ([0-9a-f]{40}) ([A-Za-z0-9_./-]+)(?: \(.*\))?", line)
        require(m is not None, "Invalid submodule identity")
        require(m[2] not in rows, "Duplicate submodule path")
        rows[m[2]] = m[1]
    require(len(rows)==46, "Expected 46 pinned submodules")
    return rows

def artifact_hashes(run, source):
    expected = {}
    for line in (run/"build-artifacts.sha256").read_text().splitlines():
        m = re.fullmatch(r"([a-f0-9]{64})  (build/px4_sitl_default/(?:bin/px4|px4_sitl_default\.sbom\.spdx\.json))",line)
        require(m is not None and m[2] not in expected, "Invalid artifact manifest")
        expected[m[2]]=m[1]
    require(len(expected)==2,"Expected binary and SBOM")
    require(all(digest(source/p)==h for p,h in expected.items()),"Build artifact changed")
    return expected

def check_stage(run, kind):
    count=verify(run)
    obj=json.loads((run/"finalization.json").read_text())
    require(obj=={"kind":kind,"execution_exit_code":0,"effective_exit_code":0,
                  "missing_or_empty_required":[]},"Stage finalization not successful")
    require((run/"source-commit.txt").read_text().strip()==PIN,"Stage source mismatch")
    if kind=="tests":
        require((run/"outcome.txt").read_text().strip()=="initial_exit_code=0","Initial test failure")
        cases=ET.parse(run/"regression.xml").getroot().findall(".//testcase")
        require(len(cases)==179 and not any(c.find(t) is not None for c in cases for t in ("failure","error","skipped")),"Regression not successful")
    if kind=="sitl":
        obj=json.loads((run/"summary.json").read_text())
        require(obj.get("status")=="PASS" and obj.get("natural_px4_exit_code")==0
                and obj.get("shutdown_acknowledged") is True
                and obj.get("old_logs_unchanged") is True
                and obj.get("remaining_simulation_processes")==[]
                and obj.get("residual_after_cleanup")==[]
                and len(obj.get("commands",{}))==4 and all(v is True for v in obj["commands"].values()),"SITL lifecycle not successful")
        u=obj["ulog"]
        require(u["sha256"]==digest(run/"telemetry.ulg") and u["source_checksum_match"] is True
                and u["file_corruption"] is False and u["dropouts"]==0
                and all(u["samples"].get(t,0)>1 for t in ("sensor_combined","vehicle_local_position")),"SITL telemetry not successful")
    return count

def main():
    os.umask(0o077)
    source=Path(os.environ.get("PX4_DIR",str(ROOT/"PX4-Autopilot"))).resolve()
    env=dict(os.environ,PX4_DIR=str(source),TEST_PARALLEL="1",JOBS="4")
    runs=ROOT/"runs"
    runs.mkdir(exist_ok=True)
    with (ROOT/"pipeline.lock").open("a") as lock:
        fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
        out=Path(tempfile.mkdtemp(prefix="pipeline-",dir=runs))
        print("Pipeline evidence:",out,flush=True)
        report={"source_commit":PIN,"status":"BLOCKED","release_authorized":False,"stages":[]}
        started=time.monotonic()
        try:
            deps=integration(source,env)
            (out/"integration.json").write_text(json.dumps(deps,indent=2)+"\n")
            report["stages"].append({"kind":"integration","status":"PASS","submodules":len(deps)})
            built=None
            for kind,script in STAGES:
                stage={"kind":kind,"status":"BLOCKED"}
                report["stages"].append(stage)
                require(integration(source,env)==deps,"Source dependencies changed")
                if built:
                    artifact_hashes(built,source)
                before=set(runs.iterdir())
                print("Running",kind,flush=True)
                with (out/(kind+".log")).open("w") as log:
                    proc=subprocess.run(["bash",str(ROOT/"scripts"/script)],env=env,stdout=log,stderr=subprocess.STDOUT)
                stage["exit_code"]=proc.returncode
                new=[p for p in set(runs.iterdir())-before if p.name.startswith(kind+"-")]
                require(len(new)==1 and new[0].is_dir() and not new[0].is_symlink(),"Cannot uniquely identify new stage run")
                run=new[0]
                stage["run"]=run.name
                stage["manifest_sha256"]=digest(run/"SHA256SUMS.txt")
                stage["checksums"]=verify(run)
                require(proc.returncode==0,"Stage execution failed")
                check_stage(run,kind)
                require(integration(source,env)==deps,"Source dependencies changed")
                if kind=="build":
                    built=run
                    report["artifact_hashes"]=artifact_hashes(run,source)
                else:
                    artifact_hashes(built,source)
                if kind=="sitl":
                    summary=json.loads((run/"summary.json").read_text())
                    require(summary["binary_sha256"]==report["artifact_hashes"]["build/px4_sitl_default/bin/px4"],"SITL binary identity mismatch")
                stage["status"]="PASS"
            for stage in report["stages"][1:]:
                run=runs/stage["run"]
                require(digest(run/"SHA256SUMS.txt")==stage["manifest_sha256"],"Stage manifest changed")
                check_stage(run,stage["kind"])
            report["status"]="ELIGIBLE_FOR_REVIEW"
        except Exception as exc:
            report["error"]=str(exc)
        finally:
            report["wall_seconds"]=round(time.monotonic()-started,3)
            (out/"pipeline.json").write_text(json.dumps(report,indent=2)+"\n")
            files=sorted(p for p in out.iterdir() if p.is_file())
            (out/"SHA256SUMS.txt").write_text("".join(digest(p)+"  "+p.name+"\n" for p in files))
            verify(out)
            print(json.dumps(report,indent=2))
        return 0 if report["status"]=="ELIGIBLE_FOR_REVIEW" else 1

if __name__=="__main__":
    raise SystemExit(main())
