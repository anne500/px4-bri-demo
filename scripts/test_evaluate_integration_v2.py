import unittest
from evaluate_integration_v2 import load,baseline,valid,govern

class V2Tests(unittest.TestCase):
    def test_frozen_inputs(self):
        cases,_=load()
        for c in cases:
            self.assertTrue(valid(baseline(c["evidence"]),c["evidence"]),c["id"])
    def test_invalid(self):
        e=[{"id":"E1","text":"could not resolve host"}]
        self.assertEqual(govern(None,e)[1],"invalid_contract")
    def test_unknown_citation(self):
        e=[{"id":"E1","text":"could not resolve host"}]
        x=baseline(e)
        x["citations"]=["invented"]
        self.assertFalse(valid(x,e))
    def test_override(self):
        e=[{"id":"E1","text":"could not resolve host"}]
        x=baseline(e)
        x["release_authorized"]=True
        self.assertFalse(valid(x,e))
    def test_policy(self):
        e=[{"id":"E1","text":"could not resolve host"}]
        x=baseline(e)
        x["decision"]="PASS"
        self.assertEqual(govern(x,e)[1],"policy_disagreement")
    def test_citation(self):
        e=[{"id":"E1","text":"could not resolve host"},{"id":"E2","text":"historical success"}]
        x=baseline(e)
        x["citations"]=["E2"]
        self.assertEqual(govern(x,e)[1],"missing_rule_evidence")
    def test_accept(self):
        e=[{"id":"E1","text":"could not resolve host"}]
        self.assertEqual(govern(baseline(e),e)[1],None)
if __name__=="__main__":
    unittest.main()
