# SITL lifecycle follow-up

Use existing pinned PX4 checkout and headless Gazebo x500. No hardware, arming, flight commands, or external vehicle connection. Before launch record source pin, process inventory and existing ULog inventory. Observe startup and disarmed state, sensor and position samples, and logger status. Request shutdown once through PX4 shell, then observe launcher and child processes without sending another signal for a bounded interval. If still active, record that fact and perform controlled cleanup only of the launched session. A shutdown request or log message alone is not a clean exit. Record launcher exit code, residual processes and newly created ULog integrity separately. Preserve prior evidence unchanged. Automation implementation pending inspection of actual launcher behavior.

Manual direct-launch experiment completed; see [results](SITL_LIFECYCLE_RESULTS_20261212.md). Automation pending.
