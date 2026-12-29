---
title: "Next Loop 方法 v001（監査時点の固定写し）"
version: v001
canonical_path: ai/agents/muse/tower/lane/pstack-lane/artifacts/interrogate-method/method-v001.md
role: stored copy of an other-house audit dossier file; body identical to the local original
status: stored 2026-12-04 on YusukeJP's instruction; original at ~/workspace/codex-experiment/interrogate-method/method-v001.md
created: 2026-12-04
updated: 2026-12-04
repository: yusukefujiijp/ai-project
expected_eof: EOF::INTERROGATE_METHOD_METHOD_V001::v001
---

# Next Loop の方法 v001（確定文面 ── 2026-12-04、TOWER↔pstack LANE の Next Loop で共同制作）

1. **定義**: 格上げとは、今走っている Next Query の連鎖を、内容を変えずに、提示と封の単位を Loop へ上げることである。現在の Query が Loop の第1の輪になり、後続が後ろの輪になる。
2. **事前出力**: AI は次の Loop を地図として事前に出す ── 目的／柵（触るファイル集合）／輪の列（各輪は編集内容ではなく検証目標で宣言）／push 点（回数と位置を明示）／終了条件（チェック可能な述語）／停止条件／決定ログの置き場所。彼が地図を封じる時点で、彼の総タップ数（封1回＋カード回数）が確定する。
3. **封**: 人間は地図を読み、「○○をAI-Loopして下さい」で封じる。AI は自分で格上げしない ── 地図を出すことはできても、連鎖が始まるのは彼の Keyword によってのみである。通常の封（1輪の意味）は変わらない。Keyword は連鎖に効く別の発話である。2形（させて下さい／して下さい）は同じカプセルで、ニュアンスのみが違う。
4. **実行**: 各輪は 実行 → 検証 → 圧縮行の報告（輪番号／何をしたか／検証結果／次の輪の題）で進む。全文の Query 連鎖は決定ログに残る ── 決定ログの行は3種: 意図（各輪の Query）、結果（検証）、陰性判断。
5. **境界 v2**: 止まるのは、その決定が (a) 既に封じられたものの「意味」を変える場合（既存レコードに対する契約の解釈、緑信号の意味論 ── check_mirrors の MATCH の意味を変える変更は停止側）、(b) 不可逆または巻き戻しが高コストな場合、(c) Loop の柵の外の資源・関係を消費する場合。逆に、既存の意味を変えずに「拡張」し、可逆であるものは、進めて陰性判断ログに1行残す。迷ったら止まる ── 誤って止まるコストはタップ1回、誤って進むコストは信頼だから。
6. **改訂条項**: 地図は目的・柵・終了条件を固定し、輪の内容は結果に応じて改訂してよい。改訂は全て決定ログに記録する。柵・終了条件・目的に触れる改訂は停止する。
7. **停止**: 終了条件の達成／判断事項の出現（境界 v2 の停止側）／FAIL・UNKNOWN／彼の STOP（いつでも有効）。
8. **終了報告**: Attention を先頭に ── 彼の判断が要る点、陰性判断の件数と最も境界に近かった1〜3件、輪ごとの結果、数字（回った輪／彼のタップ数／変更ファイル）。彼は夜全体を読み直すのではなく、決定を監査する。
EOF::INTERROGATE_METHOD_METHOD_V001::v001
