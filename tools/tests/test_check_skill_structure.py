import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import check_skill_structure as css  # noqa: E402

HUB = "## 2. Available skills\n\n| Skill | 場面 | 入口 |\n|---|---|---|\n{rows}\n\n## 3. Next\n"


def build(root: Path, skills: dict[str, dict[str, str]], rows: str) -> None:
    (root / "skills").mkdir()
    (root / "skills/README.md").write_text(HUB.format(rows=rows), encoding="utf-8")
    for name, files in skills.items():
        (root / "skills" / name).mkdir()
        for filename, text in files.items():
            (root / "skills" / name / filename).write_text(text, encoding="utf-8")


GOOD = {"SKILL.md": "---\nname: a\ndescription: x\n---\nbody\n", "README.md": "r\n"}
ROW_A = "| A / a | x | [README](a/README.md) |"


class SkillStructure(unittest.TestCase):
    def run_check(self, skills, rows, baseline_text=""):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            build(root, skills, rows)
            baseline = root / "baseline.txt"
            baseline.write_text(baseline_text, encoding="utf-8")
            return css.check(root, baseline)

    def test_complete_skill_passes(self):
        self.assertEqual(self.run_check({"a": GOOD}, ROW_A), [])

    def test_skill_added_without_index_row_is_named(self):
        (problem,) = self.run_check({"a": GOOD}, "")
        self.assertIn("skills/a/", problem)
        self.assertTrue(problem.startswith("unindexed"))

    def test_name_mismatch_missing_readme_and_dead_link(self):
        skill = {"SKILL.md": "---\nname: other\n---\n"}
        problems = self.run_check({"a": skill}, ROW_A + "\n| G / g | x | [README](gone/README.md) |")
        rules = sorted(p.split(":")[0] for p in problems)
        self.assertEqual(rules, ["dead-link", "dead-link", "frontmatter", "readme"])

    def test_baseline_tolerates_existing_and_flags_stale_entries(self):
        baseline = "unindexed\ta\tlegacy\nreadme\tzzz\tgone\n"
        (problem,) = self.run_check({"a": GOOD}, "", baseline)
        self.assertTrue(problem.startswith("stale-baseline"))
        self.assertIn("readme zzz", problem)


if __name__ == "__main__":
    unittest.main()
