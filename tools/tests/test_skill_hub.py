import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import check_skill_structure as css  # noqa: E402


class HubLinks(unittest.TestCase):
    def test_failed_label_consumes_nested_openers_in_one_match(self):
        openings = "[" * 8192
        for suffix in ("", "]", "](#fragment)"):
            with self.subTest(suffix=suffix):
                row = openings + suffix
                (candidate,) = css.HUB_LINK_CANDIDATE.finditer(row)
                self.assertEqual(candidate.end(), len(openings))
                self.assertEqual(list(css.hub_links(row)), [])

    def test_invalid_target_does_not_hide_an_adjacent_link(self):
        row = "[bad]()[bad](#x)[bad](\u3000x)[bad][](a/README.md)[x](b/SKILL.md"
        self.assertEqual(list(css.hub_links(row)), [("", "a/README.md"), ("x", "b/SKILL.md")])

    def test_first_opener_preserves_the_exact_legacy_label_distinction(self):
        row = "[[旧版の読取案内](a/README.md#x)[旧版の読取案内](b/README.md)"
        self.assertEqual(list(css.hub_links(row)), [
            ("[旧版の読取案内", "a/README.md"),
            ("旧版の読取案内", "b/README.md"),
        ])

    def test_brackets_in_the_target_do_not_start_a_second_link(self):
        row = "[a](dir/[b](file.md)[c](next.md title)"
        self.assertEqual(list(css.hub_links(row)), [("a", "dir/[b](file.md"), ("c", "next.md")])


if __name__ == "__main__":
    unittest.main()
