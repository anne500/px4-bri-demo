import unittest
from bri_evidence import snapshot, integration_context, validate_selection

class EvidenceTests(unittest.TestCase):
    def setUp(self):
        self.ctx=integration_context(snapshot())
        self.ids=[x["id"] for x in self.ctx["facts"]]
    def test_six_facts(self):
        self.assertEqual(len(self.ids),6)
        self.assertEqual(len(set(self.ids)),6)
    def test_valid(self):
        self.assertFalse(validate_selection({"evidence_ids":self.ids},self.ctx)["release_authorized"])
    def test_missing(self):
        with self.assertRaises(ValueError):
            validate_selection({"evidence_ids":self.ids[:-1]},self.ctx)
    def test_unknown(self):
        with self.assertRaises(ValueError):
            validate_selection({"evidence_ids":self.ids+["invented"]},self.ctx)
    def test_duplicate(self):
        with self.assertRaises(ValueError):
            validate_selection({"evidence_ids":self.ids+[self.ids[0]]},self.ctx)
    def test_authorization_override(self):
        with self.assertRaises(ValueError):
            validate_selection({"evidence_ids":self.ids,"release_authorized":True},self.ctx)
    def test_wrong_type(self):
        with self.assertRaises(ValueError):
            validate_selection({"evidence_ids":"local.source_commit"},self.ctx)
if __name__=="__main__":
    unittest.main()
