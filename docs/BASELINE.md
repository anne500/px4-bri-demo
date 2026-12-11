# 🔬 Baseline reproduction protocol

Observed environment: Ubuntu 24.04.3 LTS (WSL2), Ryzen 7 5825U, 16 logical processors, 7.4 GiB WSL RAM, GCC 13.3.0, Python 3.12.3, CMake 3.28.3, Ninja 1.11.1, Gazebo Sim 8.16.0.

```bash
git clone --branch v1.18.0 --single-branch --recursive https://github.com/PX4/PX4-Autopilot.git
cd PX4-Autopilot
test "$(git rev-parse HEAD)" = 935addf1d6bec6e955b155494a52e7eb4b750eb3 || exit 1
bash Tools/setup/ubuntu.sh --no-nuttx
export PATH="$HOME/.local/bin:$PATH"
export CCACHE_DISABLE=1
set -o pipefail
make -j4 px4_sitl_default 2>&1 | tee ../build.log
```

Use a fresh checkout for cold build trials. Record full package inventory, commit, submodules, start/end timestamps and exit code. Verify executable presence and hash, SBOM hash and package count. Preserve failed runs. The protocol is based on the observed local commands; independent reproduction is pending. Package versions may change when installing from live repositories.
