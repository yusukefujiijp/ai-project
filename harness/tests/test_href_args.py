import io
import sys
import unittest
from contextlib import redirect_stderr, redirect_stdout
from unittest.mock import patch

from ark_harness import __main__ as cli


PREFIX = ["check-links", "--run", "run", "--source-id", "origin"]


def outcome(parse, argv):
    stdout, stderr = io.StringIO(), io.StringIO()
    with redirect_stdout(stdout), redirect_stderr(stderr):
        try:
            result = parse(argv)
        except SystemExit as exc:
            result = exc.code
    return result, stdout.getvalue(), stderr.getvalue()


class HrefArgsTests(unittest.TestCase):
    def test_many_hrefs_give_argparse_only_one_pair(self):
        hrefs = [f"page{i}.md" for i in range(8000)]
        argv = PREFIX + [arg for href in hrefs for arg in ("--href", href)]
        parser = cli.parser()
        with patch.object(sys, "argv", ["ark_harness", *argv]), \
                patch.object(cli, "parser", return_value=parser), \
                patch.object(parser, "parse_args", wraps=parser.parse_args) as parse:
            result = cli._parse_args(None)
        parse.assert_called_once_with(argv[:7])
        self.assertEqual(result.href, hrefs)

    def test_values_and_diagnostics_match_argparse(self):
        class CustomValue(str):
            def startswith(self, prefix):
                return False

        batch = PREFIX + ["--href", "one", "--href", "two"]
        cases = [
            PREFIX, batch, batch + ["--href"], batch + ["--help"],
            batch + ["--href", "one", "--href", "", "--href", "文書 A#見出し"],
            batch + ["--href", "https://example.invalid/?q=--help", "--href", "$(literal)"],
            batch + ["--hre", "three"], batch + ["--href=-file"],
            batch + ["--unknown", "three"], batch + ["--", "three"],
            batch + ["--run", "other"], batch + ["--source-id", "other"],
            ["check-link", *batch[1:]], ["check-links", *batch[3:], *batch[1:3]],
            ["check-links", "--run", "--help", *batch[3:]],
            [*batch[:4], "--help", *batch[5:]],
        ]
        for value in ("-", "-42", "-file", "--help", "--run", "--", "--href=three", CustomValue("--help")):
            cases.append([*batch, "--href", value])
        parse = cli.parser().parse_args
        for argv in cases:
            with self.subTest(argv=argv):
                self.assertEqual(outcome(cli._parse_args, iter(argv)), outcome(parse, argv))
