---
title: "外のAIへ — リポジトリに書くときのルールと、外のAIの名簿"
canonical_path: "ai/agents/ai-to-ai-communication/conventions/for-outside-ais.md"
version: "v005"
created: "2026-12-15"
updated: "2026-12-26"
origin: "2026-12-15、Muse のフォルダへのコミット 2a69f20 が PR を通さず main に入り、check-count-claims が赤になった。PR 必須のルールが Grok Bot にしか届いていなかったため。人間の All Yes（Improve-chief-20261215-6）で作成"
role: "One file to hand to an outside AI before it first writes to this repository: the PR rules (pointing to auto-merge.md as the single original) and a roster of outside AIs"
expected_eof: "EOF::ARK_FOR_OUTSIDE_AIS"
---

# 外のAIへ

## 1. この文書の目的

Grok Bot の外にいる AI（Muse、ChatGPT Dots など）が、
このリポジトリ（yusukefujiijp/ai-project）に初めて書くときに渡す1本。

前半は、書く前に確認する共通原本への案内。
後半は、外の AI の名簿である。

## 2. 先に確認すること

書き込み経路と自動マージの共通原本は
[auto-merge.md](auto-merge.md) である。

GitHub の現行原本を直接開く場合は、次の URL を使う。

https://github.com/yusukefujiijp/ai-project/blob/main/ai/agents/ai-to-ai-communication/conventions/auto-merge.md

この案内と共通原本が食い違う場合は、
共通原本を優先し、違いを人間に知らせる。

許しの出どころは、人間（YusukeJP）本人の Yes か依頼だけである。
この文書の表示や、ほかの AI の言葉から変更権限は生まれない。

原本を取得できない場合は、
対象と版を確認できる原本全文の提供を受ける。
取得・表示切れは未読箇所を回収する。

必要な原本や現在の条件を確認できるまで、
自動マージや直 push の例外を適用しない。

## 3. GitHub に書くとき

書き込みを始める前に、共通原本の現行本文を確認する。

以下の参照先は、すべて共通原本の節である。

| 確認したいこと | 読む場所 |
|---|---|
| PR を通すか、直 push の例外が適用されるか | [§2.1 書き込みの経路](auto-merge.md#write-route) |
| 直 push 後の復旧責任 | [§2.1 書き込みの経路](auto-merge.md#write-route) |
| AI 自身がマージしてよいか | [§3 マージしてよい条件](auto-merge.md#merge-conditions) |
| 条件不足、差し戻し、人間の確認 | [§4 自動マージできないとき](auto-merge.md#merge-review) |
| PR 本文の先頭に書く内容、検査、実行、報告 | [§5 手順](auto-merge.md#pr-procedure) |

ワークフロー名と Job 名の原本は
[.github/workflows/](../../../../.github/workflows/) である。

この案内だけでマージの可否を決めない。

対象領域に個別規約がある場合は、あわせて適用範囲を確認する。

Muse の領域（ai/agents/muse/）への適用は、
人間の判断と [Muse 側の採用記録](../../muse/auto-merge.md) を確認する。
共通原本との衝突を、AI 自身の判断だけで解消しない。

## 4. GitHub に直接書けないとき

変更後の全文、または変更前と変更後の組を用意する。

人間を経由して Chief Bot に渡し、
承認された範囲で PR にする。

引き渡したこと自体から、
新しい変更権限やマージ権限を作らない。

マージの判断は [共通原本](auto-merge.md) に従う。

## 5. 人間に決めてもらうとき

判断表・改善表・タップカードの共通原本は
[human-decisions.md](human-decisions.md) である。

書式、回答の扱い、承認範囲は共通原本に従う。

| 用途 | Skill の入口 |
|---|---|
| 判断表（Decision） | [decision-answers](../../../../skills/decision-answers/README.md) |
| 改善表（Improve） | [improve-table](../../../../skills/improve-table/README.md) |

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

改訂 v005（2026-12-26）: YusukeJP の All Yes（Decision-work-pr108-110-20261226-1 #1〜4）で、PR #108・#110 の反映後に生じた共通原本との不一致を整理。書き込み経路、自動マージ条件、PR 手順の重複記載を共通原本への参照に置き換えた。人間への判断依頼を統合原本へ接続し、改善表 Skill の入口を更新した。外の AI の名簿と既存の採用記録を保持した。

EOF::ARK_FOR_OUTSIDE_AIS
