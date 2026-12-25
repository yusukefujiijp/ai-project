import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import check_json as cj  # noqa: E402


def repo(files: dict[str, bytes | str]) -> tempfile.TemporaryDirectory:
    tmp = tempfile.TemporaryDirectory()
    root = Path(tmp.name)
    for rel, content in files.items():
        path = root / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(content.encode("utf-8") if isinstance(content, str) else content)
    subprocess.run(["git", "init", "-q"], cwd=root, check=True)
    subprocess.run(["git", "add", "-A"], cwd=root, check=True)
    return tmp


class CheckJson(unittest.TestCase):
    def run_check(self, files):
        with repo(files) as tmp:
            return cj.check(Path(tmp))

    def test_valid_json_and_jsonl_pass(self):
        self.assertEqual(
            self.run_check(
                {
                    "a.json": '{"items": [1, 2]}\n',
                    "b.jsonl": '{"id": 1}\n\n{"id": 2}\n',
                    "empty.jsonl": "\n",
                    "notes.md": "PLACEHOLDER_FOR_FULL_UPDATE",
                }
            ),
            [],
        )

    def test_placeholder_text_in_json_is_named(self):
        (problem,) = self.run_check({"ark-recall-portal/items.json": "PLACEHOLDER_FOR_FULL_UPDATE\n"})
        self.assertTrue(problem.startswith("ark-recall-portal/items.json: not valid JSON"))

    def test_unexpanded_shell_substitution_in_json_is_named(self):
        (problem,) = self.run_check({"items.json": "$(cat /tmp/items_updated.json)\n"})
        self.assertIn("items.json", problem)

    def test_trailing_comma_is_named(self):
        self.assertEqual(len(self.run_check({"a.json": '{"a": 1,}'})), 1)

    def test_duplicate_key_is_named(self):
        (problem,) = self.run_check({"a.json": '{"a": 1, "a": 2}'})
        self.assertIn("duplicate key 'a'", problem)

    def test_bad_jsonl_line_reports_its_line_number(self):
        (problem,) = self.run_check({"r.jsonl": '{"id": 1}\n{"id": 2,\n'})
        self.assertTrue(problem.startswith("r.jsonl:2:"))

    def test_two_values_on_one_jsonl_line_fail(self):
        self.assertEqual(len(self.run_check({"r.jsonl": '{"id": 1} {"id": 2}\n'})), 1)

    def test_invalid_utf8_is_named(self):
        (problem,) = self.run_check({"a.json": b'{"a": "\xff"}'})
        self.assertIn("not valid UTF-8", problem)

    def test_untracked_and_archived_files_are_skipped(self):
        with repo({"ok.json": "{}"}) as tmp:
            root = Path(tmp)
            (root / "draft.json").write_text("not json", encoding="utf-8")
            archived = root / "__archives" / "old.json"
            archived.parent.mkdir()
            archived.write_text("not json", encoding="utf-8")
            subprocess.run(["git", "add", "__archives"], cwd=root, check=True)
            self.assertEqual(cj.check(root), [])

    def test_command_exit_code(self):
        script = Path(cj.__file__)
        with repo({"a.json": "PLACEHOLDER"}) as tmp:
            bad = subprocess.run([sys.executable, str(script), "--root", tmp], capture_output=True, text=True)
        with repo({"a.json": "{}"}) as tmp:
            good = subprocess.run([sys.executable, str(script), "--root", tmp], capture_output=True, text=True)
        self.assertEqual(bad.returncode, 1)
        self.assertIn("json: a.json", bad.stdout)
        self.assertEqual(good.returncode, 0)


if __name__ == "__main__":
    unittest.main()
