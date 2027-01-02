import io
import json
import subprocess
import sys
import unittest
from contextlib import redirect_stderr, redirect_stdout
from datetime import datetime, timezone
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import check_overlap as overlap

LESSONS = "references/lessons/lessons.jsonl"


def pr(number, day=1, draft=False, count=1):
    return dict(number=number, createdAt=f"2026-12-{day:02}T12:00:00Z",
                isDraft=draft, changedFiles=count)


def inline_pr(number, *names, day=1, draft=False, change="MODIFIED"):
    nodes = [dict(path=name, changeType=change) for name in names]
    return pr(number, day, draft, len(nodes)) | {"files": dict(totalCount=len(nodes), nodes=nodes)}


def page(*nodes, total=None, more=False):
    info = dict(hasNextPage=more, endCursor="next" if more else None)
    connection = dict(nodes=nodes, totalCount=len(nodes) if total is None else total, pageInfo=info)
    return {"data": {"repository": {"pullRequests": connection}}}


def files(*names):
    return [dict(filename=name, status="modified") for name in names]


class OverlapTests(unittest.TestCase):
    def run_check(self, args, *responses):
        output, errors = io.StringIO(), io.StringIO()
        replies = [json.dumps(r).encode() if isinstance(r, list) else r for r in responses]
        with (patch.object(subprocess, "check_output", side_effect=replies) as gh,
              patch.object(overlap, "datetime", wraps=datetime) as clock,
              redirect_stdout(output), redirect_stderr(errors)):
            clock.now.return_value = datetime(2026, 12, 30, 12, tzinfo=timezone.utc)
            status = overlap.main(args)
        self.assertEqual(gh.call_count, len(responses))
        self.commands = [call.args[0] for call in gh.call_args_list]
        for cmd in self.commands:
            self.assertEqual(cmd[:6], ["gh", "api", "--hostname", "github.com", "--paginate", "--slurp"])
        self.errors = errors.getvalue()
        return status, output.getvalue().splitlines()

    def test_no_arguments_skip_without_gh(self):
        status, lines = self.run_check([])
        self.assertEqual(status, 0)
        self.assertIn("skipped", lines[0])

    def test_no_overlap(self):
        self.assertEqual(self.run_check(["--files", "a.md"], [page()]), (0, []))
        result = self.run_check(["--files", "a.md", "docs"], [page(pr(7))], [files("docs-old/a.md")])
        self.assertEqual(result, (0, []))

    def test_only_lessons_warns(self):
        result = self.run_check(["--files", LESSONS], [page(pr(7, draft=True))], [files(LESSONS)])
        self.assertEqual(result, (0, [f"WARN #7｜draft｜29日｜{LESSONS}"]))

    def test_pr_warns_only_while_all_file_lists_are_complete(self):
        prs = [page(pr(7), pr(8, 2), pr(9, 3))]
        args = ["--pr", "9"]
        warning = [f"WARN #7｜ready｜29日｜{LESSONS}"]
        result = self.run_check(args, prs, [files(LESSONS)], [files(LESSONS)], [files("x.md")])
        self.assertEqual(result, (0, warning))
        result = self.run_check(args, prs, [files(LESSONS)], [files(LESSONS)], [[]])
        self.assertEqual(result, (1, warning))
        self.assertIn("incomplete file list for #8", self.errors)

    def test_normal_overlap_fails_even_with_warning(self):
        result = self.run_check(["--files", "other-lessons.jsonl", LESSONS],
                                [page(pr(7, count=2))], [files(LESSONS, "other-lessons.jsonl")])
        self.assertEqual(result, (1, ["#7｜ready｜29日｜other-lessons.jsonl",
                                     f"WARN #7｜ready｜29日｜{LESSONS}"]))

    def test_folder_matches_components_and_reports_each_path_once(self):
        result = self.run_check(["--files", "./docs/", "docs/sub", "tools"],
                                [page(pr(7, count=3))],
                                [files("docs/sub/a.md", "docs-old/a.md", "tools/x.py")])
        self.assertEqual(result, (1, ["#7｜ready｜29日｜docs/sub/a.md", "#7｜ready｜29日｜tools/x.py"]))

    def test_folder_matching_preserves_literal_git_paths_for_short_and_long_lists(self):
        prs = [page(inline_pr(7, "docs/sub", "docs/sub/", "docs/sub//a", "docs/sub/deep/x",
                             "docs/sub/z", "docs/sub-old/y",
                             "./docs/sub/z", "docs//sub/z", "docs/./sub/z", "docs/submarine"))]
        for count in (0, 256):
            with self.subTest(count=count):
                extra = [f"other/{i}" for i in range(count)]
                args = ["--files", *extra, "./docs/sub/", "docs/sub", "docs/sub/deep"]
                self.assertEqual(self.run_check(args, prs), (1, [
                    "#7｜ready｜29日｜docs/sub", "#7｜ready｜29日｜docs/sub/",
                    "#7｜ready｜29日｜docs/sub//a", "#7｜ready｜29日｜docs/sub/deep/x",
                    "#7｜ready｜29日｜docs/sub/z"]))

    def test_dot_in_long_list_includes_both_sides_of_rename_and_warnings(self):
        args = ["--files", *(f"other/{i}" for i in range(256)), "."]
        prs = [page(pr(9, day=2), inline_pr(7, LESSONS, draft=True))]
        renamed = dict(status="renamed", filename="new/a", previous_filename="old/b")
        self.assertEqual(self.run_check(args, prs, [[renamed]]), (1, [
            f"WARN #7｜draft｜29日｜{LESSONS}", "#9｜ready｜28日｜new/a", "#9｜ready｜28日｜old/b"]))

    def test_earlier_pr_ignores_self_later_and_equal_times(self):
        result = self.run_check(["--pr", "7"], [page(pr(3, 2), pr(7), pr(5))], [files("a.md")])
        self.assertEqual(result, (0, []))
        self.assertIn("/pulls/7/files?", self.commands[1][-1])

    def test_later_pr_checks_all_pages_by_time_not_number(self):
        result = self.run_check(["--pr", "7"],
                                [page(pr(7, 3, count=2), total=2, more=True),
                                 page(pr(8, 1, draft=True, count=2), total=2)],
                                [files("a.md"), files("b.md")],
                                [files("a.md/child"), files("b.md")])
        self.assertEqual(result, (1, ["#8｜draft｜29日｜b.md"]))
        query = self.commands[0]
        self.assertEqual(query[6], "graphql")
        self.assertIn("states: [OPEN]", query[8])
        self.assertIn("after: $endCursor", query[8])
        self.assertNotIn("mutation", query[8])
        self.assertIn("/pulls/7/files?", self.commands[1][-1])
        self.assertIn("/pulls/8/files?", self.commands[2][-1])

    def test_renamed_file_includes_previous_name(self):
        renamed = dict(status="renamed", filename="new.md", previous_filename="old.md")
        result = self.run_check(["--files", "old.md"], [page(pr(9))], [[renamed]])
        self.assertEqual(result, (1, ["#9｜ready｜29日｜old.md"]))

    def test_complete_graphql_pages_need_no_rest_and_keep_output_order(self):
        prs = [page(inline_pr(9, "docs/z", "docs/a", "docs-old/b", day=2, change="ADDED"),
                    inline_pr(6, "docs/x", draft=True, change="DELETED"), total=4, more=True),
               page(inline_pr(5, LESSONS), inline_pr(8), total=4)]
        result = self.run_check(["--files", "docs", LESSONS], prs)
        self.assertEqual(result, (1, [f"WARN #5｜ready｜29日｜{LESSONS}", "#6｜draft｜29日｜docs/x",
                                     "#9｜ready｜28日｜docs/a", "#9｜ready｜28日｜docs/z"]))
        self.assertIn("files(first: 20) { totalCount nodes { path changeType } }", self.commands[0][8])

    def test_inline_target_checks_only_earlier_prs(self):
        prs = [page(pr(11, 3), inline_pr(9, "a", day=2), pr(2, 2), inline_pr(7, "a", "a/b"))]
        self.assertEqual(self.run_check(["--pr", "9"], prs), (1, ["#7｜ready｜29日｜a"]))

    def test_renamed_target_and_candidate_include_both_names_via_rest(self):
        prs = [page(inline_pr(7, "new.md", change="RENAMED"),
                    inline_pr(9, "new.md", day=2, change="RENAMED"))]
        renamed = [[dict(status="renamed", filename="new.md", previous_filename="old.md")]]
        result = self.run_check(["--pr", "9"], prs, renamed, renamed)
        self.assertEqual(result, (1, ["#7｜ready｜29日｜new.md", "#7｜ready｜29日｜old.md"]))
        self.assertIn("/pulls/9/files?", self.commands[1][-1])
        self.assertIn("/pulls/7/files?", self.commands[2][-1])

    def test_only_truncated_pr_needs_all_rest_pages(self):
        names = [f"p{i}" for i in range(20)]
        full = inline_pr(7, *names)
        large = inline_pr(8, *names, "last")
        large["files"]["nodes"].pop()
        result = self.run_check(["--files", "last"], [page(full, large)], [files(*names), files("last")])
        self.assertEqual(result, (1, ["#8｜ready｜29日｜last"]))
        self.assertIn("/pulls/8/files?", self.commands[1][-1])

    def test_unusable_inline_files_are_replaced_by_rest(self):
        item = dict(path="a", changeType="MODIFIED")
        for data in (None, [], {}, dict(totalCount=True, nodes=[item]), dict(totalCount=2, nodes=[item]),
                     dict(totalCount=1, nodes=None), dict(totalCount=1, nodes=[]),
                     dict(totalCount=1, nodes=[None]), dict(totalCount=1, nodes=[item | {"path": ""}]),
                     dict(totalCount=1, nodes=[item | {"path": 42}]),
                     dict(totalCount=1, nodes=[item | {"changeType": "COPIED"}]),
                     dict(totalCount=1, nodes=[item | {"changeType": []}])):
            with self.subTest(data=data):
                result = self.run_check(["--files", "b"], [page(pr(7) | {"files": data})], [files("b")])
                self.assertEqual(result, (1, ["#7｜ready｜29日｜b"]))
        duplicate = inline_pr(7, "a", "a")
        result = self.run_check(["--files", "b"], [page(duplicate)], [files("a", "b")])
        self.assertEqual(result, (1, ["#7｜ready｜29日｜b"]))

    def test_fallback_timeout_or_missing_rename_fails_after_inline_warning(self):
        prs = [page(inline_pr(7, LESSONS), inline_pr(8, "x", change="RENAMED"))]
        for response in (subprocess.TimeoutExpired("gh", 120), [[dict(filename="x", status="renamed")]]):
            with self.subTest(response=response):
                result = self.run_check(["--files", LESSONS], prs, response)
                self.assertEqual(result, (1, [f"WARN #7｜ready｜29日｜{LESSONS}"]))
                self.assertIn("failed", self.errors)

    def test_api_errors_and_partial_pr_lists_fail(self):
        for response in (subprocess.CalledProcessError(1, "gh"), subprocess.TimeoutExpired("gh", 120),
                         b"not JSON", [], [page() | {"errors": [{}]}], [page(total=1)],
                         [page(pr(7), more=True)], [page(pr(7), pr(7))],
                         [page(pr(7, count=True))], [page(pr(7) | {"createdAt": None})]):
            with self.subTest(response=response):
                self.assertEqual(self.run_check(["--files", "a.md"], response), (1, []))
                self.assertIn("failed", self.errors)

    def test_missing_target_and_incomplete_file_lists_fail(self):
        self.assertEqual(self.run_check(["--pr", "7"], [page()]), (1, []))
        for response in ([], [files("a.md")], [files("a.md"), files("a.md")],
                         [files("a.md"), [dict(filename="b.md", status="renamed")]],
                         subprocess.CalledProcessError(1, "gh")):
            with self.subTest(response=response):
                self.assertEqual(self.run_check(["--pr", "7"], [page(pr(7, count=2))], response), (1, []))
                self.assertIn("failed", self.errors)


if __name__ == "__main__":
    unittest.main()
