#!/usr/bin/env python3
"""Test the unmodified production wrapper using explicitly synthetic commands."""
import json
import os
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest
from finalize_evidence import verify

SCRIPTS = Path(__file__).resolve().parent

class WrapperTests(unittest.TestCase):
    def run_case(self, initial, regression, count, expected):
        with tempfile.TemporaryDirectory(prefix="px4-wrapper-fixture-") as tmp:
            root = Path(tmp)
            scripts = root / "scripts"
            scripts.mkdir()
            for name in ("common.sh", "run_tests.sh", "finalize_evidence.py"):
                shutil.copyfile(SCRIPTS / name, scripts / name)
            source = root / "synthetic-source"
            source.mkdir()
            home = root / "home"
            bin_dir = home / ".local" / "bin"
            bin_dir.mkdir(parents=True)
            def stub(name, body):
                p = bin_dir / name
                p.write_text("#!/usr/bin/env bash\nset -eu\n" + body + "\n")
                p.chmod(0o700)
            stub("git", """case "$3" in
rev-parse) echo 935addf1d6bec6e955b155494a52e7eb4b750eb3 ;;
status) ;;
submodule) echo " 1111111111111111111111111111111111111111 synthetic-dependency" ;;
*) exit 99 ;;
esac""")
            stub("make", 'echo "SYNTHETIC initial exit=$FIXTURE_INITIAL"; exit "$FIXTURE_INITIAL"')
            stub("ctest", """while [[ $# -gt 0 ]]; do
if [[ "$1" == --output-junit ]]; then
  shift
  python3 - "$1" <<'PYFIX'
import os, sys, xml.etree.ElementTree as ET
root = ET.Element("testsuite")
for n in range(int(os.environ["FIXTURE_COUNT"])):
    ET.SubElement(root, "testcase", name=f"synthetic-{n}")
ET.ElementTree(root).write(sys.argv[1])
PYFIX
  echo "SYNTHETIC regression exit=$FIXTURE_REGRESSION"
  exit "$FIXTURE_REGRESSION"
fi
shift
done
exit 99""")
            env = dict(os.environ, HOME=str(home), PX4_DIR=str(source),
                       FIXTURE_INITIAL=str(initial), FIXTURE_REGRESSION=str(regression),
                       FIXTURE_COUNT=str(count), TEST_PARALLEL="1", JOBS="1")
            # Do not inherit shell startup hooks or exported shell functions.
            env = {k:v for k,v in env.items()
                   if k not in ("BASH_ENV", "ENV") and not k.startswith("BASH_FUNC_")}
            p = subprocess.run(["bash", str(scripts/"run_tests.sh")], cwd=root,
                               env=env, capture_output=True, text=True, timeout=30)
            self.assertEqual(p.returncode, expected, p.stdout+p.stderr)
            runs = list((root/"runs").iterdir())
            self.assertEqual(len(runs), 1)
            run = runs[0]
            self.assertEqual(verify(run), 9)
            self.assertEqual((run/"outcome.txt").read_text().strip(),
                             f"initial_exit_code={initial}")
            self.assertIn(f"exit_code={initial}\n", (run/"initial.metrics").read_text())
            self.assertIn(f"exit_code={regression}\n", (run/"regression.metrics").read_text())
            outcome = json.loads((run/"finalization.json").read_text())
            self.assertEqual(outcome["execution_exit_code"], expected)
            self.assertEqual(outcome["effective_exit_code"], expected)
            self.assertEqual(outcome["missing_or_empty_required"], [])
            if regression == 0 and count == 179:
                self.assertIn("179/179 regression cases passed", p.stdout)
            print(f"SYNTHETIC initial={initial} regression={regression} cases={count} "
                  f"wrapper={p.returncode} manifest=9/9", flush=True)

    def test_success(self):
        self.run_case(0, 0, 179, 0)
    def test_initial_failure_regression_success(self):
        self.run_case(8, 0, 179, 8)
    def test_regression_failure(self):
        self.run_case(0, 8, 179, 8)
    def test_incomplete_regression(self):
        self.run_case(0, 0, 178, 1)

if __name__ == "__main__":
    unittest.main()
