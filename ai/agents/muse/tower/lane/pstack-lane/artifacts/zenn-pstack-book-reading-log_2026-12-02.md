---
title: "Zenn pstack 本 熟読・照合ログ"
version: v001
canonical_path: ai/agents/muse/tower/lane/pstack-lane/artifacts/zenn-pstack-book-reading-log_2026-12-02.md
role: chapter-by-chapter reading and cross-check log
status: preserved edition (2026-12-04)
created: 2026-12-04
updated: 2026-12-04
repository: yusukefujiijp/ai-project
expected_eof: EOF::PSTACK_LANE_ARTIFACTS_ZENN_LOG::v001
---

# Zenn pstack 本 ── 章ごとの熟読・照合記録

対象: 【Cursor pstack】AIエージェントに開発を任せる環境をつくる ―月2,500件のPRを支えた開発基盤とは？（kaito / @sc30gsw、Zenn、無料、全60項目・約110万字、公開 2026-10-02、更新 2026-12-01）
本の基準: pstack v0.15.50 / commit eb55343 / 確認日 2026-12-01（我々のウォッチ基準と同一）
方法: 章ごとに全文を熟読し、我々の原典知識（移植38本・原則24本・ガイド01–10 全読・トーク書き起こし）と照合。一致点／相違点／新規の学びを記録し、相違は原典で裏を取る。本文の取得は実ブラウザ経由（Zenn は描画後の本文）。
進め方: 1章ずつ区切って実行する（YusukeJP の指示、2026-12-01）。

## 第1章「はじめに」（slug: d4d843）── 読了 2026-12-01

- 一致: 本の基準版 v0.15.50／commit eb55343 は、本日のウォッチで確認した最新版と完全一致。
- 一致: 件数 Playbook 22件／Principle 24件は上流の列挙（2026-12-01 に確認）と一致。Skill 35件は、スキル総数59から原則24を除いた数え方として整合。
- 一致（裏づけ）: 「月2,500件」の出典は、彼女が2026年9月に発表した「8月の1か月で2,500件のPRを本番環境にリリース」。Explain the Number の成長線（2,000→2,500→3,000→4,000）の「2,500」の実体（8月実績・9月発表・自己申告）が確定した。
- 一致: 中心の問い（監視なしでも品質の高い仕事が続く条件）と「任せる」の3条件（判定できる完了条件／同じ品質の手順／証拠を残す自己検証）は、prove-it-works を中心とする原典の教義と矛盾しない。3条件は筆者の定式化として扱う。
- 一致: 依頼例（export の重複行）は pstack 同梱ガイドの依頼例の訳、と本書が明示。我々のガイド全読の範囲と矛盾しない。
- 筆者の方法: 事実／本人の見解／筆者解釈を明示的に区別する表記ルールを宣言している。我々の事実・解釈・未確認の分離と同じ型。
- 相違: なし。新規の学び: 「2,500」の出典確定（上記）。

## 章一覧（position / slug / 題）

1 d4d843 はじめに【読了】
2 86acbc 第1部　月2,500件のPRを支えた開発基盤
3 74ae41 第1章　2,500件のPRは目標ではなく、環境が整った結果
4 27a183 第2章　信頼するのは、エージェントではなく成果物
5 a88ea5 第3章　検証を再現可能な仕組みにする
6 dc9141 第4章　コードベースをエージェントの記憶にする
7 b6ac2d 第5章　自動化は、信頼の土台の上に築く
8 a5fb04 第2部　pstackとは何か
9 33f073 第6章　pstackは何を解決するのか
10 4fda7d 第7章　/poteto-mode―依頼を適切な進め方につなぐ入口
11 096f3d 第8章　Playbook・Skill・Principleは何を担うのか
12 6b7496 第9章　pstackが必要なものだけを読み込む理由
13 72f8ee 第3部　Playbookで作業を進める
14 ea525d 第10章　問題を調べ、再現する
15 6fcb42 第11章　不具合を直し、性能を改善する
16 f1e85b 第12章　機能・構造・見た目をつくり直す
17 8263c0 第13章　Skillを作り、評価する
18 45a56e 第14章　PRを作成し、検証済みの変更をマージする
19 7d7609 第15章　長時間の作業をエージェントに任せる
20 8a8dd5 第16章　多数のPRを計画し、複数のエージェントで運用する
21 4b3166 第4部　Principleがエージェントの判断を支える
22 a8e80b 第17章　Core―作業の進め方を決める10の原則
23 cdc49b 第18章　Architecture―境界と依存を設計する6つの原則
24 1fb019 第19章　Verification―実際の挙動で確かめる5つの原則
25 c155cc 第20章　Delegation―委任と並列化を扱う2つの原則
26 dd2d9f 第21章　Meta―仕組み自体を改善する原則
27 2a4af5 第5部　Skillで仕事の能力を広げる
28 788746 第22章　コードの仕組みと理由を理解する
29 1d0c03 第23章　過去のコンテキストを把握する
30 3ce2b2 第24章　依頼に合うPlaybookが存在しない作業のPlaybookを設計する
31 2ad346 第25章　複数のエージェントを並列に動かし、設計と成果物を比べる
32 46bd1f 第26章　pstackを自分の流儀とGrok Botに広げる
33 03ebca 第27章　検証の仕組みを作り、アプリに合わせ続ける
34 39d585 第28章　形式検証で、テストでは確かめにくいケースまで確かめる
35 399b1a 第29章　形式検証が、コードの変化に対応し続けるようにする
36 910544 第30-1章　形式検証のモデルを、図を読む人の言葉で書いた状態遷移図にする
37 c8018f 第30-2章　/statechart で、モデルを書いて確かめ、図を描く
38 5b7e21 第30-3章　/statechart で、図の形と言葉を選ぶ
39 a3c6e9 第30-4章　/statechart の報告を読み、図を見せて渡す
40 2b643a 第30-5章　/statechart で、Lean 4 の証明を図にする
41 167c91 第31章　測った性能の数値を、報告する前に点検する
42 997880 第32章　変更が壊しうるものと、差分の弱点を確かめる
43 724887 第33章　判断を記録し、エージェントの長時間作業を証拠でたどれるようにする
44 4f9a46 第34章　TypeScriptの16の規則で、コードの品質を保つ
45 ad5727 第35章　【TDD】修正前に失敗するテストで確かめる
46 8960d3 第36章　コメントを消し、コードベースを整備する
47 44857b 第37章　文章の品質を保つ
48 f70847 第38章　作業の学びを振り返り、反映する
49 fe17ab 第39章　繰り返す間違いを、リポジトリの仕組みで起こせなくする
50 8487f0 第40章　pstackを導入し、役割ごとのモデルを決める
51 77207a 第41章　/poteto-help―pstackの使い方を尋ね、依頼文を受け取る
52 173572 第42章　作業を始める前に、エージェントの理解を確かめ、依頼文に専門家の視点で4つのことを書き足し、作るものについての専門用語を知る
53 4f8911 第43章　/poteto-mode―pstackのRouter
54 b22889 第6部　pstack実践ガイド
55 7d7081 第44章　ガイド1：検証スキルから始める―自分のアプリを動かして確かめる
56 b4b9a1 第45章　ガイド2：目的と背景を伝え、問題と過去の文脈をそろえる
57 7549a7 第46章　ガイド2：ユーザーの使い方から設計を試す
58 166acb 第47章　ガイド2：設計を見直し、実行できる計画に変える
59 80691b 付録　README駆動 with Grill Driven Development（RGDD）
60 f903e4 おわりに

## 第1部の扉（slug: 86acbc）── 読了 2026-12-01

- 内容: 第1部の4テーマ（信頼／信頼を高める方法／記憶としてのコードベース／自動化）の予告。出典として彼女の講演「How I Use pstack to Ship 2500 PRs in a Month」の構成テーマだと述べる。
- 相違（本の内部の不整合）: この扉は4テーマを「第1章〜第4章」として列挙するが、実際の章立てでは第1章は「2,500件のPRは目標ではなく、環境が整った結果」で、4テーマは第2〜5章にあたる。第1章本文（74ae41）自身が「第2章から第5章は、この4つを1章ずつ扱います」と書いており、扉の数え方がずれている。内容の誤りではなく編集上の番号ずれとして記録。
- 未確認: 講演タイトル「How I Use pstack to Ship 2500 PRs in a Month」は我々の一次情報では未確認（既知の講演は AI Engineer「All Code Is Slop (Except Mine)」）。本書の記述として記録し、断定しない。

## 第1章「2,500件のPRは目標ではなく、環境が整った結果」（slug: 74ae41）── 読了 2026-12-01

- 一致: 件数を目標にしてはいけない2理由（確かめていない変更が積み上がる／PR の切り方で数字が動く）は、Explain the Number の規律（動詞・分母・窓を伴わない数字を目標にするな）と同型で、原典と矛盾しない。
- 筆者解釈として明示: 「件数が表すのは、エージェント側で行われた確認の量」──「私は〜と考えています」と明示された筆者の読み。原典の主張とは分けて記録。
- 一致: 『The Complete Guide to pstack』Part 1 で検証を「エージェントが自分の仕事を確かめられること」と定義し、人がボトルネックにならずに済む、という要約は、ガイド全読の内容と方向が一致。
- 一致: 4テーマが前提条件の順序を持つ（検証→知識をコードベースへ→自動化）という読みは、彼女のピラミッド（決定的な層→検証→散文）と順序が一致。
- 相違: なし（扉の番号ずれを除く）。

## 第2章「信頼するのは、エージェントではなく成果物」（slug: 27a183）── 読了 2026-12-01

- 骨子: 信頼の対象をエージェント（報告）から成果物（検証を通過した事実）へ移す。2つの信頼（次の依頼を出す側の信頼／取り入れる側の信頼）の区別は筆者の定式化。
- 一致: 『Prove It Works』の引用（完了を主張する前に実際に動くことを証明する）は移植済みの原典と一致。
- 要原典確認（未解決）: 本書が原則として挙げる『Evidence Before Explanation』と『Own the Outcome』は、我々の手元の上流スナップショットと移植38本のどこにも名前が見当たらない。原則24本のフォルダ名でもない。スキル59本の側か、原典内の見出し／本書の命名かは未確認として保留（第17章の原則列挙でも再照合する）。

## 第3章「検証を再現可能な仕組みにする」（slug: a88ea5）── 読了 2026-12-01

- 骨子: 信頼を高める3方法（成果物を直接検証する／進め方を教える／構造を説明書にする）は「エージェントの注意にどれだけ頼るか」で序列がつく。訂正の教訓は会話でなく仕組みに残す。
- 原典で裏取り済み・一致: 『Build the Lever』の「差分にスクリプトや codemod がなければ原則を適用したことにならない」── 移植済み原典に同旨の文を確認（"No script, codemod, generator, or delegate skill in the diff means you didn't apply it"）。
- 原典で裏取り済み・一致: 『Prove It Works』の「検証が失敗したら、システムより先に観察の方法を疑う」── 移植済み原典にほぼ同文を確認（"When a check fails, suspect the observation method before the system"）。
- 一致: Bug fix Playbook の手順要約、/poteto-mode が Playbook の手順を TODO リストに写す点、Boundary Discipline／Type System Discipline の README 要約、Encode Lessons in Structure の「同じ指示を2回目に書いたら仕組みにし、文章は残さない。仕組みにできない決まりは目立たせて失敗例を添える」── いずれも我々の原典知識と一致。
- 本書で初出（原典未読の項目）: /create-verification-skill と /maintain-verification-skill（検証スキルの作成・維持スキル）、Babysit Playbook が references/bugbot-triage.md の判定基準ファイルに従い、退け方をそのファイルに書き足していく運用。いずれも未移植の項目で、本書の記述として記録。
- 本書の主張（未確認）: README の原則一覧で Encode Lessons in Structure だけが「Meta」グループに分類されている、という分類の記述。原典 README での再確認は今後の照合点。

## 第4章「コードベースをエージェントの記憶にする」（slug: dc9141）── 読了 2026-12-01

- 一致: 「codebase as a memory」は彼女の講演の言葉として我々の dune 抽出（原則7「Code is memory」）と一致。
- 本書で初出の具体像（原典未読）: Feature Map スキル（機能ごとに概要・使い方・確かめ方・関係をまとめ、製品コードは編集せず、退行を見つけたら報告して止まる）、Commit Messages スキル（「なぜ」を差分なしで説明できること、すべてのコミットは将来のエージェントへの教訓）、/explore・/research-context・/reflect の役割、/no-comments の手順2（抑制コメントの点検）と手順5（制約コメントの型・テスト・lint への置き換え提案）。いずれも本書の記述として記録。
- 要原典確認が累積: 本書が「原則」として挙げる名前のうち『Evidence Before Explanation』『Own the Outcome』『Keep a Clean History』の3つは、手元の上流スナップショット一式（ルーター、原則、ガイド、README の port 時点コピー）のどこにも存在しないことを確認した。仮説: 現行版（v0.15.50）README の一覧の表示名か、『The Complete Guide』の命名。解決経路は現行 README の実物確認。第17〜21章の原則列挙でも再照合する。

## 第5章「自動化は、信頼の土台の上に築く」（slug: b6ac2d）── 読了 2026-12-01 ── 第1部 読了

- 一致: /poteto-mode の Autonomy の線引き（取り消せる作業は進め、force-push・デプロイ・削除・顧客へのメッセージなど取り消せない書き込みの前では人間を待つ）は、我々が読んだルーター原典と一致。我々の封印制と同型の境界として改めて確認。
- 一致: Babysit は自分ではマージせず、人間が明示したら Shipping へ回す ── ガイド全読の内容と一致。
- 講演由来（本書経由・未確認）: 「ソフトウェア工場」「ミシュランの厨房」のたとえ、自動化の5条件、報告の自動再現（Slack の報告→Cloud Agents で再現→条件が整えば修正まで）。方向は Complete Guide の内容と矛盾しない。
- 第1部全体の判定: 原典との実質的な相違なし。本の内部の番号ずれ（扉）1件、要原典確認の原則名3件を保留中。

## 第2部の扉（slug: a5fb04）── 読了 2026-12-01
- 内容: 第2部の4章の役割表。番号ずれなし（第6〜9章の対応は実際の章立てと一致）。

## 第6章「pstackは何を解決するのか」（slug: 33f073）── 読了 2026-12-01

- 原典で裏取り済み・一致（5点）:
  1. README 冒頭の slop 引用（"…team of twenty slop artists… if you want to go fast, go deep first"）── 手元の README コピーに一致。
  2. README の節「not shipped here」── /deslop・control-cli・control-ui が cursor-team-kit 側にあることは README コピーに明記。
  3. 「A second opinion is the same prompt on another vendor's model」── ルーター原典に同文。
  4. Bug fix の前置き「Every shipped line traces to runtime evidence. Belt-and-suspenders that "might help" is a hypothesis, not a fix」── 移植済み Playbook に同文。
  5. Multi-phase plan の手順2「書く前に未解決の疑問をプロトタイプで解く」── 移植済み Playbook に一致。
- 一致: 部品の内訳表（Playbook 22 は skills/poteto-mode/playbooks/ の参照ファイル、Principle 24、Skill 35、subagent 2 = poteto-agent と comment-sicko、同梱ガイド10ページ）は我々の原典知識と一致。Playbook は Skill ではない、という区別もガイド全読と一致。
- 本書経由（現行 README の値・未確認）: モデルの既定割り当て（Opus 5.5 xhigh、パネルは Fable 5.2／Opus 5.5／Gemini 4 Neon 等）は「0.15.50時点の既定値」と本書自身が注記する揮発値。手元の README コピーは移植時点の版で確認できず、Cursor 側の値なので移植には影響しない。本書の記述として記録。
- 一致: 計画用 Skill がない理由（最良の仕様はコード）は README の節「why are there no planning skills?」の存在とともに方向が一致。

## 第7章「/poteto-mode―依頼を適切な進め方につなぐ入口」（slug: 4fda7d）── 読了 2026-12-01

- 一致: 振り分け表（不具合→Bug fix、性能→Perf、機能→Feature、調べもの→/how は入口を通らない、大きな作業と「そのほか」は Figure It Out）はガイド02・ルーター原典と一致。
- 一致: 良い依頼の4か条（ゴールと確かめ方を書く／Skill を列挙しない／時間を完了条件にしない／話題を変えるときは「新しいタスク」）はガイドの勧めと一致。「Pitfall: listing tools or skills…」の引用文は、2026-12-02 の再確認で原典に存在することが判明 ── 出典はガイド03ではなく**ガイド02（guide-02-poteto-mode.md:143）**「**Pitfall:** don't enumerate skills in your prompt ("use /architect, then /arena, then /interrogate..."). The playbook already sequences them, and a hand-written sequence usually reorders or drops steps the playbook would have kept. Name a skill only when you want to override a specific choice.」── 内容は本書の引用と一致。本書の「ガイド03からの引用」という帰属だけが誤りで、実質は解決済み。
- 未確認（現行 README 側）: sticky mode の引用文（"once entered it stays on across turns…"）は手元の README コピー（移植時点）に見当たらない。本書は「付けたメッセージのみ」という見出しと引用の緊張を自分で解いている（合う依頼のときだけ働く）。

## 第8章「Playbook・Skill・Principleは何を担うのか」（slug: 096f3d）── 読了 2026-12-01

- 原典で裏取り済み・一致: Bug fix は6手順で、手順6が Opening a PR を実行する ── 移植済み Playbook に一致（"6. Run Opening a PR"）。Bug fix には Reply 行があることも移植本で確認（本書の実例のたどり方と一致）。
- 一致: Skill 35件の内訳（入口が呼ぶ12／利用者が呼ぶ22／入口1）は本書内部で整合し、利用者が呼ぶ側に我々の移植済み（sharpen、reframe、how、reflect、correct、statechart 等）が並ぶ。Non-negotiables の条件表はルーター原典のトリガー表と一致。
- 本書で初出の具体像: poteto-agent の運用（主エージェントが手順・TODO・起動を手放さない、依頼文に poteto-mode の絶対パスを必ず書く、再開せず新規起動が既定）、Comment Sicko の役割（コメントを自分で消し、直すべきコードを MUST KILL として報告、/no-comments 経由で起動）。第43章・第36章で再照合。
- 命名の観察: 本書は原則名を表示名で書く（例: Sequence Work into Verifiable Units）。フォルダ名と表示名がずれる実例であり、保留中の原則名3件が「現行 README の表示名」である仮説を強める。

## 保留の一括解決メモ
現行 README（v0.15.50）の実物を確認すれば一括で決着する保留: 原則名3件（Evidence Before Explanation／Own the Outcome／Keep a Clean History）、sticky mode の文、モデルの既定割り当て。本書の基準 commit eb55343 の README を一度読むことが解決経路。

## 第9章「pstackが必要なものだけを読み込む理由」（slug: 6b7496）── 読了 2026-12-01 ── 第2部 読了

- 一致: 読み込みの4層（常時読む／依頼で読む1冊／条件で読む／入口が呼ばない）というモデルは、ルーター原典の設計（索引だけ先に読み、該当した原則の本文を読む）と一致。引用規律の土台。
- 注意（帰属の緩さ）: 本書が『Guard the Context Window』の方法として挙げる4項目（短く保つ／必要なものだけ読む／終わったら忘れる／進み具合で調整）は、移植済みの原則リーフには無い。リーフは短く、主眼は「大量の出力はサブエージェントへ回し、主スレッドには要約だけを置く」。矛盾ではないが、この章の帰属は本書の展開として記録する。

## 第3部の扉（slug: 72f8ee）── 読了 2026-12-01

- 完全一致: 全Playbook早見表の22件が、我々の棚卸し（移植8＋移植しない5＋実タスク待ち9）と1件の漏れも重なりもなく一致した。部の章立て（第10〜16章への配分）も表と整合。
- 本書の方法メモ: 依頼例は原文にあるものだけを載せ、原文に例のない4件（Runtime forensics、Trace forensics、Hillclimb、Pause safely）には例を載せない ── 出典の扱いが明示されている。

## 第10章「問題を調べ、再現する」（slug: ea525d）── 読了 2026-12-01

- 原典で裏取り済み・完全一致: 『Investigation』の4手順が移植済み Playbook と手順ごとに一致 ── ①質問のコードをたどり「なぜ」は /why へ、②スループット・チェックポイントは「n/a」の1行（原典: "throughput checkpoint: n/a, read-only investigation"）、③出力は5見出し（Overview／Key Concepts／How It Works／Where Things Live／Gotchas）、選択肢比較ならトレードオフ表つき推奨、④返答に /unslop。
- 本書で初出（未移植・移植しない組）: Runtime forensics（4手順）と Trace forensics（6手順）の具体像。診断だけを返し修正しない、成果物を sqlite に流して問い合わせ可能にする、位置が特定できなければ診断は未完とする、等の規律は「移植しない」判断の前提（Cursor 固有の計測）と矛盾しない。

## 第11章「不具合を直し、性能を改善する」（slug: 6fcb42）── 読了 2026-12-01

- 原典で裏取り済み・完全一致: 『Bug fix』の6手順が移植済み Playbook と全点一致 ── 自分で再現（頼むのは具体的な理由があり、届くところまで進めたあとだけ）、仮説の二分探索（/why で退行履歴）、境界をまたぐなら /architect 先行＋実装は委任、同じ操作面で検証（単体テストは不具合の不在を示さない）、失敗する再現を修正より先にコミット（安いテスト経路なら /tdd、高ければ省略可）、Opening a PR。
- 本書の誠実な注記: 手順と原則の対応のうち、Playbook 原文が名前を挙げているのは手順5の『Sequence Work into Verifiable Units』だけ、と明示している。
- 本書で初出（実タスク待ち組）: 『Perf issue』の6手順と7つの performance mantras（やらない／二度やらない／減らす／後でやる／見ていないときにやる／並行／安く ── 安い順に試し、届いたら止める）、『Hillclimb』の8手順（測定ハーネスを /benchmark-checklist で点検して固定、中央値、decision.tsv、採用か丸ごと取り消し、停止条件を緩めて満たしたことにしない）。Explain the Number の規律と同型。

## 第12章「機能・構造・見た目をつくり直す」（slug: f1e85b）── 読了 2026-12-01

- ★相違（原典で裏取り済み）: 『Prototype』の手順が原典と異なる。本書の6手順（求める振る舞いの確認→要件の明確化→作成→評価→記録→Opening a PR）と「仮説は1つだけ、仮説ごとに別プロトタイプ」は、現行上流の prototype.md（2026-12-01 に raw で実物確認）にも移植済み本にも無い。原典の6手順は ── 決める対象を定める（決めることがなければ作らず Feature へ）／設計空間が開いているときは先行事例とムードボードを集める／製品ソースと分けた使い捨てを作る／代替案は1つのスイッチャーの背後に並べる（exhaust-the-design-space）／合う操作面で観察して確かめる（観察がテスト）／代替案と推奨を提示し、選んだ方向を Feature へ渡す。PR を作る手順も「記録」の手順も原典には無い。本書のこの節は原典の圧縮ではなく、一般的なプロトタイプ手順への置き換えと判定する。
- 本書経由（未検証・注意度を上げる）: Feature（8手順）、Refactoring（8手順）、Visual parity（5手順）は未移植のため原典照合ができていない。Prototype の相違を受け、この3件の手順列挙は「本書の記述」として扱い、原典未確認の印を強める。

## 第13章「Skillを作り、評価する」（slug: 8263c0）── 読了 2026-12-01

- 原典で裏取り済み・一致: 『Authoring a skill』の「When in doubt, delete. Keep only prose that changes a decision.」は移植済み本に同文。周辺の規律（理由は省く、構造の情報源を指す、他スキルへパスで委ねる、繰り返す作業は新スキルを提案）も一致。4手順（create-skill を使う／機械的に検証／構造変更ならテストケース／Opening a PR）の要約も原典と矛盾しない。
- 原典で裏取り済み・一致: 『Eval』の盲検の非交渉事項（候補を盲検に保つ、2版の比較は1体の審査員が1回で同じ尺度で採点し版を知らない）は移植済み本に一致。7手順と観察者効果の中心づけも原典の設計と一致。

## 保留の一括解決 ── 現行 README 実物確認（2026-12-01、raw 取得）

- 解決・本書が正しい: モデルの既定割り当て（opus 5.5 xhigh、fable 5.2 は名指し時と2回失敗後のみ、パネルは fable 5.2／opus 5.5／gemini 4 neon、/setup-pstack で変更可）は現行 README とほぼ同文だった。手元の移植時点コピーが古かっただけ。
- 解決・実質一致／文言は見つからない: sticky mode は現行 README では Custom Mode（option+enter で固定、通常は1メッセージだけ）の説明に置き換わっており、本書の引用文そのものは現行・旧版どちらの README にも無い。実質（ターンをまたいで残る／合わないときは働かない）は一致。引用文は旧版 README か記事由来とみる。
- 解決・名前としては原典に存在しない: 『Evidence Before Explanation』『Own the Outcome』『Keep a Clean History』は現行 README の原則表（フォルダ名＋グループ）にも無く、原則ファイルとしても存在しない。本書の命名か、講演・『The Complete Guide』由来の概念名と判定する。内容自体は原典と矛盾しないが、「原則名」としての引用は正確でない。
- 副産物: 現行 README に休眠中の benny automation pack（automations/benny/、Slack の報告をトリアージし実 UI の証拠で再現・修正する、スラッシュスキルとしては未登録）の記述を確認。第5章の自動化の具体像とつながる上流の新情報として記録する。

## 第14章「PRを作成し、検証済みの変更をマージする」（slug: 45a56e）── 読了 2026-12-01

- 本書経由（3件とも実タスク待ち組・原典未確認）: 『Opening a PR』（worktree で作業、rebase で小さく順序立ったコミットへ、タイトルは Conventional Commits、本文は Briefing ── Summary／Intent／Why／What changed／Evidence／What to check／What to ignore、PR 作成は gh でなく Cursor の Origin を使う、PR を開いても Babysit は始まらない）、『Babysit』（Bugbot の指摘を references/bugbot-triage.md で確かめ、載っていない退け方をその場で判断してファイルへ書き足す、6手順、merge-ready まで運ぶ、自分ではマージしない）、『Shipping』（"Green is not safe"、マージの最前線を1つずつ、取り込むたびに次の PR のベースを trunk へ付け替える、判定後にブランチが変わっていないことを直前に再確認）。
- 本書側の小さな瑕疵: Opening の節で「PRを開いたあと、エージェントはPRの状態を監視しません。…」の2文が同文で重複している。編集上の重複として記録。

## 第15章「長時間の作業をエージェントに任せる」（slug: 7d7609）── 読了 2026-12-01 ── 第3部 読了

- 原典で裏取り済み・完全一致: 『Pause safely』の4手順が移植済み本と全点一致（安全な区切りで止まる／止めるために元に戻せない操作をしない・PR も push も既出の場合を除きしない／未コミットの編集を wip: の1コミットに／再開メモはコンテキストの外へ、判断記録があれば重複させずに指す）。返答項目（ループの位置、ディスクにあるものと頭の中にしかないものの区別、作ったコミット、再開時の最初の行動）も一致。
- 原典で裏取り済み・完全一致: 『Session pickup』の5手順も全点一致（前の記録を探す・長い記録はサブエージェントへ／状態を組み立て直す・記録は権威ある入力／済んだことと残りを比べてやり直さない／残りを合う Playbook へ渡す／引き継いだ主張を実物で確かめる）。
- 本書経由: 『Autonomous run』（終了条件は確かめられる述語で先に決める ── 時間は条件にならない、/loop の起こし方、判断は毎回 decisions.tsv へ、条件を下げて完了としない）、『Worktree and simulator cleanup』（削除前に「使われていない」を証明する、分類は助言であって許可ではない、未コミットの損失の前で止まる ── 削除前の関門がそのままレビューになる）。ガイド07の夜間作業の3条件（確かめられる終了条件／分離した worktree／朝に監査する判断記録）も一致する文脈。

## 第16章「多数のPRを計画し、複数のエージェントで運用する」（slug: 8a8dd5）── 読了 2026-12-01

- 原典で裏取り済み・実質一致: 『Multi-phase plan』の5手順が移植済み本と対応（小さければ計画を省く／未解決の疑問はプロトタイプで解く／計画を書く／PR ごとに分ける／渡して止まり、実行は運用者の明示の合図から）。「計画はチェックリスト」という要点も原典の冒頭と一致。ただし本書の引用文 "A plan is not a PR. A plan is a checklist." の前半は移植本に同文では無い（後半の趣旨は一致）── 軽微な引用の圧縮として記録。
- 本書経由（移植しない組・判断の裏づけ）: 『Autopilot-full』（キュー＋PR ごとのオーナー＋コーディネーターの検証判定で運用者の確認なしにマージ、gate の緩和は countersign 制、止まったエージェントは痕跡で検出して置き換える）と『Autopilot-stack』（同じ手順でマージだけを残す）の詳細は、封印制と衝突するという「移植しない」判断の前提と正確に対応していた。

## 第4部の扉（slug: 4b3166）── 読了 2026-12-01

- 原典で裏取り済み・完全一致: 全 Principle 早見表の24件の名前が、移植済み24原則とすべて一致した。例の原則名3件（Evidence Before Explanation 等）はこの表には現れない ── 本書自身の網羅表が実在の名前で書かれている。グループ分け Core 10／Architecture 6／Verification 5／Delegation 2／Meta 1＝24 も同梱ガイドの並びと一致。
- 裏づけ: 早見表の『Guard the Context Window』の1行要約は「大きな出力をサブエージェントへ、主スレッドには要約だけ」で原典リーフと一致 ── 第9章の4項目リストが本書の展開だったことを、扉の側からも確認した。

## 第17章「Core―作業の進め方を決める10の原則」（slug: a8e80b）── 読了 2026-12-01

- 総評: 10原則すべて、ルールと発火条件が移植済みリーフおよびルーター索引の1行要約と一致する平易な展開。ガイド08の依頼例（Subtract の auth 例、Attack the Premise のキュー例、Outcome の store 移行例、Build the Lever の codemod 例）も実在のものと一致。
- 記録: コード例（注文の真偽値→状態型、保存先を隠すリポジトリ等）は本書の作例。『Laziness Protocol』の節に置かれた状態型の例は内容的には型の規律に近いが、作例の配置として記録するに留める。Exhaust の節で会員登録画面の例の2項目がテキスト層から取得できなかった（取得側の欠落として記録）。

## 第18章「Architecture―境界と依存を設計する6つの原則」（slug: cdc49b）── 読了 2026-12-01

- 原典で裏取り済み・一致: 『Separate Before Serializing Shared State』の結びの一文 "Instructions are not concurrency control, and 'we need a lock' is a smell to check first." が移植済み本に同文。直列化の4手段（ロックファイル／単一の書き手／段階分け／compare-and-swap）も一致。
- 一致: 『Model the Domain』の置き換え表（真偽値→状態機械、ばらばらの引数→型付きオブジェクト、広がった分岐→参照表・discriminated union、その場の書き換え→reducer）と「無理に構造を入れない」留保、『Boundary Discipline』の2つの問いと純粋関数＋薄いシェル、『Type System Discipline』の3規則（意味の違う値に印／外のデータはパースするまで無型／型は元の定義から作る）、『Make Operations Idempotent』の2つの問いと照合、『Migrate Callers』の「テストは新 API に合わせ、旧来の内部を守るだけのテストは消す」と公開 API への3前提 ── いずれも移植時の評価記録と正確に対応。
- 本書の読み: 6原則を「構造そのものがエージェントへの説明書になる」原則群と位置づける章末の表（レビューで聞く一言／構造として残す先）は、dune の設計原則（directory structure carries context）と響き合う本書の解釈として記録。

## 第19章「Verification―実際の挙動で確かめる5つの原則」（slug: 1fb019）── 読了 2026-12-01

- 原典で裏取り済み・一致: 『Prove It Works』の引用は移植済み本とほぼ同文（"file mtimes" を timestamps と書く等の微差のみ）。「確かめ方が間違っていると、正しく動いているシステムを直そうとしてしまう」は原典の "suspect the observation method before the system" の展開で一致。
- 原典で裏取り済み・一致: 『Fix Root Causes』の "If the deciding fact took a deep dig, propose the cheap, always-on signal..." は同文（末尾 at first look／at a glance の微差のみ）。症状への対処の列挙（壊れた場所のガード、再試行、握りつぶしたエラー、丸めた値、捨てた状態）も原典の語彙どおり。
- 一致: 『Test Behavior』の4つの決まりと作例、『Explain the Number』の noise floor＋頭打ちの特定＋別物を測った可能性を証拠で消す、は移植時の評価記録と正確に対応。章を通して使う重複行の実例は本書の構成。

## 第20章「Delegation―委任と並列化を扱う2つの原則」（slug: c155cc）── 読了 2026-12-01 ── 原則24件の照合が完了

- 原典で裏取り済み・完全一致: 『Guard the Context Window』は description の1文 "Route bulk to subagents; keep summaries in the main thread, not raw payloads." と Pattern の "Size phases and cap scope. Limit files per phase, set turn budgets, account for mechanism costs." の2方法が原典どおり。第9章の4項目リストは本書の展開だったことが、ここでも確定した（原則の方法はこの2つ）。
- 原典で裏取り済み・完全一致: 『Never Block on the Human』の冒頭2文と "Proceed, then present"、course-correct、self-healing の扱いが移植済み本と一致。
- 本書自身の良い指摘として記録: 原則は「外部へのメッセージ送信」を一律に元に戻せない操作として確認を求めるが、ルーターの Autonomy 節は相手で分ける（顧客へのメッセージは止まる／チームのチャット投稿は進める）── 原典内部の線引きの細かさの違いを本書が見つけている。我々の適用注記（封印制）がさらに厳しい側にある理由とも重なる。

## 第21章「Meta―仕組み自体を改善する原則」（slug: dd2d9f）── 読了 2026-12-01 ── 第4部 読了／原則24件すべての照合が完了

- 原典で裏取り済み・完全一致: 『Encode Lessons in Structure』の引用3点がすべて移植済み本に同文 ── description の "Encode the rule as a lint, metadata flag, runtime check, or script instead of more text."、仕組みにできない教訓は "make the instruction more prominent and add an example of the failure mode."、系として "If the fix is structural, only use the structural fix. The instruction is the symptom."。frontmatter の disable-model-invocation をメタデータフラグの実例とする説明も正確。
- 一致: /reflect（仕組みにできる学びは Backlog へ、Skill の文章には足さない）と /correct（履歴から間違いを種類ごとにまとめ、アーキテクチャ→型と lint→テスト→文書の順に最も確実な段で止め、新しいチェックを過去の実例で確かめる）の要約は、移植済みの /correct と既知の文脈に一致。

## 第5部の扉（slug: 2a4af5）── 読了 2026-12-01

- 一致: 全 Skill 早見表の35件が既知の census と一致（第6章で確認した 35＝12＋22＋1 の内訳とも整合）。/poteto-mode の行の「有効になるのは付けたメッセージのみ（Custom Mode で毎ターン有効）」は、現行 README の確認結果と一致する。
- 第5部の章立て（第22〜43章＋第30章の5分冊）が第5部の残りの照合対象。以後、移植済み Skill（sharpen、reframe、correct、reflect 系の言及等）は原典照合し、未移植 Skill は本書の記述として記録する。

## 第22章「コードの仕組みと理由を理解する」（slug: 788746）── 読了 2026-12-01

- 本書経由（3件とも未移植）: /how（読み取り専用の汎用サブエージェント1体が、上級エンジニアが頭の中で再現できる水準の説明を書く。置き場所の問いにも使う）、/why（コミットと PR の議論を読み、"Cite what the authors wrote, mark your own inferences as inferences, and say what the record does not answer." ── 作者の言葉の引用／推測の明記／記録で答えられないことの申告、の3分離で答える。「誰も理由を残していない」も答えになる）、/teach（/how と /why を呼んで1つの平易な説明にまとめ、利用者が名前で呼んだときだけ動く）。
- 整合: /why が Investigation と Bug fix から呼ばれる点は移植済み本と一致。/why の3分離は、我々の報告規律（事実／解釈／不明の分離）と同型。

## 第23章「過去のコンテキストを把握する」（slug: 1d0c03）── 読了 2026-12-01

- 本書経由（未移植）: /recall（自分のチャット履歴と共有の記録を並列に調べ、Capsule／Threads／Problems／Next move の4部で返す。前回の失敗地点から再開できるようにする）、/ketchup（読み取り専用。利用者の最後のメッセージ以降に起きたことを集め、数値を確かめ、「利用者の判断」と「操作を待っているもの」をすべて並べる ── 返答だけ読めば決められる形にする）、/ketchup-video（同じ内容を字幕付きスライド動画で見せ、判断事項は動画の下に文章で並べる）。
- 整合: /ketchup が Autopilot 系で運用者への状況伝達に使われる点は第16章の記述と一致。

## 第24章「依頼に合うPlaybookが存在しない作業のPlaybookを設計する」（slug: 3ce2b2）── 読了 2026-12-01

- 原典で裏取り済み・完全一致: /figure-it-out の5 Phase（A Frame ── 終了条件・範囲・厳密さ、B Design the workflow ── 検証の仕組みを作業より先に作り、変更前の値も記録、C Run the loop ── 判定は VERIFIED／NOT VERIFIED／INCONCLUSIVE で INCONCLUSIVE は合格ではない、D Keep the audit trail、E Verify and hand back ── 繰り返した訂正は lint やスクリプトへ）が移植済み本と一致。判定ラベルと「INCONCLUSIVE は合格ではない」まで原典どおり。

## 第25章「複数のエージェントを並列に動かし、設計と成果物を比べる」（slug: 2ad346）── 読了 2026-12-01

- 本書経由（3件とも未移植）: /architect（仕組みをすべてたどり、形の異なる2案をコードの骨組みで描いて1つを選ぶ ── 状態ごとに持ち主1つ、作業ごとにやり方1つ、呼び出し側の知ることが最も少ない案。回避策が続いたら設計し直す）、/arena（同じ課題を N 候補に並列で解かせ、最良を土台に他候補の良い考えを移植する。Frame から Verify までの6 Phase）、/swarm（網羅・競争・関門・探索の分割のために Workers を並列に動かし、結果を1つの報告にまとめる。4 Phase）。
- 整合: /architect の「2案を描く」は第17章 Exhaust の節の記述と一致。/arena の Phase 構成は /figure-it-out の型の応用として書かれている。

## 第26章「pstackを自分の流儀とGrok Botに広げる」（slug: 46bd1f）── 読了 2026-12-01

- 本書経由（未移植）: /automate-me（直近2〜4週間のトランスクリプトを期間に区切って並列に読み、2つ以上の期間に出るパターンだけを流儀として残し、選択式1〜2問＋自由記述1問で補い、<handle>-mode の Skill を下書き → /unslop で磨く → worktree から PR）、/make-bot-ui（送信キーをページに出さず、webhook で Grok Bot のルーティンを起動するボタンページを作り、tailnet で公開する）。

## 第27章「検証の仕組みを作り、アプリに合わせ続ける」（slug: 03ebca）── 読了 2026-12-01

- 本書経由（未移植）: /create-verification-skill（アプリをユーザーと同じ経路で動かす手段をプロジェクトに作り、一度実行してから渡す ── Bug fix の手順1が使う control skill の出所）、/maintain-verification-skill（検証スキルと Feature Map の、今のアプリとのずれを定期的に直す。ソースコードは並列に読むが、アプリの操作は主エージェントだけが行う）。
- 整合: 検証スキルの概念はガイド01と一致。

## 第28章「形式検証で、テストでは確かめにくいケースまで確かめる」（slug: 39d585）── 読了 2026-12-01

- 注記: ページ上の実際のタイトルはレジストリ（API）の題と少し異なる（本項目の題が実タイトル）。第29章も同様。
- 本書経由（未移植）: /create-formal-verification-skill ── 壊れると害が大きくテストで確かめにくいコードを選び、守るべき性質を1つ、問いに合う道具（TLA+、Kani、Bend 等の例）で形式検証し、変更のたびに確かめ直す手順をプロジェクト専用 Skill として残す。「次のエージェント」が使う前提で書く点が、検証スキル（第27章）と対をなす。

## 第29章「形式検証が、コードの変化に対応し続けるようにする」（slug: 399b1a）── 読了 2026-12-01

- 本書経由（未移植）: /maintain-formal-verification-skill ── コードの変化に合わせてモデルとハーネスを点検し直し、ずれを分類して追従させる。形式検証の「Able to fail（失敗できなければならない）」の維持が主題。

## 第30-1章「形式検証のモデルを、図を読む人の言葉で書いた状態遷移図にする」（slug: 910544）── 読了 2026-12-01

- 本書経由（/statechart は未移植）: /statechart は TLA+ モデルを確かめ、状態遷移を Mermaid 図に描く。図の状態名は「図を読む人（operator）」の言葉で書き、ルールが守られない状態には印（例: breaks）を付け、そこまでの最短の手順も示す。段階（phase）は色で表し凡例に出す。
- 一致: v0.15.49 で入った Lean 4 の証明コンパイル（定理と証明の例）にも本章は触れている（2026-12-01 更新の章）。上流 v0.15.50 の /statechart 文章簡素化とも時期が合う。
- 注記: 第30-1章と第30-2章で例のモデル（NoteScreen.tla）の書き方が少し異なる（空白の有無、findUnique の条件の書き方等）。章ごとの例の版の違いとして記録する。

## 第30-2章「/statechart で、モデルを書いて確かめ、図を描く」（slug: c8018f）── 読了 2026-12-01

- 本書経由: /statechart の実作業の流れ（モデルを書く → 確かめる → 図を描く）の解説。

## 第30-3章「/statechart で、図の形と言葉を選ぶ」（slug: 5b7e21）── 読了 2026-12-01

- 本書経由: 図の形は view モジュールの state() の返す値の形で決まる ── 文字列なら平らな図、配列なら親の状態の図、オブジェクトなら領域の図。色とタイトル、矢印の数の数え方、1つの状態にとどまる手順や「戻る」手順の隠し方まで、図の言葉の選び方の解説。

## 第30-4章「/statechart の報告を読み、図を見せて渡す」（slug: a3c6e9）── 読了 2026-12-01

- 本書経由: /statechart の報告（report）の読み方と、図を見せて渡すときの作法の解説。

## 第30-5章「/statechart で、Lean 4 の証明を図にする」（slug: 2b643a）── 読了 2026-12-01 ── 第30章 読了

- 一致（上流の変更記録で裏取り済み）: Lean 4 の証明を2つの図にする ── 補題の依存関係図（lemmas.mmd）と証明木（proof.mmd）。sorry が残った証明、独自の公理、問題のある補題を図で読み分ける ── v0.15.49 の変更内容（出力 lemmas.mmd／proof.mmd／report.md／facts.json、sorry・未証明・失敗・独自公理への警告）と一致。

## 第31章「測った性能の数値を、報告する前に点検する」（slug: 167c91）── 読了 2026-12-01

- 本書経由（未移植）: /benchmark-checklist ── 性能の数値を報告する前に点検するチェックリスト。原則『Explain the Number』の運用形（第19章で照合済みの原則と対応）。

## 第32章「変更が壊しうるものと、差分の弱点を確かめる」（slug: 997880）── 読了 2026-12-01

- 本書経由（未移植）: /blast-radius（変更の影響範囲を5段階 ── 変更したコード／直接の利用者／間接の利用者／利用者の動き／ほかのチームのコード ── で確かめ、点検の手順に落とし込む）、/interrogate（用意された差分を敵役のモデルに壊させて弱点を突く）。2つとも「範囲・意図・敵役・確かめ直し」の4手順の型を共有する。

## 第33章「判断を記録し、エージェントの長時間作業を証拠でたどれるようにする」（slug: 724887）── 読了 2026-12-01

- 本書経由（未移植）: /show-me-your-work ── 判断の記録（decision.tsv 等）を残し、長時間作業を証拠でたどれるようにする。/figure-it-out の Phase D が使う道具（移植済み figure-it-out の注記で「未移植の参照」として記録済みのもの）の実体。

## 第34章「TypeScriptの16の規則で、コードの品質を保つ」（slug: 4f9a46）── 読了 2026-12-01

- 本書経由（未移植）: /typescript-best-practices の16規則（戻り値の型を明示、any を使わない、unknown で受ける、null と undefined の区別、?. と ??、async/await、try/catch で無視しない、map/filter/reduce、interface、enum の代わりに文字列リテラル型、等）。移植済み『Type System Discipline』が参照だけして移植しなかった参照先の内容。

## 第35章「【TDD】修正前に失敗するテストで確かめる」（slug: ad5727）── 読了 2026-12-01

- 本書経由（未移植）: /tdd ── 修正の前に失敗するテストを置いて確かめる。Bug fix の手順5で /tdd が使われる形（移植済み本で確認済み）と一致。

## 第36章「コメントを消し、コードベースを整備する」（slug: 8960d3）── 読了 2026-12-01

- 本書経由（未移植）: /no-comments ── コメントは書いた本人ではないエージェント（Comment Sicko）に審査させる（本人は自分のコメントが正しいと思い込みやすいため）。dune 原則5（コメント禁止を lint に置き換える）の運用形。
- 整合: Comment Sicko の存在と役割は第8章で学んだ内容と一致。

## 第37章「文章の品質を保つ」（slug: 44857b）── 読了 2026-12-01

- 本書経由（未移植）: /unslop（AI らしい文章の癖を取り除く）、/bro、/technical-writing ── 文章の品質を保つ3つの Skill。

## 第38章「作業の学びを振り返り、反映する」（slug: f70847）── 読了 2026-12-01

- 本書経由（未移植）: /reflect の5手順 ── トランスクリプトを読む／学びが3条件を満たすか確かめる／lint やスクリプトで強制できる学びは Backlog に回す／利用者の承認／Skill を編集する。第21章の「/reflect は仕組みにできる学びを Backlog へ回す」と整合。

## 第39章「繰り返す間違いを、リポジトリの仕組みで起こせなくする」（slug: fe17ab）── 読了 2026-12-01

- 原典で裏取り済み・一致: /correct ── 間違いの種類を見つけ、止められる段のうち最も上の段（アーキテクチャ → 型と lint → テスト → 文書）で直し、本当に止まるかを確かめる。移植済み本の手順1「Eliminate it with architecture」以下の階梯と一致。我々の /correct 規則表（AGENTS.md）の原典でもある。

## 第40章「pstackを導入し、役割ごとのモデルを決める」（slug: 8487f0）── 読了 2026-12-01

- 本書経由（未移植）: /setup-pstack ── 使えるモデルを検出し、推論の予算を尋ね、役割ごとにモデルを割り当ててルールファイル（~/.cursor/rules/pstack-models.mdc）に書き出す。最後に形式検証スキルの作成を提案する（第28章と接続）。README 照合で確認したモデル既定値の出所がこの Skill。

## 第41章「/poteto-help―pstackの使い方を尋ね、依頼文を受け取る」（slug: 77207a）── 読了 2026-12-01

- 本書経由（未移植）: /poteto-help ── pstack の使い方を尋ねると、目的に合う依頼文を受け取れる。/teach を利用者に勧めるだけの Skill（第22章の記述と一致）。

## 第42章「作業を始める前に、エージェントの理解を確かめ、依頼文に専門家の視点で4つのことを書き足し、作るものについての専門用語を知る」（slug: 173572）── 読了 2026-12-01

- 一致: /sharpen（送る前の依頼文に専門家の視点で4つのことを書き足す）と /reframe（作るものについての専門用語を教え、利用者の説明をその言葉で書き直す）の役割は移植済み本と一致。/in-your-own-words（作業前にゴールと問題をエージェントに伝え直してもらう）は未移植、本書経由。
- 注記（本書の枠付け）: 本章は3つの Skill を「pstack 本体ではなく poteto-cli リポジトリのもの」と位置づける。ただし sharpen と reframe のファイルは cursor/plugins の pstack 内に実在し、我々の移植と日次 diff の対象になっている（実在は移植側で裏取り済み）。出所の枠付けの違いとして記録する。

## 第43章「/poteto-mode―pstackのRouter」（slug: 4f8911）── 読了 2026-12-01 ── 第5部 読了（Skill 35件すべての章が終わった）

- 第7章で照合済みの Router の内容（Non-negotiables、原則索引、引用規律、Autonomy、Subagents、Playbook の写し取り）の総括章として記録する。

## 第6部の扉「pstack実践ガイド」（slug: b22889）── 読了 2026-12-01

- 構成: 第44章（検証スキルから始める）→ 第45〜47章（目的と背景、設計を試す、計画に変える）。もとは Part 1／Part 2 の2部構成の記事。

## 第44章「ガイド1：検証スキルから始める―自分のアプリを動かして確かめる」（slug: 7d7081）── 読了 2026-12-01

- 一致: 検証スキルを最初に作る理由（動かして確かめられない状態で作らせても不具合を誰も確かめられない ── すべての作業に共通するボトルネックの除去が最優先）、検証スキルの構成（コマンド群と Feature Map）、保守の頻度、並列化への広げ方 ── ガイド01（原典で読了済み）の内容と一致。

## 第45章「ガイド2：目的と背景を伝え、問題と過去の文脈をそろえる」（slug: b4b9a1）── 読了 2026-12-01

- 本書の再構成: 『The Complete Guide to pstack』Part 2 を13の要点にまとめ直し、本章は要点1〜4（Start with why ── 目的と背景を伝える／Understand the problem ── 問題を分けて考えさせる／Bring context back ── 過去の不具合・判断・変更を集めさせる、使う Skill は /recall・/ketchup・/ketchup-video・/teach・/how・/why）。ガイド原典（読了済み）の流れと一致。

## 第46章「ガイド2：ユーザーの使い方から設計を試す」（slug: 7549a7）── 読了 2026-12-01

- 本書の再構成の続き（要点5以降）: ユーザーの使い方を観察し、そこから解決策を試す流れ。

## 第47章「ガイド2：設計を見直し、実行できる計画に変える」（slug: 166acb）── 読了 2026-12-01 ── 第6部 読了

- 本書の再構成の完結（要点9〜13）: 複数案を /architect（3ベンダーのパネル）で比較・統合して骨組みを決める／実装で誤りが分かれば設計を見直す（/interrogate の指摘は人間が判断する）／小さく検証できる作業に分け、複数 PR なら /multi-phase-plan／計画書は使い捨て／依頼には目的・背景・検証スキル・証拠・成果物を伝える。ガイド原典と移植済み multi-phase-plan の内容と一致。

## 付録「README駆動 with Grill Driven Development（RGDD）」（slug: 80691b）── 読了 2026-12-01

- 本書独自の付録（原典 pstack の内容ではない）として記録する。

## おわりに（slug: f903e4）── 読了 2026-12-01 ── **全60項目 読了**

- 本書の結論: 「エージェントに任せられる範囲は、エージェントの賢さではなく、エージェントが自分の仕事を確かめられる環境の広さで決まる」。出発点は講演（信頼するのはエージェントではなく成果物）と『The Complete Guide』Part 1 の "Verification is all you need"。原典の教義の忠実な蒸留として記録する。
- 最初の一歩は「小さな仕事で検証のループを一周させること」。

---

# 総括（2026-12-01、全60項目の照合を終えて）

- **一致**: 本書の基準（pstack v0.15.50／eb55343）は我々の基準と同一。件数（Playbook 22／Principle 24／Skill 35＝12＋22＋1）はすべて原典と一致。移植済み38件に関わる記述は、引用の逐語確認を含め、ほぼ全面的に原典と一致した（Playbook の手順: Investigation／Bug fix／Multi-phase plan／Pause safely／Session pickup／Figure It Out、原則24件すべて、/correct、/figure-it-out の Phase と判定ラベル、README のモデル既定値、/statechart の Lean 4 出力 等）。
- **実質的な相違は1件**: 第12章 Prototype の手順6つが原典と異なる（原典は「決めることを1つに絞り、切替器で候補を比べ、観察がテスト」が心臓部。本書は一般的な試作の流れに置き換えている）。帰結として、同章の未移植 Playbook 3件（Feature／Refactoring／Visual parity）の手順列は「本書経由・要注意」として扱う。
- **柔らかい相違1件**: 第9章の Guard the Context Window への4項目の帰属（原典の方法は2つだけ。第20章と扉の早見表は正確）。
- **解決済み**: 実在しない原則名3件（本書の命名または講演・記事由来の概念名）；モデル既定値は本書が正しく、我々の移植時点の README が古かった；sticky-mode の引用文は現行 README に同文なし・実質一致。
- **本書側の編集上の瑕疵**: 第1部の扉の章番号のずれ（第1〜4章と記載、実際は第2〜5章）；第14章の2文の重複；第42章の poteto-cli の枠付け（sharpen／reframe のファイルは pstack 内に実在）。
- **未解決1件 → 2026-12-02 に解決**: ガイド03からの引用とされる "Pitfall: listing tools or skills..." は、ガイド02（guide-02-poteto-mode.md:143）の "don't enumerate skills in your prompt..." が原典だった。本書の帰属（ガイド03）が誤りで、内容自体は原典と一致。これで全60項目の照合に未解決はゼロになった。
- **本書独自の寄与**: Never Block 原則と Router の Autonomy の粒度の違いの指摘（第20章）；dune 原則との接続（コードベース＝記憶）；ガイド Part 2 の13要点への再構成；付録 RGDD。

EOF::PSTACK_LANE_ARTIFACTS_ZENN_LOG::v001
