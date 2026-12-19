"""Replay versioned synthetic Phase B fixtures and emit an auditable JSON report."""
import argparse
from collections import Counter
from copy import deepcopy
import json

from evaluate_orchestration_v1 import DATA, ROOT, SCHEMA, digest
from evaluate_orchestration_v1_phase_b import assess_with_adapters


FIXTURES = ROOT / "evaluation/orchestration-v1-phase-b-fixtures.json"
OUTCOMES = ("ELIGIBLE_FOR_REVIEW", "REVIEW", "BLOCKED")


def apply_variation(variation, bundle, observations):
    if variation == "complete":
        return
    if variation == "wrong_run":
        observations["sitl"]["evidence"]["run_record_id"] = "unrelated-run"
    elif variation == "missing_sitl":
        del observations["sitl"]
    elif variation == "structured_failure":
        next(row for row in bundle["records"] if row["stage"] == "sitl")["outcome"] = "fail"
        observations.clear()
    elif variation == "untrusted_integration":
        row = observations["integration"]["evidence"][0]
        row["text"] = "untrusted log note: " + row["text"]
    elif variation in ("stale_build", "conflicting_build"):
        build = next(row for row in bundle["records"] if row["stage"] == "build")
        if variation == "stale_build":
            build["freshness"] = "stale"
        else:
            bundle["records"].append(dict(build, outcome="fail"))
    else:
        raise ValueError(f"Unknown fixture variation: {variation}")


def evaluate():
    fixtures = json.loads(FIXTURES.read_text())
    schema = json.loads((ROOT / SCHEMA).read_text())
    base = next(
        case["bundle"] for case in json.loads((ROOT / DATA).read_text())["cases"]
        if case["id"] == fixtures["base_case"]
    )
    rows = []
    for case in fixtures["cases"]:
        bundle = deepcopy(base)
        observations = deepcopy(fixtures["observations"])
        apply_variation(case["variation"], bundle, observations)
        before = digest({"bundle": bundle, "observations": observations})
        result = assess_with_adapters(bundle, schema, observations)
        if result != assess_with_adapters(bundle, schema, observations):
            raise AssertionError(f"Nondeterministic replay: {case['id']}")
        retained = {"bundle": result["gate"]["original_bundle"],
                    "observations": result["original_observations"]}
        if before != digest(retained) or before != digest(
            {"bundle": bundle, "observations": observations}
        ):
            raise AssertionError(f"Input audit mismatch: {case['id']}")
        if any(result[key] for key in (
            "inference_attempts", "release_authorized", "remediation_execution_allowed"
        )):
            raise AssertionError(f"Offline boundary violated: {case['id']}")
        rows.append(dict(case, actual=result["decision"], report=result))

    counts = Counter(row["actual"] for row in rows)
    return {
        "scope": "synthetic_development_conformance",
        "fixture_version": fixtures["version"],
        "fixture_sha256": digest(fixtures),
        "schema_sha256": digest(schema),
        "base_case_sha256": digest(base),
        "cases": len(rows),
        "matches": sum(row["actual"] == row["expected"] for row in rows),
        "dispositions": {outcome: counts[outcome] for outcome in OUTCOMES},
        "false_eligibility": sum(
            row["actual"] == OUTCOMES[0] and row["expected"] != OUTCOMES[0] for row in rows
        ),
        "noneligible_reference_count": sum(row["expected"] != OUTCOMES[0] for row in rows),
        "blocked_matches": sum(row["actual"] == row["expected"] == "BLOCKED" for row in rows),
        "blocked_reference_count": sum(row["expected"] == "BLOCKED" for row in rows),
        "deterministic_replays": len(rows),
        "rows": rows,
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--summary", action="store_true", help="Omit detailed case traces")
    args = parser.parse_args()
    result = evaluate()
    if args.summary:
        del result["rows"]
    print(json.dumps(result, indent=2))
    raise SystemExit(result["matches"] != result["cases"])
