import unittest
import copy
import evaluate_build_v1 as v1
import evaluate_build_v1_1 as v11

class V11Tests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.cases,_=v1.load()
    def test_only_format_changes(self):
        for c in self.cases:
            e=c["evidence"]
            p=v11.payload(e)
            self.assertIsInstance(p["format"],dict)
            p["format"]="json"
            self.assertEqual(p,v1.payload(e))
    def test_schema_contract(self):
        s=v11.payload(self.cases[0]["evidence"])["format"]
        self.assertEqual(set(s["required"]),{"decision","diagnosis","citations","remediation","uncertainty"})
        self.assertFalse(s["additionalProperties"])
        self.assertEqual(s["properties"]["uncertainty"],{"type":"string","minLength":1})
        self.assertEqual(s["properties"]["citations"]["items"]["enum"],["E1","E2","E3"])
        self.assertTrue(s["properties"]["citations"]["uniqueItems"])
        self.assertEqual(set(s["properties"]["decision"]["enum"]),{"PASS","REVIEW","BLOCKED"})
    def test_original_validator_unchanged(self):
        self.assertIs(v11.valid,v1.valid)
        e=self.cases[0]["evidence"]
        raw=v1.baseline(e)
        for u in ([],["unknown"],"", "   "):
            self.assertFalse(v11.valid(dict(raw,uncertainty=u),e))
        self.assertTrue(v11.valid(raw,e))
    def test_authority_and_quarantine(self):
        self.assertIs(v11.baseline,v1.baseline)
        self.assertIs(v11.separate,v1.separate)
        refs,_=v1.references()
        for c in self.cases:
            e=c["evidence"]
            rule=v11.baseline(e)
            self.assertEqual(rule["decision"],refs[c["id"]])
            for raw in (rule,dict(rule,uncertainty=[]),dict(rule,decision="REVIEW")):
                g=v11.separate(rule,raw,e)
                self.assertEqual(g["authoritative"],rule)
                self.assertEqual(g["advisory"]["source_response"],raw)
                self.assertTrue(g["advisory"]["human_review_required"])
                self.assertFalse(g["advisory"]["approved_for_execution"])
                self.assertFalse(g["release_authorized"])
                self.assertFalse(g["remediation_execution_allowed"])
    def test_payload_does_not_mutate_original(self):
        e=self.cases[0]["evidence"]
        before=copy.deepcopy(v1.payload(e))
        v11.payload(e)
        self.assertEqual(v1.payload(e),before)
if __name__=="__main__":
    unittest.main()
