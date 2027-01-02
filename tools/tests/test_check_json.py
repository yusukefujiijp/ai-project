import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import check_json as cj  # noqa: E402


def repo(files: dict[str, str], *, use_git: bool = True) -> tempfile.TemporaryDirectory:
    tmp = tempfile.TemporaryDirectory()
    root = Path(tmp.name)
    for rel, content in files.items():
        path = root / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content, encoding="utf-8")
    if use_git:
        subprocess.run(["git", "init", "-q"], cwd=root, check=True)
        subprocess.run(["git", "add", "-A"], cwd=root, check=True)
    return tmp


DAY = "records/2026/12/2026-12-31.jsonl"
NEXT_DAY = "records/2027/01/2027-01-01.jsonl"
FIRST_ID = "10000000-0000-4000-8000-00000000000a"
SECOND_ID = "10000000-0000-4000-8000-00000000000b"
MIDNIGHT = "2026-12-31T15:00:00Z"


def activity(**changes) -> dict:
    return {
        "schema_version": 1,
        "id": FIRST_ID,
        "recorded_at": "2026-12-31T14:59:59Z",
        "recorded_by": "test",
        "summary": "Checked a sample.",
        "sources": [{"locator": "example:sample", "supports": "sample result"}],
        **changes,
    }


def jsonl(*rows) -> str:
    return "".join(json.dumps(row) + "\n" for row in rows)


class ActivityRecords(unittest.TestCase):
    def test_only_daily_paths_require_activity_objects(self):
        raw = jsonl({}, [], None).encode()
        for rel in ("other/2026/12/2026-12-31.jsonl", "records/2026/12/notes.jsonl"):
            self.assertEqual(cj.problems_in(rel, raw + b"\n"), [])
        problems = cj.problems_in(DAY, raw)
        for line in (1, 2, 3):
            self.assertTrue(any(p.startswith(f"{DAY}:{line}:") for p in problems), problems)

    def test_required_fields_and_types(self):
        for field in activity():
            with self.subTest(missing=field):
                row = activity()
                del row[field]
                (problem,) = cj.problems_in(DAY, jsonl(row).encode())
                self.assertIn(field, problem)
        for field, invalid in {
            "schema_version": [True, 1.0, "1", 2],
            "id": [[], FIRST_ID.upper(), FIRST_ID.replace("-", ""), "bad"],
            "recorded_at": [
                None, "2026-02-29T00:00:00Z", "2026-12-31T1:00:00Z",
                "2026-12-31T00:00:00+00:00", "2026-12-31T00:00:00.000Z",
            ],
            "recorded_by": [1, "  "],
            "summary": [False, "\t"],
            "sources": [
                {}, [], ["text"], [{}], [{"locator": "x", "supports": 1}],
                [activity()["sources"][0], {"locator": " ", "supports": "result"}],
            ],
        }.items():
            for value in invalid:
                with self.subTest(field=field, value=value):
                    problems = cj.problems_in(DAY, jsonl(activity(**{field: value})).encode())
                    self.assertTrue(any(field in p for p in problems), problems)

    def test_tokyo_midnight_changes_file_and_directories(self):
        before = jsonl(activity(extra={"preserved": True})).encode()
        after = jsonl(activity(recorded_at=MIDNIGHT)).encode()
        self.assertEqual(cj.problems_in(DAY, before), [])
        self.assertEqual(cj.problems_in(NEXT_DAY, after), [])
        for rel in (DAY, "records/2026/12/2027-01-01.jsonl"):
            (problem,) = cj.problems_in(rel, after)
            self.assertIn(NEXT_DAY, problem)
            self.assertIn("recorded_at", problem)

    def test_daily_lines_keep_syntax_checks_and_require_lf(self):
        good = jsonl(activity()).encode()
        for raw in (good.rstrip(), good + b"\n", good.replace(b"\n", b"\r\n"), b""):
            with self.subTest(raw=raw):
                self.assertTrue(cj.problems_in(DAY, raw))
        problems = cj.problems_in(DAY, good + b'{"a":1,"a":2}\nNaN\n')
        self.assertEqual([p.split(": ")[0] for p in problems], [f"{DAY}:2", f"{DAY}:3"])

    def test_streamed_daily_diagnostics_match_whole_file_order(self):
        good = jsonl(activity(), activity(id=SECOND_ID, corrects=FIRST_ID)).encode()
        files = {DAY: "", NEXT_DAY: jsonl(activity(recorded_at=MIDNIGHT))}
        with repo(files, use_git=False) as tmp, patch.object(cj, "tracked_json", return_value=sorted(files)):
            for raw in (b"", b"\n", good, good + b"\r\nNaN\n" + good.rstrip()):
                with self.subTest(raw=raw):
                    (Path(tmp) / DAY).write_bytes(raw)
                    seen = {}
                    expected = cj.problems_in(DAY, raw, seen)
                    expected += cj.problems_in(NEXT_DAY, files[NEXT_DAY].encode(), seen)
                    self.assertEqual(cj.check(Path(tmp)), expected)

    def test_invalid_utf8_discards_only_the_current_days_records(self):
        previous = "records/2026/12/2026-12-30.jsonl"
        correction = activity(id=SECOND_ID, recorded_at=MIDNIGHT, corrects=FIRST_ID)
        correction["sources"][0]["locator"] = previous
        files = {
            previous: jsonl(activity(recorded_at="2026-12-30T14:59:59Z")),
            DAY: "",
            NEXT_DAY: jsonl(correction),
        }
        prefix = jsonl(activity(id=SECOND_ID)).encode() + b"NaN\n"
        with repo(files, use_git=False) as tmp, patch.object(cj, "tracked_json", return_value=sorted(files)):
            for extra in (b"", b"[" * 65_536 + b"\n"):
                with self.subTest(nested=bool(extra)):
                    (Path(tmp) / DAY).write_bytes(prefix + extra + b"\xff")
                    self.assertEqual(cj.check(Path(tmp)), [
                        f"{DAY}: not valid UTF-8 (invalid start byte at byte {len(prefix + extra)})"
                    ])

    def test_same_day_duplicate_and_correction_targets(self):
        first = activity()
        (problem,) = cj.problems_in(DAY, jsonl(first, first).encode())
        self.assertTrue(problem.startswith(f"{DAY}:2:"))
        self.assertIn(f"{DAY}:1", problem)
        correction = activity(id=SECOND_ID, corrects=FIRST_ID)
        self.assertEqual(cj.problems_in(DAY, jsonl(first, correction).encode()), [])
        for target in (None, [], "bad", FIRST_ID, SECOND_ID):
            with self.subTest(target=target):
                (problem,) = cj.problems_in(DAY, jsonl(activity(corrects=target)).encode())
                self.assertIn("corrects", problem)

    def test_cross_day_duplicates_and_corrections(self):
        files = {DAY: jsonl(activity()), NEXT_DAY: jsonl(activity(recorded_at=MIDNIGHT))}
        with repo(files, use_git=False) as tmp, patch.object(cj, "tracked_json", return_value=sorted(files)):
            root = Path(tmp)
            (problem,) = cj.check(root)
            self.assertTrue(problem.startswith(f"{NEXT_DAY}:1:"))
            self.assertIn(f"{DAY}:1", problem)
            correction = activity(id=SECOND_ID, recorded_at=MIDNIGHT, corrects=FIRST_ID)
            (root / NEXT_DAY).write_text(jsonl(correction), encoding="utf-8")
            (problem,) = cj.check(root)
            self.assertIn("sources", problem)
            correction["sources"][0]["locator"] = DAY + "#L1"
            (root / NEXT_DAY).write_text(jsonl(correction), encoding="utf-8")
            self.assertEqual(cj.check(root), [])


class CheckJson(unittest.TestCase):
    def test_jsonl_checks_each_line_before_reading_the_next(self):
        def lines():
            yield first.encode()
            parse.assert_called_once_with(first.removesuffix("\n"))
            yield second.encode()

        for rel, first, second in (
            ("r.jsonl", '{"id": 1}\n', '{"id": 2}'),
            (DAY, jsonl(activity()), jsonl(activity(id=SECOND_ID))),
        ):
            with (
                self.subTest(rel=rel),
                patch.object(cj, "tracked_json", return_value=[rel]),
                patch.object(Path, "open") as source,
                patch.object(cj, "parse", wraps=cj.parse) as parse,
            ):
                source.return_value.__enter__.return_value = lines()
                self.assertEqual(cj.check(Path(".")), [])
                self.assertEqual(parse.call_count, 2)

    def test_jsonl_preserves_lf_boundaries_and_error_order(self):
        text = '"あ\u2028い"\n \r\n{"v":[-Infinity]}\n{"a":1,"a":2}\n1\r2\n{'
        with (
            repo({"r.jsonl": text}, use_git=False) as tmp,
            patch.object(cj, "tracked_json", return_value=["r.jsonl"]),
        ):
            problems = cj.check(Path(tmp))
        self.assertEqual(problems, cj.problems_in("r.jsonl", text.encode()))
        self.assertEqual([p.split(": ")[0] for p in problems], [f"r.jsonl:{i}" for i in (3, 4, 5, 6)])

    def test_jsonl_utf8_error_overrides_earlier_errors_at_absolute_byte_offset(self):
        prefix = '"猫"\r\n\nNaN\n{"a":"'.encode()
        with (
            repo({"r.jsonl": ""}, use_git=False) as tmp,
            patch.object(cj, "tracked_json", return_value=["r.jsonl"]),
        ):
            for tail, reason in (
                (b"\xe3\x82\n", "invalid continuation byte"),
                (b"\xe3\x82", "unexpected end of data"),
            ):
                with self.subTest(tail=tail):
                    (Path(tmp) / "r.jsonl").write_bytes(prefix + tail)
                    expected = [f"r.jsonl: not valid UTF-8 ({reason} at byte {len(prefix)})"]
                    self.assertEqual(cj.check(Path(tmp)), expected)
                    with patch.object(cj, "parse", side_effect=RecursionError):
                        self.assertEqual(cj.check(Path(tmp)), expected)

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
