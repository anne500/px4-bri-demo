# SITL automation pilot

Run `PX4_DIR=/path/to/PX4-Autopilot bash scripts/run_sitl.sh` on the existing Linux build. PyULog required. Do not run alongside other simulator jobs. The controller uses a PTY, a separate session, a unique Gazebo partition and bounded prompt/command waits. Only read-only console observations and shutdown are issued. Cleanup signals target members of the launched session, not arbitrary matching processes. SIGKILL fallback is a failed acceptance result. New ULog copied to run directory, prior ULogs hashed before and after. Summary distinguishes natural PX4 exit from managed cleanup. Gazebo exit code is not independently captured. This is a first implementation pending live verification; no claim of production reliability or hardware safety.

## V2 correction

See [V1 results](SITL_AUTOMATION_V1_RESULTS.md). Run `python3 scripts/test_sitl_console.py` before the live pilot. Raw console retained; ANSI CSI normalized for parsing only. V2 live validation pending.

V2 local pilot passed all four offline tests and live acceptance. See [V2 results](SITL_AUTOMATION_V2_RESULTS.md). Normalized console review and all five local checksum checks passed.
