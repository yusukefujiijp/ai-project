"""Format probes for the ordinary continuation triad (Living Review / Next Step / Next Query)."""

from __future__ import annotations

import unittest
from pathlib import Path

from ark_harness.next_query_format import probe_continuation, score_continuation


GOOD = """結論：検査を追加した。

【Living Review: 改善の余地】
- 形式契約をテストへ移し、判断は残せる

【Next Step】
- 同じ契約でCIを通す

宛先：現ThreadのCurrent AI

【Next Query】
宛先：現ThreadのCurrent AI
```text
宛先：現ThreadのCurrent AI

- harness の agent-docs lint を CI で実行し、結果を確認する
```
"""

BAD_ORDER = """
【Next Query】
```text
x
```

【Next Step】
- y

【Living Review: 改善の余地】
- z
"""

NONE_OK = """
【Living Review: 改善の余地】
- 今回は追作業なし

【Next Step】
- 完了を確認して終了する

【Next Query】
- None
"""


class NextQueryFormatTests(unittest.TestCase):
    def test_good_sample_passes(self):
        result = score_continuation(GOOD)
        self.assertTrue(result["all_passed"], result)

    def test_bad_order_fails(self):
        checks = {c.code: c.status for c in probe_continuation(BAD_ORDER)}
        self.assertEqual(checks["triad-order"], "fail")
        self.assertEqual(checks["next-query-final"], "fail")

    def test_none_form(self):
        result = score_continuation(NONE_OK)
        self.assertTrue(result["all_passed"], result)

    def test_none_rejects_trailing_commentary(self):
        # Ablation A-rep3 failure pattern: explanation after `- None`.
        fixture = (
            Path(__file__).resolve().parents[1]
            / "evals"
            / "ablation"
            / "fixtures"
            / "next_query_none_with_commentary.md"
        )
        checks = {c.code: c.status for c in probe_continuation(fixture.read_text(encoding="utf-8"))}
        self.assertEqual(checks["none-form"], "fail")

    def test_fixture_files_if_present(self):
        fixture_dir = Path(__file__).resolve().parents[1] / "evals" / "ablation" / "fixtures"
        good = fixture_dir / "next_query_good.md"
        if good.is_file():
            self.assertTrue(score_continuation(good.read_text(encoding="utf-8"))["all_passed"])


if __name__ == "__main__":
    unittest.main()
