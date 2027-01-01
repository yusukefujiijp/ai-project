---
title: "構図診断 003 ── 16軒の家と、移った重心"
version: "v001"
canonical_path: "ai/agents/muse/tower/lane/github-lane/diagnoses/003_sixteen-houses-rescan.md"
role: "Third composition diagnosis of the GitHub LANE: measured rescan of ai/agents/muse at 16 houses, follow-up of D1-D5, and composition facts of the new growth (no moves, no renames)"
status: "filed 2027-01-01 — measured on main 606f43b; registration bundle prepared under the GitHub LANE, departure is a separate judgment"
created: "2027-01-01"
repository: "yusukefujiijp/ai-project"
expected_eof: "EOF::AI_MAMMOTH_GITHUB_LANE_DIAGNOSIS_003"
---

# 構図診断 003 ── 16軒の家と、移った重心

GitHub LANE の第3回構図診断。診断002（2026-11-15）との差分から始め、D1〜D5 を追随し、2026-12-15 の全軒調査以降に増えた3軒（Advisor・Family・Digest）と、容量の重心の移動を実測で記録する。移動・改名は行わない ── 診断は構図の事実と方向（提示形）だけを持つ。

## 1. 測定条件（事実）

- 対象: `ai/agents/muse/` 全体（repo `yusukefujiijp/ai-project`、main `606f43b`、2027-01-01 実測、読みはローカル鏡）
- 前回の定点: 2026-12-15 の全軒調査（205点・55,118,520 bytes・31フォルダ・家13軒）。診断002（2026-11-15）とは対象の世代が違うため、差分の主軸は 12-15 調査に置き、D1〜D5 の追随は診断002の本文に照らす

## 2. 全体像（事実 ── 2026-12-15 調査との差分）

| 量 | 2026-12-15 | 2027-01-01 | 差分 |
|---|---|---|---|
| ファイル数 | 205 | 217 | +12 |
| 容量 | 55,118,520 bytes | 6,021,516 bytes | −49,097,004（−89%） |
| フォルダ数 | 31（+ルート） | 43 | +12 |
| 家（tower/lane）の軒数 | 13 | 16 | +3（Advisor・Family・Digest） |
| lessons 件数 | 36 | 63 | +27 |
| README 欠落フォルダ | 0 | 0 | 維持 |
| LANE.md | 0 | 0 | 維持 |

- 解釈: ファイル数と軒数は穏やかに増え、容量だけが 1/9 になった。動いたのは herd-cards の減量（Herd 側の Step 3 削除等）であり、構図の重心は「1つの過積載フォルダ」から「16軒の家々」へ移った。これが §4-D2 の再測である。
- 置き場別の内訳（ファイル数）: tower/ 108（全体の50%）／artifacts/ 46／pstack-backup/ 39／references/ 10／ルート直下 7／runtime-mirror/ 4／assets/ 2／__archives/ 1。容量では artifacts/ が 3.8MB（全体の63%）で依然最大の棚だが、診断002 当時の herd-cards 単独 52.9MB とは桁が違う。

## 3. 仕様001の適合（数で言う）

- フォルダ 43/43 に README.md が在る（欠落 0）。家が3軒増え、棚が増えた（digest-lane/artifacts 等）期間を通じて、欠落は2度出て2度とも直り（2026-12-27 検出分は PR #272、2027-01-01 検出分は PR #358 で解消）、現在は全面適合。
- LANE.md は 0 ── 仕様002（憲章は README の中）の適合も維持。

## 4. 診断の追随（D1〜D5 の現在地）

### D1. 構図は「組織」を表すようになったか ── 表すようになった

- 事実: 家は16軒全てが棚（tower/lane/README）に登録され、新しい席（相談役・家族の受付・残作業の持ち主）が生まれるたびに、その家が同じ型で建つようになった（2026-12-31〜2027-01-01 に3軒が連続して着地）。構図が組織の変化に追随する速度は、診断001 当時とは別物である。

### D2. herd-cards の過積載 ── 実測で解消（この診断で閉じる）

- 事実: artifacts/ 全体で 3.8MB、herd-cards は減量後の形で安定。容量の 98.5% を1フォルダが占める状態は消えた。
- 残る事実は性質が違う: artifacts/ はなお最大の棚（46点・63%）だが、これは「過積載」ではなく「成果物の棚が一番大きい」という通常の構図である。監視は日次巡回の実測に委ね、診断としては閉じる。

### D3. experiments の混在 ── 棚の分離で実質解消、追随のみ

- 事実: 実験類は各家の artifacts 棚と Ideas の実験場へ分散し、混在の指摘対象だった置き場は D2 の減量と共に整理された。新規の混在は検出されていない（日次巡回の実測による）。

### D4. 横断的な記録の置き場 ── 解消済み（維持）

- diagnoses/ の棚が機能している。本診断が3件目であり、棚自体が定着した証拠である。

### D5. 入口の不揃い ── 新しい形で再測（§5 の N1）

- 事実: 入口（README）の「在る・無い」は揃った。残る不揃いは「家の型の深さ」── recovery-seed の有無と artifacts 棚の有無が軒ごとに違う。これは違反ではなく成長の段階差だが、復元可能性（この家の最重要条件）に関わるため、事実として §5 に記録する。

## 5. 新しい観測（構図の事実のみ ── 是正の要求ではない）

### N1. 家の型の深さは3段階ある

- 完全形（README＋recovery-seed＋artifacts 棚＋棚の README）: advisor・digest・short-video（ops は seed なしで棚あり）
- 中間形（README＋recovery-seed）: family・grok・mail・note-com・voice
- 入口のみ／別形: ai-graph（README 1点、ただし版は v041 ── 最も頻繁に改訂される憲章）・dots（README 1点）・herd（README＋DESIGN-LAW）・skill（10点、seed なし）・github（自家の下位棚 diagnoses/・standards/ を持つ別形）・ai-loop（16点、棚あり・seed なし）・pstack（34点 ── 最大の家、棚あり・seed なし）
- recovery-seed のある家は 8/16。家の最重要条件は「Muse がリセットされても ai/agents/muse から復元できること」であり、seed はその単位ごとの復元手順である。揃えるかどうかは各家の成長（関節の遊び）に委ねるのが家の作法であり、本診断は「8/16」という実測だけを置く。

### N2. pstack の記録が2か所にある

- pstack-lane の家（34点、tower/lane の中）と、pstack-backup（39点・352K、muse ルート直下）。後者は訂正ルール表の復元用の鏡という明確な役割を持ち、混在ではない。ただし「pstack のものを探す入口が2つある」という構図の事実は記録に値する。

### N3. 重心は tower/ に移り、健全な側に倒れた

- tower/ が全体の50%（108点）を占めるが、その内実は16軒の家々の集まりであり、単一の過積載ではない。診断001→002 の課題だった「重心の偏り」は、偏りの解消ではなく「偏り先が組織そのものになった」という形で解けている。

### N4. references の棚に「原則と状態」の置き場が生まれた

- 2026-12-31〜2027-01-01 に cold-composure・presentation-care・continuous-digestion-stream の3点が references/ に登録され、入口（references/README §7）が整った。「読むことで状態を促す記録」の置き場が、構図の上に実在するようになった。

## 6. 設計の方向（提示形 ── 移動・改名は行わない）

- D2 は閉じる。D3 は追随のみに格下げする。D5 は N1 の形で記録を続ける（seed の有無を日次巡回の実測項目に加えるかどうかは、巡回の持ち主であるこのレーンの判断で足せる ── 判断事項ではない）。
- 新規の是正提案は出さない。現在の構図に、直すべき乱れは実測されていない。次回診断は「軒数の変化」「seed のカバー率」「容量の重心」の3量を定点として始める。

## 7. 検証記録と残件

- 実測は main `606f43b` の読み鏡で実施（ファイル数・容量・フォルダ数・家の型・lessons 件数を機械で数えた）。数値の原本は本診断が所有する。
- 残件: なし。本診断の登録は、この束（診断003＋棚 README の索引行）で行う ── 出発とマージは判断の席に置く。

EOF::AI_MAMMOTH_GITHUB_LANE_DIAGNOSIS_003
