import io
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import check_doc_versions as cdv  # noqa: E402


def repo(files: dict[str, str], *, use_git: bool = True) -> tempfile.TemporaryDirectory:
    tmp = tempfile.TemporaryDirectory()
    root = Path(tmp.name)
    for rel, text in files.items():
        (root / rel).parent.mkdir(parents=True, exist_ok=True)
        (root / rel).write_text(text, encoding="utf-8")
    if use_git:
        subprocess.run(["git", "init", "-q"], cwd=root, check=True)
        subprocess.run(["git", "add", "-A"], cwd=root, check=True)
    return tmp


def doc(version: str, expected: str, last: str) -> str:
    return f'---\nversion: "{version}"\nexpected_eof: "{expected}"\n---\n\nbody\n\n{last}\n\n'


class DocVersions(unittest.TestCase):
    def test_git_prefilter_keeps_nested_docs_under_pathspec_overrides(self):
        files = {name: "" for name in (
            "a.md", "docs/nested/b.md", "docs/c.MD", "data.csv",
            "__archives/d.md", "ark-project/e.md", "ark-project-old/f.md",
        )}
        expected = ["a.md", "ark-project-old/f.md", "docs/nested/b.md"]
        modes = ("GIT_LITERAL_PATHSPECS", "GIT_GLOB_PATHSPECS", "GIT_NOGLOB_PATHSPECS", "GIT_ICASE_PATHSPECS")
        with repo(files) as tmp, patch.dict(os.environ):
            for mode in modes:
                os.environ.pop(mode, None)
            root = Path(tmp)
            with patch.object(cdv, "tracked_files", wraps=cdv.tracked_files) as listing:
                self.assertEqual(cdv.live_docs(root), expected)
                listing.assert_called_once_with(root, "*.md")
            for mode in modes:
                with self.subTest(mode=mode), patch.dict(os.environ, {mode: "1"}):
                    self.assertEqual(cdv.live_docs(root), expected)

    def test_only_tracked_documents_are_checked(self):
        with repo({"tracked.md": "EOF::X::v001"}) as tmp:
            root = Path(tmp)
            (root / "draft.md").write_text("EOF::X::v001", encoding="utf-8")
            (problem,) = cdv.check(root, root / "none.txt")
            self.assertIn("tracked.md -> versioned-eof", problem)

    def test_scan_reads_long_body_in_chunks_and_keeps_marker_before_blank_chunks(self):
        class BoundedReader(io.StringIO):
            def read(self, size=-1):
                if not 0 < size <= cdv.SCAN_CHARS:
                    raise AssertionError("unbounded read")
                return super().read(size)

        text = "---\nexpected_eof: EOF::A\n---\n" + "本文\n" * cdv.SCAN_CHARS
        source = BoundedReader(text + "EOF::A::v002\n" + " \t\n" * cdv.SCAN_CHARS)
        with patch.object(cdv, "live_docs", return_value=["a.md"]), patch.object(Path, "open", return_value=source):
            self.assertEqual(cdv.scan(Path(".")), (
                {"a.md -> eof-mismatch (expected_eof EOF::A, last line EOF::A::v002)"},
                {"a.md": "EOF::A::v002"},
            ))

    def test_chunk_boundary_cannot_close_a_partial_or_unterminated_header(self):
        prefix = "---\nversion: v002\n---"
        header = prefix + " not a fence\nexpected_eof: EOF::A::v001\n"
        with tempfile.TemporaryDirectory() as tmp, patch.object(cdv, "SCAN_CHARS", len(prefix)):
            path = Path(tmp) / "a.md"
            path.write_text(header + "---\nEOF::A::v001", encoding="utf-8")
            self.assertEqual(cdv.inspect_file(path), (
                ["version-mismatch (version v002, expected_eof v001)"], "EOF::A::v001",
            ))
            path.write_text(header + "body\nEOF::A::v003", encoding="utf-8")
            self.assertEqual(cdv.inspect_file(path), ([], "EOF::A::v003"))

    def test_streamed_tail_preserves_decoding_and_splitlines_boundaries(self):
        header = "\ufeff--- # metadata\r\nexpected_eof: EOF::A\r---\n"
        with tempfile.TemporaryDirectory() as tmp, patch.object(cdv, "SCAN_CHARS", 64):
            path = Path(tmp) / "a.md"
            for sep in ("\r", "\r\n", "\v", "\f", "\x1c", "\x1d", "\x1e", "\x85", "\u2028", "\u2029"):
                with self.subTest(sep=sep):
                    path.write_bytes(header.encode() + b"x\n" * 100 + b"\xff" + sep.encode() + b"EOF::A")
                    self.assertEqual(cdv.inspect_file(path), ([], ""))
            path.write_bytes(b"body\n" * 50 + b"<!-- A_EOF_v002 -->\r\n")
            self.assertEqual(cdv.inspect_file(path), ([], "<!-- A_EOF_v002 -->"))

    def run_check(self, files, baseline_text="", versioned_text=None):
        with repo(files, use_git=False) as tmp, patch.object(cdv, "tracked_files", return_value=sorted(files)):
            baseline = Path(tmp) / "baseline.txt"
            baseline.write_text(baseline_text, encoding="utf-8")
            versioned = Path(tmp) / "versioned.txt"
            if versioned_text is None:
                # Tests written before the ratchet: list every file so the ratchet stays silent.
                versioned_text = "".join(f"{f}\n" for f in files)
            versioned.write_text(versioned_text, encoding="utf-8")
            return cdv.check(Path(tmp), baseline, versioned)

    def test_agreeing_markers_pass_in_every_marker_format(self):
        files = {
            "a.md": doc("v005", "EOF::ARK_A::v005", "EOF::ARK_A::v005"),
            "b.md": doc("v002-candidate", "B_EOF_v002-candidate", "B_EOF_v002-candidate"),
            "c.md": doc("1.14.0", "END::C::v1.14.0", "END::C::v1.14.0"),
            "d.md": "---\nexpected_eof: EOF::D::v001\n---\nno version field\nEOF::D::v001\n",
            "e.md": "no front matter\nEOF::E::v009\n",
        }
        self.assertEqual(self.run_check(files), [])

    def test_suffix_must_match_exactly(self):
        (problem,) = self.run_check({"a.md": doc("v001-human-authorized", "EOF::A::v001", "EOF::A::v001")})
        self.assertIn("version-mismatch", problem)

    def test_baseline_tolerates_existing_and_flags_fixed_entries(self):
        files = {"a.md": doc("v002", "EOF::A::v001", "EOF::A::v001")}
        line = "a.md -> version-mismatch (version v002, expected_eof v001)\n"
        self.assertEqual(self.run_check(files, "# comment\n" + line), [])
        (problem,) = self.run_check(files, line + "b.md -> eof-missing (expected_eof EOF::B::v001)\n")
        self.assertTrue(problem.startswith("stale-baseline"))
        self.assertIn("b.md -> eof-missing", problem)

    # Versionless EOF markers (EOF::NAME, END::NAME, NAME_EOF): version lives only in "version:".

    def test_versionless_marker_matching_trailing_line_passes(self):
        files = {
            "a.md": doc("v003", "EOF::NAME", "EOF::NAME"),
            "b.md": doc("v003", "END::NAME", "END::NAME"),
            "c.md": doc("1.2.0", "NAME_EOF", "NAME_EOF"),
            "d.md": "---\nexpected_eof: EOF::D\n---\nno version field\nEOF::D\n",
        }
        self.assertEqual(self.run_check(files, versioned_text=""), [])

    def test_versionless_marker_without_trailing_marker_fails_with_guidance(self):
        for expected in ("EOF::NAME", "END::NAME", "NAME_EOF"):
            with self.subTest(expected=expected):
                (problem,) = self.run_check({"a.md": doc("v003", expected, "last paragraph of prose")})
                self.assertIn(f"a.md -> eof-missing (expected_eof {expected})", problem)
                self.assertIn(cdv.GUIDANCE, problem)

    def test_versionless_marker_with_other_trailing_marker_fails_as_missing(self):
        (problem,) = self.run_check({"a.md": doc("v003", "EOF::NAME", "EOF::OTHER")})
        self.assertIn("a.md -> eof-missing (expected_eof EOF::NAME)", problem)
        self.assertIn(cdv.GUIDANCE, problem)

    def test_versionless_marker_with_leftover_version_suffix_is_mismatch(self):
        for expected, last in (("EOF::NAME", "EOF::NAME::v003"), ("NAME_EOF", "NAME_EOF_v003")):
            with self.subTest(expected=expected):
                (problem,) = self.run_check({"a.md": doc("v003", expected, last)})
                self.assertIn(f"a.md -> eof-mismatch (expected_eof {expected}, last line {last})", problem)
                self.assertIn(cdv.GUIDANCE, problem)

    def test_legacy_versioned_markers_still_fail_as_before(self):
        cases = {
            "eof-mismatch": (doc("v006", "EOF::ARK_A::v006", "EOF::ARK_A::v005"), "eof-mismatch (expected_eof EOF::ARK_A::v006, last line EOF::ARK_A::v005)"),
            "eof-missing": (doc("v001", "B_EOF_v001", "prose"), "eof-missing (expected_eof B_EOF_v001)"),
            "end-mismatch": (doc("v002", "END::C::v002", "END::C::v001"), "eof-mismatch (expected_eof END::C::v002, last line END::C::v001)"),
        }
        problems = self.run_check({f"{kind}.md": text for kind, (text, _) in cases.items()})
        self.assertEqual(len(problems), len(cases))
        for kind, (_, key) in cases.items():
            with self.subTest(kind=kind):
                (problem,) = [p for p in problems if p.startswith(f"{kind}.md -> ")]
                self.assertTrue(problem.startswith(f"{kind}.md -> {key}"), problem)
                self.assertIn("say the same version", problem)
                self.assertIn(cdv.GUIDANCE, problem)


# One-way ratchet: tools/versioned-eof-baseline.txt lists the files that still carry a versioned EOF.

HEADER = "# shrink-only\n"


class VersionedEofRatchet(unittest.TestCase):
    def run_check(self, files, versioned_text):
        with repo(files, use_git=False) as tmp, patch.object(cdv, "tracked_files", return_value=sorted(files)):
            versioned = Path(tmp) / "versioned.txt"
            versioned.write_text(versioned_text, encoding="utf-8")
            return cdv.check(Path(tmp), Path(tmp) / "none.txt", versioned)

    def test_new_file_with_versioned_expected_eof_fails(self):
        (problem,) = self.run_check({"new.md": doc("v001", "EOF::NEW::v001", "EOF::NEW::v001")}, HEADER)
        self.assertTrue(problem.startswith("new.md -> versioned-eof (EOF::NEW::v001)"), problem)
        self.assertIn("versionless EOF::NAME", problem)
        self.assertIn("python3 tools/check_doc_versions.py --fix <file>", problem)

    def test_new_file_with_trailing_only_versioned_eof_fails(self):
        cases = {
            "a.md": "---\nversion: v001\n---\nbody\nEOF::A::v001\n",
            "b.md": "---\nversion: v001\n---\nbody\nEND::B::v001\n",
            "c.md": "body\nC_EOF_v001-candidate\n",
            "d.md": "---\nversion: v001\n---\nbody\n<!-- D_EOF_v001-candidate -->\n",
        }
        problems = self.run_check(cases, HEADER)
        self.assertCountEqual([p.split(" (")[0] for p in problems], [f"{name} -> versioned-eof" for name in cases])

    def test_listed_baseline_file_passes(self):
        files = {
            "a.md": doc("v001", "EOF::A::v001", "EOF::A::v001"),
            "b.md": "---\nversion: v002\n---\nbody\nEOF::B::v002\n",
        }
        self.assertEqual(self.run_check(files, HEADER + "a.md\nb.md\n"), [])

    def test_migrated_or_deleted_file_still_in_baseline_does_not_fail(self):
        files = {
            "a.md": doc("v002", "EOF::A", "EOF::A"),
            "b.md": "---\nversion: v002\n---\nbody\nEOF::B\n",
        }
        self.assertEqual(self.run_check(files, HEADER + "a.md\nb.md\ngone.md\n"), [])

    def test_versionless_files_and_frozen_directories_pass_unlisted(self):
        files = {
            "a.md": doc("v001", "EOF::A", "EOF::A"),
            "b.md": "no front matter\nplain last line\n",
            "c.md": "body\nEOF::X_HTML_THUMBNAIL_DESIGN\n",
            "__archives/x.md": doc("v002", "EOF::X::v001", "prose"),
            "ark-project/y.md": doc("v002", "EOF::Y::v001", "prose"),
        }
        self.assertEqual(self.run_check(files, HEADER), [])

    def test_date_segment_in_name_is_not_a_version(self):
        text = doc("v001", "EOF::CLEANUP::20261003::v001", "EOF::CLEANUP::20261003::v001")
        self.assertEqual(cdv.versioned_eof(text), "EOF::CLEANUP::20261003::v001")
        fixed = doc("v001", "EOF::CLEANUP::20261003", "EOF::CLEANUP::20261003")
        self.assertEqual(cdv.versioned_eof(fixed), "")
        self.assertEqual(cdv.doc_problems(fixed), [])

    # Good test: caught unlisted EOFs in PRs #89, #106, #108, #109 and #110.
    def test_repository_baseline_covers_every_versioned_eof_on_this_tree(self):
        root = Path(__file__).resolve().parents[2]
        listed = set(cdv.baseline_lines(root / cdv.VERSIONED_BASELINE))
        self.assertTrue(listed)
        self.assertEqual(cdv.check(root, root / "tools/doc-versions-baseline.txt"), [])

    def test_mismatches_do_not_hide_the_versioned_marker(self):
        text = doc("v002", "EOF::A::v001", "EOF::A::v003")
        problems = self.run_check({"a.md": text}, HEADER)
        self.assertEqual(len(problems), 3)
        self.assertIn("eof-mismatch", problems[0])
        self.assertIn("version-mismatch", problems[1])
        self.assertIn("versioned-eof (EOF::A::v001)", problems[2])

    def test_version_mismatch_hint_points_to_fix(self):
        (problem,) = self.run_check({"a.md": doc("v006", "EOF::A::v005", "EOF::A::v005")}, HEADER + "a.md\n")
        self.assertTrue(problem.startswith("a.md -> version-mismatch (version v006, expected_eof v005)"), problem)
        self.assertIn("python3 tools/check_doc_versions.py --fix <file>", problem)
        self.assertNotIn("say the same version", problem)
        self.assertIn(cdv.GUIDANCE, problem)


class FixAndPrune(unittest.TestCase):
    def setUp(self):
        self.tmp = repo({
            "quoted.md": doc("v005", "EOF::Q::v005", "EOF::Q::v005"),
            "plain.md": "---\nversion: v002\nexpected_eof: END::P::v002-candidate\n---\nbody\n\nEND::P::v002-candidate\n",
            "under.md": "---\nversion: v0.1.0\nexpected_eof: U_EOF_v0.1.0\n---\nbody\nU_EOF_v0.1.0\n",
            "trail.md": "---\nversion: v002\n---\nbody\nEOF::T::v002\n",
            "html.md": "---\nversion: v001\n---\nbody\n<!-- H_EOF_v001-candidate -->\n\n",
            "date.md": doc("v001", "EOF::D::20261003::v001", "EOF::D::20261003::v001"),
            "clean.md": doc("v003", "EOF::C", "EOF::C"),
            "tools/versioned-eof-baseline.txt": HEADER + "quoted.md\ntrail.md\n",
            "__archives/z.md": doc("v001", "EOF::Z::v001", "EOF::Z::v001"),
            "ark-project/y.md": doc("v001", "EOF::Y::v001", "EOF::Y::v001"),
        })
        self.root = Path(self.tmp.name)
        self.cwd = Path.cwd()

    def tearDown(self):
        self.tmp.cleanup()

    def run_main(self, *args):
        import contextlib, io, os
        os.chdir(self.root)
        try:
            with contextlib.redirect_stdout(io.StringIO()) as self.stdout, contextlib.redirect_stderr(io.StringIO()):
                try:
                    return cdv.main(["--root", str(self.root), *args])
                except SystemExit as e:
                    return e.code
        finally:
            os.chdir(self.cwd)

    def text(self, rel):
        return (self.root / rel).read_text(encoding="utf-8")

    def test_fix_strips_version_from_expected_eof_and_trailing_line(self):
        before = self.text("tools/versioned-eof-baseline.txt")
        self.assertEqual(self.run_main("--fix", "quoted.md", "plain.md", "under.md"), 0)
        self.assertEqual(self.text("tools/versioned-eof-baseline.txt"), before)
        self.assertEqual(self.text("quoted.md"), doc("v005", "EOF::Q", "EOF::Q"))
        self.assertIn("\nexpected_eof: END::P\n", self.text("plain.md"))
        self.assertTrue(self.text("plain.md").endswith("\nEND::P\n"))
        self.assertIn("expected_eof: U_EOF\n", self.text("under.md"))
        self.assertTrue(self.text("under.md").endswith("U_EOF\n"))

    def test_fix_strips_trailing_only_and_html_comment_forms(self):
        self.assertEqual(self.run_main("--fix", "trail.md", "html.md", "date.md"), 0)
        self.assertTrue(self.text("trail.md").endswith("EOF::T\n"))
        self.assertTrue(self.text("html.md").endswith("<!-- H_EOF -->\n\n"))
        self.assertEqual(self.text("date.md"), doc("v001", "EOF::D::20261003", "EOF::D::20261003"))

    def test_fix_never_truncates_prose_or_partial_markers(self):
        path = self.root / "prose.md"
        for last in ("末尾の例は A_EOF_v003 です。", "example A_EOF_v003", "EOF::A::v003 is an example",
                     "END::A::v003.", "<!-- A_EOF_v003 note -->"):
            with self.subTest(last=last):
                original = f"body\n{last}\n".encode()
                path.write_bytes(original)
                self.assertEqual(self.run_main("--fix", path.name), 1)
                self.assertIn("prose.md: skipped", self.stdout.getvalue())
                self.assertEqual(path.read_bytes(), original)

    def test_fix_preserves_yaml_comments_quotes_and_line_endings_on_rerun(self):
        path = self.root / "commented.md"
        for quote in ('"', "'", ''):
            for newline in ("\n", "\r\n"):
                with self.subTest(quote=quote, newline=newline):
                    template = newline.join([
                        "---" if quote else "--- # metadata", "version: v003 # retain",
                        f"expected_eof:  {quote}{{marker}}{quote}\t # was A_EOF_v003  ",
                        "---", "history A_EOF_v003", "  {marker}  ", "", "",
                    ])
                    original = template.format(marker="A_EOF_v003")
                    expected = template.format(marker="A_EOF")
                    path.write_bytes(original.encode())
                    self.assertEqual(cdv.inspect_doc(original), ([], "A_EOF_v003"))
                    self.assertEqual(self.run_main("--fix", path.name), 0)
                    self.assertEqual(path.read_bytes(), expected.encode())
                    self.assertEqual(cdv.inspect_doc(expected), ([], ""))
                    with patch.object(Path, "write_bytes") as write:
                        self.assertEqual(self.run_main("--fix", path.name), 0)
                        write.assert_not_called()

    def test_fix_skips_unsafe_pairs_without_partial_writes_and_continues(self):
        path = self.root / "unsafe.md"
        for declaration, last in [
            ('expected_eof: "EOF::A::v003', "EOF::A::v003"),
            ("expected_eof: |\n  EOF::A::v003", "EOF::A::v003"),
            ("expected_eof: EOF::A::v003\n  more text", "EOF::A::v003"),
            ('{expected_eof: "EOF::A::v003"}', "EOF::A::v003"),
            ("expected_eof: EOF::A::v003\ntitle: A\nexpected_eof: EOF::B::v003", "EOF::A::v003"),
            ("expected_eof: EOF::A::v003", "EOF::B::v003"),
            ("expected_eof: EOF::A::v003", "last paragraph"),
        ]:
            with self.subTest(declaration=declaration, last=last):
                original = f"---\n{declaration}\n---\nbody\n{last}".encode()
                path.write_bytes(original)
                self.assertEqual(self.run_main("--fix", path.name, "quoted.md"), 1)
                self.assertIn("unsafe.md: skipped", self.stdout.getvalue())
                self.assertEqual(path.read_bytes(), original)
                self.assertEqual(self.text("quoted.md"), doc("v005", "EOF::Q", "EOF::Q"))

    def test_fix_is_idempotent(self):
        names = ["quoted.md", "plain.md", "under.md", "trail.md", "html.md", "date.md", "clean.md"]
        self.assertEqual(self.run_main("--fix", *names), 0)
        once = {n: self.text(n) for n in names}
        self.assertEqual(self.run_main("--fix", *names), 0)
        self.assertEqual({n: self.text(n) for n in names}, once)

    def test_fix_requires_explicit_paths(self):
        self.assertNotEqual(self.run_main("--fix"), 0)
        self.assertEqual(self.text("quoted.md"), doc("v005", "EOF::Q::v005", "EOF::Q::v005"))

    def test_fix_refuses_frozen_paths(self):
        for rel in ("__archives/z.md", "ark-project/y.md"):
            with self.subTest(rel=rel):
                self.assertEqual(self.run_main("--fix", rel), 1)
                self.assertEqual(self.text(rel), doc("v001", "EOF::Z::v001" if "z" in rel else "EOF::Y::v001", "EOF::Z::v001" if "z" in rel else "EOF::Y::v001"))

    def test_prune_baseline_removes_migrated_and_keeps_still_versioned(self):
        baseline = self.root / "tools/versioned-eof-baseline.txt"
        baseline.write_text(HEADER + "clean.md\ngone.md\nquoted.md\ntrail.md\n", encoding="utf-8")
        self.assertEqual(self.run_main("--prune-baseline"), 0)
        self.assertEqual(baseline.read_text(encoding="utf-8"), HEADER + "quoted.md\ntrail.md\n")
        original = self.text("quoted.md")
        self.assertEqual(self.run_main("--fix", "quoted.md"), 0)
        self.assertEqual(self.run_main("--prune-baseline"), 0)
        self.assertEqual(baseline.read_text(encoding="utf-8"), HEADER + "trail.md\n")
        (self.root / "quoted.md").write_text(original, encoding="utf-8")
        problems = cdv.check(self.root, self.root / "none.txt", baseline)
        self.assertTrue(any(p.startswith("quoted.md -> versioned-eof") for p in problems), problems)


if __name__ == "__main__":
    unittest.main()
