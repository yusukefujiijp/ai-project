import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import check_count_claims as cc  # noqa: E402


def build(root: Path, success_cases_claim: int, hub_claim: int) -> None:
    pillars = root / cc.PILLAR_DIR
    for name, n in zip(cc.PILLARS, (2, 1, 3)):
        (pillars / name).mkdir(parents=True)
        (pillars / name / f"{name}.jsonl").write_text('{"id": 1}\n' * n + "\n", encoding="utf-8")
    (root / "ai/agents/muse").mkdir(parents=True, exist_ok=True)
    (root / "ai/agents/muse/CONTROL.md").write_text(
        f"| 経験の基盤（三本柱） | ── | x | feedback 2／lessons 1／success-cases {success_cases_claim}（2026-12-06 現在）。 |\n",
        encoding="utf-8",
    )
    (root / "skills").mkdir()
    (root / "skills/README.md").write_text(
        f"## 2. Available skills\n\n掲載する共有Skillは{hub_claim}件。\n\n| Skill | 場面 | 入口 |\n|---|---|---|\n"
        "| A / a | x | [README](a/README.md) |\n| B / b | x | [README](b/README.md) / [SKILL.md](b/SKILL.md) |\n\n## 3. Next\n",
        encoding="utf-8",
    )


class CountClaims(unittest.TestCase):
    def run_check(self, success_cases: int, hub: int, baseline_text: str = "") -> list[str]:
        with tempfile.TemporaryDirectory() as tmp:
            build(Path(tmp), success_cases, hub)
            baseline = Path(tmp) / "baseline.txt"
            baseline.write_text(baseline_text, encoding="utf-8")
            return cc.check(Path(tmp), baseline)

    def test_matching_claims_pass(self):
        self.assertEqual(self.run_check(3, 2), [])

    def test_stale_pillar_count_is_named(self):
        (problem,) = self.run_check(2, 2)
        self.assertIn("success-cases 2", problem)
        self.assertIn("has 3 records", problem)

    def test_stale_skill_count_is_named(self):
        (problem,) = self.run_check(3, 1)
        self.assertIn("states 1 skills", problem)
        self.assertIn("links 2", problem)

    def test_baseline_tolerates_known_stale_claim_and_flags_fixed_one(self):
        known = "ai/agents/muse/CONTROL.md\tsuccess-cases\t2\n"
        self.assertEqual(self.run_check(2, 2, known), [])
        (problem,) = self.run_check(3, 2, known)
        self.assertTrue(problem.startswith("stale-baseline"))


if __name__ == "__main__":
    unittest.main()
