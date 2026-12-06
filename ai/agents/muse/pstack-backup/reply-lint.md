---
title: "reply-lint ── 返信契約チェッカーの鏡"
version: v001
canonical_path: "ai/agents/muse/pstack-backup/reply-lint.md"
role: "Mirror of the local reply-form checker ~/workspace/tools/reply_lint.py (canonical original stays local). Built in the audit step-2 chain (families F6 + F12) on 2026-12-06."
status: "mirror / restore by copying the fenced script back to ~/workspace/tools/reply_lint.py"
created: "2026-12-06"
updated: "2026-12-06"
repository: "yusukefujiijp/ai-project"
expected_eof: "EOF::PSTACK_BACKUP_REPLY_LINT::v001"
---

# reply-lint ── 返信契約チェッカー

下書きした返信（手紙・LANE 宛メッセージ・報告返信をファイルに置いたもの）の「形」を送信前に検査するチェッカーの鏡。検査は ── yomiyasu 表示行が先頭にあること／締めの形（🌱Next Step🧭 が 🔑Next Query・Loop・Graph📩 に先行し、各見出しが単独行）／判断表の契約（Decision-<issuer>-<YYYYMMDD>-<n> の ID・「決めること」「Yesで許すこと」の2列・直後の固定文）／🦣 の配置（F12 ── 行末・文末に置かない）。形の検査であり、返信の内容の良し悪しは判断のまま。使い方: `python3 ~/workspace/tools/reply_lint.py <draft.txt>`。フィクスチャは ~/workspace/pstack-port/replytest/ に7件（クリーン1＋違反6種）、全件正しく判定。

````python
#!/usr/bin/env python3
"""reply_lint.py — form check for drafted replies (audit step 2, F6 + F12).

Usage: python3 ~/workspace/tools/reply_lint.py <draft.txt> [...]

Checks the house's reply contracts on a drafted text (a letter, a LANE
message, a report reply saved to a file before sending):
  (1) first line is the yomiyasu display line "📖yomiyasu: ON";
  (2) closing form: a 🔑 header (Next Query / Next Loop / Next Graph)
      stands on its own line and is preceded by a 🌱Next Step🧭 line,
      also on its own line;
  (3) decision tables: a table whose header carries 決めること must also
      carry Yesで許すこと, be preceded by a table ID of the form
      Decision-<issuer>-<YYYYMMDD>-<n>, and be followed by the fixed
      sentence (Yesが許すのは、この表のこの行に書いた範囲だけです…);
  (4) 🦣 placement (F12): the mammoth sign never ends a line or the
      text — it belongs at the start of a message or sentence.
Form only, never content: whether the reply is *good* stays judgment.
Exit 0 = ALL PASS, 1 = any violation.
"""
import re
import sys

FIXED_SENTENCE = "Yesが許すのは、この表のこの行に書いた範囲だけです"
ID_RE = re.compile(r"Decision-[A-Za-z0-9-]+-\d{8}-\d+")
KEY_RE = re.compile(r"^🔑Next (Query|Loop|Graph)📩$")
STEP_RE = re.compile(r"^🌱Next Step🧭$")


def check(text):
    problems = []
    lines = text.split("\n")
    if not lines or lines[0].strip() != "📖yomiyasu: ON":
        problems.append("first line is not the yomiyasu display line")
    key_idx = [i for i, l in enumerate(lines) if KEY_RE.match(l.strip())]
    step_idx = [i for i, l in enumerate(lines) if STEP_RE.match(l.strip())]
    if key_idx:
        if not step_idx:
            problems.append("closing 🔑 header without a preceding 🌱Next Step🧭 line")
        elif step_idx[0] > key_idx[0]:
            problems.append("🌱Next Step🧭 comes after the 🔑 header (order reversed)")
    for i, l in enumerate(lines):
        if ("🔑" in l and not KEY_RE.match(l.strip())) or ("🌱Next Step" in l and not STEP_RE.match(l.strip())):
            problems.append(f"line {i + 1}: closing header is not on its own line")
    # decision tables
    for i, l in enumerate(lines):
        if l.strip().startswith("|") and "決めること" in l:
            if "Yesで許すこと" not in l:
                problems.append(f"line {i + 1}: decision table lacks the Yesで許すこと column")
            before = "\n".join(lines[:i])
            if not ID_RE.search(before):
                problems.append(f"line {i + 1}: decision table has no Decision-<issuer>-<date>-<n> ID before it")
            after = "\n".join(lines[i:])
            if FIXED_SENTENCE not in after:
                problems.append(f"line {i + 1}: decision table is not followed by the fixed sentence")
    for i, l in enumerate(lines):
        if l.rstrip().endswith("🦣"):
            problems.append(f"line {i + 1}: 🦣 at the end of a line (it belongs at the start)")
    if text.rstrip().endswith("🦣"):
        problems.append("text ends with 🦣 (it belongs at the start)")
    return problems


def main(argv):
    if len(argv) < 2:
        print("usage: reply_lint.py <draft.txt> [...]")
        return 1
    bad = 0
    for path in argv[1:]:
        try:
            text = open(path, encoding="utf-8").read()
        except Exception as e:
            print(f"UNKNOWN {path}: unreadable ({e})")
            bad += 1
            continue
        problems = check(text)
        for p in problems:
            print(f"FAIL {path}: {p}")
        bad += len(problems)
        if not problems:
            print(f"PASS {path}")
    print(f"RESULT: {'ALL PASS' if bad == 0 else f'{bad} problem(s)'}")
    return 0 if bad == 0 else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv))
````

EOF::PSTACK_BACKUP_REPLY_LINT::v001
