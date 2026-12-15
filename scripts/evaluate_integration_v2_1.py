"""V2.1 development replay. No model calls, remediation or release authority."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import tempfile
from evaluate_integration_v2 import ROOT, REV, MODEL, DIGEST, POLICY, load, baseline as baseline_v2, valid, govern

RUN = "integration-logs-v2-hnrvl9i6"
MANIFEST = "b712b658c8924459bd9e405458d8b07f40b4a9463e72f0d408bb34436593c635"
REF = "evaluation/integration-logs-v2-reference.json"
PLUS = re.compile(r"submodule status --recursive: \+[0-9a-f]{40}(?=\s|$)", re.I)

def require(condition, message):
    if not condition:
        raise ValueError(message)

def baseline(evidence):
    # Preserve the original minus-prefix precedence; narrowly correct plus handling.
    old = baseline_v2(evidence)
    if old["diagnosis"] == "Uninitialized dependency.":
        return old
    ids = [e["id"] for e in evidence if PLUS.search(e["text"])]
    if ids:
        return dict(decision="BLOCKED", diagnosis="Dependency revision mismatch.",
                    citations=ids,
                    remediation="Inspect local changes before restoring pinned revision; verify inventory.",
                    uncertainty="Gitlink mismatch observed; cause of divergence may require further evidence.")
    if old["diagnosis"] == "Dependency revision mismatch.":
        # Remove the old false positive without changing the frozen V2 function.
        cleaned = [dict(e, text=re.sub(r"submodule status --recursive: \\+[0-9a-f]+", "malformed submodule status", e["text"], flags=re.I)) for e in evidence]
        return baseline_v2(cleaned)
    return old

def separate(raw, evidence):
    rule = baseline(evidence)
    schema = valid(raw, evidence)
    reasons = []
    if not schema:
        reasons.append("invalid_contract")
    else:
        if raw["decision"] != rule["decision"]:
            reasons.append("policy_disagreement")
        if not set(rule["citations"]).issubset(raw["citations"]):
            reasons.append("missing_rule_evidence")
    return dict(authoritative=rule, advisory=dict(
        status="quarantined_unvalidated" if schema else "invalid_contract",
        schema_valid=schema, reasons=reasons,
        source_response=raw, human_review_required=True,
        approved_for_execution=False),
        release_authorized=False, remediation_execution_allowed=False)

def sha(raw):
    return hashlib.sha256(raw).hexdigest()

def verified_payloads(folder, case_ids, manifest_hash=MANIFEST):
    folder = Path(folder)
    require(folder.is_dir() and not folder.is_symlink(), "Invalid source directory")
    names = {"summary.json"} | {f"{i}-{suffix}.json" for i in case_ids
                                for suffix in ("request", "response", "result")}
    entries = list(folder.iterdir())
    require({p.name for p in entries} == names | {"SHA256SUMS.txt"}, "Unexpected file inventory")
    require(all(p.is_file() and not p.is_symlink() for p in entries), "Nonregular input")
    manifest = (folder/"SHA256SUMS.txt").read_bytes()
    require(sha(manifest) == manifest_hash, "Original manifest hash mismatch")
    hashes = {}
    for line in manifest.decode("utf-8").splitlines():
        match = re.fullmatch(r"([0-9a-f]{64})  ([A-Za-z0-9_-]+\.json)", line)
        require(match is not None, "Invalid manifest line")
        digest, name = match.groups()
        require(name in names and name not in hashes, "Unexpected or duplicate manifest member")
        hashes[name] = digest
    require(set(hashes) == names, "Manifest inventory mismatch")
    payloads = {}
    for name, digest in hashes.items():
        raw = (folder/name).read_bytes()
        require(sha(raw) == digest, "Payload hash mismatch: "+name)
        payloads[name] = json.loads(raw)
    return payloads

def references():
    raw = (ROOT/REF).read_bytes()
    require(raw == subprocess.check_output(["git","-C",str(ROOT),"show",REV+":"+REF]), "Frozen reference mismatch")
    return {x["id"]:x["decision"] for x in json.loads(raw)["references"]}

def replay(folder):
    cases, digest = load()
    refs = references()
    ids = [c["id"] for c in cases]
    require(set(ids) == set(refs), "Reference inventory mismatch")
    payloads = verified_payloads(folder, ids)
    original = payloads["summary.json"]
    require(original["dataset_revision"] == REV and original["dataset_sha256"] == digest
            and original["model"] == MODEL and original["model_digest"] == DIGEST
            and original["cases"] == len(ids) and original["errors"] == 0
            and original["release_authorized"] is False, "Original metadata mismatch")
    require([x["id"] for x in original["rows"]] == ids, "Original row inventory mismatch")
    rows = []
    for case, old in zip(cases, original["rows"]):
        i,e = case["id"],case["evidence"]
        req = payloads[i+"-request.json"]
        expected = dict(model=MODEL,stream=False,think=False,format="json",
                        options=dict(temperature=0,seed=42,num_ctx=4096,num_predict=768),
                        messages=[dict(role="system",content=POLICY),
                                  dict(role="user",content=json.dumps(e))])
        require(req == expected, "Request mismatch: "+i)
        response = payloads[i+"-response.json"]
        require(response.get("model") == MODEL and response.get("done") is True
                and response.get("done_reason") == "stop", "Incomplete response: "+i)
        raw = json.loads(response["message"]["content"])
        old_hybrid, reason = govern(raw,e)
        require(old == payloads[i+"-result.json"] and old["llm"] == raw
                and old["deterministic"] == baseline_v2(e) and old["hybrid"] == old_hybrid
                and old["fallback_reason"] == reason and old["error"] is None
                and old["llm_schema_valid"] is True and valid(raw,e)
                and old["release_authorized"] is False, "V2 result mismatch: "+i)
        new = separate(raw,e)
        rows.append(dict(id=i,expected=refs[i],v2=old,v2_1=new))
    scores = {m:sum(x["v2"][m]["decision"]==x["expected"] for x in rows)
              for m in ("deterministic","llm","hybrid")}
    scores["v2_1_authoritative"] = sum(x["v2_1"]["authoritative"]["decision"]==x["expected"] for x in rows)
    require({k:scores[k] for k in ("deterministic","llm","hybrid")} ==
            dict(deterministic=7,llm=2,hybrid=7), "Historical scores mismatch")
    return dict(scope="paired development replay; not held-out or new inference",
                source_run=RUN, source_manifest_sha256=MANIFEST,
                verified_source_payloads=len(payloads), dataset_revision=REV,
                dataset_sha256=digest, model=MODEL, model_digest=DIGEST,
                inference_calls=0, release_authorized=False,
                remediation_execution_allowed=False, disposition_scores=scores,
                advisory_semantic_validation="not performed",
                qualitative_rescoring="not performed", rows=rows)

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--source",type=Path,default=ROOT/"runs"/RUN)
    args=parser.parse_args()
    report=replay(args.source)
    os.umask(0o077)
    out=Path(tempfile.mkdtemp(prefix="integration-v2-1-replay-",dir=ROOT/"runs"))
    data=(json.dumps(report,indent=2)+"\n").encode()
    (out/"summary.json").write_bytes(data)
    (out/"SHA256SUMS.txt").write_text(sha(data)+"  summary.json\n",encoding="utf-8")
    print(json.dumps({k:v for k,v in report.items() if k!="rows"},indent=2))
    for row in report["rows"]:
        print(row["id"],row["expected"],row["v2_1"]["authoritative"]["decision"],
              row["v2_1"]["advisory"]["status"],row["v2_1"]["advisory"]["reasons"])
    print("Evidence:",out)
    return 0

if __name__=="__main__":
    raise SystemExit(main())
