"""Quota checks use synthetic session logs only."""
import importlib.util
import io
import json
import os
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

SPEC = importlib.util.spec_from_file_location("runner", Path(__file__).resolve().parents[1] / "runner.py")
runner = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(runner)


def event(pct):
    limits = {"primary": {"used_percent": pct}}
    return json.dumps({"timestamp": str(pct), "payload": {"rate_limits": limits}}).encode()


class UsageTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.home = Path(tmp.name)
        self.path = self.home / ".codex" / "sessions" / "test.jsonl"
        self.path.parent.mkdir(parents=True)

    def test_recent_record_needs_only_a_short_read(self):
        class CountReads(io.BytesIO):
            total = 0

            def read(self, *args):
                chunk = super().read(*args)
                self.total += len(chunk)
                return chunk

        data = b"{}\r\n" * 200_000 + event(10) + b"\r\n" + event(90)
        fh = CountReads(data)
        with patch.object(runner, "open", return_value=fh, create=True):
            result = runner.last_rate_limits(self.path)
        self.assertEqual(result[1]["primary"]["used_percent"], 90)
        self.assertLessEqual(fh.total, runner.USAGE_TAIL_BYTES)

    def test_partial_first_line_cannot_invent_a_quota_record(self):
        # If a seek lands right before a JSON object, the complete line can still be invalid.
        tail = (event(10) + b"\n").ljust(runner.USAGE_TAIL_BYTES, b" ")
        self.path.write_bytes(event(95) + b"\ninvalid " + tail)
        self.assertEqual(runner.last_rate_limits(self.path)[0], "95")

    def test_fallback_preserves_a_record_crossing_the_seek_and_utf8(self):
        record = '{"timestamp":"使用量","rate_limits":{"primary":{"used_percent":91}}}'.encode()
        offset = record.index("使".encode()) + 1
        tail = (record[offset:] + b"\n").ljust(runner.USAGE_TAIL_BYTES, b" ")
        self.path.write_bytes(b"{}\n" + record[:offset] + tail)
        self.assertEqual(runner.last_rate_limits(self.path)[0], "使用量")

    def test_incomplete_newest_event_and_unusable_limits(self):
        self.path.write_bytes(b"{}\n" * 20_000 + event(91) +
                              b'\n{"rate_limits":null}\n{"rate_limits":{"primary":\xff')
        self.assertEqual(runner.last_rate_limits(self.path)[0], "91")

    def test_other_line_separators_preserve_latest_valid_event(self):
        self.path.write_bytes(event(12) + b"\r" + event(90) + "\u2028".encode() + b'{"rate_limits":null}')
        self.assertEqual(runner.last_rate_limits(self.path)[0], "90")

    def test_original_four_million_byte_window(self):
        self.path.write_bytes((event(93) + b"\n").ljust(4_000_000, b" "))
        self.assertEqual(runner.last_rate_limits(self.path)[0], "93")
        with self.path.open("ab") as f:
            f.write(b" ")
        self.assertIsNone(runner.last_rate_limits(self.path))

    def test_newly_appended_limits_trigger_a_stop(self):
        with patch.dict(os.environ, HOME=str(self.home)):
            self.path.write_bytes(b"{}\n" * 20_000 + event(89) + b"\n")
            self.assertIsNone(runner.quota_stop(runner.usage()))
            with self.path.open("ab") as f:
                f.write(event(90))
            self.assertTrue(runner.quota_stop(runner.usage()))

    def test_missing_logs_and_eight_most_recent_files(self):
        with patch.dict(os.environ, HOME=str(self.home)):
            self.assertIsNone(runner.last_rate_limits(self.path))
            self.assertTrue(runner.quota_stop(runner.usage()))
            for i, pct in enumerate([99, 90, 60, 55, 54, 51, 42, 35, 11]):
                path = self.path.with_name(f"{i}.jsonl")
                path.write_bytes(b"{}\n" * 20_000 + event(pct))
                os.utime(path, (i + 1, i + 1))
            usage = runner.usage()
            self.assertEqual(usage["used_percent"], 90)
            self.assertTrue(runner.quota_stop(usage))
            self.path.with_name("1.jsonl").unlink()
            self.assertEqual(runner.usage()["used_percent"], 99)
