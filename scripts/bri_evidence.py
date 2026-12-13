"""Read-only, frozen historical evidence for the BRI agent pilot."""
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SOURCE_REVISION = "5f5e3d0f043103b698ab0fbb0aea2c74b162a035"
SOURCES = {
    "local": "evidence/pipeline-live-20261213.json",
    "hosted": "evidence/pipeline-hosted-20261213.json",
    "offline": "evidence/pipeline-offline-20261213.json",
}

def snapshot(root=ROOT):
    records = {}
    for name, relative in SOURCES.items():
        raw = (root/relative).read_bytes()
        records[name] = {"path":relative,"sha256":hashlib.sha256(raw).hexdigest(),
                         "record":json.loads(raw)}
    return {"schema_version":1,"scope":"historical research only",
            "reference_revision":SOURCE_REVISION,"release_authorized":False,
            "sources":records}

def integration_context(bundle):
    facts = []
    for name in ("local","hosted"):
        source=bundle["sources"][name]
        record=source["record"]
        stage=[s for s in record["stages"] if s["kind"]=="integration"]
        if len(stage)!=1:
            raise ValueError("Ambiguous integration evidence")
        for field,value,pointer in (
            ("source_commit",record["source_commit"],"/source_commit"),
            ("integration_status",stage[0]["status"],f"/stages/{record['stages'].index(stage[0])}/status"),
            ("submodules",stage[0]["submodules"],f"/stages/{record['stages'].index(stage[0])}/submodules")):
            facts.append({"id":name+"."+field,"value":value,"path":source["path"],
                          "sha256":source["sha256"],"pointer":pointer})
    return {"scope":bundle["scope"],"facts":facts,"release_authorized":False}

def validate_selection(output, context):
    """Model selects evidence IDs only; trusted code renders values."""
    if not isinstance(output,dict) or set(output)!={"evidence_ids"}:
        raise ValueError("Unexpected model output fields")
    ids=output["evidence_ids"]
    allowed={f["id"]:f for f in context["facts"]}
    if not isinstance(ids,list) or not all(isinstance(x,str) for x in ids):
        raise ValueError("Invalid evidence selection")
    if len(ids)!=len(set(ids)) or set(ids)!=set(allowed):
        raise ValueError("Missing, duplicate or unknown evidence IDs")
    return {"facts":[allowed[x] for x in ids],"scope":context["scope"],
            "release_authorized":False}

if __name__=="__main__":
    print(json.dumps(integration_context(snapshot()),indent=2))
