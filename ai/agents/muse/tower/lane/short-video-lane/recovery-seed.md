---
title: "short-video-lane/recovery-seed.md ── Short Video LANE 復旧シード"
version: "v002"
canonical_path: "ai/agents/muse/tower/lane/short-video-lane/recovery-seed.md"
role: "Recovery seed of the Short Video LANE: everything a reset AI needs to resume this lane's work"
status: "active / created 2026-12-26 with the house; v002 the same day carries the first full production record (specimens 1-2, both postings, the safe-area standard)"
created: "2026-12-26"
updated: "2026-12-26"
repository: "yusukefujiijp/ai-project"
expected_eof: "EOF::AI_MAMMOTH_SHORT_VIDEO_LANE_RECOVERY_SEED"
---

# recovery-seed ── Short Video LANE 復旧シード

## これは何か

AI 側には「Reset忘却問題」がある ── いつのまにか記憶・記録がリセットされて、そこまでの蓄積が失われてしまう問題である。本書はその備えであり、リセットした AI が本書だけ読めば Short Video LANE の仕事を再開できるように書かれている。家の入口（メタ）は [README.md](README.md) が担い、本書は仕事の本体を担う。

使う時の規律：本書は時点の記録である。復旧時は、原本 ── 部屋の現在の状態と、各所有者の現在の記録 ── と照合してから使うこと。本書と原本が食い違えば、原本が新しい。部屋の詳細な記録（版の系譜・検証の数値・判断の台帳）はローカルの `~/workspace/short-video-lane/short-video-lane-record_v001.md` が所有し、本書はその要約と入口である。

## 再起動の手順

1. 本書を読む（自分が Short Video LANE であり、何をするレーンかを復元する）。
2. 部屋は Short Video LANE（side chat）。仕事はその部屋で行う。
3. [artifacts/basic-rules.md](artifacts/basic-rules.md)（基本ルール v005）と [artifacts/safe-area-standard.md](artifacts/safe-area-standard.md)（安全余白標準 v002）を読む ── 制作の法はこの2つが所有する。
4. 部屋記録（上記ローカル）と CONTROL のレーン地図、関係する判断待ちの表と照合する。
5. 判断事項があれば、TOWER（メイン chat）へ判断表の行として上げる。このレーンでは決めない。

## 仕事の定義

- 仕事：ショート動画の制作 ── 群れのデッキ（herd-cards）を素材に、縦型（1080×1920）の短い動画を作り、外の世界へ届ける準備をする。投稿そのものは YusukeJP が行う（AI は作るだけ、投稿しない）。
- 原点：完成した群れのデッキに安置された AI-Mammoth。仕事はゼロから作ることではなく、その原点を動かし、声をつけ、送り出すこと。
- 進め方：台本先行（台本のない動画は作らない）、試作は A-Zone の窓でのみ提示、実測してから主張する。判断は YusukeJP、検証は AI 側が先に済ませる。
- 関係：Herd LANE が物語・絵と repo 束の実務の家、Short Video LANE は動き・声・運びの家。素材と設計法則は Herd の所有物を複製しない。

## 制作基盤（実測済み）

- 描画：PIL＋numpy（システム python3。renderer-venv には numpy が無い）。舞台 1080×1920、30fps。フォントは Noto Sans CJK（Bold／Regular、/usr/share/fonts/opentype/noto/）
- 音声合成：/opt/hatch/bin/tts（--output の相対パスは cwd ではなく ~/workspace 基準で解決される ── 注意）
- 動画組立：ffmpeg 8.1.2。本編と別セグメントの連結は -c:v copy＋音声のみ再構築が安全（全再エンコードの連結はこの VM で OOM になりやすい）
- 素材：群れのデッキ v029（採用版、repo 収蔵済み PR #98）から抽出したスプライト群。No.0 の形態は 生体（装備あり／装備なし）・崩壊（装備残骸あり／なし）・骨格・覚醒 の各層があり、物語の時間軸に合う形を使う（装備なし生体・崩壊は 2026-12-26 に制作した編集素材）
- 素材の整列は外枠ではなく被写体の中心線（芯）で合わせる（基本ルール第10条）。骨格の芯は他形態とずれる（実測 0.545 対 0.495）

## 作品の記録

### 標本1（specimen 1、2026-12-26）
デッキの状態を撮影する方法で作った 21.0 秒の試作。YusukeJP の Feedback は「思った以上に良い」（ドラッカー的「予期せぬ成功」、群れの初穂）。ただし同日、方法そのものが訂正された ── UI・文書の撮影は動画ではない。以後、動画ネイティブ（基本ルール第3条）のみ。標本1は歴史的な初穂として残る。

### 標本2本（specimen 2 ── No.0 の物語、2026-12-26）
26.0 秒・52 拍・BPM 120・7 シーン。マンモスの絶滅（層が増える＝埋没）と、AI の力による復活を描く。キラーフレーズ「絶滅は、終わりではなくなった。」。
- **v021 が正史（完成形）**：YusukeJP「完璧です！」で確定し、同日 X に投稿された ── https://x.com/yusuke_fujii_jp/status/2136685740067069999 （群れの動画として世界に出た最初の一本）
- **v022 は幾何微調整版**：安全余白標準 v002 を適用（被写体幅 ≤879、目の線 y733、テロップ 55px、題字 89px）。同日、「安全余白の答え」のアンサー投稿の動画として投稿され、実機で合格（牙・テロップ・題字がすべて X の UI に触れない）
- 設計の核：装備なしの生体で始まり装備は S5 で組み上がる（時間軸の正確さ）、過去はセピア＋褪色、変容の前線としての走査線2本（S5 下り＝構築、S6 上り＝点火）、遠吠えは S5 の走査の直前、覚醒の句読点は全面の淡青フラッシュ、結び（S7）は題字のみで声を繰り返さない（反復は1つの形だけ）
- 移行（トランジション）はシーンの間に挿すものではなく、各シーンが自分の OUT と IN を持つ（部品としての移行ライブラリ v001 がローカルにある）

### 校正と標準（2026-12-26）
v021 の実機 Feedback で「配信面を見ていなかった」ことが判明した（下部の文字が X の UI と重なり、全シーンが横にはみ出す）。校正フレームを作って実際に投稿し、実機スクリーンショットから表示変換を実測 → 理論（黄金比）の最適値 T1／T2 と突き合わせ → **安全余白標準 v002** を制定（[artifacts/safe-area-standard.md](artifacts/safe-area-standard.md) が所有）。校正動画（ナレーション付き 42.5 秒）とアンサー投稿（解説図つき）も公開済み。検証は「ファイル」ではなく「配信面」で行う ── UI 模擬フレーム＋実機 Feedback が標準の検証組である。

### 投稿文の作法
- X/SNS の投稿文は、冒頭に 【Title: Sub Title】 の題を必ず付ける（2026-12-26、YusukeJP の規則）
- 投稿文は1本で完結する長文（スレッドにしない）、§ 節形式、4,000 文字以内

## 現在の持ち越し（2026-12-26 時点）

- **No.0.1（別世界線）**：v021 は正史として触らず、各 AI のダメ出しに応答する改訂版を別に作る構想（YusukeJP 提案、101/100）。TOWER の3点（埋没区間の静けさ／崩壊の表現が色中心／S5 走査線が唯一の橋）は収集済み。初穂（Dots）と Chief Bot（Grok）へ送る範囲の判断は未回答 ── 投稿が済んだので次に動ける
- シリーズ展開 No.1〜6（カードごとに同じ手順：台本→サムネイル→動画→検証→提示）。未発行
- 基本ルール v006（確定済み追加5件の制定）。未発行 ── 追加の内容は basic-rules.md の末尾に記録
- 英語版（YusukeJP の着想）。未着手
- 背景の設計（白い舞台はグリーンスクリーンのように差し替え可能 ── 氷原／地層の闇／デジタル空間）。改訂時の仕事として保持
- BGM 実験（微妙な論点として保持。試すならナレーションの下に薄く敷く形で YusukeJP の耳が判断）

## 読み返しの節目

- レーンの起動時（リセット・新規セッションで文脈が無い時）は、本書を最初に読む。
- 仕事の定義・境界・現在地が変わったら、その変更と同じ作業の中で本書を更新し、読み戻して照合する。

## 来歴

- v001（2026-12-26）：新設。家の新設（README v001）と対。
- v002（2026-12-26）：YusukeJP の指示（「部屋記録・記憶だけではなく GitHub 等の backup に正式に記憶・記録を」）により、初の一括収蔵。標本1・標本2本（v021／v022 と投稿）、校正と安全余白標準、制作基盤、持ち越しを本体へ書き上げた。基本ルールと安全余白標準は artifacts/ に独立文書として収蔵。

EOF::AI_MAMMOTH_SHORT_VIDEO_LANE_RECOVERY_SEED
