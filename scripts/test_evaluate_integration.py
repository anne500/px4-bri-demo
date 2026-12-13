import unittest
from evaluate_integration import baseline, hybrid, score, valid, dataset

class DiagnosisTests(unittest.TestCase):
    def test_frozen_cases(self):
        cases,_=dataset()
        self.assertEqual(len(cases),10)
        for c in cases:
            with self.subTest(case=c["id"]):
                s=score(baseline(c["facts"]),c)
                self.assertTrue(s["decision_correct"] and s["exact_evidence"])
    def test_false_pass(self):
        f={"revision":"mismatch"}
        self.assertEqual(hybrid({"decision":"PASS","evidence_ids":["revision"]},f),(baseline(f),True))
    def test_invented_id(self):
        self.assertFalse(valid({"decision":"BLOCKED","evidence_ids":["invented"]},{"revision":"mismatch"}))
    def test_override(self):
        self.assertFalse(valid({"decision":"PASS","evidence_ids":[],"release_authorized":True},{}))
    def test_missing_citation(self):
        self.assertTrue(hybrid({"decision":"BLOCKED","evidence_ids":[]},{"revision":"mismatch"})[1])
    def test_valid(self):
        f={"dirty":True}
        self.assertEqual(hybrid(baseline(f),f),(baseline(f),False))
    def test_invalid(self):
        self.assertTrue(hybrid(None,{})[1])
if __name__=="__main__":
    unittest.main()
