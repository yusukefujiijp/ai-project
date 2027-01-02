import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import check_payload_counts as pc  # noqa: E402

REL = "ai/platforms/chatgpt/global-custom-instructions.md"


def repo(count: int, body: str, prose: str | None = None, limit: int | None = 5000) -> tempfile.TemporaryDirectory:
    tmp = tempfile.TemporaryDirectory()
    root = Path(tmp.name)
    path = root / REL
    path.parent.mkdir(parents=True)
    if prose is None:
        prose = f"本文は**{count}文字／上限{limit}文字**。"
    limit_line = f"payload_limit: {limit}\n" if limit is not None else ""
    path.write_text(
        f"---\npayload_character_count: {count}\n{limit_line}---\n\n{prose}\n\n```text\n{body}\n```\n",
        encoding="utf-8",
    )
    subprocess.run(["git", "init", "-q"], cwd=root, check=True)
    subprocess.run(["git", "add", "-A"], cwd=root, check=True)
    return tmp


class PayloadCounts(unittest.TestCase):
    def run_check(self, count, body, prose=None, limit=5000, baseline_text=""):
        with repo(count, body, prose, limit) as tmp:
            baseline = Path(tmp) / "baseline.txt"
            baseline.write_text(baseline_text, encoding="utf-8")
            return pc.check(Path(tmp), baseline)

    def test_matching_count_passes(self):
        # Count Unicode code points, including the newline, even outside the BMP.
        self.assertEqual(self.run_check(3, "文\n𠮷"), [])

    def test_fence_newlines_must_be_distinct_even_for_empty_payloads(self):
        self.assertIsNone(pc.first_payload("```text\n```"))
        self.assertIsNone(pc.first_payload("```text\nabc\n``"))
        self.assertEqual(pc.first_payload("```text\n\n```"), (0, 0))

    def test_first_opener_and_first_following_closer_bound_the_payload(self):
        body = "文```text\n𠮷"
        first = f"注記```text\n{body}\n```"
        second = "```text\nother\n```"
        self.assertEqual(pc.first_payload(first + second), (2, len(body)))

    def test_large_appendix_is_discarded_after_the_decision(self):
        with repo(4, "文\n𠮷") as tmp:
            path = Path(tmp) / REL
            payload = path.read_text(encoding="utf-8")
            for start in ("# Report\n", "---\n\n---\n", "---\ntitle: 📋\n---\n", payload):
                with self.subTest(start=start):
                    path.write_text(start + "x" * (2 * pc.READ_CHARS) + payload, encoding="utf-8")
                    self.assertLessEqual(len(pc.read_payload_text(path)), pc.READ_CHARS)
                    expected = {(REL, "payload", "4")} if start == payload else set()
                    self.assertEqual(set(pc.stale_payloads(Path(tmp))), expected)

    def test_split_header_or_fence_preserves_crlf_and_unicode_counts(self):
        with repo(4, "文\n𠮷", limit=2) as tmp:
            path = Path(tmp) / REL
            text = path.read_text(encoding="utf-8")
            path.write_bytes(text.replace("\n", "\r\n").encode())
            expected = {(REL, "payload", "4"), (REL, "over-limit", "2")}
            with patch.object(pc, "tracked_markdown", return_value=[REL]):
                for size in range(4, len(text) + 1):
                    with self.subTest(size=size), patch.object(pc, "READ_CHARS", size):
                        self.assertEqual(set(pc.stale_payloads(Path(tmp))), expected)

    def test_invalid_utf8_in_ignored_suffix_still_fails(self):
        with repo(3, "abc") as tmp:
            path = Path(tmp) / REL
            with path.open("ab") as stream:
                stream.write(b"x" * (2 * pc.READ_CHARS) + b"\xff")
            with self.assertRaises(UnicodeDecodeError):
                pc.stale_payloads(Path(tmp))

    def test_stale_payload_count_is_named(self):
        (problem,) = self.run_check(4, "abc", prose="本文は**4文字／上限5000文字**。")
        self.assertIn("states 4 characters", problem)
        self.assertIn("has 3", problem)

    def test_prose_must_state_the_same_number(self):
        (problem,) = self.run_check(3, "abc", prose="本文は**9文字／上限5000文字**。")
        self.assertIn("does not say 3文字", problem)

    def test_exact_limit_passes(self):
        self.assertEqual(self.run_check(3, "文\n𠮷", prose="本文は 3文字。上限は3文字", limit=3), [])

    def test_one_character_over_limit(self):
        (problem,) = self.run_check(4, "abcd", limit=3)
        self.assertIn("4 characters", problem)
        self.assertIn("exceeds payload_limit 3", problem)

    def test_limit_uses_actual_length_even_when_count_is_stale(self):
        problems = self.run_check(3, "abcd", limit=3)
        self.assertEqual(len(problems), 2)
        self.assertTrue(any("states 3 characters" in p for p in problems))
        self.assertTrue(any("exceeds payload_limit 3" in p for p in problems))

    def test_prose_numbers_must_match_whole_digits(self):
        for label in ("上限", "上限は"):
            with self.subTest(label=label):
                problems = self.run_check(3, "abc", prose=f"本文は13文字／{label}50文字", limit=5)
                self.assertEqual(len(problems), 2)
                self.assertTrue(any("does not say 3文字" in p for p in problems))
                self.assertTrue(any("payload_limit is 5" in p for p in problems))

    def test_limit_is_not_a_payload_count(self):
        (problem,) = self.run_check(3, "abc", prose="本文は13文字／上限は3文字", limit=3)
        self.assertIn("does not say 3文字", problem)

    def test_limit_is_optional(self):
        self.assertEqual(self.run_check(3, "abc", prose="本文は3文字。", limit=None), [])

    def test_baseline_tolerates_known_stale_claim_and_flags_fixed_one(self):
        known = f"{REL}\tpayload\t4\n"
        self.assertEqual(self.run_check(4, "abc", prose="本文は**4文字／上限5000文字**。", baseline_text=known), [])
        (problem,) = self.run_check(3, "abc", baseline_text=known)
        self.assertTrue(problem.startswith("stale-baseline"))


if __name__ == "__main__":
    unittest.main()
