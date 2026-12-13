"""Export allowlisted hosted results; never upload raw logs or telemetry."""
import json
from pathlib import Path
from finalize_evidence import verify

def main():
    out=Path("hosted-evidence")
    out.mkdir(exist_ok=True)
    runs=list(Path("runs").glob("pipeline-*"))
    result={"pipeline_status":"NOT_COMPLETED","release_authorized":False}
    if len(runs)==1:
        run=runs[0]
        try:
            count=verify(run)
            data=json.loads((run/"pipeline.json").read_text())
            result.update(pipeline_status=data["status"], source_commit=data["source_commit"],
                          wall_seconds=data["wall_seconds"], pipeline_checksums=count,
                          stages=[{k:s[k] for k in ("kind","status","exit_code","submodules","checksums","manifest_sha256") if k in s} for s in data["stages"]],
                          artifact_hashes=data.get("artifact_hashes",{}))
        except (OSError, ValueError, KeyError):
            result["pipeline_status"]="EVIDENCE_INVALID"
    (out/"result.json").write_text(json.dumps(result,indent=2)+"\n")
    print(json.dumps(result,indent=2))
    return 0

if __name__=="__main__":
    raise SystemExit(main())
