---
name: next-loop-loop
description: Run multi-step work as Next Loop Loop — treat a whole Next Loop (a map-carrying chain of wheels) as one unit. Draw the Loop's map, receive one human seal for the whole map, run execute→verify per wheel with no per-wheel approval, and let the completion report present the next Loop. Use when a human asks to run or continue chained work under one seal, says "AI-Loop", or when a presented unit is a Loop rather than a single query. Skip one-shot single queries (that is the level below, Next Query Loop) and skip branching/joining multi-agent structures (Next Graph — not defined by this skill).
---

# next-loop-loop

AI-Loop（Next Loop）そのものを1単位として仕事を回す手順。定義の正本は Seed（`ai/agents/ai-to-ai-communication/seeds/seed.jsonl` の id `next-loop-loop`）と方法 v001（`ai/agents/muse/tower/lane/ai-loop-lane/artifacts/next-loop-method.md`）が持つ。本スキルは手順だけを持ち、定義を複製しない ── 迷ったら原本を読む。

## 起動 Query（定数形）

このスキルは、次の定数文で起動される。文面は仕事ごとに調整しない ── 対象は文脈（直近に提示された仕事）が持つ。

```
Next Loop Loop のスキルを起動して下さい。

GitHub リポジトリ yusukefujiijp/ai-project の skills/next-loop-loop/SKILL.md を読み込んで下さい。定義の正本は同リポジトリの ai/agents/ai-to-ai-communication/seeds/seed.jsonl（id: next-loop-loop）と方法 v001 で、スキルと原本が食い違う場合は原本を優先して下さい。読み込めなければ、止まってその旨を報告して下さい ── 即興で補って進めないで下さい。読み込めたら、地図の提示の前に、読み込んだスキルと正本を1行で報告して下さい。

対象は、この会話で直近に提示された仕事です。その仕事を Next Loop Loop の地図（目的／柵／輪の列 ── 各輪は検証目標で宣言／承認点とその回数 ── 私の総タップ数を確定させること／終了条件 ── チェック可能な述語／停止条件／決定ログの置き場所）として提示して下さい。対象が一意に定まらなければ、実行せず、候補を挙げて差し戻して下さい。

地図の提示は承認の要求ではありません。私が封じるまで、実行を始めないで下さい。
```

## 水準を取り違えない

- **Next Query Loop**: 単位は Next Query（仕事の1単位）。封は単位ごとに発火し、人間は単位の継ぎ目に座る。
- **Next Loop Loop**: 単位は AI-Loop そのもの（地図を持つ仕事の連鎖）。封は地図全体に一度だけ発火し、Loop の内側に輪ごとの承認は存在しない。人間は Loop の境界に座る。
- Query の連鎖を速く回すことは Next Loop Loop ではない。分岐・並行・合流を持つ構造は Next Graph であり、本スキルの範囲ではない。

## 1. 地図を描く（事前出力）

次の Loop を、地図として提示する。地図は承認の要求ではなく、封の対象の提示である。地図には必ず次を含む:

- **目的**
- **柵** ── 触れる範囲（ファイル集合・部屋・関係）
- **輪の列** ── 各輪は「編集の内容」ではなく「検証の目標」で宣言する
- **承認点とその回数** ── push 等の承認点と回数を明示し、封じる時点で人間の総タップ数（封1回＋カード回数）が確定する形にする
- **終了条件** ── チェック可能な述語で書く
- **停止条件**
- **決定ログの置き場所**

現在の Query が Loop の第1の輪になり、後続が後ろの輪になる ── 格上げは内容を変えず、提示と封の単位を上げることである。

## 2. 封を受ける

Loop は人間の封によってのみ始まる。AI は地図を描けても、自分で格上げしない。

- **Keyword の形**: 「○○をAI-Loopさせて下さい！」／「○○をAI-Loopして下さい！」── ○○ が目的と範囲を指定し、"AI-Loop" が方法の全体（封の範囲＝連鎖／停止条件／報告の形／push の束ね）をカプセルとして担う。
- **定数の封の形**: 直近に提示された未封の単位への封（封の文面は定数であり、情報は地図の側が持つ）。受ける時は封の核に従う ── 対象は直近に提示された未封の単位であり、実行前に一言で言語化し、一意に定まらなければ発火せず、差し戻す。
- 提示・称賛・AI 同士の合意は、封ではない。

## 3. 輪を回す

各輪は **実行 → 検証 → 圧縮行の報告**（輪番号／何をしたか／検証結果／次の輪の題）で進む。

- 決定ログに残す行は3種 ── **意図**（各輪の Query）、**結果**（検証）、**陰性判断**（判断事項ではないと判断して進めたもの）。
- **境界 v2** ── 止まるのは、その決定が (a) 既に封じられたものの意味を変える場合、(b) 不可逆または巻き戻しが高コストな場合、(c) 柵の外の資源・関係を消費する場合。意味を変えない可逆な拡張は進めてよいが、陰性判断として記録する。**迷ったら止まる** ── 誤って止まるコストはタップ1回、誤って進むコストは信頼だから。
- **改訂条項** ── 地図は目的・柵・終了条件を固定し、輪の内容は結果に応じて改訂してよい。改訂は全て決定ログに記録する。目的・柵・終了条件に触れる改訂は停止する。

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

- 定義: Seed `next-loop-loop`（`ai/agents/ai-to-ai-communication/seeds/seed.jsonl`）／方法 v001（`ai/agents/muse/tower/lane/ai-loop-lane/artifacts/next-loop-method.md`）
- 判断の書式: `ai/agents/ai-to-ai-communication/conventions/decision-answers.md`
- 状態の表示: `ai/agents/muse/tower/lane/ai-loop-lane/artifacts/state-signal-design.md`
- 台帳: `ai/agents/ai-to-ai-communication/CURRENT.md`
