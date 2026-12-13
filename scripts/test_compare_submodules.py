import unittest
from compare_submodules import compare

A = " " + "a"*40 + " path/sub (heads/main)\n"
B = " " + "b"*40 + " nested/other (v1)\n"

class IdentityTests(unittest.TestCase):
    def test_description_and_order(self):
        self.assertEqual(compare(A+B, B+A.replace("heads/main", "remotes/origin/main")), 2)
    def test_hash(self):
        with self.assertRaises(ValueError): compare(A, A.replace("a"*40, "b"*40))
    def test_path(self):
        with self.assertRaises(ValueError): compare(A, A.replace("path/sub", "other/sub"))
    def test_missing(self):
        with self.assertRaises(ValueError): compare(A+B, A)
    def test_duplicate(self):
        with self.assertRaises(ValueError): compare(A, A+A)
    def test_bad_state(self):
        for state in "-+U":
            with self.subTest(state=state), self.assertRaises(ValueError):
                compare(A, state+A[1:])
    def test_empty(self):
        with self.assertRaises(ValueError): compare("", "")
    def test_malformed(self):
        with self.assertRaises(ValueError): compare(A, "invalid")

if __name__ == "__main__":
    unittest.main()
