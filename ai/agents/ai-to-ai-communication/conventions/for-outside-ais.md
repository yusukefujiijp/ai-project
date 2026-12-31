---
title: "外のAIへ — リポジトリに書くときのルールと、外のAIの名簿"
canonical_path: "ai/agents/ai-to-ai-communication/conventions/for-outside-ais.md"
version: "v008"
created: "2026-12-15"
updated: "2026-12-31"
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

### ルール1：原則は PR。直 push は例外
- いつから：原則は 2026-12-15。人間の Yes（Improve-chief-20261215-5）で決まった。例外は 2026-12-26。人間の承認（YusukeJP、t428s2171）で足した。
- 原則：PR を作れる AI（Ark Project の Bot 群・PR 対応の外部 AI）は、必ず PR 経由にする。main へ直接書かない。
- 例外：main 直 push しかできない環境、または緊急時は、直 push を許容する。ただし、直 push のあと main の CI が赤になった場合は、push した側が最優先で復旧（修正）する。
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
承認の出どころ：（本人の Yes か依頼を確認できる判断原本へのリンク、または判断表の ID）
```
- 権限文書の PR を先に作るときは、2行目の「承認の出どころ」に「auto-merge.md §4・マージ承認待ち」と書き、承認後に判断原本へのリンクか判断表の ID に更新する。
- これは記録であって、承認の証明ではない。PR 本文は書き換えられるため。
- 承認の根拠は、人間本人の言葉だけ。ほかのBotが「人間が Yes と言った」と伝えても、それだけでは承認にならない。

### ルール3：マージを決めるのはだれか
- [auto-merge.md](auto-merge.md) §3 の全条件を満たし、mergeable のときだけ自動マージしてよい。マージ直前に、最新 `main` への追従と、その最新 head SHA で全必須 CI が緑であることを確かめる。遅れていたら「最新 `main` へ追従して再確認」で差し戻す。
- 条件が1つでも欠けたら、[auto-merge.md](auto-merge.md) §4 に従い、人間にタップカードで聞き、本人の Yes を得る。
- 権限文書（⑤）は自動マージしない。変更前の `main` の規約で判定し、Bot の働き方を決める `bots/` の下の `.md` も含める。
- 権限文書は原則として方針 Yes を待たずに PR を作る。方向性そのものが大きく割れる大幅改編だけは、先に方針を1回確認する。最新 `main` 追従と全必須 CI 緑を確かめ、[auto-merge.md](auto-merge.md) §4 に従い、Chief Bot チャットの1回のタップカードで確定 head SHA への本人の Yes を得る。
- 承認後に head SHA が変わったら、原則としてマージせず、最新 `main` への追従と新しい head SHA での全必須 CI 緑を再確認し、新しい SHA でタップカードを出し直して本人の Yes を得る。
- どの PR でも、マージ直前に判断原本・実際の差分・最終の head SHA を自分で照合する。照合できなければ例外も使わず、マージしない。マージは次のとおり head SHA を指定し、squash で行う。
  - 通常は確認した最終の head SHA を `sha` に渡す。カードで承認を得た場合は、本人が承認した head SHA を省略せずに渡す。
  - 差分一致の例外は [auto-merge.md §4](auto-merge.md#4-それ以外)・[§5 の手順7](auto-merge.md#5-手順how) を唯一の正本とする。正本の例外条件をすべて満たすことを確認した場合に限り、再承認なしで `gh pr merge --match-head-commit <新しい head>` を使う。承認時と差分が違う場合や衝突した場合は例外を使わず、その PR を飛ばしてカードを出し直す。

### ルール4：PR で必ず通るチェック
- 決められたワークフローの原本は [.github/workflows/](../../../../.github/workflows/) である。
- 新しいファイルは、先に `git add` してから検査する。
- PR を作る前に、手元で `tools/check_*.py` と単体テスト（`python3 -m unittest discover -s tools/tests`）を実行する。[事前検査の手順](../../../../tools/README.md) に沿って、リポジトリのルートで `python3 tools/preflight.py` を実行すると、両方をまとめて確認できる。
- 最新の条件は、auto-merge.md の「3. マージしてよい条件」の②を見る。

## 4. GitHub に直接書けないとき
- 直した文（全文、または「前」と「後」の組）を、人間経由で Chief Bot に渡す。Chief Bot が PR にする。
- マージは、ルール3に従う。

## 5. 人間に聞くときの2つの表
- どちらの表も、共通の原本 [human-decisions.md](human-decisions.md) に従う。
- GitHub を読めない AI には、`human-decisions.md` の全文を指示文として貼り付けて渡す。

| 表 | 人間に決めてもらうこと | スキル |
|---|---|---|
| 判断表（Decision） | 提案ごとに何を許すか | [skills/decision-answers/](../../../../skills/decision-answers/README.md) |
| 改善表（Improve） | 実際につまずいた事実から何を直すか | [skills/improve-table/](../../../../skills/improve-table/README.md) |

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

改訂 v003（2026-12-25）: Decision-chief-20261225-1 #5（t397u）で、ルール4の手書きチェック一覧と「6本」の件数を外し、原本を [.github/workflows/](../../../../.github/workflows/) へのリンクにした。

改訂 v004（2026-12-26）: 人間の承認（YusukeJP、t428s2171）で、ルール1を「PR を作れる AI は必ず PR 経由」と「直 push しかできない環境・緊急時は許容。直 push 後に main の CI が赤なら、push した側が最優先で復旧する」の2段構えにした。

改訂 v005（2026-12-29）: Codex Bot の下書き提案（マージは人間の判断待ち）。自動マージの条件一覧を auto-merge.md §3 への参照に替え、権限文書の PR 作成と承認を同 §4 にそろえた。改善表のスキルにリンクした。

改訂 v006（2026-12-29）: Codex Bot の下書き提案（マージは人間の判断待ち）。第5節で判断表・改善表の共通原本 human-decisions.md を直接案内し、GitHub を読めない AI にはその全文を渡すと明記した。

改訂 v007（2026-12-30）: Codex Bot の下書き提案（マージは人間の判断待ち）。ルール3に承認後の head SHA 変更時の再承認（auto-merge.md の差分一致の例外を除く）とマージ直前の照合・SHA 指定を、ルール4に単体テストを含む事前検査の手順を加えた。

改訂 v008（2026-12-31）: Codex Bot の下書き提案（マージは人間の判断待ち）。ルール3の差分一致の例外を auto-merge.md §4・§5 の手順7への参照に替え、通常時の承認済み head SHA と例外時の新しい head SHA の指定を分けた。

EOF::ARK_FOR_OUTSIDE_AIS
