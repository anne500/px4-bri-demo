# Direct-launch SITL lifecycle results, December 12, 2026

Pinned source: `935addf1d6bec6e955b155494a52e7eb4b750eb3`. Gazebo Harmonic 8.16.0, X500, headless. Direct binary invocation from generated gz_bridge working directory, using absolute path. Initial relative path attempt failed before startup; corrected absolute invocation succeeded.

## Observations
- Startup succeeded; vehicle disarmed, Hold, no active failsafe. Heading-good-for-control and distance-to-ground validity false.
- Three sensor and position samples showed 4 ms and 8 ms intervals respectively. Logger reported 201 subscriptions and zero dropouts since status.
- PX4 shell shutdown returned naturally with exit 0. Gazebo PID 100697 remained active; targeted SIGTERM followed by five seconds produced an empty matching process listing.
- New ULog 245705130 bytes, 1109.084 s logged simulation time, 86 datasets, zero recorded dropouts, no parser corruption flag, 277251 sensor and 138633 position samples. Average rates 249.983 and 124.998 Hz.
- New and original ULog checksums revalidated; source status clean.

## Interpretation
Compared with December 11 launcher exit 130, this manual run establishes natural PX4 exit and separate Gazebo cleanup. It does not establish causal attribution to Make/Ninja, Gazebo exit code, complete final log writes, or independent reproduction. No flight or arming experiment. Raw telemetry remains local. Automated controller remains pending live verification.

Machine-readable record: [sitl-lifecycle-20261212.json](../evidence/sitl-lifecycle-20261212.json).

Local archive copy `archive/20261212-lifecycle/telemetry/04_26_15.ulg` verified against the recorded SHA-256; archive disk usage approximately 235 MiB. Same-drive copy, not independent backup or public raw evidence.
