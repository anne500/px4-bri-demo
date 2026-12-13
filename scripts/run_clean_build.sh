#!/usr/bin/env bash
# Fresh checkout pilot; never clean or overwrite the established baseline.
source "$(dirname "${BASH_SOURCE[0]}")/common.sh"
BASELINE="$PX4_DIR"
require_source
[[ $# == 1 ]] || { echo "Usage: $0 NEW_CHECKOUT_PATH" >&2; exit 2; }
CLEAN="$(realpath -m "$1")"
[[ ! -e "$CLEAN" && ! -L "$CLEAN" ]] || { echo "Checkout already exists" >&2; exit 1; }
case "$CLEAN/" in "$BASELINE/"*|"$ROOT/"*) echo "Use a separate sibling checkout" >&2; exit 1;; esac
[[ -d "$(dirname "$CLEAN")" ]] || exit 1
exec 9>"$ROOT/runs-concurrency.lock"
flock -n 9 || { echo "Another experiment holds the lock" >&2; exit 1; }
# WSL virtual capacity alone is not a physical storage guarantee.
df -h "$(dirname "$CLEAN")"
if [[ -d /mnt/c ]]; then
  df -h /mnt/c
  available=$(df -PB1 /mnt/c | awk 'NR==2 {print $4}')
  [[ "$available" -ge 21474836480 ]] || { echo "Less than 20 GiB Windows free; refusing pilot" >&2; exit 1; }
fi
new_run clean-build
umask 077
trap 'rc=$?; printf "exit_code=%s\n" "$rc" > "$RUN/outcome.txt"; (cd "$RUN" && find . -type f ! -name SHA256SUMS.txt -print0 | sort -z | xargs -0 -r sha256sum > SHA256SUMS.txt); exit "$rc"' EXIT
exe=build/px4_sitl_default/bin/px4
sbom=build/px4_sitl_default/px4_sitl_default.sbom.spdx.json
(cd "$BASELINE" && sha256sum "$exe" "$sbom") > "$RUN/baseline-artifacts.sha256"
record checkout git clone --no-local --no-checkout "$BASELINE" "$CLEAN"
record checkout-pin git -C "$CLEAN" checkout --detach "$PIN"
git -C "$CLEAN" remote set-url origin https://github.com/PX4/PX4-Autopilot.git
record submodules git -C "$CLEAN" submodule update --init --recursive --jobs 4
PX4_DIR="$CLEAN"
require_source
git -C "$CLEAN" submodule status --recursive > "$RUN/clean-submodules.txt"
cmp "$RUN/submodules.txt" "$RUN/clean-submodules.txt"
[[ ! -e "$CLEAN/build" ]] || { echo "Unexpected existing build directory" >&2; exit 1; }
printf 'fresh_build_directory_absent=true\nccache_disable=%s\njobs=%s\n' "$CCACHE_DISABLE" "${JOBS:-4}" > "$RUN/build-preconditions.txt"
{ uname -a; gcc --version; cmake --version; ninja --version; python3 --version; free -h; df -h "$CLEAN"; } > "$RUN/environment.txt"
cd "$CLEAN"
record clean-build make -j"${JOBS:-4}" px4_sitl_default
test -s "$exe"
test -s "$sbom"
sha256sum "$exe" "$sbom" > "$RUN/clean-artifacts.sha256"
python3 - "$BASELINE" "$CLEAN" "$RUN" <<'PY'
import hashlib,json,sys
from pathlib import Path
base,clean,run=map(Path,sys.argv[1:])
def digest(p):
    with p.open("rb") as f:
        return hashlib.file_digest(f,"sha256").hexdigest()
paths=["build/px4_sitl_default/bin/px4","build/px4_sitl_default/px4_sitl_default.sbom.spdx.json"]
result={}
for name in paths:
    a,b=base/name,clean/name
    result[name]={"baseline_sha256":digest(a),"clean_sha256":digest(b),"byte_identical":digest(a)==digest(b),"clean_bytes":b.stat().st_size}
for label,root in [("baseline",base),("clean",clean)]:
    result[label+"_sbom_packages"]=len(json.loads((root/paths[1]).read_text())["packages"])
(run/"comparison.json").write_text(json.dumps(result,indent=2)+"\n")
print(json.dumps(result,indent=2))
PY
require_source
(cd "$BASELINE" && sha256sum -c "$RUN/baseline-artifacts.sha256")
echo "PASS: fresh compilation and baseline artifact preservation; regression verification is a separate step"
