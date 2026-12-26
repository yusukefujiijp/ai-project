import io
import re
import sys
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import preflight


class PreflightTests(unittest.TestCase):
    def test_matches_current_workflow_commands(self):
        commands = []
        for workflow in (preflight.ROOT / ".github/workflows").glob("check-*.yml"):
            # Each current check has one literal Python step. A change needs review.
            steps = re.findall(r"^[ \t]*(?:- )?run: python3 (.+)$", workflow.read_text(), re.M)
            self.assertEqual(len(steps), 1, workflow)
            commands.append(tuple(steps[0].split()))
        self.assertCountEqual(preflight.COMMANDS, commands)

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
