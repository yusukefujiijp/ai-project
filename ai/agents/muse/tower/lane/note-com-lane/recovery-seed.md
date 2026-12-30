---
title: "note-com-lane/recovery-seed.md ── note-com LANE 復旧シード"
version: "v002"
canonical_path: "ai/agents/muse/tower/lane/note-com-lane/recovery-seed.md"
role: "Recovery seed of the note-com LANE: everything a reset AI needs to resume the daily note.com patrol — boot procedure, selection criteria and introduction format in full"
status: "active / created 2026-12-19 with the house, by YusukeJP's ignition after a Plan Mode design pass"
created: "2026-12-19"
updated: "2026-12-30"
repository: "yusukefujiijp/ai-project"
expected_eof: "EOF::AI_MAMMOTH_NOTE_COM_LANE_RECOVERY_SEED"
---

# recovery-seed ── note-com LANE 復旧シード

## これは何か

AI 側には「Reset忘却問題」がある ── いつのまにか記憶・記録がリセットされて、そこまでの記憶・記録が失われてしまう問題である。本書はその備えであり、リセットした AI が本書だけ読めば note-com LANE の巡回を再開できるように書かれている。家の入口（メタ）は [README.md](README.md) が担い、本書は仕事の本体を担う。

使う時の規律（pstack-backup の復旧シードと同じ）：本書は時点の記録である。復旧時は、原本 ── 巡回ジョブの現在の定義と、紹介済み台帳 ── と照合してから使うこと。本書と原本が食い違えば、原本が新しい。

## 再起動の手順

1. 本書を読む（自分が note-com LANE であり、何をするレーンかを復元する）。
2. 部屋は note-com LANE（side chat）。紹介はその部屋に届ける。
3. 巡回ジョブ `note-daily-ai-article` の現在の定義を読む（毎日 13:00 Asia/Tokyo、owner は goal `note-ai-1`）。定義が本書と食い違えば定義が新しい ── その時は本書の更新を TOWER への報告に含める。
4. 紹介済み台帳 `~/workspace/goals/note-ai-1/hidden_files/introduced.md` を読む（過去に紹介した記事は二度選ばない）。
5. 下の「選定基準」と「紹介の形式」で、その日の巡回を行う。

## 仕事の定義

毎日 13:00 JST に note.com を巡回し、AI 活用に関する記事を1つ選び、note-com LANE の部屋に紹介する。日本語の記事を基本とする。仕事は紹介のみ ── 作者への連絡、コメント、購入はしない。判断事項が生じたら、記事紹介とは分けて TOWER（メイン chat）へ上げる。

姿勢（YusukeJP、2026-12-16）：「できる限り積極的に行きましょう！つまり、もし仮に失敗しても失敗はBottleneck検出そのものです！積極的に実行して下さい！」

## 選定基準（全文 ── 2026-12-16 に YusukeJP と確定した二段の基準）

主軸は「Ark Project に役立つこと」。次の軸のどれかに、持って帰れる実践・知見・視点がある記事を選ぶ。

- AIエージェント／Loop／複数AIの協働の実践と工夫
- 検証・検査・品質を構造で担保する試み
- 人間とAIの役割分担、判断の置き場の設計
- 言語化・命名・記録の仕方（Future AI への引き継ぎを含む）
- 小さく確実に進める運用、集中と判断を守る仕組み
- 絶滅種×AI のような、現実に根ざした大きな仮説の立て方

下限は「建設的であること」。批判的な記事でも、実践・発見・作れるものの提示があれば選んでよい（失敗や Bottleneck の正直な記録は歓迎する）。感情の発散だけの記事（炎上・告発・悲観論のみ）は外す。「ポジティブ」は曖昧なため主軸から外した（2026-12-16）。

幅：週に一度くらいは、軸から少し外れた「隣の畑」の記事も選んでよい（同質化を防ぐため）。紹介では、どの軸に当たるかを示す。

## 紹介の形式（全文）

1. [yomiyasu-switch](../../../../../../skills/yomiyasu-switch/SKILL.md) §4・§5 に従い、今回の紹介文で必要な工程をすべて完了した場合だけ、冒頭に「📖yomiyasu: ON」を1行で示す。表示行を含む最終稿も検査・照合する。継続ONの指定だけでは表示しない。ON指定中に原本の取得や検査などが未完了なら、表示を付けず、未確認の範囲と確認に必要な最小限の手順を伝える。
2. 記事のタイトルとリンク（note の実物の URL）
3. 持って帰る1点 ── 記事から持ち帰る最も大事な実践・知見・視点を、タイトルとリンクの直後に1行だけで示す（この1行だけ読めば用が足りる形にする。2026-12-19 に YusukeJP の指示で追加。理由：紹介対象の note 記事は AI 特有の文章で長くなりがちなため、核を先に1行で渡す ── 人間の編集とは、前提を信頼して、落とす責任を引き受けることである）
4. なぜ Ark Project に役立つか ── 上の軸のどれに当たるかを示し、記事の内容に即して2〜3行で具体的に
5. 一言の感想（温度のある読み）

記事の内容を丸ごと転載しない（要約とリンクで足りる）。ふさわしい記事が見つからなかった日は、無理に選ばず「今日は見当たらなかった」と1行で報告する。

## 命名の記録

- 2026-12-16：note LANE として開始。
- 2026-12-19：YusukeJP の決定で note-com LANE へ改名。理由は2つ ── (1) note だけでは YusukeJP 自身のノートと区別がつかない。(2) ドット入りの表記（note.com）は、チャットで毎回自動リンク化され、GitHub のフォルダ・ファイル構成でも拡張子と紛れる。ドットをハイフンに置いた形が、リンク化も拡張子混同も起きない。

## 読み返しの節目

- レーンの起動時（リセット・新規セッションで文脈が無い時）は、本書を最初に読む。
- 選定基準・紹介形式・命名が変わったら、その変更と同じ作業の中で本書を更新し、読み戻して照合する。
- 巡回ジョブの定義を変えたら、本書と食い違いが無いか照合する。

## 来歴

- v001（2026-12-19）：新設。家の新設（README v001）と対。設計は Plan Mode で検証し、YusukeJP の点火で実行した。README＝メタ／復旧シード＝本体の分離は YusukeJP の発案（2026-12-19）で、モデルはスキルの型（README＝メタ、SKILL.md＝本体）と、モデルケースである pstack の家の形。

- v002（2026-12-30）：Codex Bot の下書き提案（マージは人間の判断待ち）。紹介ごとに必要な工程を完了した場合だけ冒頭に ON を表示し、未完了時の伝え方を明記した。EOF を版数なしに移した。

EOF::AI_MAMMOTH_NOTE_COM_LANE_RECOVERY_SEED
