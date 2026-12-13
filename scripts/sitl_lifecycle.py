"""Bounded, disarmed PX4 SITL lifecycle pilot (Linux)."""
import errno
import hashlib
import json
import os
from pathlib import Path
import pty
import re
import select
import shutil
import signal
import subprocess
import sys
import time

ANSI_CSI = re.compile(r"\x1b\[[0-?]*[ -/]*[@-~]")

def normalize_console(data):
    return ANSI_CSI.sub("", data.decode(errors="replace")).replace("\r\n", "\n").replace("\r", "\n")

def digest(path):
    with path.open("rb") as f:
        return hashlib.file_digest(f, "sha256").hexdigest()

def processes():
    rows = subprocess.check_output(
        ["ps", "-eo", "pid=,sid=,stat=,args="], text=True)
    return [line.strip().split(None, 3) for line in rows.splitlines()
            if len(line.strip().split(None, 3)) == 4]

def simulation_processes():
    return [r for r in processes() if not r[2].startswith("Z")
            and re.search(r"(^|/|\s)(px4|gz-sim)(\s|$)|\bgz sim\b", r[3])]

def members(sid):
    return [r for r in processes() if int(r[1]) == sid
            and not r[2].startswith("Z")]

def main():
    from pyulog import ULog
    source, run = map(Path, sys.argv[1:])
    build = source / "build/px4_sitl_default"
    binary = build / "bin/px4"
    logs = build / "rootfs/log"
    before = {p: digest(p) for p in logs.rglob("*.ulg")}
    if simulation_processes():
        raise RuntimeError("Existing simulation processes; refusing launch")
    env = {k: v for k, v in os.environ.items()
           if not k.startswith(("PX4_", "GZ_", "IGN_"))}
    env.update(HEADLESS="1", PX4_SIM_MODEL="gz_x500", GZ_IP="127.0.0.1",
               GZ_PARTITION="px4-bri-" + run.name)
    result = {"controller_version": 2, "status": "FAIL", "binary_sha256": digest(binary),
              "commands": {}, "cleanup": [], "old_logs_unchanged": False}
    master, slave = pty.openpty()
    proc = None
    started = time.monotonic()
    transcript = bytearray()
    with (run / "console.log").open("wb") as log:
        def pump(seconds):
            until = time.monotonic() + seconds
            while time.monotonic() < until:
                ready, _, _ = select.select([master], [], [],
                                             min(0.2, max(0, until-time.monotonic())))
                if ready:
                    try:
                        chunk = os.read(master, 65536)
                    except OSError as e:
                        if e.errno == errno.EIO:
                            return
                        raise
                    if not chunk:
                        return
                    log.write(chunk)
                    log.flush()
                    transcript.extend(chunk)
        def wait_text(pattern, start, timeout):
            deadline = time.monotonic() + timeout
            while time.monotonic() < deadline:
                pump(0.2)
                output = normalize_console(transcript[start:])
                if re.search(pattern, output):
                    return output
                if proc.poll() is not None:
                    break
            raise RuntimeError("Missing console evidence: " + pattern)
        try:
            proc = subprocess.Popen([str(binary)], cwd=build / "src/modules/simulation/gz_bridge",
                                    env=env, stdin=slave, stdout=slave, stderr=slave,
                                    start_new_session=True)
            os.close(slave)
            slave = None
            wait_text(r"pxh>", 0, 120)
            pump(15)
            for cmd, marker in [
                ("commander status", r"(?m)^INFO\s+\[commander\]\s+Disarmed[ \t]*$"),
                ("listener sensor_combined -n 3", r"TOPIC: sensor_combined instance 0 #3"),
                ("listener vehicle_local_position -n 3", r"TOPIC: vehicle_local_position instance 0 #3"),
                ("logger status", r"Full File Logging Running")]:
                start = len(transcript)
                os.write(master, (cmd + "\n").encode())
                wait_text(marker, start, 30)
                output = wait_text(marker + r"[\s\S]*pxh>", start, 15)
                result["commands"][cmd] = True
            shutdown_start = len(transcript)
            os.write(master, b"shutdown\n")
            deadline = time.monotonic() + 30
            while proc.poll() is None and time.monotonic() < deadline:
                pump(0.2)
            pump(0.5)
            result["natural_px4_exit_code"] = proc.poll()
            result["shutdown_acknowledged"] = "Exiting NOW." in normalize_console(transcript[shutdown_start:])
            if proc.poll() != 0 or not result["shutdown_acknowledged"]:
                raise RuntimeError("Natural PX4 shutdown not verified")
        except (Exception, KeyboardInterrupt) as exc:
            result["error"] = str(exc) or type(exc).__name__
        finally:
            if slave is not None:
                os.close(slave)
            if proc is not None:
                result["residual_before_cleanup"] = members(proc.pid)
                for sig in (signal.SIGTERM, signal.SIGKILL):
                    remaining = members(proc.pid)
                    if not remaining:
                        break
                    result["cleanup"].append(sig.name)
                    for row in remaining:
                        try:
                            if os.getsid(int(row[0])) == proc.pid:
                                os.kill(int(row[0]), sig)
                        except ProcessLookupError:
                            pass
                    deadline = time.monotonic() + 10
                    while members(proc.pid) and time.monotonic() < deadline:
                        pump(0.2)
                        proc.poll()
                result["residual_after_cleanup"] = members(proc.pid)
                result["final_px4_exit_code"] = proc.poll()
            os.close(master)
    try:
        result["remaining_simulation_processes"] = simulation_processes()
        result["old_logs_unchanged"] = all(p.is_file() and digest(p) == h for p,h in before.items())
        new = sorted(set(logs.rglob("*.ulg")) - set(before))
        if len(new) != 1:
            raise RuntimeError(f"Expected exactly one new ULog, found {len(new)}")
        archived = run / "telemetry.ulg"
        shutil.copyfile(new[0], archived)
        ulog = ULog(str(archived))
        result["ulog"] = {"sha256": digest(archived), "bytes": archived.stat().st_size,
                          "source_checksum_match": digest(new[0]) == digest(archived),
                          "file_corruption": bool(ulog.file_corruption),
                          "dropouts": len(ulog.dropouts), "datasets": len(ulog.data_list),
                          "duration_seconds": (ulog.last_timestamp-ulog.start_timestamp)/1e6,
                          "samples": {d.name: len(d.data["timestamp"]) for d in ulog.data_list
                                      if d.multi_id == 0 and d.name in
                                      ("sensor_combined", "vehicle_local_position")}}
        u = result["ulog"]
        if ("error" not in result and result.get("natural_px4_exit_code") == 0
                and result.get("shutdown_acknowledged")
                and not result.get("residual_after_cleanup")
                and not result["remaining_simulation_processes"]
                and "SIGKILL" not in result["cleanup"] and result["old_logs_unchanged"]
                and u["source_checksum_match"] and not u["file_corruption"]
                and u["dropouts"] == 0
                and all(u["samples"].get(t, 0) > 1 for t in
                        ("sensor_combined", "vehicle_local_position"))):
            result["status"] = "PASS"
    except Exception as exc:
        result["validation_error"] = str(exc)
    result["wall_seconds"] = round(time.monotonic()-started, 3)
    (run / "summary.json").write_text(json.dumps(result, indent=2)+"\n")
    print(json.dumps(result, indent=2))
    return 0 if result["status"] == "PASS" else 1

if __name__ == "__main__":
    sys.exit(main())
