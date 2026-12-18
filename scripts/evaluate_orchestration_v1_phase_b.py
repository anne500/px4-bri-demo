"""Run existing stage comparators against explicitly bound offline observations."""
from copy import deepcopy

import evaluate_build_v1 as build
import evaluate_integration_v2_1 as integration
import evaluate_release_v1 as release
import evaluate_test_v1 as testing
from evaluate_orchestration_v1 import assess, digest


def invoke(stage, payload):
    if stage == "integration":
        return integration.baseline(payload)
    if stage == "build":
        return build.baseline(payload)
    if stage == "release":
        return release.baseline({"origin": "synthetic_current", "evidence": payload})
    return testing.baseline({
        "origin": "synthetic_current",
        "stage": "tests",
        "evidence": payload,
    })


def supported_payload(payload):
    return isinstance(payload, list) and bool(payload) and all(
        isinstance(row, dict)
        and isinstance(row.get("id"), str) and bool(row["id"].strip())
        and isinstance(row.get("text"), str) and bool(row["text"].strip())
        and not row["text"].strip().lower().startswith("untrusted log note:")
        for row in payload
    ) and len({row["id"] for row in payload}) == len(payload)


def assess_current_sitl(evidence, record):
    """Confirm a structured synthetic SITL observation against its gate record."""
    checks = ("lifecycle_passed", "observations_complete", "cleanup_complete",
              "manifest_verified")
    if not isinstance(evidence, dict) or not record:
        return {"status": "REVIEW", "reason": "unsupported_sitl_payload"}
    identity = {
        "run_record_id": record["id"],
        **{key: record[key] for key in ("candidate_id", "source_sha256", "artifact_sha256")},
    }
    if any(evidence.get(key) != value for key, value in identity.items()):
        return {"status": "REVIEW", "reason": "wrong_sitl_run_binding"}
    if any(type(evidence.get(key)) is not bool for key in checks):
        return {"status": "REVIEW", "reason": "incomplete_sitl_checks"}
    if not all(evidence[key] for key in checks):
        return {"status": "REVIEW", "reason": "sitl_checks_not_confirmed"}
    return {"status": "PASS", "reason": "current_sitl_checks_confirmed"}


def assess_with_adapters(bundle, schema, observations):
    """Observations are caller-supplied development summaries with digest bindings."""
    gate = assess(bundle, schema)
    adapters = {}
    for stage in ("integration", "build", "regression", "sitl", "release"):
        if stage == "release":
            binding = gate["input_sha256"]
            eligible = gate["decision"] == "ELIGIBLE_FOR_REVIEW"
        else:
            result = gate["stage_results"][stage]
            eligible = result["status"] == "PASS"
            record = next((
                item for item in gate["original_bundle"]["records"]
                if item["stage"] == stage
            ), None)
            binding = digest(record) if record is not None else None

        entry = observations.get(stage)
        outcome = {"status": "REVIEW", "reason": "structured_gate_not_passed"}
        if eligible:
            if not isinstance(entry, dict) or entry.get("binding_sha256") != binding:
                outcome["reason"] = "missing_or_wrong_binding"
            elif stage == "sitl":
                outcome = assess_current_sitl(entry.get("evidence"), record)
            elif not supported_payload(entry.get("evidence")):
                outcome["reason"] = "unsupported_payload"
            else:
                advice = invoke(stage, deepcopy(entry["evidence"]))
                expected = "ELIGIBLE_FOR_REVIEW" if stage == "release" else "PASS"
                supported = advice["decision"] == expected
                outcome = {
                    "status": "PASS" if supported else "REVIEW",
                    "reason": "comparator_supported" if supported else "comparator_did_not_confirm",
                    "advice": advice,
                }
        adapters[stage] = outcome

    decision = gate["decision"]
    if decision == "ELIGIBLE_FOR_REVIEW" and any(
        result["status"] == "REVIEW" for result in adapters.values()
    ):
        decision = "REVIEW"
    report = {
        "decision": decision,
        "gate": gate,
        "adapters": adapters,
        "original_observations": deepcopy(observations),
        "inference_attempts": 0,
        "release_authorized": False,
        "remediation_execution_allowed": False,
    }
    report["output_sha256"] = digest(report)
    return report
