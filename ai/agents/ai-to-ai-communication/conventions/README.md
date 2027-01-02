---
title: "Conventions — 全AI共通の書式"
canonical_path: "ai/agents/ai-to-ai-communication/conventions/README.md"
version: "v008"
created: "2026-12-05"
updated: "2027-01-01"
change_record: "../../../../control-center/changes/STR-028-decision-answers-convention.md"
role: "Shelf of one-file promises shared by every AI-Agent"
expected_eof: "EOF::ARK_AI_TO_AI_COMMUNICATION_CONVENTIONS"
---

# Conventions

全 AI-Agent が共通で使う書式・約束ごとの原本を置く棚。1ファイル1約束。各ファイルは単独で読める。

今ある約束:

- [人間に決めてもらうときの共通書式（タップカード・判断表・改善表）](human-decisions.md) — 正本
- [計画表（Plan Table）](plan-table.md) — Goalまでの工程・現在地・次の一手を可視化する基本Commandの原本。
- [ゆっくり三問](three-questions.md) — 答えにくいことを聞く前に、判断表とタップカードで本人の合意を得る。自由記述で1問ずつ、合計3問まで。複数問を同時に出す例外の採否は人間が決める。
- [判断表（Yes/No表）](decision-answers.md) — redirect stub（[human-decisions.md](human-decisions.md) へ）
- [判断表を使うための指示文（どのAIにも貼れる）](decision-answers-prompt.md) — redirect stub（[human-decisions.md](human-decisions.md) へ）
- [タップで答える指示文（どのAIにも貼れる）](tap-to-answer.md) — redirect stub（[human-decisions.md](human-decisions.md) へ）
- [改善表（事実から「何を直すか」を決める表・実験版）](improve-table.md) — redirect stub（[human-decisions.md](human-decisions.md) へ）
- [改善表を使うための指示文（どのAIにも貼れる）](improve-table-prompt.md) — redirect stub（[human-decisions.md](human-decisions.md) へ）
- [自動マージ（Botがマージしてよい条件と手順）](auto-merge.md)
- [外のAIへ（リポジトリに書くときのルールと、外のAIの名簿）](for-outside-ais.md)

## 境界

ここの文書は書式を定めるだけで、採用・実行を生むのは各家の人間の言葉だけ。文書そのものや、AIが表を出したことは許しにならない。

## 改訂

改訂は版と理由を残し、過去の記録を新しい意味で読み替えない。

改訂 v002（2026-12-05）: どの AI にも貼れる指示文 `decision-answers-prompt.md` を棚に加えた（STR-030）。原本 v002 は変えていない。

改訂 v003（2026-12-12）: `decision-answers.md` と `decision-answers-prompt.md` を v003 にした。`decision-answers.md` には、表の作り方として、迷いそうな要素・例外を別行に切ること、「やらないこと（保護範囲）」を「Yesで許すこと」に明記すること、行の極性をそろえることを足した。`decision-answers-prompt.md` には、それに加えて、判断材料がそろったら1往復聞かずに最初から判断表を出すことを足した。

改訂 v004（2026-12-15）: 人間の All Yes（Improve-chief-20261215-6）で、外のAI向けの案内 `for-outside-ais.md` を棚に加えた。

改訂 v005（2026-12-15）: 人間の All Yes（Improve-chief-20261215-7 #3）で、改善表の指示文 `improve-table-prompt.md` を棚に加えた。原本 `improve-table.md` は変えていない。

改訂 v006（2026-12-23）: Decision-chief-20261222-2 の All Yes で、人間に決めてもらう書式の正本を `human-decisions.md` にし、旧5ファイルを redirect stub として棚に残した。

改訂 v007（2026-12-29）: Codex Bot の下書き提案（マージは人間の判断待ち）。「ゆっくり三問」の用途と事前合意の条件、同時に複数問を出す例外の判断者を一覧に加えた。

改訂 v008（2027-01-01）: YusukeJP本人の依頼で、計画表の基本Command原本への案内を1行追加。既存の約束は変更なし。EOFは版数なしの形式へ更新。

EOF::ARK_AI_TO_AI_COMMUNICATION_CONVENTIONS
