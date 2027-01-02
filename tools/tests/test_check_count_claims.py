import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import check_count_claims as cc  # noqa: E402


def build(root: Path, success_cases_claim: int, hub_claim: int, row_tail: str | None = None) -> None:
    pillars = root / cc.PILLAR_DIR
    for name, n in zip(cc.PILLARS, (2, 1, 3)):
        (pillars / name).mkdir(parents=True)
        (pillars / name / f"{name}.jsonl").write_text('{"id": 1}\n' * n + "\n", encoding="utf-8")
    (root / "ai/agents/muse").mkdir(parents=True, exist_ok=True)
    (root / "ai/agents/muse/CONTROL.md").write_text(
        "| 経験の基盤（三本柱） | ── | x | "
        + (row_tail if row_tail is not None else f"feedback 2／lessons 1／success-cases {success_cases_claim}（2026-12-06 現在）。")
        + " |\n",
        encoding="utf-8",
    )
    (root / "skills").mkdir()
    (root / "skills/README.md").write_text(
        f"## 2. Available skills\n\n掲載する共有Skillは{hub_claim}件。\n\n| Skill | 場面 | 入口 |\n|---|---|---|\n"
        "| A / a | x | [README](a/README.md) |\n| B / b | x | [README](b/README.md) / [SKILL.md](b/SKILL.md) |\n\n## 3. Next\n",
        encoding="utf-8",
    )


class CountClaims(unittest.TestCase):
    def test_cli_defaults_and_independent_overrides(self):
        root = Path("fixture").resolve()
        script = str(root / "tools/check_count_claims.py")
        baseline = root / "tools/count-claims-baseline.txt"
        for flags, expected_root, expected_baseline in (
            ([], root, baseline),
            (["--root", "other"], Path("other"), baseline),
            (["--baseline", "known.txt"], root, Path("known.txt")),
        ):
            with (
                self.subTest(flags=flags),
                patch.object(cc, "__file__", script),
                patch.object(sys, "argv", [script, *flags]),
                patch.object(cc, "check", return_value=[]) as check,
            ):
                self.assertEqual(cc.main(), 0)
                check.assert_called_once_with(expected_root, expected_baseline)

    def run_check(self, success_cases: int, hub: int, baseline_text: str = "", row_tail: str | None = None) -> list[str]:
        with tempfile.TemporaryDirectory() as tmp:
            build(Path(tmp), success_cases, hub, row_tail)
            baseline = Path(tmp) / "baseline.txt"
            baseline.write_text(baseline_text, encoding="utf-8")
            return cc.check(Path(tmp), baseline)

    def test_matching_claims_pass(self):
        self.assertEqual(self.run_check(3, 2), [])

    def test_jsonl_counts_nonblank_records_across_splitlines_boundaries(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "records.jsonl"
            for sep in ("\n", "\r", "\r\n", "\v", "\f", "\x1c", "\x1d", "\x1e", "\x85", "\u2028", "\u2029"):
                with self.subTest(separator=sep):
                    text = sep.join(["{}", " \t\u3000", "", "{}", "{}"])
                    path.write_bytes(text.encode("utf-8"))
                    self.assertEqual(cc.jsonl_records(path), 3)

    def test_jsonl_rejects_invalid_utf8_after_valid_records(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "records.jsonl"
            path.write_bytes(b"{}\n" * 4096 + b"\xff")
            with self.assertRaises(UnicodeDecodeError):
                cc.jsonl_records(path)

    # Good regression cases: stale success-cases (#23) and lessons (#68, #73).
    def test_stale_pillar_count_is_named(self):
        (problem,) = self.run_check(2, 2)
        self.assertIn("success-cases 2", problem)
        self.assertIn("has 3 records", problem)
        (problem,) = self.run_check(3, 2, row_tail="feedback 2／lessons 0／success-cases 3")
        self.assertIn("lessons 0", problem)
        self.assertIn("lessons.jsonl has 1 ", problem)

    def test_stale_skill_count_is_named(self):
        (problem,) = self.run_check(3, 1)
        self.assertIn("states 1 skills", problem)
        self.assertIn("links 2", problem)

    def check_hub(self, total=3, active=2, legacy=1, extra_row="", sentence=None):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            build(root, 3, total)
            if sentence is None:
                sentence = f"掲載する共有Skillは{total}件（現用{active}件と、後継行から参照する旧版の読取案内{legacy}件）。"
            (root / "skills/README.md").write_text(
                "## 2. Available skills\n\n"
                f"{sentence}"
                "旧名は[案内](alias/README.md)へ。\n\n"
                "| Skill | 使用場面 | 入口・手順 |\n|---|---|---|\n"
                "| A / a | x | [README・Query](a/README.md) / [SKILL.md](a/SKILL.md) "
                " / [旧版の読取案内](old/README.md) |\n"
                "| B / b | x | [README・Query](b/README.md) / [SKILL.md](b/SKILL.md) |\n"
                f"{extra_row}\n## 3. Next\n| C | x | [README](other/README.md) |\n",
                encoding="utf-8",
            )
            return cc.check(root, root / "none.txt")

    def test_wrong_breakdown_fails_even_when_the_total_matches(self):
        problems = self.check_hub(active=1, legacy=2)
        self.assertEqual(len(problems), 2)
        self.assertTrue(any("現用1件" in p and "現用2件" in p for p in problems))
        self.assertTrue(any("旧版の読取案内2件" in p and "旧版の読取案内1件" in p for p in problems))

    def test_spaced_skill_counts_are_checked(self):
        sentence = "掲載する共有Skillは 3件（現用 2件、旧版の読取案内　1件）。"
        self.assertEqual(self.check_hub(sentence=sentence), [])
        problems = self.check_hub(sentence="掲載する共有Skillは3件（現用 99件、旧版の読取案内　8件）。")
        self.assertEqual(len(problems), 2)
        self.assertTrue(any("現用 99件" in p and "現用2件" in p for p in problems))
        self.assertTrue(any("旧版の読取案内　8件" in p and "旧版の読取案内1件" in p for p in problems))

    def test_conflicting_skill_counts_are_checked_after_correct_ones(self):
        sentence = "掲載する共有Skillは3件（現用2件、現用99件）。掲載する共有Skillは4件。"
        problems = self.check_hub(sentence=sentence)
        self.assertEqual(len(problems), 2)
        self.assertTrue(any("現用99件" in p for p in problems))
        self.assertTrue(any("states 4 skills" in p for p in problems))

    def test_new_skill_with_only_total_updated_fails(self):
        row = "| C / c | x | [README・Query](c/README.md) / [SKILL.md](c/SKILL.md) |\n"
        (problem,) = self.check_hub(total=4, extra_row=row)
        self.assertIn("現用2件", problem)
        self.assertIn("現用3件", problem)
        self.assertEqual(self.check_hub(total=4, active=3, extra_row=row), [])

    def test_multiple_links_to_each_directory_count_once(self):
        row = "| See also | x | [SKILL.md](a/SKILL.md) / [旧版の読取案内](old/README.md) |\n"
        self.assertEqual(self.check_hub(extra_row=row), [])

    def test_another_legacy_guide_only_changes_the_legacy_count(self):
        row = "| See also | x | [SKILL.md](b/SKILL.md) / [旧版の読取案内](older/README.md) |\n"
        (problem,) = self.check_hub(total=4, extra_row=row)
        self.assertIn("旧版の読取案内1件", problem)
        self.assertIn("旧版の読取案内2件", problem)
        self.assertEqual(self.check_hub(total=4, legacy=2, extra_row=row), [])

    def test_baseline_tolerates_known_stale_claim_and_flags_fixed_one(self):
        known = "ai/agents/muse/CONTROL.md\tsuccess-cases\t2\n"
        self.assertEqual(self.run_check(2, 2, known), [])
        (problem,) = self.run_check(3, 2, known)
        self.assertTrue(problem.startswith("stale-baseline"))

    def test_pointer_form_counts_as_resolved(self):
        for tail in ("件数の原本は各 .jsonl ファイル。", "件数の原本は各 `.jsonl` ファイルです。"):
            self.assertEqual(self.run_check(3, 2, row_tail=tail), [], tail)

    def test_no_count_and_no_pointer_still_fails(self):
        for tail in ("三本柱を記録する。", "各 .jsonl ファイルに記録する。", "件数の原本は README"):
            (problem,) = self.run_check(3, 2, row_tail=tail)
            self.assertIn("neither", problem, tail)
            self.assertIn("update tools/check_count_claims.py", problem)

    def test_numeric_claim_wins_over_pointer_wording(self):
        tail = "feedback 2／lessons 1／success-cases 9。件数の原本は各 .jsonl ファイル。"
        (problem,) = self.run_check(3, 2, row_tail=tail)
        self.assertIn("success-cases 9", problem)

    def test_pointer_does_not_hide_individual_counts(self):
        pointer = "件数の原本は各 .jsonl ファイル。"
        self.assertEqual(self.run_check(3, 2, row_tail=pointer + "feedback 2"), [])
        for pillar, space in zip(cc.PILLARS, (" ", "　", "")):
            claim = f"{pillar}{space}999"
            with self.subTest(claim=claim):
                (problem,) = self.run_check(3, 2, row_tail=pointer + claim)
                self.assertIn(f"{pillar} 999", problem)
                self.assertIn(f"{pillar}.jsonl has", problem)

    def test_all_pillars_are_required_without_pointer(self):
        self.assertEqual(self.run_check(3, 2, row_tail="lessons1、feedback  2、success-cases　3"), [])
        (problem,) = self.run_check(3, 2, row_tail="feedback 2、lessons 1、lessons 1")
        self.assertIn("neither", problem)

    def test_conflicting_pillar_counts_are_checked_in_both_orders(self):
        complete = "feedback 2／lessons 1／success-cases 3"
        for tail in (complete + "、feedback 9", "feedback 9、" + complete):
            (problem,) = self.run_check(3, 2, row_tail=tail)
            self.assertIn("feedback 9", problem)

    def test_missing_row_still_fails(self):
        with tempfile.TemporaryDirectory() as tmp:
            build(Path(tmp), 3, 2)
            c = Path(tmp) / "ai/agents/muse/CONTROL.md"
            c.write_text("no row\n", encoding="utf-8")
            (problem,) = cc.check(Path(tmp), Path(tmp) / "none.txt")
            self.assertIn("neither", problem)


if __name__ == "__main__":
    unittest.main()
