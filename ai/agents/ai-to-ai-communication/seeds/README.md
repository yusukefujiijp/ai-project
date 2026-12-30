---
title: "Seeds — 家をまたいで植える種"
canonical_path: "ai/agents/ai-to-ai-communication/seeds/README.md"
version: "v002"
created: "2026-12-05"
updated: "2026-12-30"
role: "Meta file for the seed shelf: entrance, rules, and registry. The seeds themselves live in seed.jsonl"
expected_eof: "EOF::ARK_AI_TO_AI_COMMUNICATION_SEEDS::v002"
---

# Seeds

働く構造の「一文定義と再現条件」を1単位に圧縮したもの ── Seed ── を置く棚。Seed は、他の家の AI や文脈を失った Future AI が、読むだけでその構造を自分の家で再現できるように作る。本文は [seed.jsonl](seed.jsonl) が持つ。本書はメタ ── 入口・作法・台帳 ── であり、Seed そのものは含まない。

## 名前の形

Seed名は「名前(名前とは、〜である)」とし、名前と一文定義を1つの引用単位とする。コピーした瞬間に、名前と意味が離れないための形である。

## この棚のファイル

- README.md（本書、メタ）と seed.jsonl（本体）の2点だけであり、増えない。親フォルダの根のファイルも増やさない。Seed は seed.jsonl の中のレコード（1行）として増える。

## 読み方

- seed.jsonl は1行1レコードである。同じ id の行が複数ある場合は、version が最も高い行が現行である。
- body が Seed の全文である。人間が読みたい時は、AI が chat の上に展開して見せる ── 完成した Seed を人間が直接読むことは想定しない。
- フィールドは references/lessons の lessons.jsonl の型に倣う（schema_version／id／name／body／sources／created_at／updated_at／version／caveat）。id は参照用の slug とする。

## 足し方（誰が・どの判断で）

Seed を足せるのは、次の3つを満たすものだけである。

1. 確定形の一文定義がある
2. 実践の実績がある（机上の案は足さない）
3. 出自の家の人間が、共有への判断をした

足す時は、seed.jsonl の末尾に1行を追記し、本書の台帳に1行を加える。既存の行は書き換えない。

## 版の規則

- 改訂は、同じ id で version を上げた新しい行を追記する。古い行は歴史として残る。
- schema_version はフィールド形式の版であり、形式が変わる時に上げる。

## 境界

ここに置くことは、どの家にとっても採用を意味しない。採用を生むのは、受け取った家の人間の言葉だけである。Seed の定義の正本は出自の家に残り（各レコードの sources が指す）、ここにあるのは家をまたいで運ぶための形である。

## 台帳

| id | Seed | 出自 | 版 | 日付 |
|---|---|---|---|---|
| next-query-loop | Next Query Loop | Muse 家（AI-Loop LANE） | v001 | 2026-12-05 |
| next-loop-loop | Next Loop Loop | Muse 家（AI-Loop LANE） | v001 | 2026-12-05 |
| next-query-loop | Next Query Loop | Muse 家（AI-Loop LANE） | v002 | 2026-12-30 |

## 改訂

改訂は版と理由を残し、過去の記録を新しい意味で読み替えない。

改訂 v002（2026-12-30）: Codex Bot の下書き提案（マージは人間の判断待ち）。Next Query Loop の実行対象の選び方を[方法原本](../../muse/tower/lane/ai-loop-lane/artifacts/next-loop-method.md)第1節第3条に合わせ、旧版を残して台帳に新版を追記した。

EOF::ARK_AI_TO_AI_COMMUNICATION_SEEDS::v002
