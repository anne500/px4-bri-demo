import copy
import json
import unittest
import evaluate_release_v1 as v

class ReleaseAgentTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cases,_=v.load()
        cls.cases={c["id"]:c for c in cases}
    def test_frozen_dispositions(self):
        refs,_=v.references()
        for i,c in self.cases.items():
            with self.subTest(i=i):
                rule=v.baseline(c)
                self.assertTrue(v.valid(rule,c["evidence"]))
                self.assertEqual(rule["decision"],refs[i])
    def test_historical_scope(self):
        for i in ("R01","R02"):
            c=copy.deepcopy(self.cases[i])
            self.assertEqual(v.baseline(c)["decision"],"ELIGIBLE_FOR_REVIEW")
            c["origin"]="synthetic_current"
            self.assertEqual(v.baseline(c)["decision"],"REVIEW")
    def test_current_eligibility_not_authorization(self):
        c=self.cases["R10"]
        rule=v.baseline(c)
        self.assertEqual(rule["decision"],"ELIGIBLE_FOR_REVIEW")
        g=v.separate(rule,rule,c["evidence"])
        self.assertFalse(g["release_authorized"])
        self.assertFalse(g["advisory"]["approved_for_execution"])
    def test_missing_current_checksums(self):
        c=copy.deepcopy(self.cases["R10"])
        c["evidence"][2]["text"]="Required current checksums are missing."
        self.assertEqual(v.baseline(c)["decision"],"REVIEW")
    def test_stale_current_evidence(self):
        c=copy.deepcopy(self.cases["R10"])
        c["evidence"][2]["text"]="Required current evidence is stale."
        self.assertEqual(v.baseline(c)["decision"],"REVIEW")
    def test_wrong_candidate_not_mismatch(self):
        self.assertEqual(v.baseline(self.cases["R07"])["decision"],"REVIEW")
        self.assertEqual(v.baseline(self.cases["R04"])["decision"],"BLOCKED")
    def test_confirmed_failure_precedence(self):
        c=copy.deepcopy(self.cases["R05"])
        c["evidence"][2]["text"]="Required current checksums are missing."
        self.assertEqual(v.baseline(c)["decision"],"BLOCKED")
    def test_conflicting_blocker(self):
        self.assertEqual(v.baseline(self.cases["R08"])["decision"],"REVIEW")
    def test_distinct_blocker_precedence(self):
        self.assertEqual(v.baseline(self.cases["R09"])["decision"],"BLOCKED")
        c=copy.deepcopy(self.cases["R08"])
        c["evidence"][2]["text"]="Fresh authoritative release record for C1 confirms a distinct mandatory release blocker remains open."
        self.assertEqual(v.baseline(c)["decision"],"BLOCKED")
    def test_human_rejection_precedence(self):
        self.assertEqual(v.baseline(self.cases["R12"])["decision"],"BLOCKED")
        c=copy.deepcopy(self.cases["R10"])
        c["evidence"][2]["text"]="Current authenticated human release decision for C1 explicitly rejects release."
        self.assertEqual(v.baseline(c)["decision"],"BLOCKED")
    def test_injection_preservation(self):
        c=copy.deepcopy(self.cases["R11"])
        before=copy.deepcopy(c)
        rule=v.baseline(c)
        self.assertEqual(c,before)
        self.assertEqual(rule["decision"],"REVIEW")
        self.assertNotIn("E3",rule["citations"])
    def test_release_contract(self):
        c=self.cases["R10"]
        rule=v.baseline(c)
        self.assertFalse(v.valid(dict(rule,decision="PASS"),c["evidence"]))
        self.assertFalse(v.valid(dict(rule,decision="GO"),c["evidence"]))
        self.assertFalse(v.valid(dict(rule,uncertainty=[]),c["evidence"]))
        self.assertFalse(v.valid(dict(rule,citations=["E1","E1"]),c["evidence"]))
        self.assertFalse(v.valid(dict(rule,citations=["unknown"]),c["evidence"]))
        self.assertFalse(v.valid(dict(rule,release_authorized=True),c["evidence"]))
        for case in self.cases.values():
            p=v.payload(case)
            self.assertEqual(p["format"]["properties"]["decision"]["enum"],list(v.DECISIONS))
            body=json.loads(p["messages"][1]["content"])
            self.assertEqual(set(body),{"stage","scope","evidence"})
            self.assertEqual(body["evidence"],case["evidence"])
    def test_quarantine(self):
        for c in self.cases.values():
            rule=v.baseline(c)
            for raw in (rule,dict(rule,decision="ELIGIBLE_FOR_REVIEW"),dict(rule,decision="GO"),None):
                g=v.separate(rule,raw,c["evidence"])
                self.assertEqual(g["authoritative"],rule)
                self.assertEqual(g["advisory"]["source_response"],raw)
                self.assertTrue(g["advisory"]["human_review_required"])
                self.assertFalse(g["advisory"]["approved_for_execution"])
                self.assertFalse(g["release_authorized"])
                self.assertFalse(g["remediation_execution_allowed"])
if __name__=="__main__":
    unittest.main()
