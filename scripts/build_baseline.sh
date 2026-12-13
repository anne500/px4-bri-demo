#!/usr/bin/env bash
source "$(dirname "${BASH_SOURCE[0]}")/common.sh"
require_source
new_run build
enable_evidence_finalization build
cd "$PX4_DIR"
record build make -j"${JOBS:-4}" px4_sitl_default
exe=build/px4_sitl_default/bin/px4
sbom=build/px4_sitl_default/px4_sitl_default.sbom.spdx.json
test -s "$exe"
test -s "$sbom"
sha256sum "$exe" "$sbom" > "$RUN/build-artifacts.sha256"
python3 -c 'import json,sys; print("sbom_packages="+str(len(json.load(open(sys.argv[1]))["packages"])))' "$sbom" >> "$RUN/build.metrics"
