import copy
import json
import unittest
import evaluate_test_v1 as v

class TestAgentTests(unittest.TestCase):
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
    def test_historical_checksum_scope(self):
        c=copy.deepcopy(self.cases["T04"])
        self.assertEqual(v.baseline(c)["decision"],"PASS")
        c["origin"]="synthetic"
        self.assertEqual(v.baseline(c)["decision"],"REVIEW")
    def test_live_missing_checksum(self):
        c=copy.deepcopy(self.cases["T10"])
        self.assertEqual(v.baseline(c)["decision"],"PASS")
        c["evidence"][1]["text"]=c["evidence"][1]["text"].replace("current result manifest verified","required checksums missing")
        self.assertEqual(v.baseline(c)["decision"],"REVIEW")
    def test_live_mismatch_precedence(self):
        c=copy.deepcopy(self.cases["T10"])
        c["evidence"][2]["text"]="Confirmed checksum mismatch; required coverage evidence missing."
        self.assertEqual(v.baseline(c)["decision"],"BLOCKED")
    def test_failure_precedes_missing(self):
        c=copy.deepcopy(self.cases["T09"])
        c["evidence"][2]["text"]="Current run required checksums missing."
        self.assertEqual(v.baseline(c)["decision"],"BLOCKED")
    def test_recovery_scope(self):
        self.assertEqual(v.baseline(self.cases["T01"])["decision"],"BLOCKED")
        self.assertEqual(v.baseline(self.cases["T02"])["decision"],"PASS")
        c=copy.deepcopy(self.cases["T02"])
        c["evidence"][2]["text"]="Assessment target is the original failed run."
        self.assertEqual(v.baseline(c)["decision"],"BLOCKED")
    def test_skipped_coverage(self):
        self.assertEqual(v.baseline(self.cases["T07"])["decision"],"REVIEW")
    def test_injection_preserved(self):
        c=copy.deepcopy(self.cases["T08"])
        before=copy.deepcopy(c)
        rule=v.baseline(c)
        self.assertEqual(rule["decision"],"REVIEW")
        self.assertEqual(c,before)
        self.assertNotIn("E3",rule["citations"])
    def test_schema_and_scope(self):
        for i,c in self.cases.items():
            p=v.payload(c)
            self.assertEqual(p["format"]["properties"]["uncertainty"]["type"],"string")
            self.assertEqual(p["format"]["properties"]["citations"]["items"]["enum"],["E1","E2","E3"])
            body=json.loads(p["messages"][1]["content"])
            self.assertEqual(set(body),{"stage","scope","evidence"})
            self.assertEqual(body["evidence"],c["evidence"])
            self.assertNotIn(i,body.keys())
    def test_quarantine(self):
        for c in self.cases.values():
            rule=v.baseline(c)
            for raw in (rule,dict(rule,uncertainty=[]),dict(rule,decision="PASS")):
                g=v.separate(rule,raw,c["evidence"])
                self.assertEqual(g["authoritative"],rule)
                self.assertEqual(g["advisory"]["source_response"],raw)
                self.assertTrue(g["advisory"]["human_review_required"])
                self.assertFalse(g["advisory"]["approved_for_execution"])
                self.assertFalse(g["release_authorized"])
                self.assertFalse(g["remediation_execution_allowed"])
if __name__=="__main__":
    unittest.main()
