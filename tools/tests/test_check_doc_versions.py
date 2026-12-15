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


if __name__ == "__main__":
    unittest.main()
