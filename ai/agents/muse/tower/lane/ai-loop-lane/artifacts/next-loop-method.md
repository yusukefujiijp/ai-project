---
title: "Next Loop の方法 ── 定義（単一所有）"
version: v001
canonical_path: ai/agents/muse/tower/lane/ai-loop-lane/artifacts/next-loop-method.md
role: The single-owner definition of the Next Loop method (operative text v001), the keyword capsule, and the version record — the reboot point for any future AI
status: experimental record / operative definition v001 worded jointly 2026-12-04; NOT canonization; a v002 draft exists separately and is unadopted
created: 2026-12-04
updated: 2026-12-04
repository: yusukefujiijp/ai-project
expected_eof: EOF::AI_MAMMOTH_AI_LOOP_LANE_NEXT_LOOP_METHOD::v001
---

# Next Loop の方法 ── 定義（単一所有）

本書は、Next Loop の方法の **単一所有の定義** である。Keyword「○○をAI-Loopして下さい」のカプセルの中身は、ここにだけ置く ── 他の文書は本書を指すだけで、文面を複製しない（単一所有の原則）。

状態の表示: 本書は実験記録であり、運用中の定義であって、**正典化ではない**。睡眠時自動実行の正典化（凍結中）とは別物であり、本書はその主題に触れない。

来歴の要約: 本方法は 2026-12-04 夜、TOWER（メイン chat）と pstack LANE の対話を Next Loop として回す中で共同制作され、同夜に外部の家（Codex）の /interrogate による監査を受けた。誕生の道筋と実例の記録は [next-loop-experiments-2026-12-04.md](next-loop-experiments-2026-12-04.md) が持つ。

## 1. 方法の文面（v001 確定形）

1. **定義**: 格上げとは、今走っている Next Query の連鎖を、内容を変えずに、提示と封の単位を Loop へ上げることである。現在の Query が Loop の第1の輪になり、後続が後ろの輪になる。
2. **事前出力**: AI は次の Loop を地図として事前に出す ── 目的／柵（触るファイル集合）／輪の列（各輪は編集内容ではなく検証目標で宣言）／push 点（回数と位置を明示）／終了条件（チェック可能な述語）／停止条件／決定ログの置き場所。彼が地図を封じる時点で、彼の総タップ数（封1回＋カード回数）が確定する。
3. **封**: 人間は地図を読み、「○○をAI-Loopして下さい」で封じる。AI は自分で格上げしない ── 地図を出すことはできても、連鎖が始まるのは彼の Keyword によってのみである。通常の封（1輪の意味）は変わらない。Keyword は連鎖に効く別の発話である。2形（させて下さい／して下さい）は同じカプセルで、ニュアンスのみが違う。
4. **実行**: 各輪は 実行 → 検証 → 圧縮行の報告（輪番号／何をしたか／検証結果／次の輪の題）で進む。全文の Query 連鎖は決定ログに残る ── 決定ログの行は3種: 意図（各輪の Query）、結果（検証）、陰性判断。
5. **境界 v2**: 止まるのは、その決定が (a) 既に封じられたものの「意味」を変える場合（既存レコードに対する契約の解釈、緑信号の意味論 ── check_mirrors の MATCH の意味を変える変更は停止側）、(b) 不可逆または巻き戻しが高コストな場合、(c) Loop の柵の外の資源・関係を消費する場合。逆に、既存の意味を変えずに「拡張」し、可逆であるものは、進めて陰性判断ログに1行残す。迷ったら止まる ── 誤って止まるコストはタップ1回、誤って進むコストは信頼だから。
6. **改訂条項**: 地図は目的・柵・終了条件を固定し、輪の内容は結果に応じて改訂してよい。改訂は全て決定ログに記録する。柵・終了条件・目的に触れる改訂は停止する。
7. **停止**: 終了条件の達成／判断事項の出現（境界 v2 の停止側）／FAIL・UNKNOWN／彼の STOP（いつでも有効）。
8. **終了報告**: Attention を先頭に ── 彼の判断が要る点、陰性判断の件数と最も境界に近かった1〜3件、輪ごとの結果、数字（回った輪／彼のタップ数／変更ファイル）。彼は夜全体を読み直すのではなく、決定を監査する。

## 2. Keyword の定義

- **文**: 「○○をAI-Loopさせて下さい！」／「○○をAI-Loopして下さい！」── ○○ が目的と範囲を指定し、単語 "AI-Loop" が本方法の全体（封の範囲＝連鎖／停止条件／報告の形／push の束ね）をカプセルとして担う。
- **2形**: 同じカプセルであり、効き目は同じ。「させて下さい」は人間が可能にする形（封の主は人間であることが文法に残る）、「して下さい」は直接の実行依頼。
- **通常の封との関係**: 封「上記Next Query実行して下さい」は従来どおり1輪に効く。Keyword は意味の上書きではなく、別の発話として追加されたものである。
- **発火条件についての正直な注記**: v001 の文面は、Keyword の発火の文脈条件（地図が提示され、それを封じる文脈でのみ発火すること）を明文では規定していない ── 2026-12-04 の監査で CONFIRMED 6 として確認された穴であり、v002 草案が第3条への追加として発火条件を提案している（未採用・下記 §4）。

## 3. 境界 v2 の実例（2026-12-04 の実務から）

- 進める側（既存の意味を変えない拡張＋可逆）: 三本柱の契約への `edited` フィールド追加（D3）／CRLF の EOF 失敗を形式を緩めず診断の具体化で処理したこと／PGM の穴を検査の拡張で閉じたこと（「テキスト記録のみ」という既存規則の意味を変えず執行を強くした）。
- 止まる側（既存の意味を変える）: check_mirrors の MATCH の定義を変える修正／三本柱の契約から `supports` を消す変更。

## 4. 版と来歴

- **v001（2026-12-04）**: 本書の文面。TOWER↔pstack LANE の対話Loop（初の Next Loop）で共同制作され、YusukeJP の封で確定した。固定された写しは pstack LANE の監査 dossier（Muse 内 `~/workspace/codex-experiment/interrogate-method/method-v001.md`）にもあるが、定義の所有は本書である。
- **v002 草案（未採用）**: 同夜の監査Loop（第2の Next Loop）で、裏づけの取れた穴への意味を変えない修正として作られた改訂案（rev.3 まで）。本命は Muse 内 `~/workspace/codex-experiment/interrogate-method/method-v002-draft.md`。意味を変える4件は判断事項として分離され、YusukeJP の判断待ちである（実験記録 §5）。v002 草案の採用は彼の判断による ── 採用されるまでは、運用の定義は v001 である。

EOF::AI_MAMMOTH_AI_LOOP_LANE_NEXT_LOOP_METHOD::v001
