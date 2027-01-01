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
GOOD_B = {**GOOD, "SKILL.md": "---\nname: b\ndescription: x\n---\nbody\n"}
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

    def test_swapped_procedures_fail_on_both_rows(self):
        rows = (
            "| A / a | x | [README・Query](a/README.md) / [SKILL.md](b/SKILL.md) |\n"
            "| B / b | x | [README・Query](b/README.md) / [SKILL.md](a/SKILL.md) |"
        )
        problems = self.run_check({"a": GOOD, "b": GOOD_B}, rows)
        self.assertEqual([p.split(":")[0] for p in problems], ["row-mismatch", "row-mismatch"])
        for readme, procedure in (("a", "b"), ("b", "a")):
            self.assertTrue(any(f"{readme}/README.md" in p and f"{procedure}/SKILL.md" in p for p in problems))

    def test_another_live_procedure_is_not_hidden_by_a_matching_link(self):
        row = "| A | x | [README](a/README.md) / [手順](a/SKILL.md) / [詳細](b/SKILL.md#steps) |"
        (problem,) = self.run_check({"a": GOOD, "b": GOOD_B}, row)
        self.assertTrue(problem.startswith("row-mismatch"))
        self.assertIn("b/SKILL.md", problem)

    def test_procedure_matching_only_the_legacy_guide_fails(self):
        row = "| Skill A | x | [README](a/README.md) / [手順](./b/SKILL.md) / [旧版の読取案内](b/README.md) |"
        (problem,) = self.run_check({"a": GOOD, "b": GOOD_B}, row)
        self.assertTrue(problem.startswith("row-mismatch"))
        self.assertIn("a/README.md", problem)
        self.assertIn("b/SKILL.md", problem)

    def test_legacy_guide_and_pilot_are_not_live_row_targets(self):
        row = (
            "| A | x | [共有版README・Query](a/README.md#query) / [SKILL.md](a/SKILL.md) "
            "/ [旧版の読取案内](b/README.md) / [Pilot](../.agents/skills/n/README.md) |"
        )
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            build(root, {"a": GOOD, "b": GOOD_B}, row)
            pilot = root / ".agents/skills/n"
            pilot.mkdir(parents=True)
            (pilot / "SKILL.md").write_text(NEW_GOOD, encoding="utf-8")
            (pilot / "README.md").write_text("pilot", encoding="utf-8")
            self.assertEqual(css.violations(root), set())
            (pilot / "README.md").unlink()
            self.assertEqual(css.violations(root), {("dead-link", "../.agents/skills/n/README.md")})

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


# Expected-result fixture for experiment B2. It is NOT judging code and does not prove how
# the bots behave; it only records the agreed expectation. A change under .agents/skills/ is
# outside auto-merge (skill-structure change), even when it is Markdown only.
# (changed paths) -> expected result
B2_EXPECTED_NOT_AUTO_MERGEABLE = {
    (".agents/skills/new-skill/SKILL.md", ".agents/skills/new-skill/README.md"): "not auto-mergeable; human card",
}


NEW = ".agents/skills"
NEW_GOOD = "---\nname: n\ndescription: x\n---\nbody\n"


class NewLocation(unittest.TestCase):
    def run_check(self, new_files, skills=None, baseline_text=""):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            skills = {"a": GOOD} if skills is None else skills
            build(root, skills, ROW_A if "a" in skills else "")
            for rel, text in new_files.items():
                (root / NEW / rel).parent.mkdir(parents=True, exist_ok=True)
                (root / NEW / rel).write_text(text, encoding="utf-8")
            baseline = root / "baseline.txt"
            baseline.write_text(baseline_text, encoding="utf-8")
            return css.check(root, baseline)

    def rules(self, problems):
        return sorted(p.split(":")[0] for p in problems)

    def description_checker(self):
        # css.check only reads the tree, so each subtest can replace just SKILL.md.
        root = Path(self.enterContext(tempfile.TemporaryDirectory()))
        build(root, {"a": GOOD}, ROW_A)
        baseline = root / "baseline.txt"
        baseline.touch()
        skill_md = root / NEW / "n/SKILL.md"
        skill_md.parent.mkdir(parents=True)

        def check(text):
            skill_md.write_text(text, encoding="utf-8")
            return css.check(root, baseline)

        return check

    def test_valid_skill_passes_without_hub_row_or_readme(self):
        self.assertEqual(self.run_check({"n/SKILL.md": NEW_GOOD, "README.md": "top\n"}), [])

    def test_missing_skill_md(self):
        (problem,) = self.run_check({"n/notes.md": "x\n"})
        self.assertTrue(problem.startswith("new-skill-md"))
        self.assertIn(".agents/skills/n", problem)

    def test_name_mismatch(self):
        problems = self.run_check({"n/SKILL.md": "---\nname: other\ndescription: x\n---\n"})
        self.assertEqual(self.rules(problems), ["new-frontmatter"])

    def test_missing_front_matter_fails_name_and_description(self):
        problems = self.run_check({"n/SKILL.md": "no front matter\n"})
        self.assertEqual(self.rules(problems), ["new-description", "new-frontmatter"])

    def test_missing_empty_or_blank_description_fails(self):
        check = self.description_checker()
        for text in ("---\nname: n\n---\n", "---\nname: n\ndescription:\n---\n",
                     "---\nname: n\ndescription:   \n---\n", '---\nname: n\ndescription: ""\n---\n'):
            with self.subTest(text=text):
                self.assertEqual(self.rules(check(text)), ["new-description"])

    def test_description_requires_text_before_the_next_field(self):
        check = self.description_checker()
        for value in (
            "# comment", "null", "Null # comment", "NULL", "~", '"" # comment', "'  ' # comment",
            r'"\t\n"', r'"\x20\u3000\U00000020"', "|", ">- # comment", "|+\n   \n  ",
            ">2-\n\n# comment", "|2\n # outside", "\n  # comment",
        ):
            with self.subTest(value=value):
                text = f"---\nname: n\ndescription: {value}\nmetadata:\n  key: text\n---\nbody\n"
                self.assertEqual(self.rules(check(text)), ["new-description"])

    def test_description_preserves_quoted_and_multiline_text(self):
        check = self.description_checker()
        for value in (
            '"#" # comment', "'null'", '"~"', "'|'", "''''", r'"\"" # comment', "C# # comment",
            "| # comment\n  一行目\n  二行目", ">-\n\n  folded\n  text", "|2+\n  # literal",
            "\n  indented text", '"first\n  second"', "# comment\n  説明", r'"\\u3000"',
        ):
            with self.subTest(value=value):
                text = f"---\nname: n\ndescription: {value}\n---\nbody\n"
                self.assertEqual(check(text), [])

    def test_reserved_folder_without_skill_md_passes(self):
        self.assertEqual(self.run_check({"_drafts/notes.md": "x\n"}), [])

    def test_skill_md_directly_in_reserved_folder_fails(self):
        (problem,) = self.run_check({"_drafts/SKILL.md": NEW_GOOD})
        self.assertTrue(problem.startswith("misplaced"))
        self.assertIn(".agents/skills/_drafts/SKILL.md", problem)

    def test_deeper_skill_md_fails_even_in_reserved_folder(self):
        problems = self.run_check({
            "n/SKILL.md": NEW_GOOD,
            "n/references/SKILL.md": NEW_GOOD,
            "_drafts/old/SKILL.md": NEW_GOOD,
        })
        self.assertEqual(self.rules(problems), ["misplaced", "misplaced"])

    def test_name_collision_with_old_skill(self):
        skill = "---\nname: a\ndescription: x\n---\n"
        (problem,) = self.run_check({"a/SKILL.md": skill})
        self.assertTrue(problem.startswith("name-collision"))

    def test_unindexed_invalid_old_skill_still_collides_by_folder_name(self):
        problems = self.run_check({"n/SKILL.md": NEW_GOOD}, skills={"n": GOOD})
        self.assertEqual(self.rules(problems), ["frontmatter", "name-collision", "unindexed"])

    def test_reserved_old_folder_still_gets_structure_checks(self):
        problems = self.run_check({"_drafts/SKILL.md": NEW_GOOD}, skills={"_drafts": GOOD})
        self.assertEqual(self.rules(problems), ["frontmatter", "misplaced", "unindexed"])

    def test_indexed_old_folder_without_skill_md_does_not_collide(self):
        problems = self.run_check({"a/SKILL.md": GOOD["SKILL.md"]}, skills={"a": {"README.md": "r\n"}})
        self.assertEqual(problems, [])

    def test_baseline_entry_for_new_root_matches_and_goes_stale(self):
        baseline = "new-skill-md\t.agents/skills/n\tlegacy\n"
        self.assertEqual(self.run_check({"n/notes.md": "x\n"}, baseline_text=baseline), [])
        (problem,) = self.run_check({"n/SKILL.md": NEW_GOOD}, baseline_text=baseline)
        self.assertTrue(problem.startswith("stale-baseline"))


if __name__ == "__main__":
    unittest.main()
