import sys
import tempfile
import unittest
from pathlib import Path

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
    def run_check(self, success_cases: int, hub: int, baseline_text: str = "", row_tail: str | None = None) -> list[str]:
        with tempfile.TemporaryDirectory() as tmp:
            build(Path(tmp), success_cases, hub, row_tail)
            baseline = Path(tmp) / "baseline.txt"
            baseline.write_text(baseline_text, encoding="utf-8")
            return cc.check(Path(tmp), baseline)

    def test_matching_claims_pass(self):
        self.assertEqual(self.run_check(3, 2), [])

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

    def test_missing_row_still_fails(self):
        with tempfile.TemporaryDirectory() as tmp:
            build(Path(tmp), 3, 2)
            c = Path(tmp) / "ai/agents/muse/CONTROL.md"
            c.write_text("no row\n", encoding="utf-8")
            (problem,) = cc.check(Path(tmp), Path(tmp) / "none.txt")
            self.assertIn("neither", problem)


if __name__ == "__main__":
    unittest.main()
