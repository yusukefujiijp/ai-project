---
title: "Ark Bot Card の型"
canonical_path: "ai/agents/grok-bot/bots/_card-template.md"
version: "v001"
created: "2026-12-30"
updated: "2026-12-30"
expected_eof: "EOF::ARK_GROK_BOT_CARD_TEMPLATE"
---

# Ark Bot Card の型

- 各 Bot の「名刺」の型。名刺は、その Bot の役割文書 `bots/<名前>.md` の先頭に置く
- 名刺が正本。プロフィール（表札）は名刺の写し
- 出どころ：Ark Bot プロフィール設計 統合版（本人の Yes、Chief Bot のチャットのカード t550s2887、2026-12-30 10:03 JST「実装に進める」）
- 先頭の `_` は、特定の Bot の役割文書ではなく、共通の型であることを示す

## 3つの層

- **表札（プロフィール）**：名前・肩書き・説明・マーク・通知。人と Bot が一瞬で見分けるためのもの
- **名刺（Ark Bot Card）**：`bots/<名前>.md` の先頭に置く下の項目の表。正本
- **手順書（本文とスキル）**：その Bot 本人が読む、仕事のやり方
- 直すのは名刺だけ。表札は名刺から写す

## 名刺の項目

| # | 項目 | 書き方 |
|---|---|---|
| 1 | 名前と版 | Bot の名前と、その役割文書の版（front matter の version） |
| 2 | 状態 | 稼働・休止・退役 のどれか |
| 3 | 唯一の仕事 | 1文 |
| 4 | 呼ぶとき | いつ呼ぶか。例を3つ |
| 5 | 受け取るもの | 受け取るものの形式 |
| 6 | 返すもの | 返すものの形式 |
| 7 | やらないこと | ほかの Bot の仕事との境目が分かるように |
| 8 | 承認の確かめ方 | 本人の承認をどう確かめるか |
| 9 | できること | ルーティン・ブラウザ・マージ・メール送信・Codex起動 を、それぞれ true か false で |
| 10 | 通知 | オンかオフか、とその理由 |
| 11 | 連絡先 | Bot の名前と、押し上げ先（ふつうは Chief Bot）。Bot の内部ID は書かない（[README の「置いてはいけないもの」](../README.md#置いてはいけないもの)） |

- 埋められない項目は、推測で埋めず「未記載」と書く

## 表札への写し方

| 表札の項目 | 名刺からの写し方 |
|---|---|
| 肩書き | 仕事の動詞を2〜6字（例：Chief「受付・判断」）。休止中は「休止中」 |
| 説明 | 「唯一の仕事：…。やらない：…。」の型で、100字以内。休止中は先頭に【休止中】 |
| マーク | 色は層で決める：受付は黒、働き手は青、監査は紫、記録は緑、休止は灰。形は仕事のたとえ |
| 通知 | 名刺の「通知」のとおり |

## 根拠

- A2A の Agent Card：エージェントの自己紹介の文書で、説明で目的を示し、できることを真偽値で示す（[A2A 仕様 4.4](https://a2a-protocol.org/latest/specification/)）
- Anthropic の subagent の description：Claude は description を見て、どの subagent に任せるかを決める。いつ使うかが分かるように書く（[Claude Code subagents](https://code.claude.com/docs/en/sub-agents)）。1つの役割に絞り、ほかと重ならない言葉を使う
- Google SRE の通知：人を呼ぶのは、急ぎで、対処でき、判断が要るときだけ（[Monitoring Distributed Systems](https://sre.google/sre-book/monitoring-distributed-systems/)）

## この文書の扱い

- `bots/` の文書は権限文書。この文書の変更は、必ず人のカードで決めてからマージする

EOF::ARK_GROK_BOT_CARD_TEMPLATE
