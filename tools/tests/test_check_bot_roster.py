import io
import json
import sys
import tempfile
import unittest
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import check_bot_roster as roster

CHARTER = """## 体制
- **Chief Bot**：受付
"""
ROUTING = """## 動詞と持ち主
| 動詞 | 持ち主の Bot | 根拠 |
|---|---|---|
| 受付 | Chief Bot | chief.md |
"""


class BotRosterTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.bots = self.root / "ai/agents/grok-bot/bots"
        self.bots.mkdir(parents=True)
        self.charter = self.bots.parent / "charter.md"
        self.routing = self.bots / "_routing-table.md"
        self.charter.write_text(CHARTER, encoding="utf-8")
        self.routing.write_text(ROUTING, encoding="utf-8")
        (self.bots / "chief.md").write_text("# Chief Bot\n", encoding="utf-8")

    def run_check(self, *args):
        output, errors = io.StringIO(), io.StringIO()
        default_root = self.root / "unused" if "--root" in args else self.root
        with (patch.object(roster, "ROOT", default_root),
              redirect_stdout(output), redirect_stderr(errors)):
            status = roster.main(list(args))
        self.errors = errors.getvalue()
        return status, output.getvalue()

    def test_no_arguments_skip_for_wildcard_runner(self):
        self.charter.unlink()
        status, output = self.run_check()
        self.assertEqual(status, 0)
        self.assertIn("skipped", output)

    def test_matching_names_and_filename_fallback(self):
        self.charter.write_text(CHARTER + """- **samwise**：庭番
- **Engineering Lead Bot**：分担
- **PR-Merge Bot**：例外
""", encoding="utf-8")
        self.routing.write_text(ROUTING + """| 庭番 | SAMWISE（注記） | Chief Bot |
| 分担 | engineering lead bot | 根拠 |
| 例外 | PR-Merge Bot (note) | 根拠 |
""", encoding="utf-8")
        for stem in ("samwise", "engineering-lead", "pr-merge"):
            (self.bots / f"{stem}.md").write_text("役割の説明\n", encoding="utf-8")
        status, output = self.run_check("--root", str(self.root), "--json")
        self.assertEqual(status, 0)
        self.assertEqual(json.loads(output), {
            "missing_from_roster": [], "missing_role_docs": [], "missing_from_routing": [],
        })
        self.assertEqual(self.run_check("--check")[0], 0)

    def test_role_only_routing_only_and_roster_without_role(self):
        self.charter.write_text(CHARTER + """- **samwise**：庭番
- **振り分けの方向**：会議の記録は Scribe Bot。
- **Chief Bot への直接連絡**：Slack Bot からの連絡
""", encoding="utf-8")
        self.routing.write_text(ROUTING + """| 会議 | Scribe Bot（bots/*.md なし・他文書から） | Slack Bot |
| 庭番 | samwise（bots/*.md なし・他文書から） | chief.md |
| 記録 | Scribe Bot | chief.md |
""", encoding="utf-8")
        (self.bots / "slack.md").write_text("# Slack Bot\n", encoding="utf-8")
        status, output = self.run_check("--json")
        self.assertEqual(status, 1)
        self.assertEqual(json.loads(output), {
            "missing_from_roster": ["Scribe Bot", "Slack Bot"],
            "missing_role_docs": ["samwise", "Scribe Bot"],
            "missing_from_routing": ["Slack Bot"],
        })
        status, output = self.run_check("--check")
        self.assertEqual(status, 1)
        self.assertEqual(output.splitlines(), [
            "名簿にない：Scribe Bot、Slack Bot", "役割文書がない：samwise、Scribe Bot",
            "振り分け表にない：Slack Bot",
        ])

    def test_only_direction_can_add_a_registration_warning(self):
        self.charter.write_text(CHARTER + """- **会議**：Guest Bot が出席
- **振り分けの方向**：Chief Bot から Engineering Lead Bot へ。samwise、Grok Bot、〇〇 Bot
## Botの命名
- **pstack Bot**：例
""", encoding="utf-8")
        status, output = self.run_check("--json")
        self.assertEqual(status, 1)
        self.assertEqual(json.loads(output), {
            "missing_from_roster": ["Engineering Lead Bot", "samwise"],
            "missing_role_docs": [], "missing_from_routing": [],
        })

    def test_roster_only_missing_from_both_other_sources(self):
        self.charter.write_text(CHARTER + "- **Digest Bot**：要約\n", encoding="utf-8")
        status, output = self.run_check("--root", str(self.root))
        self.assertEqual(status, 1)
        self.assertEqual(output.splitlines(), ["役割文書がない：Digest Bot", "振り分け表にない：Digest Bot"])

    def test_empty_owner_table_reports_missing_routes(self):
        self.routing.write_text("| 動詞 | 持ち主の Bot | 根拠 |\n|---|---|---|\n", encoding="utf-8")
        status, output = self.run_check("--root", str(self.root))
        self.assertEqual((status, output.strip()), (1, "振り分け表にない：Chief Bot"))

    def test_common_files_prose_platform_and_history_are_ignored(self):
        for name in ("_card-template.md", "_other.md"):
            (self.bots / name).write_text("# Example Bot\n", encoding="utf-8")
        (self.bots / "chief.md").write_text("# Chief Bot\n改訂 v001：Writer Bot\n", encoding="utf-8")
        self.charter.write_text(CHARTER + """- **Grok Bot**：製品名
- **〇〇 Bot**：例
- **会議**：Scribe Bot
## 変更履歴
- **Author Bot**：改訂
""", encoding="utf-8")
        self.routing.write_text(ROUTING + """| Guest Bot から受付 | Chief Bot | Other Bot |

改訂 v001：Author Bot が作成
""", encoding="utf-8")
        self.assertEqual(self.run_check("--check")[0], 0)

    def test_missing_input_and_bad_section(self):
        for path in (self.charter, self.routing):
            with self.subTest(path=path):
                content = path.read_bytes()
                path.unlink()
                status, output = self.run_check("--json")
                self.assertEqual(status, 2)
                self.assertIn(path.name, json.loads(output)["error"])
                path.write_bytes(content)
        for source in ("## 別の節\n- **Chief Bot**：受付", "## 体制\n- **振り分けの方向**：Chief Bot"):
            with self.subTest(source=source):
                self.charter.write_text(source, encoding="utf-8")
                self.assertEqual(self.run_check("--check"), (2, ""))
                self.assertIn("体制", self.errors)

    def test_invalid_routing_or_unreadable_role(self):
        self.routing.write_text("改訂 v001：Chief Bot\n", encoding="utf-8")
        self.assertEqual(self.run_check("--check")[0], 2)
        self.routing.write_text(ROUTING, encoding="utf-8")
        (self.bots / "chief.md").write_bytes(b"\xff")
        self.assertEqual(self.run_check("--check")[0], 2)

    def test_read_only_even_on_difference(self):
        def snapshot():
            return {path: (path.stat().st_mtime_ns, path.read_bytes() if path.is_file() else None)
                    for path in self.root.rglob("*")}

        (self.bots / "chief.md").unlink()
        before = snapshot()
        self.assertEqual(self.run_check("--check")[0], 1)
        self.assertEqual(snapshot(), before)


if __name__ == "__main__":
    unittest.main()
