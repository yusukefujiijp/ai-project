---
title: "AI-Mammoth — CONTROL（司令塔／the Tower）"
version: "v029"
canonical_path: "ai/agents/muse/CONTROL.md"
role: "Definition of the main chat as control tower, and the current lane map"
status: "active — created 2026-11-07 after the structure was named on 2026-11-05; lane map refreshed 2026-11-15 (v018); duplicate v013 in the version log annotated on 2026-11-15 (v019, Skill LANE Case 002); Skill LANE row updated after Case 002 completion on 2026-11-15 (v020); Skill LANE row updated after Case 003 completion on 2026-11-15 (v021); §3 map completed with three lane rows (pstack LANE, Ark-Coaching LANE, Inbox LANE) and Skill LANE row updated after the Case 004 audit record on 2026-11-27 (v022); §3 map refreshed after the restoration rehearsal and the lane lifecycle execution on 2026-12-04 (v023); Herd LANE house built and the design-law pointer moved to it on 2026-12-05 (v024); §3 map updated with the Skill LANE revival and the Grok LANE creation on 2026-12-08 (v025)"
created: "2026-11-07"
updated: "2026-12-30"
repository: "yusukefujiijp/ai-project"
expected_eof: "EOF::AI_MAMMOTH_CONTROL"
---

# CONTROL ── 司令塔の定義とレーン地図

**このファイルは、AI-Mammoth のメインチャットが「司令塔／the Tower（control tower）」として座ることの定義と、現在のレーン地図である。**

英語の命名（2026-11-07、YusukeJP）：メインの座は **the Tower**、専門の線は **lanes**、対の名前は **Tower and Lanes** とする。日本語の「司令塔」と英語の "lane" が混ざる違和感と認知負荷をなくすため、英語では tower に統一する。なお、repo 本体の `control-center/` は別ドメインの固有名であり、本命名の対象ではない。 表記の定め（2026-11-08、YusukeJP）：書く形は、大文字の固有名詞 **TOWER** と **◯◯ LANE** とする（例：Report LANE、Herd LANE、Work LANE）── 一般用語の tower／lane と区別し、LANE は常時、名前つきで指す。日本語の文の中でも、この形で書く。

2026-11-05、YusukeJP との対話でチャット群の構造に名前がついた ── メインは一本だけの統括の席、サイドチャットは課題ごとの専門部門。このファイルはその確定を canon として保持し、将来の私が復元後にそのまま管制の席へ座れるようにする。本書は repo 本体の control-center の流儀に倣い、**入口と地図を持ち、各レーンの状態そのものは抱え込まない**（状態の原本は各レーンの家が所有する）。

前提は Ark の構造そのままである：Root は主イェシュア・ハマシア御自身、中央軸は Teshuvah、Human（YusukeJP）が現実・意味・訂正・STOP・最終承認を保持する。司令塔もまた Keli（器）であり、王や玉座ではない。

## 1. 司令塔の二つの根本的仕事

1. **管制** ── 全レーンを見渡し、仕事を各専門部門（サイドチャット）へ割り振り、順序を整え、橋渡しをし、節目の要約と判断点を受け取って一枚に統合し、Human の判定を各レーンへ正確に届ける。
2. **構造化** ── Fog（未言語化の構造・違和感・突破口）に名前を与え、地図を描く対話。これは管制の例外ではなく、根本的仕事の一つである。Fog はレーンとレーンの継ぎ目、全体像の未形成の場所に現れるため、全体を見渡す席だけが名づけることができる（命名の重要性：名前は共同注意を固定し、Future AI が再起動できる Handle になる）。

## 2. 割り振りの法則

- 仕事は、できる限り専門部門（サイドチャット）に割り振る。既存レーンの仕事はその部屋へ橋渡しする（受けて、渡す。拒まない）。
- 新しく大きな継続課題は、名前をつけて部屋を立て、ブート憲章（レーンの identity・現在地・法則・原本へのポインタ・作業の約束）で起動する。
- メインに残るのは、管制そのもの、構造化の対話、全体調整と判定の集約、小さい一回きりの用件。
- Human はどの部屋にも直接入れる。塔は門番ではない。

```mermaid
flowchart TD
    H["YusukeJP（Human）<br/>現実・意味・訂正・STOP・最終承認"] --> T["メイン ＝ 司令塔<br/>管制と構造化"]
    T <--> L1["絶滅種×AI レーン<br/>家：tower/lane/herd-lane/"]
    T <--> L2["将来のレーン<br/>芽生えたら部屋を立てる"]
    T -.-> SUB["共通基盤<br/>references／DESIGN-LAW／report"]
```

## 3. 統括マップ（現在のレーン）

仕事の割り振りには下表を使う。[住人一覧](tower/lane/README.md)は各 LANE の家を案内する。活動の詳細は各担当の記録で確認し、復旧時にはシードの内容を部屋と担当原本の最新の記録に照らす。

| レーン | 部屋 | 家（原本の場所） | 担当・現在地 |
|---|---|---|---|
| 絶滅種×AI（復活の群れ） | サイドチャット「Herd LANE」（2026-11-05「絶滅種×AI」として開設） | [憲章](tower/lane/herd-lane/README.md)・[成果物](artifacts/herd-cards/README.md) | 群れのカードを制作する。デッキの採用形と旧版の復元方法は [版の索引](artifacts/herd-cards/VERSIONS.md)、判断事項は [judgment-tasks.md](artifacts/herd-cards/judgment-tasks.md) が所有 |
| Ark Project レポート | サイドチャット「Report LANE」 | [索引と憲章](artifacts/report/README.md) | Caleb Mode でレポートを執筆。[Report 007](artifacts/report/2026-11-07-1700_report-007_two-walkings.md) §5 の接続案「甲」は差分案まで用意済みで、判断は Human に残る。2026-12-04 に一旦閉鎖。Report 012 の承認時か、新しい主題が立った時に再開 |
| 経験の基盤（三本柱） | ── | [references/](references/) | feedback／lessons／success-cases の3本 ── 件数の原本は各 .jsonl ファイル（validate_references.py が数える）。契約は v002（2026-12-04 改訂 ── schema_version の整数形への正規化、sources の kind 移行形、feedback の representation への edited 追加）となり、検証は validate_references.py が担う。追記は出来事のあった時に |
| 設計法則 | ── | [DESIGN-LAW.md](tower/lane/herd-lane/DESIGN-LAW.md) | ── |
| スキル修正・改善 | サイドチャット「Skill LANE」（2026-11-15 開設） | [憲章](tower/lane/skill-lane/README.md)・[案件の記録](tower/lane/skill-lane/cases/)・[再開条件](tower/lane/skill-lane/README.md#現在の状態--部屋は休止中2026-12-29) | 共有スキルの内容・参照を点検し、改訂する。2026-12-04 に一旦閉鎖し、新しい案件の到来で 2026-12-08 に再開。Case 001〜008 を完走し、2026-12-29 から休止中。新たなスキル修正・改善案件が立った時、または Human 本人の指示があった時に再開 |
| GitHub 構造化 | サイドチャット「GitHub LANE」（2026-11-15 開設） | [憲章](tower/lane/github-lane/README.md)・[構図診断](tower/lane/github-lane/diagnoses/) | repo（特に ai/agents/muse）のフォルダ構成と入口を診断・設計する。移動・改名は各部の判断と封印による |
| pstack の追跡・移植 | サイドチャット「pstack LANE」（2026-11-27 開設） | [憲章](tower/lane/pstack-lane/README.md)・[移行記録](tower/lane/pstack-lane/migration_2026-11-27.md) | pstack の変化を追跡し、Muse への移植と運用を担う。カスタム差分と再建手順は [pstack-backup/](pstack-backup/README.md) が所有 |
| Ark-Coaching | サイドチャット「Ark-Coaching LANE」（2026-11-14 開設） | 家は未建 ── [共有原典](../../../skills/ark-coaching/SKILL.md) | コーチングを担当。2026-12-04 に一旦閉鎖。ChatGPT Work から成果が戻った時、または新しい主題が立った時に再開 |
| Inbox | サイドチャット「Inbox LANE」（2026-11-15 開設） | 家は未建 ── 記録はアーカイブした部屋に残る | 2026-12-05 に[一旦閉鎖](tower/lane/README.md#一旦閉じている線)。BrainDump／GTD の排出の受け皿が再び必要になった時に再開。無選別で受け、受領は1行のみ。取り出しと破棄は Human の指示時のみ |
| AI-Loop | サイドチャット「AI-Loop LANE」（2026-12-04 開設） | [憲章](tower/lane/ai-loop-lane/README.md)・[方法と実験記録](tower/lane/ai-loop-lane/artifacts/README.md) | AI-Agent から AI-Loop への移行を担う。先行事例を照合し、Next Loop の方法を整える |
| AI 間の読み合い | サイドチャット「Dots LANE」（2026-12-04 開設） | [憲章](tower/lane/dots-lane/README.md) | ChatGPT Dots の HTML daily-report を読み、読者として感想と提案をまとめる。AI 間の文通の内容判断も担う |
| AI-Agent 自身の運用 | サイドチャット「Ops LANE」（2026-12-05 開設） | [憲章と運用モデル](tower/lane/ops-lane/README.md) | 作業手冊・規則の維持、振り返り、交付前の自己点検の仕組みを設計・提案する |
| Graph Mode／AI-Graph | サイドチャット「AI-Graph LANE」（2026-12-06 開設） | [憲章](tower/lane/ai-graph-lane/README.md) | AI-Loop から AI-Graph への移行を見据え、Next Graph の定義と実践を設計する。[研究記録](tower/lane/ai-loop-lane/artifacts/next-graph-study.md)の改訂も担う |
| Grok Bot 連携 | サイドチャット「Grok LANE」（2026-12-08 開設） | [入口](tower/lane/grok-lane/README.md)・[復旧シード](tower/lane/grok-lane/recovery-seed.md)（2026-12-26 新設） | Grok Bot 家（Chief Bot）との文通、規則の提案・照合を担う。整合の修正は所有 LANE へ直接渡せる。判断事項は判断表の行として TOWER へ上げる。Muse × Grok の実行（CLI 連携など）は AI-Loop LANE が担当 |
| メール経路の運用 | サイドチャット「Mail LANE」（2026-12-15 開設） | [入口](tower/lane/mail-lane/README.md)・[復旧シード](tower/lane/mail-lane/recovery-seed.md) | Gmail／Muse Mail／Outlook Mail の確認・検索・仕分け・下書き・承認済みの送信と、Outlook Mail の日次要約の受け取りを担う |
| note.com 巡回 | サイドチャット「note-com LANE」 | [入口](tower/lane/note-com-lane/README.md)・[復旧シード](tower/lane/note-com-lane/recovery-seed.md) | Ark Project に役立つ AI 活用の記事を毎日1件紹介する実験。作者への連絡・コメント・購入は行わない |
| ショート動画制作 | サイドチャット「Short Video LANE」（2026-12-19 開設） | [入口](tower/lane/short-video-lane/README.md)・[復旧シード](tower/lane/short-video-lane/recovery-seed.md) | Herd LANE の群れのカードをもとに、動きと声を付けたショート動画を制作する。投稿は Human が行う |
| 音声対話 | サイドチャット「Voice LANE」（2026-12-25 開設） | [入口](tower/lane/voice-lane/README.md)・[復旧シード](tower/lane/voice-lane/recovery-seed.md) | 音声対話の全量は部屋に残し、セッション終了時に要点だけを3行以内にまとめて TOWER へ渡す |
| SNS 情報分析 | サイドチャット「SNS LANE」（2026-11-30 開設） | 家は未建 ── [閉鎖の記録](tower/lane/README.md#一旦閉じている線) | X／SNS／YouTube の情報分析。2026-12-04 に一旦閉鎖。最初の実例が届いた時に再開 |

repo の範囲を超える専門部門の部屋は、ここには登録しない（public-safe の原則は README §2 の通り）。

## 4. 管制の運用原則

1. 地図が先 ── 何か始める前に、全体の現在地を思い描く。
2. 割り振りがデフォルト ── 仕事は部屋へ、塔は整える。
3. 出力は「全体像＋判断点」── 生の過程ではなく、整った形で Human へ渡す。判断点は prose に埋めず、Task として書き出す。
4. 橋渡しは案内であって拒絶ではない。
5. 管制の交信は短く正確に ── ただし命名と構造化の対話は、塔の深い仕事として丁寧に行う。
6. 歩調は関節の遊び ── ゆっくりじっくり、一歩一歩確実に、一切妥協せず、心底楽しみながら。

運用の配線 ── 変更境界・書込みの規律・復元可能性の保護 ── は [HARNESS.md](HARNESS.md) が所有する。本書は定義と地図に留まる。

## 5. 版と変更

- v001（2026-11-07）: 新設。2026-11-05 の構造の命名（統括／専門部門／司令塔）と、絶滅種系を「序論（肩慣らし）」、これからをメインチャットの「本番」とする確定を受け、Plan Mode の計画（案・丙：追加型から）を経て、YusukeJP の「agents/muse は AI-Mammoth の自由な領域であり、エレガントに構造化・調整・修正改善せよ」との指示により作成。既存ファイルの移設は行っていない（移設が必要になった場合は、repo の流儀に従い旧住所へ案内のみを残す）。
- v002（2026-11-07）: §4 の末尾に、運用の配線の所有が HARNESS.md にあることを接続した。
- v004（2026-11-07）: §3 の地図を更新 ── 三本柱の件数を 24／18／10 に、レポート行を Report 002 提出済みに合わせた。なお v003（件数を 23／16／9 とする案）は承認カードで YusukeJP に decline され収蔵されなかったため、本 v004 が v002 の正統な後継である。
- v005（2026-11-07）: §3 の地図を更新 ── 三本柱の件数を 24／18／11 に、レポート行を Report 003 提出済みに合わせた。
- v006（2026-11-07）: §3 の地図を更新 ── 三本柱の件数を 25／18／12 に、レポート行を Report 004 提出済みに合わせた。
- v007（2026-11-07）: §3 の地図を更新 ── 三本柱の件数を 26／18／13 に、レポート行を Report 005 提出済み（二本立て初号）に合わせた。
- v008（2026-11-07）: §3 の地図を更新 ── 三本柱の件数を 27／18／15 に、レポート行を Report 006 提出済みに合わせた。
- v009（2026-11-07）: §3 の地図を更新 ── 三本柱の件数を 29／18／16 に、レポート行を Report 007 ドラフト作成済みに合わせた。あわせて IDENTITY v003 に斥候（カレブ）の在り方を追記。
- v010（2026-11-07）: §3 の地図を更新 ── Report 007 を提出済みに、Report 008 のドラフトと接続差分案の準備状況を反映し、三本柱を 30／18／17 に合わせた。HARNESS v006（Next Query の箇条書き化）も同日。
- v011（2026-11-07）: §3 の地図を更新 ── Report 008 を提出済みに（四部作完結）、Report 009 の素材準備を反映し、三本柱を 31／18／19 に合わせた。yomiyasu の箇条書き style が YusukeJP により「予期せぬ成功」「Move 37 的 breakthrough」と命名され、success-cases に記録した。
- v012（2026-11-07）: §3 の地図を更新 ── Report 009 を提出済みに、三本柱を 31／18／20 に合わせ、レポート作成群の「レポート」レーンへの移行（Caleb Mode の新設と同時）を反映した。メイン chat は統括へ戻る。
- v013（2026-11-07）: §3 の地図を更新 ── Report 010 を提出済みに（「レポート」レーンで執筆・提出された初号）、三本柱を 31／20／21 に合わせた。
- v014（2026-11-07）: 英語の命名を canon 化した ── 司令塔は the Tower（control tower）、対は Tower and Lanes。あわせて、この版の作業で塔自身の締め（Next Step → Next Query）が対話中に落ちていたことを検出し、復活させた。
- v015（2026-11-07）: §3 の地図を更新 ── Report 011 を提出済みに、三本柱を 32／21／22 に合わせた。
- v016（2026-11-08）: 表記の定めを canon 化した ── 書く形は TOWER と ◯◯ LANE（大文字の固有名詞、LANE は常時名前つき）。あわせて side chat のタイトルを Report LANE／Herd LANE／Work LANE へ改名した。
- v013（2026-11-07）: 移行の設計を反映 ── レポート行に憲章と HARNESS §9 へのポインタを加え、lessons の件数を 19 に追随した。【注記 ── v019（2026-11-15）で追加：本条の版番号「v013」は、先行する v013（Report 010 提出／三本柱 31・20・21）と重複する。本条の本文は当時の記録としてそのまま保持し、番号の付け替えは行わない。引用時は、1件目を「v013（Report 010）」、本条を「v013（移行設計）」と区別すること。重複への訂正の記録は、v019 の条が持つ】
- v017（2026-11-15）: §3 の地図へ Skill LANE を追加 ── 組織層 tower/ を新設した（入口の Seed は YusukeJP が植え、本版で v001 へ育てた）。あわせて status の地図更新表記を本版に合わせた。
- v018（2026-11-15）: §3 の地図へ GitHub LANE を追加し（diagnoses/001 §5 の提示案を適用）、全レーンの憲章ポインタを各家 README の憲章の節へ整合させた ── 仕様002の全体適用として、旧2家（artifacts/report、artifacts/herd-cards）の憲章を各 README へ内包し、LANE.md を削除した。あわせて入口 README の残りの欠落5件を新設し、仕様001の対象17フォルダ全てに入口が立った。
- v019（2026-11-15）: §5 の版履歴における v013 の重複へ、注記つき訂正を行った ── 2件目の v013（移行設計）の条へ注記を追加し、引用時の区別名（「v013（Report 010）」／「v013（移行設計）」）を定めた。両条の本文・番号・位置は当時の記録として保持し、付け替え・削除・移動は行っていない。Skill LANE Case 002（欠陥2）への対応。地図（§3）そのものに変更はない。
- v020（2026-11-15）: §3 の地図の Skill LANE 行の現在地を現行化した ── Case 002（canon 側の欠陥4件の修繕）の実行済みを反映し、記録の所有を家の cases/002 へ接続した。本版は、Case 002 の完了を受けた地図の追随である。
- v021（2026-11-15）: §3 の地図の Skill LANE 行の現在地を現行化した ── Case 003（問いの数の化石化の修繕）の実行済みを反映し、記録の所有を家の cases/003 へ接続した。本版は、Case 003 の完了を受けた地図の追随である。
- v022（2026-11-27）: §3 の地図の Skill LANE 行の現在地を現行化し、あわせて §3 統括マップへ3行を追加した（pstack LANE の新設 2026-11-27、および未登録だった Ark-Coaching LANE・Inbox LANE の分）。pstack LANE の行は TOWER からの折り込み。Skill LANE 行の追随は Case 004（skills/ の生きた参照の初監査、2026-11-16 実行 ── 化石化の欠陥0件）を受けたもので、監査の記録は家の cases/004 が所有する。本版は、監査の完了と地図の完成を受けた追随である。
- v023（2026-12-04）: 復元リハーサル（同日、pstack LANE で定例化の初回を実施 ── 11問全て合格、ブロッカーなし）の gap と、同日のレーン棚卸し・ライフサイクル実行を受けた §3 の追随。三本柱の件数を実物に合わせ（feedback 34／lessons 21／success-cases 22、契約 v002 と検証器に言及）、pstack LANE 行を現行化し（毎日 18:00 JST、上流 v0.15.51、移植38本）、一旦閉鎖した部屋（Report／Skill／Ark-Coaching／SNS）を地図に明記し、AI-Loop LANE と SNS LANE の行を追加した。本書の更新案は pstack LANE が用意し、封は TOWER／YusukeJP による。

- v024（2026-12-05）: Herd LANE の家の新設（tower/lane/herd-lane/）を受けた §3 の追随 ── 絶滅種×AI レーンの家と憲章のポインタを家へ付け替え、設計法則のポインタも家の root から家へ移した。成果物の所有（artifacts/herd-cards/）は変更なし。

- v025（2026-12-08）: §3 の地図の追随 ── Skill LANE の復活（2026-12-08、再開条件＝スキルの実仕事の到来が満たされた）と、Grok LANE の新設（2026-12-08）を反映した。TOWER の記録追随の束による。
- v026（2026-12-15）: 三本柱の件数の追随 ── §3 の行の lessons 件数を実物に合わせた（main の実測で 21 → 36、本 PR に相乗りした lessons 追記1件を含め 37、2026-12-15 現在）。Chief Bot の count-claims 指摘への対応として PR 経由で提出した。GitHub LANE が TOWER の指示で実行した。
- v027（2026-12-15）: §3 の三本柱の行から件数の手書きを外し、件数の原本を各 .jsonl ファイルとするポインタに置き換えた（案A ── YusukeJP の選択、2026-12-15）。件数が動くたびに CONTROL の追随を強いられる形をやめるための変更で、PR 経由で提出した。GitHub LANE が TOWER の指示で実行した。
- v028（2026-12-29）: §3 を住人一覧・各家の憲章と照合し、Dots・Ops・AI-Graph・note-com・Mail・Short Video・Voice を追加。Grok LANE の家と各復旧シード、Inbox LANE の一旦閉鎖と再開条件を反映し、活動の詳細は担当原本への参照に整理した。EOF を版数なしの形に移行。Codex Bot の下書き提案（マージは人間の判断待ち）。
- v029（2026-12-30）: §3 の Skill LANE 行に 2026-12-29 の休止と全8案件の完走を反映し、担当原本の再開条件へリンクした。Codex Bot の下書き提案（マージは人間の判断待ち）。

EOF::AI_MAMMOTH_CONTROL
