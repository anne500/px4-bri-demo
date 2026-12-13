"""Exercise real orchestration and finalizer with synthetic stage commands."""
import contextlib
import io
import json
import os
from pathlib import Path
import subprocess
import tempfile
import unittest
from unittest.mock import patch
import xml.etree.ElementTree as ET
import run_pipeline as pipeline
from finalize_evidence import finalize, verify

class PipelineTests(unittest.TestCase):
    def scenario(self, fault=None):
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp)
            source=root/"synthetic-source"
            source.mkdir()
            binary=source/"build/px4_sitl_default/bin/px4"
            sbom=source/"build/px4_sitl_default/px4_sitl_default.sbom.spdx.json"
            deps={f"dependency/{i}":f"{i+1:040x}" for i in range(46)}
            invoked=[]
            def integrate(*args):
                if fault=="integration":
                    raise ValueError("Synthetic integration failure")
                return deps
            def execute(argv, **kwargs):
                kind=dict((script,kind) for kind,script in pipeline.STAGES)[Path(argv[-1]).name]
                invoked.append(kind)
                run=root/"runs"/(kind+"-synthetic")
                run.mkdir()
                (run/"source-commit.txt").write_text(pipeline.PIN+"\n")
                (run/"submodules.txt").write_text("".join(f" {h} {p}\n" for p,h in deps.items()))
                rc=0
                if kind=="build":
                    binary.parent.mkdir(parents=True)
                    binary.write_bytes(b"synthetic binary")
                    sbom.write_text("{}")
                    (run/"build.log").write_text("synthetic build")
                    (run/"build.metrics").write_text("exit_code=0\n")
                    (run/"build-artifacts.sha256").write_text("".join(
                        pipeline.digest(p)+"  "+p.relative_to(source).as_posix()+"\n"
                        for p in (binary,sbom)))
                    if fault=="build":
                        rc=8
                elif kind=="tests":
                    for label in ("initial","regression"):
                        (run/(label+".log")).write_text("synthetic test")
                        (run/(label+".metrics")).write_text("exit_code=0\n")
                    (run/"outcome.txt").write_text("initial_exit_code=0\n")
                    suite=ET.Element("testsuite")
                    for i in range(178 if fault=="short_regression" else 179):
                        ET.SubElement(suite,"testcase",name=f"synthetic-{i}")
                    ET.ElementTree(suite).write(run/"regression.xml")
                    if fault=="test_failure":
                        rc=8
                    if fault=="artifact_change":
                        binary.write_bytes(b"changed synthetic binary")
                    if fault=="old_manifest_change":
                        (root/"runs/build-synthetic/build.log").write_text("changed")
                else:
                    (run/"console.log").write_text("synthetic simulation")
                    (run/"telemetry.ulg").write_bytes(b"synthetic telemetry, not a ULog")
                    summary={"status":"PASS","natural_px4_exit_code":0,
                             "shutdown_acknowledged":True,"old_logs_unchanged":True,
                             "remaining_simulation_processes":[],"residual_after_cleanup":[],
                             "commands":{str(i):True for i in range(4)},
                             "binary_sha256":pipeline.digest(binary),
                             "ulog":{"sha256":pipeline.digest(run/"telemetry.ulg"),
                                     "source_checksum_match":True,"file_corruption":False,
                                     "dropouts":0,"samples":{"sensor_combined":2,"vehicle_local_position":2}}}
                    if fault=="sitl_identity":
                        summary["binary_sha256"]="0"*64
                    (run/"summary.json").write_text(json.dumps(summary))
                with contextlib.redirect_stdout(io.StringIO()):
                    finalize(run,kind,rc)
                if fault=="tamper" and kind=="build":
                    (run/"build.log").write_text("tampered")
                return subprocess.CompletedProcess(argv,rc)
            with patch.object(pipeline,"ROOT",root), patch.dict(os.environ,{"PX4_DIR":str(source)}), patch.object(pipeline,"integration",side_effect=integrate), patch.object(pipeline.subprocess,"run",side_effect=execute), contextlib.redirect_stdout(io.StringIO()):
                rc=pipeline.main()
            out,=list((root/"runs").glob("pipeline-*"))
            report=json.loads((out/"pipeline.json").read_text())
            self.assertGreaterEqual(verify(out),1)
            self.assertFalse(report["release_authorized"])
            self.assertEqual(rc,0 if fault is None else 1)
            self.assertEqual(report["status"],"ELIGIBLE_FOR_REVIEW" if fault is None else "BLOCKED")
            expected={None:["build","tests","sitl"],"integration":[],"build":["build"],
                      "tamper":["build"],"test_failure":["build","tests"],
                      "short_regression":["build","tests"],"artifact_change":["build","tests"],
                      "sitl_identity":["build","tests","sitl"],"old_manifest_change":["build","tests","sitl"]}
            self.assertEqual(invoked,expected[fault])
            if fault:
                self.assertIn("error",report)
            print(f"SYNTHETIC {fault or 'success'}: {report['status']}; stages={invoked}")

    def test_success(self): self.scenario()
    def test_integration_failure(self): self.scenario("integration")
    def test_build_failure(self): self.scenario("build")
    def test_tamper(self): self.scenario("tamper")
    def test_test_failure(self): self.scenario("test_failure")
    def test_short_regression(self): self.scenario("short_regression")
    def test_artifact_change(self): self.scenario("artifact_change")
    def test_sitl_identity(self): self.scenario("sitl_identity")
    def test_old_manifest_change(self): self.scenario("old_manifest_change")

if __name__=="__main__":
    unittest.main()
