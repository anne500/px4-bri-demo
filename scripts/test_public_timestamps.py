import unittest
from prepare_public_reproducibility import relative_times

class TimestampTests(unittest.TestCase):
    def test_negative_offset_preserved(self):
        self.assertEqual(relative_times([96000,104000,112000],100000),[-4000,4000,12000])
    def test_zero_offset(self):
        self.assertEqual(relative_times([100000,104000],100000),[0,4000])
    def test_duplicate_rejected(self):
        with self.assertRaises(ValueError):
            relative_times([96000,96000],100000)
    def test_decrease_rejected(self):
        with self.assertRaises(ValueError):
            relative_times([104000,96000],100000)

if __name__ == "__main__":
    unittest.main()
