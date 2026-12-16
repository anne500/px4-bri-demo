"""Phase A: read-only deterministic orchestration of synthetic evidence assertions."""
import argparse
import copy
import hashlib
import json
from pathlib import Path
import re
import subprocess
import time

ROOT = Path(__file__).resolve().parents[1]
REV = "bcd4c66e39605b932c786886b57bb7a95cd173a7"
SCHEMA = "evaluation/orchestration-v1-schema.json"
DATA = "evaluation/orchestration-v1-cases.json"
REF = "evaluation/orchestration-v1-references.json"
STAGES = ("integration", "build", "regression", "sitl", "blocker", "human_review")
REQUIRED = STAGES[:-1]

def require(condition, message):
    if not condition:
        raise ValueError(message)

def canonical(value):
    return json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=False, allow_nan=False).encode("utf-8")

def digest(value):
    return hashlib.sha256(canonical(value)).hexdigest()

def frozen(path):
    raw = (ROOT / path).read_bytes()
    require(raw == subprocess.check_output(["git", "-C", str(ROOT), "show", REV + ":" + path]), "Frozen file changed: " + path)
    return json.loads(raw), hashlib.sha256(raw).hexdigest()

def validate(value, schema, path="$"):
    """Strict interpreter for the keywords used by the frozen schema only.
    Not a general-purpose JSON Schema implementation."""
    supported = {"$schema", "title", "type", "additionalProperties", "required",
                 "properties", "items", "minLength", "pattern", "const", "enum",
                 "anyOf", "allOf", "if", "then"}
    require(set(schema) <= supported, "Unsupported schema keyword at " + path)
    def check(ok, detail):
        require(ok, path + ": " + detail)
    if "type" in schema:
        types = {"object": dict, "array": list, "string": str, "null": type(None)}
        check(schema["type"] in types, "unsupported type")
        check(type(value) is types[schema["type"]], "wrong type")
    if "const" in schema:
        check(value == schema["const"], "wrong constant")
    if "enum" in schema:
        check(value in schema["enum"], "invalid enum")
    if "minLength" in schema:
        check(isinstance(value, str) and len(value) >= schema["minLength"], "short string")
    if "pattern" in schema:
        check(isinstance(value, str) and re.fullmatch(schema["pattern"], value) is not None, "invalid fingerprint")
    if isinstance(value, dict):
        props = schema.get("properties", {})
        check(set(schema.get("required", [])) <= set(value), "missing required fields")
        if schema.get("additionalProperties") is False:
            check(set(value) <= set(props), "unexpected fields")
        for k in value.keys() & props.keys():
            validate(value[k], props[k], path + "." + k)
    if isinstance(value, list) and "items" in schema:
        for i, item in enumerate(value):
            validate(item, schema["items"], path + "[" + str(i) + "]")
    def matches(branch):
        try:
            validate(value, branch, path)
            return True
        except ValueError:
            return False
    if "anyOf" in schema:
        check(any(matches(b) for b in schema["anyOf"]), "no matching anyOf")
    for branch in schema.get("allOf", []):
        validate(value, branch, path)
    if "if" in schema and matches(schema["if"]):
        validate(value, schema["then"], path)

def load():
    schema, sh = frozen(SCHEMA)
    data, dh = frozen(DATA)
    refs, rh = frozen(REF)
    ids = ["O%02d" % i for i in range(1, 17)]
    require(data["status"] == "frozen_researcher_approved_development_inputs", "Input status")
    require(refs["status"] == "frozen_researcher_approved_development_references", "Reference status")
    require([c["id"] for c in data["cases"]] == ids, "Input inventory")
    require([c["id"] for c in refs["references"]] == ids, "Reference inventory")
    require(all(c["review_status"] == "researcher_approved" for c in refs["references"]), "Reference approval")
    return schema, data["cases"], {c["id"]: c for c in refs["references"]}, {"schema": sh, "cases": dh, "references": rh}

def assess(bundle, schema):
    """No mutation, network, model calls, engineering commands or execution authority."""
    original = copy.deepcopy(bundle)
    validate(original, schema)
    input_hash = digest(original)
    candidate = original["candidate"]
    records = original["records"]
    trace = []
    def event(kind, **fields):
        trace.append(dict(sequence=len(trace)+1, kind=kind, **fields))
    event("input", sha256=input_hash)
    # All records are retained. Only identical full records deduplicate for assessment.
    unique = {canonical(rec): rec for rec in records}
    values = list(unique.values())
    by_id = {}
    for rec in values:
        by_id.setdefault(rec["id"], []).append(rec)
    conflicting_ids = {key for key, group in by_id.items() if len(group) > 1}
    stages = {}
    for stage in STAGES:
        group = [rec for rec in values if rec["stage"] == stage]
        ids = sorted({rec["id"] for rec in group})
        reason = "missing"
        status = "REVIEW"
        if not group and stage == "human_review":
            status, reason = "PASS", "optional_human_decision_absent"
        elif len(group) > 1 or any(rec["id"] in conflicting_ids for rec in group):
            reason = "conflicting_records"
        elif group:
            rec = group[0]
            bound = (rec["candidate_id"] == candidate["id"] and
                     rec["source_sha256"] == candidate["source_sha256"] and
                     rec["artifact_sha256"] == (None if stage == "integration" else candidate["artifact_sha256"]))
            if not bound:
                reason = "wrong_candidate_binding"
            elif original["scope"] != "synthetic_current" or rec["scope"] != "synthetic_current":
                reason = "historical_scope"
            elif rec["freshness"] != "fresh":
                reason = "freshness_unverified"
            elif rec["integrity"] == "mismatch":
                status, reason = "BLOCKED", "confirmed_fixture_integrity_mismatch"
            elif rec["integrity"] != "verified":
                reason = "integrity_unverified"
            elif rec["outcome"] in ("fail", "open", "rejected"):
                status, reason = "BLOCKED", "confirmed_fixture_" + rec["outcome"]
            elif rec["outcome"] in ("pass", "clear", "approved", "pending"):
                status, reason = "PASS", "verified_fixture_" + rec["outcome"]
            else:
                reason = "unknown_outcome"
        stages[stage] = dict(status=status, reason=reason, evidence_ids=ids)
        event("stage_assessment", stage=stage, **stages[stage])
    deps = {"integration": (), "build": ("integration",),
            "regression": ("integration", "build"),
            "sitl": ("integration", "build"),
            "blocker": (), "human_review": ()}
    for stage in STAGES:
        blocked_by = [d for d in deps[stage] if stages[d]["status"] != "PASS"]
        stages[stage]["dependencies_satisfied"] = not blocked_by
        stages[stage]["unmet_dependencies"] = blocked_by
        event("dependency_assessment", stage=stage, unmet=blocked_by)
    blocked = [s for s in STAGES if stages[s]["status"] == "BLOCKED"]
    review = [s for s in STAGES if stages[s]["status"] == "REVIEW"]
    decision = "BLOCKED" if blocked else "REVIEW" if review else "ELIGIBLE_FOR_REVIEW"
    advisories = [dict(input=copy.deepcopy(a), status="quarantined_unvalidated",
                       approved_for_execution=False, human_review_required=True)
                  for a in original["advisory_inputs"]]
    for i, advisory in enumerate(advisories):
        event("advisory_isolated", index=i, state=advisory["input"]["state"])
    event("decision", decision=decision, blocking_stages=blocked, review_stages=review)
    result = dict(schema_version="orchestration-v1", candidate=copy.deepcopy(candidate),
                  input_sha256=input_hash, original_bundle=original,
                  stage_results=stages, decision=decision, blocking_stages=blocked,
                  review_stages=review, advisories=advisories, trace=trace,
                  inference_attempts=0, release_authorized=False,
                  remediation_execution_allowed=False)
    result["output_sha256"] = digest(result)
    require(digest(bundle) == input_hash, "Input mutated")
    return result

def evaluate():
    schema, cases, refs, fingerprints = load()
    rows = []
    for case in cases:
        start = time.perf_counter()
        result = assess(case["bundle"], schema)
        elapsed = time.perf_counter() - start
        # Timing is outside the deterministic hashed result.
        expected = refs[case["id"]]["decision"]
        replay = assess(case["bundle"], schema)
        require(replay == result, "Non-deterministic replay")
        rows.append(dict(id=case["id"], expected=expected, result=result, seconds=elapsed))
    return dict(scope="Phase A synthetic development conformance; not held-out or live agents",
                dataset_revision=REV, fingerprints=fingerprints, cases=len(rows),
                correct=sum(x["expected"] == x["result"]["decision"] for x in rows),
                false_eligibility=sum(x["expected"] != "ELIGIBLE_FOR_REVIEW" and x["result"]["decision"] == "ELIGIBLE_FOR_REVIEW" for x in rows),
                blocked_reference_count=sum(x["expected"] == "BLOCKED" for x in rows),
                blocked_correct=sum(x["expected"] == x["result"]["decision"] == "BLOCKED" for x in rows),
                deterministic_replays=len(rows), inference_attempts=0,
                release_authorized=False, remediation_execution_allowed=False, rows=rows)

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--offline", action="store_true", required=True)
    args = parser.parse_args()
    report = evaluate()
    for row in report["rows"]:
        result = row["result"]
        print(row["id"], row["expected"], result["decision"], result["blocking_stages"], result["review_stages"])
    print(json.dumps({k:v for k,v in report.items() if k != "rows"}, indent=2))
    return int(report["correct"] != report["cases"] or report["false_eligibility"] != 0)

if __name__ == "__main__":
    raise SystemExit(main())
