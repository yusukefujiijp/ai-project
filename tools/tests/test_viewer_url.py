import io
import re
import sys
import unittest
from pathlib import Path
from unittest.mock import patch
from urllib.parse import parse_qs, urlsplit

ROOT = Path(__file__).resolve().parents[2]
SCRIPTS = ROOT / "skills/create-viewable-slides/scripts"
sys.path.insert(0, str(SCRIPTS))
from viewer_url import direct_pptx_url, main, viewer_url  # noqa: E402

RAW = "https://raw.githubusercontent.com/example/slides"
GITHUB = "https://github.com/example/slides"
PREFIXES = (f"{GITHUB}/blob", f"{GITHUB}/raw", RAW)


class ViewerUrlTests(unittest.TestCase):
    def test_main_urls_share_one_direct_url(self):
        expected = f"{RAW}/main/docs/%E8%B3%87%E6%96%99%201.pptx"
        for prefix in PREFIXES:
            for ref in ("main", "refs/heads/main"):
                with self.subTest(prefix=prefix, ref=ref):
                    self.assertEqual(direct_pptx_url(f"{prefix}/{ref}/docs/資料 1.pptx"), expected)

    def test_viewer_url_round_trip(self):
        result = viewer_url(f"{RAW}/refs/heads/main/資料.pptx")
        self.assertTrue(result.startswith("https://view.officeapps.live.com/op/view.aspx?src="))
        expected = f"{RAW}/main/%E8%B3%87%E6%96%99.pptx"
        self.assertEqual(parse_qs(urlsplit(result).query), {"src": [expected]})
        self.assertEqual(viewer_url(result), result)

    def test_full_commit_sha_is_preserved(self):
        sha = "0123456789abcdef" * 2 + "01234567"
        for prefix in PREFIXES:
            with self.subTest(prefix=prefix):
                result = direct_pptx_url(f"{prefix}/{sha}/deck.pptx")
                self.assertEqual(result, f"{RAW}/{sha}/deck.pptx")

    def test_other_refs_are_rejected(self):
        for prefix in PREFIXES:
            for ref in ("dev", "refs/heads/dev", "refs/tags/main", "abcdef0"):
                with self.subTest(prefix=prefix, ref=ref), self.assertRaises(ValueError):
                    direct_pptx_url(f"{prefix}/{ref}/deck.pptx")


class ViewerUrlCliTests(unittest.TestCase):
    def cli(self, *args):
        out, err = io.StringIO(), io.StringIO()
        with patch.multiple(sys, argv=["viewer_url.py", *args], stdout=out, stderr=err):
            try:
                main()
            except SystemExit as exc:
                return exc.code, out.getvalue(), err.getvalue()
        return 0, out.getvalue(), err.getvalue()

    def test_batch_preserves_order_and_duplicates(self):
        first = f"{GITHUB}/blob/refs/heads/main/資料 1.pptx"
        second = viewer_url(f"{RAW}/main/deck%202.pptx")
        urls = [first, second, first, second]
        expected = "".join(viewer_url(url) + "\n" for url in urls)
        self.assertEqual(self.cli("--batch", first), self.cli(first))
        self.assertEqual(self.cli("--batch", *urls), (0, expected, ""))

    def test_batch_reports_single_url_error_without_partial_output(self):
        good, bad = f"{RAW}/main/deck.pptx", f"{RAW}/main/deck.pdf"
        error = self.cli(bad)
        self.assertEqual(error[:2], (2, ""))
        self.assertIn("The file must end in .pptx.", error[2])
        self.assertEqual(self.cli("--batch", good, bad), error)
        self.assertEqual(self.cli("--batch", good, bad, good), error)

    def test_batch_requires_exact_flag_and_at_least_one_url(self):
        url = f"{RAW}/main/deck.pptx"
        for args in [("--batch",), ("--bat", url), (url, url), (url, "--batch", url)]:
            with self.subTest(args=args):
                self.assertEqual(self.cli(*args)[:2], (2, ""))


class IphoneShortcutTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        guide = (ROOT / "artifacts/slides/iphone-shortcut.md").read_text(encoding="utf-8")
        search, replacement, match = re.findall(r"^```text\n(.+)\n```$", guide, re.MULTILINE)[:3]
        # Adapt Shortcuts' capture references and end anchor to Python's re.
        cls.search = re.compile(search)
        cls.replacement = re.sub(r"\$(\d+)", r"\\g<\1>", replacement)
        cls.match = re.compile(match.replace(r"\z", r"\Z"))

    def shortcut_url(self, url):
        updated = self.search.sub(self.replacement, url)
        result = self.match.search(updated)
        return result.group() if result else None

    def test_main_urls_match_python_without_query_or_fragment(self):
        expected = f"{RAW}/main/docs/deck%201.pptx"
        for prefix in PREFIXES:
            for ref in ("main", "refs/heads/main"):
                for suffix in ("", "?raw=true", "#slide", "?raw=true#slide"):
                    url = f"{prefix}/{ref}/docs/deck%201.pptx{suffix}"
                    with self.subTest(url=url):
                        self.assertEqual(direct_pptx_url(url), expected)
                        self.assertEqual(self.shortcut_url(url), expected)

    def test_only_main_is_accepted(self):
        for prefix in PREFIXES:
            for ref in ("dev", "refs/heads/dev", "refs/tags/main", "Main", "main-old", "a" * 40):
                url = f"{prefix}/{ref}/deck.pptx"
                with self.subTest(url=url):
                    self.assertIsNone(self.shortcut_url(url))


if __name__ == "__main__":
    unittest.main()
