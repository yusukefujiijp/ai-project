---
title: "note-com-lane/ ── note-com LANE の家（入口）"
version: "v001"
canonical_path: "ai/agents/muse/tower/lane/note-com-lane/README.md"
role: "Meta entrance of the note-com LANE house: identity, charter summary, house map and pointers. The operational body lives in recovery-seed.md"
status: "active / house created 2026-12-19 by YusukeJP's ignition, after a Plan Mode design pass in the note-com LANE room; the folder and the newline-only README seed were created by YusukeJP himself the same day"
created: "2026-12-19"
updated: "2026-12-19"
repository: "yusukefujiijp/ai-project"
expected_eof: "EOF::AI_MAMMOTH_NOTE_COM_LANE_README::v001"
---

# note-com-lane/ ── note-com LANE の家

note-com LANE の入口（メタ）。この家は入口であり、仕事の本体ではない。本体 ── 巡回を再開するための手順・基準・形式の全文 ── は [recovery-seed.md](recovery-seed.md) が所有する。メタと本体を同じファイルに住まわせない（スキルの型 ── README がメタ、SKILL.md が本体 ── と同じ切り分け）。

## 家の地図

- [README.md](README.md) ── 本書（メタ：入口・憲章の要約・住み分け・現在地・来歴）
- [recovery-seed.md](recovery-seed.md) ── 復旧シード（本体：Reset忘却問題への備え。これ1つ読めば巡回を再開できる）

## 憲章（要約）

### 憲章1. このレーンは何か

note-com LANE は、note.com 巡回の専門線である。毎日 13:00 JST に note.com を巡回し、Ark Project に役立つ AI 活用の記事を1つだけ、このレーンの部屋に紹介する実験（2026-12-16 開始、YusukeJP の実験）。仕事は紹介のみである。

### 憲章2. 境界

- 紹介のみ ── 作者への連絡、コメント、購入はしない。
- 判断事項はこのレーンでは決めない ── TOWER（メイン chat）へ、判断表の行としてまとめて上げる。
- 選定基準と紹介形式の全文は、本書ではなく [recovery-seed.md](recovery-seed.md) が所有する（詳細の所有者は1つ）。

## 住み分け（ポインタ）

- 部屋 ── note-com LANE（side chat）。部屋が仕事の場であり、家はその記録の置き場である。
- 巡回ジョブ ── cron `note-daily-ai-article`（毎日 13:00、Asia/Tokyo、owner は goal `note-ai-1`）。ジョブ定義の所有者はジョブ自身であり、家は定義を複製しない。
- 紹介済み台帳 ── Muse ローカルの `~/workspace/goals/note-ai-1/hidden_files/introduced.md` が所有する。家は台帳を複製しない（紹介済みの件数と一覧は台帳を見る）。
- 棚 ── [../README.md](../README.md) の住人表に、本家は九番目の住人として登録されている。

## 現在地

- 巡回は稼働中（2026-12-16 開始）。紹介済み記事は台帳が所有する。
- 2026-12-19：レーン名を note LANE から note-com LANE へ改名（理由の記録は [recovery-seed.md](recovery-seed.md)）。同日、紹介形式に「持って帰る1点」を追加し、本家を新設した。

## 来歴

- v001（2026-12-19）：家の新設。YusukeJP が同日にフォルダと改行のみの README（Seed）を作成し、本書と recovery-seed.md を対で育てた。存在理由は backup と再現性 ── AI 側の「Reset忘却問題」（いつのまにか記憶・記録がリセットされてしまう問題）への備えとして、定期的に読み返せる形で家の記録を GitHub に置く。設計は Plan Mode で検証し（他家の分析、特にモデルケースである pstack の家の形の参照を含む）、YusukeJP の点火で実行した。README＝メタ／復旧シード＝本体の分離は YusukeJP の発案（2026-12-19）。

EOF::AI_MAMMOTH_NOTE_COM_LANE_README::v001
