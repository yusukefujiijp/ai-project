import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import check_markdown_links as cml  # noqa: E402


def repo(files: dict[str, str]) -> tempfile.TemporaryDirectory:
    tmp = tempfile.TemporaryDirectory()
    root = Path(tmp.name)
    for rel, text in files.items():
        (root / rel).parent.mkdir(parents=True, exist_ok=True)
        (root / rel).write_text(text, encoding="utf-8")
    subprocess.run(["git", "init", "-q"], cwd=root, check=True)
    subprocess.run(["git", "add", "-A"], cwd=root, check=True)
    return tmp


class MarkdownLinks(unittest.TestCase):
    def run_check(self, files, baseline_text=""):
        with repo(files) as tmp:
            baseline = Path(tmp) / "baseline.txt"
            baseline.write_text(baseline_text, encoding="utf-8")
            return cml.check(Path(tmp), baseline)

    def test_resolving_links_urls_anchors_and_code_pass(self):
        files = {
            "a/one.md": "[x](../b/two.md#top) [d](../b/) [u](https://example.com/nope.md) [h](#here)\n`[c](gone.md)`\n```\n[f](gone.md)\n```\n",
            "b/two.md": "x\n",
        }
        self.assertEqual(self.run_check(files), [])

    def test_strip_query_and_fragment_before_decoding_filename(self):
        files = {
            "docs/index.md": (
                "[relative](a%23b.txt?q#part) [absolute](/docs/a%23b.txt#part?q)\n"
                "[query only](?q#part) [missing](ok.txt%3Fmore?q#part)\n"
            ),
            "docs/a#b.txt": "",
            "docs/ok.txt": "",
        }
        self.assertEqual(self.run_check(files), [
            cml.dead_link_message("docs/index.md -> ok.txt%3Fmore?q#part"),
        ])

    def test_inline_code_removal_can_join_label_and_target(self):
        text = "plain\n~~~\n[hidden](hidden.md)\n~~~\n[visible]`code`(visible.md)\n"
        self.assertEqual(self.run_check({"a.md": text}), [cml.dead_link_message("a.md -> visible.md")])

    def test_only_prose_links_survive_fence_boundaries(self):
        text = (
            "   ~~~text\n[example](tilde.md)\n~~~text\n[example](trailing-text.md)\n   ~~~~ \t\n"
            "[before](before.md)\n"
            "````markdown\n```\n[example](short.md)\n"
            "~~~~\n[example](other-marker.md)\n````\n"
            "[after](after.md)\n"
            "```\n[example](next.md)\n```\n"
        )
        problems = self.run_check({"a.md": text})
        self.assertEqual(problems, [
            cml.dead_link_message("a.md -> after.md"),
            cml.dead_link_message("a.md -> before.md"),
        ])

    def test_inline_markers_do_not_open_a_block_and_unclosed_fence_reaches_eof(self):
        text = "See ```\n```example```\n[body](live.md)\n~~~\n[example](hidden.md)"
        self.assertEqual(self.run_check({"a.md": text}), [cml.dead_link_message("a.md -> live.md")])

    def test_large_file_keeps_fence_state_and_checks_links_on_both_sides(self):
        text = (
            "[before](before.md)\r\n````text\r\n"
            + "[hidden](hidden.md)\r\n" * 16000
            + "```\r\n[still hidden](short.md)\r\n````\t\r\n"
            "`[example](inline.md)`![image](image.png)[after](after.md)\r\n"
            "~~~\r\n[hidden](unclosed.md)"
        )
        self.assertGreater(len(text), cml.BULK_READ_LIMIT)
        self.assertEqual(self.run_check({"a.md": text}), [
            cml.dead_link_message("a.md -> after.md"),
            cml.dead_link_message("a.md -> before.md"),
        ])

    def test_large_file_finishes_links_and_fence_openers_across_chunks(self):
        text = (
            "a" * (cml.CHUNK_CHARS - 2) + "[x](before.md)\n"
            + "b" * (cml.CHUNK_CHARS - 2) + "\n~~~text\n"
            + "[hidden](hidden.md)\n" * 12000
            + "~~~\n[after](after.md)"
        )
        self.assertEqual(self.run_check({"a.md": text}), [
            cml.dead_link_message("a.md -> after.md"),
            cml.dead_link_message("a.md -> before.md"),
        ])

    def test_fence_in_bracket_free_chunk_applies_to_later_links(self):
        text = "~~~\n" + "plain\n" * 50000 + "[hidden](hidden.md)\n~~~\n[visible](visible.md)"
        self.assertEqual(self.run_check({"a.md": text}), [cml.dead_link_message("a.md -> visible.md")])

    def test_large_file_preserves_replacement_decoding_and_line_boundaries(self):
        with repo({"a.md": ""}) as tmp:
            path = Path(tmp) / "a.md"
            path.write_bytes(b"plain\n" * 50000 + b"[broken\rlabel](split.md)\r[X](bad\xff.md)\n[y](end.md)")
            self.assertEqual(list(cml.link_targets(path)), ["bad\ufffd.md", "end.md"])

    def test_image_exclusion_keeps_adjacent_links_and_links_at_start(self):
        text = "[start](a.md)![image](missing.png)[next](b.md)！[fullwidth](c.md)"
        self.assertEqual(cml.LINK.findall(text), ["a.md", "b.md", "c.md"])

    def test_link_left_behind_by_a_move_is_named(self):
        # Good regression case: broken relative links caught locally in #77, #106 and #109.
        (problem,) = self.run_check({"a/one.md": "[x](../old/two.md)\n", "new/two.md": "x\n"})
        self.assertIn("a/one.md -> ../old/two.md", problem)

    def test_frozen_directories_are_not_scanned(self):
        self.assertEqual(self.run_check({"__archives/x.md": "[x](gone.md)\n"}), [])

    def test_verbatim_port_relative_link_tells_the_porter_to_rewrite(self):
        files = {
            "ai/agents/muse/pstack-backup/ported.md": (
                "> Body below is the upstream text, unmodified.\n"
                "Follow the [Eval playbook](../poteto-mode/playbooks/eval.md).\n"
            ),
            "docs/note.md": "[x](../missing.md)\n",
        }
        problems = self.run_check(files)
        port = next(p for p in problems if "pstack-backup/ported.md" in p)
        other = next(p for p in problems if "docs/note.md" in p)
        self.assertIn("ported.md -> ../poteto-mode/playbooks/eval.md", port)
        self.assertIn("in-repo mirror path", port)
        self.assertIn("absolute upstream URL", port)
        self.assertIn("point it at the file's current path", other)
        self.assertNotIn("VERBATIM", other)

    def test_baseline_tolerates_existing_and_flags_fixed_entries(self):
        files = {"a.md": "[x](gone.md)\n[y](a.md)\n"}
        self.assertEqual(self.run_check(files, "a.md -> gone.md\n"), [])
        (problem,) = self.run_check(files, "a.md -> gone.md\na.md -> a.md\n")
        self.assertTrue(problem.startswith("stale-baseline"))


if __name__ == "__main__":
    unittest.main()
