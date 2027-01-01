import sys
import tracemalloc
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

    def test_last_character_of_long_info_and_closing_lines_matters(self):
        opener = "```" + "x" * 65536
        closer = "```" + " \t" * 32768
        lines = [opener + "`", opener, closer + "x", "inside", closer + "\r\n", "outside"]
        self.assertEqual([flag for _, flag in mark_fences(lines)],
                         [False, True, True, True, True, False])

    def test_indentation_does_not_count_toward_marker_length(self):
        marker = "~" * 65536
        lines = [" " + marker + "a`b", "   " + marker[:-1], "inside", marker, "outside"]
        self.assertEqual([flag for _, flag in mark_fences(lines)],
                         [True, True, True, True, False])

    def test_long_markers_and_suffixes_are_not_copied(self):
        if tracemalloc.is_tracing():
            self.skipTest("Preserve the existing trace")
        size = 256 * 1024
        marker = "~" * size
        lines = [" " + marker + "x" * size, marker + " " * size, "outside"]
        # Build the input first. Even one marker or suffix copy would exceed this bound.
        tracemalloc.start()
        try:
            flags = [flag for _, flag in mark_fences(lines)]
            _, peak = tracemalloc.get_traced_memory()
        finally:
            tracemalloc.stop()
        self.assertEqual(flags, [True, True, False])
        self.assertLess(peak, size)

    def test_yields_without_reading_ahead(self):
        lines = iter(["first", "second"])
        self.assertEqual(next(mark_fences(lines)), ("first", False))
        self.assertEqual(next(lines), "second")
