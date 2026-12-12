#!/usr/bin/env bash
source "$(dirname "${BASH_SOURCE[0]}")/common.sh"
if [[ ! -e "$PX4_DIR" ]]; then
  git clone --branch v1.18.0 --single-branch --recursive https://github.com/PX4/PX4-Autopilot.git "$PX4_DIR"
fi
require_source
echo "Pinned upstream source verified: $PIN"
if [[ "${1:-}" == "--install-deps" ]]; then
  new_run setup
  cd "$PX4_DIR"
  record dependencies bash Tools/setup/ubuntu.sh --no-nuttx
  dpkg-query -W > "$RUN/ubuntu-packages.txt"
  python3 -m pip freeze > "$RUN/python-packages.txt"
elif [[ $# != 0 ]]; then
  echo "Usage: $0 [--install-deps]" >&2; exit 2
fi
