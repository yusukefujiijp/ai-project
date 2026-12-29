import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import check_json as cj  # noqa: E402


def repo(files: dict[str, str]) -> tempfile.TemporaryDirectory:
    tmp = tempfile.TemporaryDirectory()
    root = Path(tmp.name)
    for rel, content in files.items():
        path = root / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content, encoding="utf-8")
    subprocess.run(["git", "init", "-q"], cwd=root, check=True)
    subprocess.run(["git", "add", "-A"], cwd=root, check=True)
    return tmp


class CheckJson(unittest.TestCase):
    def test_only_tracked_non_archived_json_and_jsonl_are_checked(self):
        with repo({
            "a.json": '{"items": [1, 2]}\n',
            "b.jsonl": '{"id": 1}\n\n{"id": 2}\n',
            "empty.jsonl": "\n",
            "notes.md": "not json",
            "__archives/old.json": "not json",
        }) as tmp:
            root = Path(tmp)
            (root / "draft.json").write_text("not json", encoding="utf-8")
            self.assertEqual(cj.check(root), [])
            (root / "b.jsonl").write_text("{}\ninvalid", encoding="utf-8")
            (problem,) = cj.check(root)
            self.assertTrue(problem.startswith("b.jsonl:2:"), problem)

    # Regression fixtures from the items.json incident replayed in PR #100.
    def test_placeholder_text_in_json_is_named(self):
        for raw in (b"PLACEHOLDER_FOR_FULL_UPDATE\n", b"$(cat /tmp/items_updated.json)\n"):
            with self.subTest(raw=raw):
                (problem,) = cj.problems_in("ark-recall-portal/items.json", raw)
                self.assertTrue(problem.startswith("ark-recall-portal/items.json: not valid JSON"))

    def test_nonstandard_constants_are_rejected_in_json(self):
        for token in ("NaN", "Infinity", "-Infinity"):
            with self.subTest(token=token):
                (problem,) = cj.problems_in("a.json", token.encode())
                self.assertTrue(problem.startswith("a.json: not valid JSON"))
                self.assertIn(token, problem)

    def test_nested_constant_and_duplicate_key_report_their_jsonl_lines(self):
        raw = b'{"id": 1}\n\n{"values": [0, -Infinity]}\n{"a": 1, "a": 2}\n{"id": 2}\n'
        constant, duplicate = cj.problems_in("r.jsonl", raw)
        self.assertTrue(constant.startswith("r.jsonl:3:"))
        self.assertIn("-Infinity", constant)
        self.assertTrue(duplicate.startswith("r.jsonl:4:"))
        self.assertIn("duplicate key 'a'", duplicate)

    def test_quoted_constants_are_valid_strings(self):
        raw = b'["NaN", "Infinity", "-Infinity"]\n'
        self.assertEqual(cj.problems_in("a.json", raw), [])
        self.assertEqual(cj.problems_in("r.jsonl", raw), [])

    def test_duplicate_key_is_named(self):
        (problem,) = cj.problems_in("a.json", b'{"a": 1, "a": 2}')
        self.assertIn("duplicate key 'a'", problem)

    def test_bad_jsonl_lines_report_their_line_numbers(self):
        problems = cj.problems_in("r.jsonl", b'{"id": 1}\n{"id": 2,\n\n{"id": 3} {"id": 4}\n')
        self.assertEqual([p.split(": ")[0] for p in problems], ["r.jsonl:2", "r.jsonl:4"])

    def test_invalid_utf8_is_named(self):
        (problem,) = cj.problems_in("a.json", b'{"a": "\xff"}')
        self.assertIn("not valid UTF-8", problem)

    def test_command_exit_code(self):
        script = Path(cj.__file__)
        with repo({"a.json": "PLACEHOLDER"}) as tmp:
            bad = subprocess.run([sys.executable, str(script), "--root", tmp], capture_output=True, text=True)
            (Path(tmp) / "a.json").write_text("{}", encoding="utf-8")
            good = subprocess.run([sys.executable, str(script), "--root", tmp], capture_output=True, text=True)
        self.assertEqual(bad.returncode, 1)
        self.assertIn("json: a.json", bad.stdout)
        self.assertEqual(good.returncode, 0)


if __name__ == "__main__":
    unittest.main()
