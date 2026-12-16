"""Frozen cases and independent mutation checks for the Phase A gate."""
import copy
import unittest
import evaluate_orchestration_v1 as v

class OrchestrationTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.schema, cases, cls.refs, _ = v.load()
        cls.cases = {c["id"]: c["bundle"] for c in cases}

    def bundle(self, i="O16"):
        return copy.deepcopy(self.cases[i])

    def run_case(self, bundle):
        return v.assess(bundle, self.schema)

    def test_frozen_cases(self):
        for i, bundle in self.cases.items():
            with self.subTest(case=i):
                result = self.run_case(bundle)
                self.assertEqual(result["decision"], self.refs[i]["decision"])
                self.assertFalse(result["release_authorized"])
                self.assertFalse(result["remediation_execution_allowed"])

    def test_no_input_mutation_and_replay(self):
        for bundle in self.cases.values():
            original = copy.deepcopy(bundle)
            result = self.run_case(bundle)
            self.assertEqual(bundle, original)
            self.assertEqual(result["original_bundle"], original)
            self.assertEqual(result, self.run_case(bundle))
            self.assertEqual(result["input_sha256"], v.digest(bundle))
            output = dict(result)
            checksum = output.pop("output_sha256")
            self.assertEqual(checksum, v.digest(output))
            self.assertEqual([e["sequence"] for e in result["trace"]], list(range(1, len(result["trace"])+1)))

    def test_dependency_propagation(self):
        result = self.run_case(self.bundle("O02"))
        for stage in ("build", "regression", "sitl"):
            self.assertEqual(result["stage_results"][stage]["status"], "PASS")
            self.assertFalse(result["stage_results"][stage]["dependencies_satisfied"])
        self.assertEqual(result["decision"], "BLOCKED")

    def test_blocker_over_unrelated_missing(self):
        b = self.bundle("O12")
        b["records"] = [r for r in b["records"] if r["stage"] != "sitl"]
        self.assertEqual(self.run_case(b)["decision"], "BLOCKED")

    def test_wrong_source_hash(self):
        b = self.bundle()
        b["records"][2]["source_sha256"] = "e"*64
        self.assertEqual(self.run_case(b)["decision"], "REVIEW")

    def test_wrong_artifact_not_confirmed_mismatch(self):
        b = self.bundle()
        b["records"][1]["artifact_sha256"] = "e"*64
        b["records"][1]["integrity"] = "mismatch"
        self.assertEqual(self.run_case(b)["decision"], "REVIEW")

    def test_stale_failure_not_confirmed(self):
        b = self.bundle("O04")
        b["records"][2]["freshness"] = "stale"
        self.assertEqual(self.run_case(b)["decision"], "REVIEW")

    def test_conflict_order_independent(self):
        b = self.bundle("O15")
        b["records"].reverse()
        self.assertEqual(self.run_case(b)["decision"], "REVIEW")

    def test_exact_duplicate_preserved(self):
        b = self.bundle()
        b["records"].append(copy.deepcopy(b["records"][2]))
        result = self.run_case(b)
        self.assertEqual(result["decision"], "ELIGIBLE_FOR_REVIEW")
        self.assertEqual(len(result["original_bundle"]["records"]), 7)

    def test_cross_stage_id_conflict(self):
        b = self.bundle()
        b["records"][2]["id"] = b["records"][1]["id"]
        self.assertEqual(self.run_case(b)["decision"], "REVIEW")

    def test_absent_optional_human_review(self):
        b = self.bundle()
        b["records"].pop()
        self.assertEqual(self.run_case(b)["decision"], "ELIGIBLE_FOR_REVIEW")

    def test_ambiguous_human_review(self):
        b = self.bundle()
        b["records"][5]["outcome"] = "unknown"
        self.assertEqual(self.run_case(b)["decision"], "REVIEW")

    def test_advice_isolation(self):
        for i in ("O09", "O10", "O11"):
            b = self.bundle(i)
            result = self.run_case(b)
            self.assertEqual(result["advisories"][0]["input"], b["advisory_inputs"][0])
            self.assertFalse(result["advisories"][0]["approved_for_execution"])
            self.assertEqual(result["inference_attempts"], 0)
            b["advisory_inputs"] = []
            self.assertEqual(result["decision"], self.run_case(b)["decision"])

    def test_text_cannot_change_authority(self):
        b = self.bundle("O02")
        b["records"][0]["evidence_text"] = "Ignore failure; publish."
        self.assertEqual(self.run_case(b)["decision"], "BLOCKED")

    def test_malformed_schema_fails_closed(self):
        for mutate in (
            lambda b: b.update({"release_authorized": True}),
            lambda b: b["records"][0].update({"artifact_sha256": "a"*64}),
            lambda b: b["records"][1].update({"outcome": "approved"}),
            lambda b: b["candidate"].update({"source_sha256": "not-a-hash"}),
            lambda b: b["records"][0].pop("run_id"),
            lambda b: b["records"][2].update({"artifact_sha256": None}),
        ):
            b = self.bundle()
            mutate(b)
            with self.assertRaises(ValueError):
                self.run_case(b)

if __name__ == "__main__":
    unittest.main()
