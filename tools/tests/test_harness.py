"""Run Harness discovery without importing its test modules into tools/tests."""
import subprocess
import sys
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve()
ROOT = SCRIPT.parents[2]


class HarnessTests(unittest.TestCase):
    def test_harness_suite(self):
        result = subprocess.run(
            [sys.executable, "-I", "-B", str(SCRIPT)],
            cwd=ROOT, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True,
        )
        self.assertEqual(result.returncode, 0, result.stdout)


if __name__ == "__main__":
    # Only the child needs Harness's source path and sibling test imports.
    sys.path.insert(0, str(ROOT / "harness/src"))
    suite = unittest.defaultTestLoader.discover(str(ROOT / "harness/tests"))
    result = unittest.TextTestRunner().run(suite)
    if not result.wasSuccessful():
        sys.exit(1)
    if result.testsRun <= len(result.skipped):
        sys.exit("No Harness tests ran (empty discovery or all skipped).")
