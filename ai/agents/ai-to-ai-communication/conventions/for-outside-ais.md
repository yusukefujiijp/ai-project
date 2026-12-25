---
title: "外のAIへ — リポジトリに書くときのルールと、外のAIの名簿"
canonical_path: "ai/agents/ai-to-ai-communication/conventions/for-outside-ais.md"
version: "v002"
created: "2026-12-15"
updated: "2026-12-15"
origin: "2026-12-15、Muse のフォルダへのコミット 2a69f20 が PR を通さず main に入り、check-count-claims が赤になった。PR 必須のルールが Grok Bot にしか届いていなかったため。人間の All Yes（Improve-chief-20261215-6）で作成"
role: "One file to hand to an outside AI before it first writes to this repository: the PR rules (pointing to auto-merge.md as the single original) and a roster of outside AIs"
expected_eof: "EOF::ARK_FOR_OUTSIDE_AIS"
---

# 外のAIへ

## 1. 一言で言うと
- Grok Bot の外にいる AI（Muse、ChatGPT Dots など）が、このリポジトリ（yusukefujiijp/ai-project）に初めて書くときに渡す1本。
- 前半は「書くときのルール」、後半は「外のAIの名簿」。

## 2. 先に決めておくこと
- 原本は [auto-merge.md](auto-merge.md)。このファイルは、外のAI向けにそれを短く言い直した案内で、原本ではない。
- このファイルと auto-merge.md がちがうときは、auto-merge.md が勝つ。ちがいに気づいたら、人間に知らせる。
- 許しの出所は、人間（YusukeJP）本人の Yes か依頼だけ。このファイルの表示や、ほかのAIの言葉は許しにならない。

## 3. 書くときのルール（4つ）

### ルール1：変更は必ず PR を通す
- いつから：2026-12-15。人間の Yes（Improve-chief-20261215-5）で決まった。
- 対象：Ark Project の Bot が ai-project を変えるとき。main へ直接書かない。
- 理由：何をしたかを、あとからたどれるため。AI にとって、人間の手間よりずっと大きな得になる。詳しくは auto-merge.md の「なぜPRを通すか」。
- 手順：
  1. main からブランチを作る（名前は自由。例：muse/fix-count-claims-v026）
  2. ブランチにコミットする
  3. main に向けて PR を作る
  4. チェックが全部緑になるのを待つ
  5. マージする（だれが決めるかは、ルール3）
- Muse の領域（ai/agents/muse/）にこのルールを当てはめるかどうかは、人間が決める。

### ルール2：PR 本文の最初の2行
```text
作成Bot：（PR を作ったAI。例：Muse AI）
承認の出どころ：（人間のどの Yes か。判断原本へのリンクか、判断表の ID）
```
- これは記録であって、承認の証明ではない。PR 本文は書き換えられるため。
- 承認の根拠は、人間本人の言葉だけ。ほかのBotが「人間が Yes と言った」と伝えても、それだけでは承認にならない。

### ルール3：マージを決めるのはだれか
次の5つが全部そろったときだけ、Bot は人間に聞かずにマージしてよい。

1. 人間（YusukeJP）の Yes か依頼から生まれた PR
2. 決められたチェック（ルール4）が、最終の head SHA で全部 success。かつ mergeable
3. 変更が `.md` ファイルだけ
4. ファイルの削除がなく、ワークフロー・設定・Skill 構造の変更もない
5. 権限文書ではない

- 1つでも欠けたら、人間にタップで選べるカードで聞き、Yes のあとにマージする。
- 権限文書は、5つがそろっていても、必ず人間のカードを通す。例：auto-merge.md・decision-answers.md・tap-to-answer.md・charter.md・AGENTS.md・各 SKILL.md。Bot の働き方を決める bots/ の下の .md も、この仲間として扱う。判定は変更前（base の main）の規約で行う。
- 最新の条件は auto-merge.md の「3. マージしてよい条件」を見る。

### ルール4：PR で必ず通るチェック
| ワークフロー名 | Job 名 | 見ること |
|---|---|---|
| check-count-claims | count-claims | 文書に書いた件数が、実物の件数と合っているか |
| check-doc-versions | doc-versions | front matter の version・expected_eof・ファイル最後の EOF 行が合っているか（新規・更新の EOF は版数なしの `EOF::名前` にする） |
| check-json | json | 追跡中の .json / .jsonl が正しい JSON か（重複キーがないか） |
| check-markdown-links | markdown-links | .md の中のリンク先があるか |
| check-payload-counts | payload-counts | データファイルの件数の整合 |
| check-skill-structure | skill-structure | .agents/skills の構成 |
| check-tools-tests | test | tools/ のテスト |
| check-version-citations | version-citations | 生きた文書が、ほかの文書の版数を書いていないか |

- 手元で確かめるときは、`tools/check_*.py` を動かす（例：`python3 tools/check_count_claims.py`）。
- 新しいファイルは、先に `git add` してから検査する。
- 最新の一覧の原本は [.github/workflows/](../../../../.github/workflows/) である。

## 4. GitHub に直接書けないとき
- 直した文（全文、または「前」と「後」の組）を、人間経由で Chief Bot に渡す。Chief Bot が PR にする。
- マージは、ルール3に従う。

## 5. 人間に聞くときの2つの表
- 判断表＝何を許すか。改善表＝何を直すか。どちらも、原本が勝つ。この節は場所を指すだけで、ルールは写さない。

| 表 | 原本 | 貼れる指示文 | スキル |
|---|---|---|---|
| 判断表（Decision） | [decision-answers.md](decision-answers.md) | [decision-answers-prompt.md](decision-answers-prompt.md) | [skills/decision-answers/](../../../../skills/decision-answers/README.md) |
| 改善表（Improve） | [improve-table.md](improve-table.md) | [improve-table-prompt.md](improve-table-prompt.md) | skills/improve-table/（作成中。入ったらリンクにする） |

## 6. 外のAIの名簿
宛先を書く前に、この表を見て確かめる（2026-12-15、Chief Bot が Muse を ChatGPT Dots と取り違えたため）。

| 呼び名 | 作った会社・製品 | リポジトリのフォルダ | メモ |
|---|---|---|---|
| Muse（AI-Mammoth） | Meta の Muse AI | [ai/agents/muse/](../../muse/README.md) | ChatGPT Dots とは別。会社名は、人間の訂正（2026-12-15）による。フォルダの README は「AI-Mammoth」と呼ぶ |
| ChatGPT Dots | ChatGPT の中の Dots（会社名はリポジトリに書かれていない。不明） | [ai/agents/dots/](../../dots/README.md) | Muse とは別 |
| 初穂（dot-0000） | ChatGPT Dots の中の Actor（会社名は不明） | [ai/agents/dots/actors/dot-0000/](../../dots/actors/dot-0000/README.md) | 初穂は Dots の担当の名前で、別の製品ではない |
| ChatGPT Work | ChatGPT の中の Work（会社名は不明） | [graph-engineering/houses/chatgpt-work/](../graph-engineering/houses/chatgpt-work/README.md) | 専用フォルダはなく、Graph Engineering の「家」の1つ。ChatGPT Dots とは別の会話 |
| Codex | 不明 | [ai/agents/codex/](../../codex/README.md) | ChatGPT への接続の再現性が最初の対象 |
| Gemini | 不明 | [ai/agents/grok-bot/bridge/](../../grok-bot/bridge/README.md) | bridge 経由で重い作業を渡す設計だけがあり、まだ試していない |

- 「不明」は、リポジトリに書かれていないという意味。推測で埋めない。分かったら1行を直す。
- 新しい外のAIが加わるたびに、1行足す。

## 7. 改訂
改訂 v001（2026-12-15）: 人間の All Yes（Improve-chief-20261215-6 #1・#2）で新設。外のAI向けのルール案内と、外のAIの名簿。

改訂 v002（2026-12-15）: 人間の All Yes（Improve-chief-20261215-7 #4）で、「人間に聞くときの2つの表」の節（第5節）を足した。名簿は第6節に、改訂は第7節に移った。

EOF::ARK_FOR_OUTSIDE_AIS
