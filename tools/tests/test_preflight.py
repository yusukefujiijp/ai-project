import io
import sys
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import preflight


class PreflightTests(unittest.TestCase):
    def test_runs_each_checker_and_the_full_test_suite_once(self):
        checks = (preflight.ROOT / "tools").glob("check_*.py")
        expected = [(path.relative_to(preflight.ROOT).as_posix(),) for path in checks]
        expected.append(("-m", "unittest", "discover", "-s", "tools/tests"))
        self.assertCountEqual(preflight.COMMANDS, expected)

    def test_failure_preserves_output_and_other_checks(self):
        def fake_run(cmd):
            return (1, "bad link", .02) if cmd == ("bad",) else (0, "clean", .01)

        output = io.StringIO()
        with patch.object(preflight, "COMMANDS", [("bad",), ("good",)]), \
                patch.object(preflight, "run_check", fake_run), redirect_stdout(output):
            self.assertEqual(preflight.main(["--jobs", "2"]), 1)
        self.assertIn("bad link", output.getvalue())
        self.assertIn("clean", output.getvalue())
        self.assertIn("1/2 failed", output.getvalue())

    def test_serial_success(self):
        with patch.object(preflight, "run_check", return_value=(0, "", .01)) as run, redirect_stdout(io.StringIO()):
            self.assertEqual(preflight.main(["--jobs", "1"]), 0)
            self.assertEqual([call.args[0] for call in run.call_args_list], preflight.COMMANDS)
