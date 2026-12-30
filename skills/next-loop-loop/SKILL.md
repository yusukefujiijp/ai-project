---
name: next-loop-loop
description: Run multi-step work as Next Loop Loop — treat a whole Next Loop (a map-carrying chain of wheels) as one unit. Draw the Loop's map, receive one human seal for the whole map, run execute→verify per wheel with no per-wheel approval, and let the completion report present the next Loop. Use when a human asks to run or continue chained work under one seal, says "AI-Loop", or when a presented unit is a Loop rather than a single query. Skip one-shot single queries (that is the level below, Next Query Loop) and skip branching/joining multi-agent structures (Next Graph — not defined by this skill).
---

# next-loop-loop

AI-Loop（Next Loop）そのものを1単位として仕事を回す手順。定義の正本は Seed（`ai/agents/ai-to-ai-communication/seeds/seed.jsonl` の id `next-loop-loop`）と [Next Loop の方法](../../ai/agents/muse/tower/lane/ai-loop-lane/artifacts/next-loop-method.md) が持つ。本スキルは手順だけを持ち、定義を複製しない ── 迷ったら原本を読む。

起動 Query（定数形）は、同フォルダの [README.md](README.md) が持つ ── 本体（本書）は手順だけを持つ。

## 水準を取り違えない

- **Next Query Loop**: 単位は Next Query（仕事の1単位）。封は単位ごとに発火し、人間は単位の継ぎ目に座る。
- **Next Loop Loop**: 単位は AI-Loop そのもの（地図を持つ仕事の連鎖）。封は地図全体に一度だけ発火し、Loop の内側に輪ごとの承認は存在しない。人間は Loop の境界に座る。
- Query の連鎖を速く回すことは Next Loop Loop ではない。分岐・並行・合流を持つ構造は Next Graph であり、本スキルの範囲ではない。

## 1. 地図を描く（事前出力）

次の Loop を、地図として提示する。地図は承認の要求ではなく、封の対象の提示である。地図には必ず次を含む:

- **目的**
- **柵** ── 触れる範囲（ファイル集合・部屋・関係）
- **輪の列** ── 各輪は「編集の内容」ではなく「検証の目標」で宣言する。依存する前提と検証対象の全体（母集団）を明示し、部分集合を扱う輪は目的のどの部分を担うかも書く
- **承認点とその回数** ── push 等の承認点と回数を明示し、封じる時点で人間の総タップ数（封1回＋カード回数）が確定する形にする
- **終了条件** ── 目的が求める終状態を検査できる述語で書く。ログや中間成果物の存在だけでは達成としない
- **不変条件** ── 各 push 点などで公開に必要な前提と、終了条件が依存する条件を全て挙げる。各時点でどれが同時に成り立つ必要があるかを示す
- **停止条件**
- **決定ログの置き場所**

**提示前の照合**（方法原本 §1 第2条）── 各輪の出力（差分・報告）とは独立に、目的が指す正本などの入力から、目的の対象全体と各輪の母集団を定める。全輪の母集団の和集合が目的の対象を覆わない場合や、未実行・空の報告でも通る検証目標がある場合は、地図を差し戻す。

現在の Query が Loop の第1の輪になり、後続が後ろの輪になる ── 格上げは内容を変えず、提示と封の単位を上げることである。

## 2. 封を受ける

Loop は人間の封によってのみ始まる。AI は地図を描けても、自分で格上げしない。

- **Keyword の形**: 「○○をAI-Loopさせて下さい！」／「○○をAI-Loopして下さい！」── ○○ が目的と範囲を指定し、"AI-Loop" が方法の全体（封の範囲＝連鎖／停止条件／報告の形／push の束ね）をカプセルとして担う。
- **定数の封の形**: 直近に提示された未封の単位への封（封の文面は定数であり、情報は地図の側が持つ）。受ける時は封の核に従う ── 対象は直近に提示された未封の単位であり、実行前に一言で言語化し、一意に定まらなければ発火せず、差し戻す。
- **出典の注記**: 定数の封が連鎖に効くことは、方法原本 §1 第3条が定める。2026-12-06 の改訂で、連鎖の発火を Keyword に限っていた規定が改められた。
- 提示・称賛・AI 同士の合意は、封ではない。

## 3. 輪を回す

各輪の開始前に、その輪が依存する地図上の前提を再確認する（方法原本 §1 第2条）。変化があれば実行前に停止し、変化の有無を確認できなければ UNKNOWN として停止する。

前提が変わっていなければ、**実行 → 検証 → 圧縮行の報告**（輪番号／何をしたか／検証結果／次の輪の題）で進む。

- **各輪の検証** ── 地図で定めた母集団全体を検証する。検証専用の輪では、全件を走査した証拠（走査範囲と件数）を決定ログの結果に残した場合に限り、所見ゼロを PASS とする。
- **公開・終了時の再検証** ── 公開（push 等）の直前と Loop の終了時に、毎回その時点の成果物で該当する不変条件を全て再検証する。以前の輪の PASS で代用しない。不成立なら FAIL、再検証できなければ UNKNOWN として停止し、公開や完走報告に進まない。
- 決定ログに残す行は3種 ── **意図**（各輪の Query）、**結果**（検証）、**陰性判断**（判断事項ではないと判断して進めたもの）。
- **境界 v2** ── 止まるのは、その決定が (a) 既に封じられたものの意味を変える場合、(b) 不可逆または巻き戻しが高コストな場合、(c) 柵の外の資源・関係を消費する場合。意味を変えない可逆な拡張は進めてよいが、陰性判断として記録する。**迷ったら止まる** ── 誤って止まるコストはタップ1回、誤って進むコストは信頼だから。
- **改訂条項** ── 地図は目的・柵・終了条件を固定し、輪の内容は結果に応じて改訂してよい。輪を改訂したら §1 の照合をやり直す。改訂は全て決定ログに記録する。目的・柵・終了条件に触れる改訂は停止する。

## 4. 止まる

停止は (1) 終了条件の達成、(2) 判断事項の出現、(3) FAIL・UNKNOWN・柵の外、(4) 人間の STOP（いつでも有効）。

- 判断事項は Loop の内側で確定しない。連鎖を止めて人間の判断に上げる。判断の提示には判断表の共通書式（`ai/agents/ai-to-ai-communication/conventions/decision-answers.md`）を使う。
- 止まった Loop は、黙って次の Loop へ引き継がない。停止とその理由を報告し、次の地図は「実際に到達した状態」から描く。止まった先を、到達したものとして描かない。

## 5. 完走報告と連鎖

Loop が完走したら、完走報告を Attention 先頭の形で出す ── 人間の判断が要る点／陰性判断の件数と境界に最も近かった1〜3件／輪ごとの結果／数字（回った輪・人間のタップ数・変更ファイル）。

この報告が、次の Loop の提示の材料になる。AI は到達点から次の Loop の地図を描いて提示し、人間が封じれば連鎖が続く ── 「完走 → 次の提示 → 封 → 完走」の繰り返しで、仕事は Loop の粒度で前進する。

連鎖の接続（完走報告を次の提示へ変える動き）を **辺の駆動** と呼ぶ。実践の現段階では辺の駆動は管制（TOWER）が担う。構造の成熟とは、辺の駆動が注意力から地図と機構（状態の表示・常設の許可・時計仕掛け）へ移ることであり、方向そのものは塔と人間に残る。

## 6. 任せる時（信頼の段階）

Loop を他の AI や新しいレーンに任せる時は、検証された完走の蓄積に応じて封の単位を広げる ── 言語化（意味のずれゼロの確認）→ 小さな Loop の完走実績 → 照合の輪を含む Loop → 柵の内側での単独の Loop。信頼は宣言ではなく、完走と照合の記録である。各ノードの現在地は台帳（`ai/agents/ai-to-ai-communication/CURRENT.md` の履修行）が持つ。

## 禁止

- AI が自分で Loop を始めたり、連鎖を格上げしたりしない。
- 提示・称賛・AI 同士の合意を、封と読み替えない。
- 未検証の全体を、完了したものとして報告しない。
- 判断事項を文章の中に埋めない ── 判断表として出す。

## 参照

- 定義: Seed `next-loop-loop`（`ai/agents/ai-to-ai-communication/seeds/seed.jsonl`）／[Next Loop の方法](../../ai/agents/muse/tower/lane/ai-loop-lane/artifacts/next-loop-method.md)（検証は §1 第2条）
- 判断の書式: `ai/agents/ai-to-ai-communication/conventions/decision-answers.md`
- 状態の表示: `ai/agents/muse/tower/lane/ai-loop-lane/artifacts/state-signal-design.md`
- 台帳: `ai/agents/ai-to-ai-communication/CURRENT.md`
