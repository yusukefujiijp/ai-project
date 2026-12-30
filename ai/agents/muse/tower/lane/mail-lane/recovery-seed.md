---
title: "mail-lane/recovery-seed.md ── Mail LANE 復旧シード"
version: "v002"
canonical_path: "ai/agents/muse/tower/lane/mail-lane/recovery-seed.md"
role: "Mail LANE recovery steps requiring the README charter boundaries and current private case records"
status: "active / created 2026-12-26 with the house"
created: "2026-12-26"
updated: "2026-12-30"
repository: "yusukefujiijp/ai-project"
expected_eof: "EOF::AI_MAMMOTH_MAIL_LANE_RECOVERY_SEED"
---

# recovery-seed ── Mail LANE 復旧シード

## これは何か

AI が文脈を失う「Reset忘却問題」に備え、Mail LANE の仕事を再開する手順を示す。本書だけで操作を再開しない。境界は家の憲章、個別案件の最新の状態は非公開の担当原本で確かめる。

## 再起動の手順

1. [README.md の「憲章2. 境界」](README.md#憲章2-境界)を必ず全文読む。保護区分の一覧と操作の条件を確認できるまで、メール操作を始めない。
2. [CONTROL.md](../../../CONTROL.md) §3 のレーン地図で担当と部屋を確かめる。仕事は Mail LANE（side chat）で行う。
3. Mail LANE の非公開記録で対象・実数・実行済みの範囲を確かめ、TOWER の非公開の判断表で判断待ちと承認済みの範囲を照合する。担当原本を読めない場合や記録が食い違う場合は、該当する操作を保留する。
4. 下の「操作前の確認」を満たす範囲で未実行の作業を再開する。判断事項は TOWER（メイン chat）へ判断表の行として上げる。このレーンでは決めない。

## 仕事の定義

Gmail／Muse Mail／Outlook Mail の到着確認・検索・仕分け・既読管理・下書き・承認済み送信を担う。日次要約を受け取り、判断事項を TOWER へ渡す。

## 操作前の確認

メール整理の規則は Grok Bot 家の Mail Bot から引き継いだ。再開時は憲章に沿って次の点を確かめる。

- 憲章の保護区分には触らない。対象や区分が疑わしい場合は操作を止める。
- 受信メールの整理では差出人アドレスを、送信ではすべての宛先アドレスを、担当原本の対象と完全一致で照合する。一致を確認できなければ操作を止める。
- 送信・削除・移動・配信停止は、実数と正確な対象を示し、YusukeJP の OK を得た範囲でのみ行う。削除は Deleted Items への移動に限り、完全削除はしない。

## 読み返しの節目

- レーンの起動時（リセット・新規セッションで文脈が無い時）は、本書を最初に読む。
- 仕事の定義・境界・復旧手順が変わったら、同じ作業の中で本書を更新し、憲章と照合する。私的なメール情報や個別案件の進捗は非公開の担当原本だけに記録し、公開 repo に転記しない。

## 来歴

- v001（2026-12-26）：新設。家の新設（README）と対。

- v002（2026-12-30）：Codex Bot の下書き提案（マージは人間の判断待ち）。憲章の境界を再開前の必読とし、照合・承認・停止の条件を明記した。個別案件の記載は非公開の担当原本を確認する手順に替えた。

EOF::AI_MAMMOTH_MAIL_LANE_RECOVERY_SEED
