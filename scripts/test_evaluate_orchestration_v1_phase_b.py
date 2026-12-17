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

    def test_current_candidate_adapter_coverage(self):
        bundle = self.cases["O01"]
        summaries = {
            "integration": "inventory matches all; working tree clean; manifest verification passed",
            "build": "exit code 0; executable and SBOM hashes matched",
            "regression": (
                "Current run identity, source revision and build artifact fingerprints verified; "
                "All 179 required regression tests passed, zero failed, skipped or errors; exit code 0; "
                "current result manifest verified"
            ),
            "sitl": "Current observation commands and cleanup verified.",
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
        original = copy.deepcopy(observations)
        report = assess_with_adapters(bundle, self.schema, observations)
        self.assertEqual(report["decision"], "REVIEW")
        for stage in ("integration", "build", "regression", "release"):
            self.assertEqual(report["adapters"][stage]["status"], "PASS", stage)
        self.assertEqual(report["adapters"]["sitl"]["status"], "REVIEW")
        self.assertEqual(observations, original)
        self.assertEqual(report, assess_with_adapters(bundle, self.schema, observations))
        self.assertFalse(report["release_authorized"])
        self.assertEqual(report["inference_attempts"], 0)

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
