---
title: "仕様 004 ── レーンの家の型（家の最小形と住み分け）"
version: "v002"
canonical_path: "ai/agents/muse/tower/lane/github-lane/standards/004_lane-house-form.md"
role: "Composition standard owned by the GitHub LANE: the form of a lane house — one README (entrance and charter), the lane's own canon and recovery text declared in its map, products in artifacts/, state with its owners"
status: "active / established 2026-12-06 on YusukeJP's seal — designed in the Herd LANE (2026-12-05) from the frame's zoning and the first application (herd-lane house); conformance of the six existing houses verified by diagnosis before registration"
created: "2026-12-06"
updated: "2026-12-29"
repository: "yusukefujiijp/ai-project"
expected_eof: "EOF::AI_MAMMOTH_GITHUB_LANE_STD004::v002"
---

# 仕様 004 ── レーンの家の型

## 1. 規範

レーンの**家**は、棚（tower/lane/）の中に建ち、次の5条で形が定まる。

1. **家を持つ** ── 活動中の LANE は全て、棚に家を1軒持つ。入口と憲章は、家の直下の `README.md` 1点にまとめる（仕様001・[仕様002](002_charter-inside-readme.md)）。独立した `LANE.md` は置かない。
2. **固有の正本・復旧本文は家に** ── レーン固有の正本（設計法則・成り立ちの原本など）や、仕事を再開するための復旧本文は、家の直下に置いてよい。README の地図（「中身」「家の地図」など）に各文書へのリンクと役割を明記し、本文は README に複製しない。宣言のない直下の追加文書は置かない。
3. **住み分け** ── レーン自身の記録は家に置く。家全体への成果物は `artifacts/` に置き、家は成果物の倉庫にしない。状態は各所有者が持ち、家は状態を複製しない（意図的な例外は、その旨を明記して宣言する）。
4. **間取りは自由、地図は必須** ── 家の内側の間取り（artifacts/、diagnoses/、standards/、cases/ などの翼）は各 LANE の自由とする。翼を持つ家は、その間取りを README の地図に宣言する。翼を持たない最小形（README 1点だけ）も正しい家である。全てのフォルダは仕様001に従い README 入口を持つ。
5. **閉じた線の家** ── 一旦閉じた線の家と記録は残す。家が未建の線は、再開の時に建てる。

## 2. 根拠

この型は新しい発明ではない。棚の枠（tower/lane/README の住み分け）と仕様001・002 が既に核を持ち、各家はその下で育った。不足していたのは、(a) 活動中のレーンに家が無い例（Herd LANE ── 憲章が成果物側の README に畳まれ、正典が LANE 誕生前の住所に残っていた）、(b) 型を測る物差しとしての名前、の2点である。本仕様は (b) を担い、(a) は最初の適用（§4）で解消した。

文書の住所は、その文書の内容が治める範囲で決まる ── 家全体を治める文書は家の root に、1つのレーンを治める文書はそのレーンの家に。参照の数は住所の根拠にならない（よく使われる文書ほど、ポインタで指せばよい）。

## 3. 診断への接続

各家の README 原文で、front matter（version／canonical_path）、憲章の節（「憲章（要約）」を含む）、住み分けの宣言を確認する。地図に記した翼や文書と、実際の配置を照合する。

直下に追加文書があれば、第2条の宣言と本文の役割が一致し、入口・憲章を二重に持っていないことを確かめる。文書数だけで違反と判定したり、削除・統合したりしない。

例えば、[Herd の「中身」](../../herd-lane/README.md)は設計法則 `DESIGN-LAW.md` を正典として、[pstack の「中身」](../../pstack-lane/README.md)は移行記録を成り立ちの原本として宣言している。[note-com の「家の地図」](../../note-com-lane/README.md)は、巡回を再開するための本文として `recovery-seed.md` を指す。

登録に先立ち、既存6軒（ai-loop／dots／github／ops／pstack／skill）の診断が行われ、全軒適合・修繕ゼロであった（診断記録は Herd LANE が保持する ── ローカル ~/workspace/loop-lane-house-type/diagnosis.md）。

## 4. 由来

- 2026-10-27、群れの設計法則 DESIGN-LAW が正典化された当時、LANE はまだ存在せず、置き場所は家の root しかなかった。
- 2026-11-15、仕様002（憲章は README に内包する）が確立し、§4 で artifacts 側の2家（Report／Herd）の追随が「各家の移行束による」と定められた。Herd の追随は未完のまま残った。
- 2026-12-05、YusukeJP の問い（「DESIGN-LAW を自分の構図へ移せないか」）と診断（「AI 専用のフォルダ・ファイル構図構成がない」）を受け、Herd LANE が型を設計した。同日、第1歩として herd-lane の家が新設され、憲章と DESIGN-LAW が家へ移転した（commit c11cb384／83f7da58）。本仕様は、その型の canon 化である。

## 5. 来歴

- v002（2026-12-29）：第1条と第2条の役割を分け、固有の正本・復旧本文の宣言方法と診断基準を明記した。Codex Bot の下書き提案（マージは人間の判断待ち）

EOF::AI_MAMMOTH_GITHUB_LANE_STD004::v002
