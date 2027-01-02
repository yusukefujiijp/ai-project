import io
import re
import subprocess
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
            if workflow.name == "check-tools-tests.yml":
                # Online overlap detection needs GitHub and is excluded from offline preflight.
                online = "tools/check_overlap.py --pr ${{ github.event.pull_request.number }}"
                self.assertEqual(steps.count(online), 1, workflow)
                steps.remove(online)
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

    def test_report_preserves_internal_whitespace_and_normalizes_the_end(self):
        cases = [
            ("", ""), ("\n", "\n"), (" \t\n", "\n"),
            ("a", "a\n"), ("a\n", "a\n"), ("a\n\n", "a\n"),
            ("  a \t\n日本語\n", "  a \t\n日本語\n"),
            ("a\r\n", "a\n"), ("a\u3000\n", "a\n"), ("a \t", "a\n"),
        ]
        for raw, expected in cases:
            output = io.StringIO()
            with self.subTest(raw=raw), patch.object(preflight, "COMMANDS", [("check",)]), \
                    patch.object(preflight, "run_check", return_value=(0, raw, .01)), redirect_stdout(output):
                self.assertEqual(preflight.main(["--jobs", "1"]), 0)
                report = output.getvalue().partition("0/1 failed in ")[0]
                self.assertEqual(report, "[OK 0.010s] check\n" + expected)

    def test_worker_errors_preserve_results_and_summary(self):
        def fake_run(args, **kwargs):
            if args[-1] == "launch":
                raise OSError("cannot start process")
            if args[-1] == "decode":
                raise UnicodeDecodeError("utf-8", b"\xff", 0, 1, "invalid start byte")
            return subprocess.CompletedProcess(args, 0, "clean")

        commands = [("launch",), ("decode",), ("good",)]
        for jobs in ("1", "2"):
            output = io.StringIO()
            with self.subTest(jobs=jobs), patch.object(preflight, "COMMANDS", commands), \
                    patch.object(subprocess, "run", fake_run), redirect_stdout(output):
                self.assertEqual(preflight.main(["--jobs", jobs]), 1)
                report = output.getvalue()
                self.assertRegex(report, r"\[FAIL [\d.]+s\] launch\nOSError: cannot start process")
                self.assertRegex(report, r"\[FAIL [\d.]+s\] decode\nUnicodeDecodeError: .*invalid start byte")
                self.assertRegex(report, r"\[OK [\d.]+s\] good\nclean")
                self.assertIn("2/3 failed", report.splitlines()[-1])

    def test_serial_success(self):
        with patch.object(preflight, "run_check", return_value=(0, "", .01)) as run, redirect_stdout(io.StringIO()):
            self.assertEqual(preflight.main(["--jobs", "1"]), 0)
            self.assertEqual([call.args[0] for call in run.call_args_list], preflight.COMMANDS)
