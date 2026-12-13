# SITL automation V2: successful local pilot

Run `sitl-20261213T050736Z-djNrIg`, December 12 local. Controller commit `34050edcf35e437ce72146a60aa551a6f3dc549e`. All four offline console regression tests passed (0.002 s). Live acceptance PASS, automation exit 0, all four observation commands verified, natural PX4 exit 0 and shutdown acknowledged. Residual Gazebo was identified and cleaned up by SIGTERM; no SIGKILL and no matching residual processes. Prior ULogs unchanged. New archived ULog checksum matched source, 3,805,456 bytes, 86 datasets, 16.676 s logged simulation time, zero recorded dropouts, no parser corruption flag, 4167 sensor and 2085 position samples.

## Comparison

| Metric | V1 | V2 |
|---|---:|---:|
| Acceptance | FAIL | PASS |
| Verified commands | 0/4 | 4/4 |
| Natural command shutdown verified | No | Yes |
| Automation exit | 1 | 0 |
| Wall seconds | 62.917 | 34.774 |
| Residual matching processes after cleanup | 0 | 0 |

The observed 44.73% shorter elapsed time is descriptive only: V1 incurred a console timeout. One V2 execution is not a reliability benchmark. Gazebo exit code was not independently captured. Raw console review and run-wide checksum verification remain pending. No hardware, flight, safety certification or GenAI efficacy claim.

Machine-readable [evidence](../evidence/sitl-automation-v2-20261212.json).
