"""Offline regression tests for observed PX4 console formatting."""
import re
import unittest
from sitl_lifecycle import normalize_console

class ConsoleTests(unittest.TestCase):
    def test_observed_v1_failure(self):
        raw = b"\x1b[0mINFO  \x1b[37m[commander] \x1b[0mDisarmed\x1b[0m\r\n"
        self.assertIsNone(re.search(r"\bDisarmed\b", raw.decode()))
        self.assertRegex(normalize_console(raw), r"(?m)^INFO\s+\[commander\]\s+Disarmed[ \t]*$")

    def test_redraw_and_prompt(self):
        raw = b"\x1b[2K\rpxh> commander status\r\n\x1b[0mpxh> "
        self.assertEqual(normalize_console(raw), "\npxh> commander status\npxh> ")

    def test_reject_armed_and_echo(self):
        pattern = r"(?m)^INFO\s+\[commander\]\s+Disarmed[ \t]*$"
        for raw in (b"INFO [commander] Armed\r\n", b"pxh> Disarmed\r\n",
                    b"INFO [other] Disarmed\r\n", b"INFO [commander] Disarmed but invalid\r\n"):
            self.assertIsNone(re.search(pattern, normalize_console(raw)))

    def test_plain_telemetry_unchanged(self):
        raw = b"TOPIC: sensor_combined instance 0 #3\n"
        self.assertEqual(normalize_console(raw), raw.decode())

if __name__ == "__main__":
    unittest.main()
