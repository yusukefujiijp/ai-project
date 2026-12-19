import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import check_doc_versions as cdv  # noqa: E402


def repo(files: dict[str, str]) -> tempfile.TemporaryDirectory:
    tmp = tempfile.TemporaryDirectory()
    root = Path(tmp.name)
    for rel, text in files.items():
        (root / rel).parent.mkdir(parents=True, exist_ok=True)
        (root / rel).write_text(text, encoding="utf-8")
    subprocess.run(["git", "init", "-q"], cwd=root, check=True)
    subprocess.run(["git", "add", "-A"], cwd=root, check=True)
    return tmp


def doc(version: str, expected: str, last: str) -> str:
    return f'---\nversion: "{version}"\nexpected_eof: "{expected}"\n---\n\nbody\n\n{last}\n\n'


class DocVersions(unittest.TestCase):
    def run_check(self, files, baseline_text=""):
        with repo(files) as tmp:
            baseline = Path(tmp) / "baseline.txt"
            baseline.write_text(baseline_text, encoding="utf-8")
            return cdv.check(Path(tmp), baseline)

    def test_agreeing_markers_pass_in_every_marker_format(self):
        files = {
            "a.md": doc("v005", "EOF::ARK_A::v005", "EOF::ARK_A::v005"),
            "b.md": doc("v002-candidate", "B_EOF_v002-candidate", "B_EOF_v002-candidate"),
            "c.md": doc("1.14.0", "END::C::v1.14.0", "END::C::v1.14.0"),
            "d.md": "---\nexpected_eof: EOF::D::v001\n---\nno version field\nEOF::D::v001\n",
            "e.md": "no front matter\nEOF::E::v009\n",
        }
        self.assertEqual(self.run_check(files), [])

    def test_bumped_version_without_bumped_eof_is_named(self):
        (problem,) = self.run_check({"a.md": doc("v006", "EOF::ARK_A::v005", "EOF::ARK_A::v005")})
        self.assertIn("a.md -> version-mismatch (version v006, expected_eof v005)", problem)

    def test_trailing_eof_left_on_old_version_is_named(self):
        (problem,) = self.run_check({"a.md": doc("v006", "EOF::ARK_A::v006", "EOF::ARK_A::v005")})
        self.assertIn("a.md -> eof-mismatch (expected_eof EOF::ARK_A::v006, last line EOF::ARK_A::v005)", problem)

    def test_suffix_must_match_exactly(self):
        (problem,) = self.run_check({"a.md": doc("v001-human-authorized", "EOF::A::v001", "EOF::A::v001")})
        self.assertIn("version-mismatch", problem)

    def test_declared_eof_without_trailing_marker_fails(self):
        (problem,) = self.run_check({"a.md": doc("v001", "EOF::ARK_A::v001", "last paragraph of prose")})
        self.assertIn("a.md -> eof-missing (expected_eof EOF::ARK_A::v001)", problem)

    def test_frozen_directories_are_not_scanned(self):
        files = {
            "__archives/x.md": doc("v002", "EOF::X::v001", "prose"),
            "ark-project/y.md": doc("v002", "EOF::Y::v001", "prose"),
        }
        self.assertEqual(self.run_check(files), [])

    def test_baseline_tolerates_existing_and_flags_fixed_entries(self):
        files = {"a.md": doc("v002", "EOF::A::v001", "EOF::A::v001")}
        line = "a.md -> version-mismatch (version v002, expected_eof v001)\n"
        self.assertEqual(self.run_check(files, "# comment\n" + line), [])
        (problem,) = self.run_check(files, line + "b.md -> eof-missing (expected_eof EOF::B::v001)\n")
        self.assertTrue(problem.startswith("stale-baseline"))
        self.assertIn("b.md -> eof-missing", problem)


def hub(version: str, last: str, expected: str | None = None) -> str:
    eof = f'expected_eof: "{expected}"\n' if expected else ""
    return f'---\ntitle: hub\nversion: {version}\n{eof}---\n\nbody\n\n{last}\n'


class NoExpectedEof(unittest.TestCase):
    """Docs that carry version and a trailing EOF marker but no expected_eof."""

    def run_check(self, files, baseline_text=""):
        with repo(files) as tmp:
            baseline = Path(tmp) / "baseline.txt"
            baseline.write_text(baseline_text, encoding="utf-8")
            return cdv.check(Path(tmp), baseline)

    def test_real_past_mistake_97db0fe_skills_hub(self):
        # 97db0fe (2026-12-15) raised skills/README.md version to v0.64.0 and left the trailing EOF at v0.63.1.
        files = {"skills/README.md": hub("v0.64.0", "EOF::ARK_SHARED_SKILLS_HUB::v0.63.1")}
        (problem,) = self.run_check(files)
        self.assertIn("skills/README.md -> version-mismatch (version v0.64.0, trailing EOF v0.63.1)", problem)

    def test_earlier_real_drift_c9f7ffd_skills_hub(self):
        # c9f7ffd (2026-12-08): version v0.61.0, trailing EOF v0.60.0.
        (problem,) = self.run_check({"skills/README.md": hub("v0.61.0", "EOF::ARK_SHARED_SKILLS_HUB::v0.60.0")})
        self.assertIn("trailing EOF v0.60.0", problem)

    def test_agreeing_markers_pass_without_expected_eof(self):
        files = {
            "a.md": hub("v002-candidate", "EOF::A::v002-candidate"),
            "b.md": hub("v001-candidate", "<!-- B_EOF_v001-candidate -->"),
            "c.md": hub("v0.14.4", "C_EOF_v0.14.4"),
            "d.md": hub("1.2.0", "EOF::D::v1.2.0"),
            "e.md": hub("v003-human-authorized", "EOF::E::v003-human-authorized"),
        }
        self.assertEqual(self.run_check(files), [])

    def test_html_comment_marker_left_behind_is_named(self):
        (problem,) = self.run_check({"b.md": hub("v002-candidate", "<!-- B_EOF_v001-candidate -->")})
        self.assertIn("version-mismatch (version v002-candidate, trailing EOF v001-candidate)", problem)

    def test_suffix_must_match_exactly(self):
        (problem,) = self.run_check({"a.md": hub("v001-human-authorized", "EOF::A::v001")})
        self.assertIn("version-mismatch", problem)

    def test_prose_last_line_or_missing_version_is_not_flagged(self):
        files = {
            "a.md": hub("v002", "the last paragraph mentions EOF::A::v001 in prose"),
            "b.md": hub("v002", "plain prose"),
            "c.md": "---\ntitle: no version\n---\n\nEOF::C::v001\n",
            "d.md": "no front matter\nEOF::D::v001\n",
        }
        self.assertEqual(self.run_check(files), [])

    def test_expected_eof_docs_keep_their_old_rules(self):
        (problem,) = self.run_check({"a.md": hub("v002", "EOF::A::v001", expected="EOF::A::v001")})
        self.assertIn("version-mismatch (version v002, expected_eof v001)", problem)

    def test_frozen_directories_are_not_scanned(self):
        files = {"__archives/x.md": hub("v002", "EOF::X::v001"), "ark-project/y.md": hub("v002", "EOF::Y::v001")}
        self.assertEqual(self.run_check(files), [])

    def test_baseline_entry_shrinks_only(self):
        files = {"skills/README.md": hub("v0.64.0", "EOF::ARK_SHARED_SKILLS_HUB::v0.63.1")}
        line = "skills/README.md -> version-mismatch (version v0.64.0, trailing EOF v0.63.1)\n"
        self.assertEqual(self.run_check(files, line), [])
        fixed = {"skills/README.md": hub("v0.64.0", "EOF::ARK_SHARED_SKILLS_HUB::v0.64.0")}
        (problem,) = self.run_check(fixed, line)
        self.assertTrue(problem.startswith("stale-baseline"))


if __name__ == "__main__":
    unittest.main()
