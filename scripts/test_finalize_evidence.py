import tempfile
import unittest
from pathlib import Path
from finalize_evidence import finalize, verify, REQUIRED

class FinalizerTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
    def populate(self, kind):
        for name in ["source-commit.txt", "submodules.txt"] + REQUIRED[kind]:
            (self.root/name).write_text("fixture\n")
    def test_success(self):
        for kind in REQUIRED:
            with self.subTest(kind=kind), tempfile.TemporaryDirectory() as d:
                self.root = Path(d)
                self.populate(kind)
                self.assertEqual(finalize(self.root, kind, 0), 0)
                self.assertEqual(verify(self.root), len(REQUIRED[kind])+3)
    def test_failed_run(self):
        (self.root/"console.log").write_text("failure")
        self.assertEqual(finalize(self.root, "sitl", 8), 8)
        self.assertEqual(verify(self.root), 2)
    def test_missing_blocks_success(self):
        self.assertEqual(finalize(self.root, "tests", 0), 1)
        self.assertEqual(verify(self.root), 1)
    def test_tamper(self):
        self.populate("build")
        finalize(self.root, "build", 0)
        (self.root/"build.log").write_text("changed")
        with self.assertRaises(ValueError): verify(self.root)
    def test_added_file(self):
        finalize(self.root, "build", 1)
        (self.root/"extra").touch()
        with self.assertRaises(ValueError): verify(self.root)
    def test_deleted_file(self):
        self.populate("build")
        finalize(self.root, "build", 0)
        (self.root/"build.log").unlink()
        with self.assertRaises(ValueError): verify(self.root)
    def test_no_overwrite(self):
        finalize(self.root, "build", 1)
        before = (self.root/"SHA256SUMS.txt").read_bytes()
        with self.assertRaises(ValueError): finalize(self.root, "build", 0)
        self.assertEqual(before, (self.root/"SHA256SUMS.txt").read_bytes())
    def test_symlink(self):
        (self.root/"link").symlink_to("/etc/passwd")
        with self.assertRaises(ValueError): finalize(self.root, "build", 1)

if __name__ == "__main__":
    unittest.main()
