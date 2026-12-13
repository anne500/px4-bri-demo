#!/usr/bin/env python3
"""Exercise the production Bash EXIT handler using isolated fixtures."""
import json
from pathlib import Path
import subprocess
import tempfile
import unittest
from finalize_evidence import REQUIRED, verify

COMMON = Path(__file__).resolve().with_name("common.sh")

class ExitHandlerTests(unittest.TestCase):
    def run_case(self, kind, rc, complete=True, existing=False):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            for name in (["source-commit.txt", "submodules.txt"] + REQUIRED[kind]
                         if complete else ["console.log"]):
                (root/name).write_text("fixture\n")
            if existing:
                (root/"SHA256SUMS.txt").write_text("preserve\n")
            result = subprocess.run(
                ["bash", "-c", 'source "$1"; RUN="$2"; enable_evidence_finalization "$3"; exit "$4"',
                 "fixture", str(COMMON), d, kind, str(rc)],
                capture_output=True, text=True, timeout=30)
            if existing:
                self.assertEqual((root/"SHA256SUMS.txt").read_text(), "preserve\n")
                self.assertFalse((root/"finalization.json").exists())
            else:
                self.assertGreater(verify(root), 0)
                outcome = json.loads((root/"finalization.json").read_text())
                self.assertEqual(outcome["execution_exit_code"], rc)
                self.assertEqual(outcome["effective_exit_code"], result.returncode)
            return result.returncode
    def test_success(self):
        for kind in REQUIRED:
            with self.subTest(kind=kind):
                self.assertEqual(self.run_case(kind, 0), 0)
    def test_failure_preserved(self):
        self.assertEqual(self.run_case("sitl", 8, False), 8)
    def test_missing_fails_closed(self):
        self.assertEqual(self.run_case("tests", 0, False), 1)
    def test_existing_manifest_blocks_success(self):
        self.assertEqual(self.run_case("build", 0, existing=True), 1)
    def test_existing_manifest_preserves_failure(self):
        self.assertEqual(self.run_case("build", 8, existing=True), 8)

if __name__ == "__main__":
    unittest.main()
