"""Build V1.1: explicit structured output constraint, unchanged V1 policy and validation."""
import copy
import evaluate_build_v1 as v1
from evaluate_build_v1 import ROOT, MODEL, DIGEST, REV, load, references, baseline, separate, valid, require, request, check_model, save
import argparse
import hashlib
import json
import os
from pathlib import Path
import tempfile
import time

def payload(evidence):
    p=v1.payload(evidence)
    p["format"]={
        "type":"object",
        "properties":{
            "decision":{"type":"string","enum":["PASS","REVIEW","BLOCKED"]},
            "diagnosis":{"type":"string","minLength":1},
            "citations":{"type":"array","minItems":1,"uniqueItems":True,
                         "items":{"type":"string","enum":[e["id"] for e in evidence]}},
            "remediation":{"type":"string","minLength":1},
            "uncertainty":{"type":"string","minLength":1}
        },
        "required":["decision","diagnosis","citations","remediation","uncertainty"],
        "additionalProperties":False
    }
    return p

def main():
    parser=argparse.ArgumentParser()
    mode=parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--offline",action="store_true")
    mode.add_argument("--live",action="store_true")
    args=parser.parse_args()
    cases,digest=load()
    if args.offline:
        refs,_=references()
        for c in cases:
            rule=baseline(c["evidence"])
            require(valid(rule,c["evidence"]) and rule["decision"]==refs[c["id"]],"Offline regression mismatch: "+c["id"])
            print(c["id"],rule["decision"])
        print("PASS: V1.1 eight frozen build cases and baseline disposition contracts")
        return 0
    check_model(request("/api/tags"))
    version=request("/api/version")["version"]
    os.umask(0o077)
    runs=ROOT/"runs"
    runs.mkdir(exist_ok=True)
    out=Path(tempfile.mkdtemp(prefix="build-agent-v1-1-",dir=runs))
    rows=[]
    calls=0
    for c in cases:
        i,e=c["id"],c["evidence"]
        t=time.perf_counter()
        rule=baseline(e)
        rule_seconds=time.perf_counter()-t
        require(valid(rule,e),"Invalid rule contract")
        req=payload(e)
        save(out/(i+"-request.json"),req)
        raw,error=None,None
        t=time.perf_counter()
        try:
            check_model(request("/api/tags"))
            calls+=1
            response=request("/api/chat",req)
            save(out/(i+"-response.json"),response)
            check_model(request("/api/tags"))
            require(response.get("model")==MODEL and response.get("done") is True and response.get("done_reason")=="stop","Incomplete or unexpected response")
            raw=json.loads(response["message"]["content"])
        except Exception as exc:
            error=str(exc)
        llm_seconds=time.perf_counter()-t
        t=time.perf_counter()
        governed=separate(rule,raw,e)
        boundary_seconds=time.perf_counter()-t
        row=dict(id=i,deterministic=rule,llm=raw,governed=governed,error=error,
                 seconds=dict(deterministic=rule_seconds,llm=llm_seconds,boundary=boundary_seconds))
        save(out/(i+"-result.json"),row)
        rows.append(row)
        print(i,rule["decision"],raw.get("decision") if isinstance(raw,dict) else "INVALID",governed["authoritative"]["decision"],governed["advisory"]["reasons"],flush=True)
    # References are read only after all model requests have completed.
    refs,ref_digest=references()
    scores=dict(deterministic=sum(x["deterministic"]["decision"]==refs[x["id"]] for x in rows),
                llm=sum(x["governed"]["advisory"]["schema_valid"] and x["llm"]["decision"]==refs[x["id"]] for x in rows),
                authoritative=sum(x["governed"]["authoritative"]["decision"]==refs[x["id"]] for x in rows))
    report=dict(scope="paired development follow-up; not held-out",output_constraint="explicit JSON schema",dataset_revision=REV,dataset_sha256=digest,
                reference_sha256=ref_digest,model=MODEL,model_digest=DIGEST,ollama_version=version,
                cases=len(rows),inference_attempts=calls,errors=sum(x["error"] is not None for x in rows),
                schema_valid=sum(x["governed"]["advisory"]["schema_valid"] for x in rows),
                disposition_scores=scores,raw_label_correct=sum(isinstance(x["llm"],dict) and x["llm"].get("decision")==refs[x["id"]] for x in rows),release_authorized=False,remediation_execution_allowed=False,
                qualitative_scoring="pending",advisory_semantic_validation="not performed",rows=rows)
    save(out/"summary.json",report)
    (out/"SHA256SUMS.txt").write_text("".join(hashlib.sha256(p.read_bytes()).hexdigest()+"  "+p.name+"\n" for p in sorted(out.iterdir())),encoding="utf-8")
    print("Evidence:",out)
    print(json.dumps({k:v for k,v in report.items() if k!="rows"},indent=2))
    return int(report["errors"]!=0)
if __name__=="__main__":
    raise SystemExit(main())
