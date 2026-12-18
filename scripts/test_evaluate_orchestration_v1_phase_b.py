import copy
import json
import unittest

from evaluate_orchestration_v1 import DATA, ROOT, SCHEMA, digest
from evaluate_orchestration_v1_phase_b import assess_with_adapters


class AdapterTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.schema = json.loads((ROOT / SCHEMA).read_text())
        cls.cases = {
            case["id"]: case["bundle"]
            for case in json.loads((ROOT / DATA).read_text())["cases"]
        }

    def current_candidate(self):
        bundle = self.cases["O01"]
        summaries = {
            "integration": "inventory matches all; working tree clean; manifest verification passed",
            "build": "exit code 0; executable and SBOM hashes matched",
            "regression": (
                "Current run identity, source revision and build artifact fingerprints verified; "
                "All 179 required regression tests passed, zero failed, skipped or errors; exit code 0; "
                "current result manifest verified"
            ),
            "release": (
                "verified source, artifact and SBOM identity; all required integration, build, "
                "regression and SITL records match; Required current evidence is fresh, complete "
                "and consistent; no unresolved mandatory blocker in declared inventory"
            ),
        }
        bindings = {row["stage"]: digest(row) for row in bundle["records"]}
        bindings["release"] = digest(bundle)
        observations = {
            stage: {
                "binding_sha256": bindings[stage],
                "evidence": [{"id": stage, "text": summary}],
            }
            for stage, summary in summaries.items()
        }
        sitl = next(row for row in bundle["records"] if row["stage"] == "sitl")
        observations["sitl"] = {
            "binding_sha256": digest(sitl),
            "evidence": {
                "run_record_id": sitl["id"],
                **{key: sitl[key] for key in ("candidate_id", "source_sha256", "artifact_sha256")},
                "lifecycle_passed": True,
                "observations_complete": True,
                "cleanup_complete": True,
                "manifest_verified": True,
            },
        }
        return bundle, observations

    def test_current_candidate_adapter_coverage(self):
        bundle, observations = self.current_candidate()
        original = copy.deepcopy(observations)
        report = assess_with_adapters(bundle, self.schema, observations)
        self.assertEqual(report["decision"], "ELIGIBLE_FOR_REVIEW")
        for stage in ("integration", "build", "regression", "sitl", "release"):
            self.assertEqual(report["adapters"][stage]["status"], "PASS", stage)
        self.assertEqual(observations, original)
        self.assertEqual(report, assess_with_adapters(bundle, self.schema, observations))
        self.assertFalse(report["release_authorized"])
        self.assertEqual(report["inference_attempts"], 0)

    def test_sitl_fail_closed(self):
        for key, value, reason in (
            ("run_record_id", "another-run", "wrong_sitl_run_binding"),
            ("source_sha256", "another-source", "wrong_sitl_run_binding"),
            ("artifact_sha256", "another-artifact", "wrong_sitl_run_binding"),
            ("manifest_verified", None, "incomplete_sitl_checks"),
            ("observations_complete", 1, "incomplete_sitl_checks"),
            ("cleanup_complete", False, "sitl_checks_not_confirmed"),
        ):
            with self.subTest(key=key):
                bundle, observations = self.current_candidate()
                observations["sitl"]["evidence"][key] = value
                report = assess_with_adapters(bundle, self.schema, observations)
                self.assertEqual(report["decision"], "REVIEW")
                self.assertEqual(report["adapters"]["sitl"]["reason"], reason)

    def test_structured_sitl_failure_takes_precedence(self):
        bundle, observations = self.current_candidate()
        bundle = copy.deepcopy(bundle)
        next(row for row in bundle["records"] if row["stage"] == "sitl")["outcome"] = "fail"
        report = assess_with_adapters(bundle, self.schema, observations)
        self.assertEqual(report["decision"], "BLOCKED")
        self.assertIn("sitl", report["gate"]["blocking_stages"])

    def test_wrong_binding_and_malformed_payload(self):
        bundle = self.cases["O01"]
        build = next(row for row in bundle["records"] if row["stage"] == "build")
        report = assess_with_adapters(bundle, self.schema, {
            "integration": {"binding_sha256": digest(build), "evidence": []},
            "build": {"binding_sha256": digest(build), "evidence": ["bad row"]},
        })
        self.assertEqual(report["adapters"]["integration"]["reason"], "missing_or_wrong_binding")
        self.assertEqual(report["adapters"]["build"]["reason"], "unsupported_payload")

    def test_missing_observations_preserve_structured_blocker(self):
        report = assess_with_adapters(self.cases["O02"], self.schema, {})
        self.assertEqual(report["decision"], "BLOCKED")
        self.assertTrue(report["gate"]["blocking_stages"])


if __name__ == "__main__":
    unittest.main()
