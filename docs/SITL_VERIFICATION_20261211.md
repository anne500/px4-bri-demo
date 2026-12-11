# 🚁 SITL verification | 2026-12-11

Observed command: `HEADLESS=1 make px4_sitl gz_x500`. PX4 v1.18.0, pinned source commit as in baseline.json, Gazebo Sim 8.16.0. World ready, X500 model spawned, bridge and lockstep initialized, startup script returned successfully.

Commander: disarmed, Hold, no failsafe. Three samples each of sensor_combined and vehicle_local_position were supplied. Timestamp increments of 4000 and 8000 microseconds imply 250 Hz and 125 Hz over these short samples only. Position and velocity validity flags true. Heading good for control and distance-bottom validity false; GCS disconnected. SDF and LED warnings recorded. No flight or ground-truth accuracy evaluation.

Logger status: 201 subscriptions, 57.64 MiB written, average 216.62 KiB/s, zero reported dropouts since previous status, maximum buffer usage 39894 / 1024000 bytes.

Shutdown command returned Exiting NOW, followed by Ctrl+C. Exit 130, no matching PX4 or Gazebo processes found at verification, clean source tree. Graceful shutdown not established. Final ULog 66458418 bytes. Its structural readability remains unverified. Checksums and samples in [sitl.json](../evidence/sitl.json) are transcribed from supplied terminal output; raw files remain local. Completion timestamp records post-run inspection rather than runtime duration.

This is a runtime integration smoke test, not flight readiness, release authorization or formal GenAI evaluation.
