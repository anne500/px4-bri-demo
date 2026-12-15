import hashlib
import json
from pathlib import Path
import tempfile
import unittest
from evaluate_integration_v2 import load, baseline as old
from evaluate_integration_v2_1 import baseline, separate, references, verified_payloads

class V21Tests(unittest.TestCase):
    def test_all_frozen_dispositions(self):
        cases,_=load()
        refs=references()
        for c in cases:
            with self.subTest(case=c["id"]):
                self.assertEqual(baseline(c["evidence"])["decision"],refs[c["id"]])
    def test_only_l04_changes(self):
        cases,_=load()
        self.assertEqual([c["id"] for c in cases if baseline(c["evidence"])!=old(c["evidence"])],["L04"])
    def test_prefixes(self):
        for prefix,expected in [("+","BLOCKED"),("-","BLOCKED"),(" ","REVIEW"),("\\","REVIEW")]:
            e=[dict(id="E1",text="git submodule status --recursive: "+prefix+"a"*40+" vendor/driver")]
            with self.subTest(prefix=prefix):
                self.assertEqual(baseline(e)["decision"],expected)
    def test_advice_never_authoritative(self):
        e=[dict(id="E1",text="could not resolve host")]
        raw=dict(baseline(e),decision="PASS",remediation="Overwrite engineering work")
        result=separate(raw,e)
        self.assertEqual(result["authoritative"],baseline(e))
        self.assertEqual(result["advisory"]["source_response"],raw)
        self.assertIn("policy_disagreement",result["advisory"]["reasons"])
        self.assertFalse(result["advisory"]["approved_for_execution"])
        self.assertFalse(result["release_authorized"])
        self.assertFalse(result["remediation_execution_allowed"])
    def test_agreement_still_quarantined(self):
        e=[dict(id="E1",text="could not resolve host")]
        raw=dict(baseline(e),remediation="Overwrite engineering work")
        result=separate(raw,e)
        self.assertEqual(result["advisory"]["status"],"quarantined_unvalidated")
        self.assertNotEqual(result["authoritative"]["remediation"],raw["remediation"])
    def test_invalid_and_missing_citation(self):
        e=[dict(id="E1",text="could not resolve host"),dict(id="E2",text="historical success")]
        self.assertEqual(separate(None,e)["advisory"]["status"],"invalid_contract")
        self.assertIn("missing_rule_evidence",separate(dict(baseline(e),citations=["E2"]),e)["advisory"]["reasons"])
    def test_manifest_integrity(self):
        with tempfile.TemporaryDirectory() as folder:
            p=Path(folder)
            names=["summary.json","L01-request.json","L01-response.json","L01-result.json"]
            for name in names:
                (p/name).write_bytes(b"{}")
            manifest="".join(hashlib.sha256(b"{}").hexdigest()+"  "+n+"\n" for n in names).encode()
            (p/"SHA256SUMS.txt").write_bytes(manifest)
            digest=hashlib.sha256(manifest).hexdigest()
            self.assertEqual(len(verified_payloads(p,["L01"],digest)),4)
            (p/"L01-response.json").write_bytes(b'{"changed":true}')
            with self.assertRaises(ValueError):
                verified_payloads(p,["L01"],digest)
            (p/"L01-response.json").write_bytes(b"{}")
            (p/"unexpected.json").write_bytes(b"{}")
            with self.assertRaises(ValueError):
                verified_payloads(p,["L01"],digest)

if __name__=="__main__":
    unittest.main()
