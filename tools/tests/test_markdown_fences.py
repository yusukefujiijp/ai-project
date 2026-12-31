import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from markdown_fences import mark_fences  # noqa: E402


class MarkdownFences(unittest.TestCase):
    def test_openers_with_up_to_three_spaces(self):
        for opener in ("```python", "~~~a`b"):
            for spaces in range(4):
                line = " " * spaces + opener
                with self.subTest(line=line):
                    self.assertEqual(list(mark_fences([line, ""])), [(line, True), ("", True)])

    def test_invalid_openers_remain_prose(self):
        for line in ("", "本文```", "\t~~~", "    ```", "\u3000~~~", "``~", "```a`b"):
            with self.subTest(line=line):
                self.assertEqual(list(mark_fences([line])), [(line, False)])

    def test_only_matching_closer_ends_the_block(self):
        for line in ("```", "~~~~", "\t````", "````x", "    ````", "````\u00a0"):
            with self.subTest(line=line):
                lines = ["   ````py\r\n", line, "本文", "  ````` \t\r\n", "outside"]
                flags = [True, True, True, True, False]
                self.assertEqual(list(mark_fences(iter(lines))), list(zip(lines, flags)))

    def test_yields_without_reading_ahead(self):
        lines = iter(["first", "second"])
        self.assertEqual(next(mark_fences(lines)), ("first", False))
        self.assertEqual(next(lines), "second")
