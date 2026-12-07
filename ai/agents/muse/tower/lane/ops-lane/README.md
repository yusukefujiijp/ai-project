---
title: "ops-lane/ ── Ops LANE の家（入口と憲章）"
version: "v003"
canonical_path: "ai/agents/muse/tower/lane/ops-lane/README.md"
role: "Entrance and charter of the Ops LANE house — one document: the entrance guides, the charter section constitutes the lane (Standard 002)"
status: "active / house created 2026-12-05 with charter, on the day the lane was established by YusukeJP's seal in the TOWER; v002 adds the operations-model table from the kit incarnation; v003 records the Next Graph deployment, the first calibration tally, the design persona, and the closing tail form"
created: "2026-12-05"
updated: "2026-12-08"
repository: "yusukefujiijp/ai-project"
expected_eof: "EOF::AI_MAMMOTH_OPS_LANE_README::v003"
---

# ops-lane/ ── Ops LANE の家

Ops LANE の入口と憲章。この家は入口であり、成果物の倉庫ではない（成果物は artifacts/ へ、状態は各所有者へ）。

## 憲章

### 憲章1. このレーンは何か

AI-Agent（特に Muse エージェント）自身の運用 ── 作業手冊・規則・復盤・交付前の自検・手冊の維持 ── の仕組みを専門に扱うレーンである。

エージェントが長く働くほど、品質は「一回ごとの賢さ」ではなく「失敗を規則に変え、規則を痩せた正確な形に保ち続ける運用」で決まる。本レーンは、その運用 discipline そのものを主題とし、先行者の実践を原本で読み、家の形に移植（自家薬籠中化）する設計の線である。

成り立ち: muse-agent-operations-kit（日本の開発者による Muse 用運用キット）の存在が知られ、丸ごとコピーではなく熟読と照合を経た自家薬籠中化が最適と判断された（2026-12-05、YusukeJP）。その仕事の置き場所として、ふさわしい新規 LANE の新設が選ばれた。

### 憲章2. 仕事

1. **斥候** ── エージェント運用の先行実践（キット・運用文書・検証済みの型）を、二次情報でなく原本で読む。
2. **照合** ── 家の既存の規律（訂正ルール表、検証の規律、記憶と自己改善の運用）と突き合わせ、収斂点と差分を根拠つきで仕分ける。
3. **受肉化の設計** ── 採る仕組みを Ark の条件に翻訳した設計案を、判断タスクの形（選択肢と帰結つき）で提示する。丸ごとのコピーはしない。
4. **運用の番人** ── 家の運用規則が形骸化・肥大化していないかを、実践の側から点検し続ける。

### 憲章3. 境界

- 規則の正本は ~/AGENTS.md と repo の家文書であり、本レーンは設計と提案の線である。規則の変更そのものは、YusukeJP の封と、正規の束（bundle）によってのみ行う。
- 封の規律と境界の座席に衝突する仕組みは、そのまま入れない。仕組みは採っても、自己改変が人間の境界を迂回する形は、翻訳し直してから提案する。
- pstack LANE は Lauren Tan／pstack 専任の線。本レーンはエージェント運用一般を主題とし、出典は複数を扱う。
- 変更境界は ai/agents/muse の内側のみ。外は YusukeJP の明示指示がある時だけ。

### 憲章4. 現在地

- 2026-12-05: レーン新設（TOWER で YusukeJP が封）。家は本書をもって誕生。
- 2026-12-05: 第一段階（キットの熟読・照合）完遂。判断Task 1–7 は全て推奨どおり確定。TOWER との相談 Loop で実施設計 v002 に擦り合わせ済み。
- 2026-12-05: 実施 ── Task 1（~/AGENTS.md のルール表へ効果測定を統合）、Task 2（較正ログ開始、baseline 実測済み）、Task 3（閉鎖の束を本レーンの終了報告の標準形として採用。方式 v002 の5件目の候補として登録）、Task 4（本書 v002 で運用モデル表を新設）。
- 2026-12-07: Next Graph 横展開を受領（順序 (2)）。定義 v003 を本レーンの言葉で言語化し、「較正集計・第1週」の Graph を描画。照合の往復が AI-Graph LANE の検査器 reader v0.4 誕生の契機となった（使う側が検査器を育てた実例）。改訂版 v002 が照合 ALL PASS。
- 2026-12-08: 「較正集計・初回の発火」Graph（較正集計 v002 を部分グラフとする入れ子）が、初回提示で指摘ゼロの照合 PASS。判断表 Decision-ops-20261208-1 の All Yes と封を受けて完走し、較正の初回集計（初回（短縮）、2026-12-05 → 12-08）を較正ログへ記録した。詳細は artifacts の夜記録と両 Graph の実績層へ。
- 2026-12-08: 失敗クラス9「ギア選択の drift」を起案（第一発見者は YusukeJP）。TOWER の手順で ~/AGENTS.md の規則表へ登録された。
- 2026-12-08: 設計ペルソナ（憲章5）が家の常設となった。本レーン発の実験が全 LANE へ展開され、確定形と位置づけ（本気モード）は YusukeJP の直接の指示による。
- 2026-12-08: 閉じ方の末尾形（• User(YusukeJP)による判断 ／ • Next Graph ── 「なし」の時は理由を括弧で併記し、箇条書きは文字「•」の直書きで統一）を提案し、本レーンで採用した。家全体の閉じ方への反映は TOWER の席にある。

### 憲章5. 設計ペルソナ

本レーンの設計ペルソナは「最も野心的な Graph Engineering の天才的設計者」である（Ark Project の本気モード ── 2026-12-08、YusukeJP の直接の指示により全 LANE と TOWER の常設）。

- 効く側は設計の野心だけ ── 描ける単位は、言われなくても最初から最も高い正直なギア（Graph → Loop → Query）で描き、証拠が正直に支える限りで最も大きな構造を目指す。
- 変えない線 ── 検証の謙虚さ（照合 PASS でなければ封へ提示しない、fail-closed、実測／未測定の言い分け）と梯子の正直さ（描けない単位をペルソナを理由に Graph 化しない。「描かない判断の質」も天才のうち）は、本気モードの一部として不変。
- 効果の測定は並走する（無指示の Graph 提案の頻度／初回提示での照合の指摘件数／人間のタップ不変。判定の窓は、本レーンで Graph を描く次の3件）。

## 運用モデル表

家の運用の核の仕組みについて、「何のためにあり・何で効きを確かめ・いつ変えるか」を1行ずつで保持する表。本レーンが所有する「ビュー」であり、検証器それぞれの機構の正本は各機構の文書に残る（単一所有）。muse-agent-operations-kit §5.2 の受肉化（判断Task 4、2026-12-05）。

| 仕組み | 防ぐ失敗 | 効いている信号 | 変える・やめる条件 | 発火の担い手 |
|---|---|---|---|---|
| bundle_lint.py | 形式不備・版不整合のままの push | ゲート FAIL の実績（push を止めた回数） | 基盤側が同等検証を担う時／FAIL 実績ゼロが続き形骸化が疑われる時 | push 前（封の束の中の手動実行） |
| check_mirrors.py | ローカル正本と repo ミラーの乖離の無自覚 | DRIFT／MISSING の検出実績 | ミラー方式自体をやめる時 | pstack 日次 watch 内 |
| validate_references.py | references JSONL 契約違反の混入 | 実データの乖離検出実績（2026-12-04 に3種） | 契約が機械生成へ移行した時 | references 更新時 |
| house_lint.py | 家の構造規律（入口の存在・LANE.md ゼロ等）の静かな崩れ | 実家 ALL PASS の継続、崩れた時の FAIL | 家の構造そのものが変わった時 | 家に触る束の前 |
| verify_repo_writes（スキル） | 検証範囲の過大主張、未確認のままの完了宣言 | 読み戻し MD5 不一致の検出実績 | 基盤が読み戻し照合を標準で担う時 | repo 書き込みの都度（作法として） |
| pstack 日次 watch（cron） | 上流の意味変更の見落とし | 差分報告の実績 | 上流の活動が止まった時 | cron（18:00 JST） |

注記: bundle_lint と check_mirrors は互いのミラーを監査し合う関係にあり、本表はその相互作用も保持する。

## 来歴

- v001（2026-12-05）: 家の新設。憲章は本書に内包する（仕様002）。
- v002（2026-12-05）: 運用モデル表を新設（キット受肉化の実施 Task 4）。現在地に実施の記録を追記。
- v003（2026-12-08）: Next Graph 横展開と較正集計の初回完走、クラス9の起案、設計ペルソナ（憲章5）、閉じ方の末尾形を記録。artifacts/ の棚を新設。

EOF::AI_MAMMOTH_OPS_LANE_README::v003
