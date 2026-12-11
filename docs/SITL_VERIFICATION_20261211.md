# 🚁 SITL verification | 2026-12-11

Observed command: `HEADLESS=1 make px4_sitl gz_x500`. PX4 v1.18.0, pinned source commit as in baseline.json, Gazebo Sim 8.16.0. World ready, X500 model spawned, bridge and lockstep initialized, startup script returned successfully.

Commander: disarmed, Hold, no failsafe. Three samples each of sensor_combined and vehicle_local_position were supplied. Timestamp increments of 4000 and 8000 microseconds imply 250 Hz and 125 Hz over these short samples only. Position and velocity validity flags true. Heading good for control and distance-bottom validity false; GCS disconnected. SDF and LED warnings recorded. No flight or ground-truth accuracy evaluation.

Logger status: 201 subscriptions, 57.64 MiB written, average 216.62 KiB/s, zero reported dropouts since previous status, maximum buffer usage 39894 / 1024000 bytes.

Shutdown command returned Exiting NOW, followed by Ctrl+C. Exit 130, no matching PX4 or Gazebo processes found at verification, clean source tree. Graceful shutdown not established. Final ULog 66458418 bytes. Subsequent local pyulog parsing succeeded with no detected corruption. Checksums and samples in [sitl.json](../evidence/sitl.json) are transcribed from supplied terminal output; raw files remain local. Completion timestamp records post-run inspection rather than runtime duration.

This is a runtime integration smoke test, not flight readiness, release authorization or formal GenAI evaluation.

## ✅ Final ULog verification

| Metric | Observed value |
|---|---:|
| Logged simulation duration | 299.652 s |
| Logged datasets | 86 |
| Recorded dropout events | 0 |
| Parser-detected corruption | False |
| sensor_combined samples (instance 0) | 74,913 |
| vehicle_local_position samples (instance 0) | 37,457 |
| Simulation artifact SHA-256 rechecks | 3/3 OK |

Counts divided by the full logged duration approximate 250 Hz and 125 Hz, consistent with short-window observations; exact topic-specific rates and continuity were not independently analyzed. The parser result does not prove all intended final records were written. Graceful shutdown remains unverified. Raw artifacts remain local.

Selected telemetry exports are available in [v0.1.0-baseline](https://github.com/anne500/px4-bri-demo/releases/tag/v0.1.0-baseline). Original binary remains private.
