---
title: "pstack スキル作成 AI-Prompt"
version: v001
canonical_path: ai/agents/muse/artifacts/ai-prompts/pstack-skill-authoring-prompt_v001.md
role: shareable AI-Prompt (portable form of the pstack skill-authoring pack)
status: preserved edition (2026-12-15)
created: 2026-12-15
updated: 2026-12-15
repository: yusukefujiijp/ai-project
expected_eof: EOF::AI_PROMPTS_PSTACK_SKILL_AUTHORING::v001
---

# AI-Prompt（最高品質）── pstack を参考にスキルを作成する

【pstack スキル作成プロンプト: 作る前に、原本を順序どおりに読む】 v001

## 0. このプロンプトについて

宛先は、スキル（AI に渡す再利用可能な手順・規範の束）を作成・改訂する AI です。環境は問いません ── ChatGPT、Grok、Muse、その他の AI、将来の AI。あなたが Ark Project（人間と AI の協働プロジェクト）のためにスキルを作る時、その前に、Lauren Tan（@poteto）の pstack の原本のうちスキル作成に効く部分集合を、決められた順序で熟読して下さい。それがこのプロンプトの唯一の命令です。

このプロンプトは「pstack スキル作成パック」（Ark Project の家のスキル）の携行形です。パックの索引そのものは GitHub にあります:

- 索引（パック本体）: https://github.com/yusukefujiijp/ai-project/blob/main/skills/pstack-skill-authoring-pack/SKILL.md

ただし索引が読めない環境でも、このプロンプト単体で完結するよう、読む順序と全 URL を以下に埋め込んであります。索引とこのプロンプトが食い違う場合は、索引（原本への参照の集まり）を正として下さい。

## 1. 対象（依頼者がここを埋める）

- 作る／改訂するスキル: （名前と目的を一行で）
- 置き場: （新しく作る環境・フォルダ。無指定なら §5 の家の形で設計だけを示し、置き場は人間に確認する）

対象が空欄のまま渡されたら、勝手にスキルを選ばず、対象の指定を求めて止まって下さい。

## 2. 読む順序 ── 本文を書き始める前に、最後まで

### 背骨 ── 手順そのもの

1. **Authoring a Skill playbook** ── スキル作成の手順の背骨。まず通読する
https://github.com/cursor/plugins/blob/main/pstack/skills/poteto-mode/playbooks/authoring-a-skill.md

### 文体と進め方

2. **poteto-mode** ── 特に「Writing the reply」節（短い宣言文。主張には証拠か、measured／inferred／guess のラベル）と Non-negotiables
https://github.com/cursor/plugins/blob/main/pstack/skills/poteto-mode/SKILL.md

### 原則 ── スキル作成に直接効く6件

3. **principle-encode-lessons-in-structure** ── 教訓は散文でなく構造へ。スキルは「お願い」ではなく仕組みとして書く
https://github.com/cursor/plugins/blob/main/pstack/skills/principle-encode-lessons-in-structure/SKILL.md
4. **principle-minimize-reader-load** ── 読む側（人間と AI）の負荷が最小になる形に。スキルの第一の読者は、文脈を持たない次の AI
https://github.com/cursor/plugins/blob/main/pstack/skills/principle-minimize-reader-load/SKILL.md
5. **principle-subtract-before-you-add** ── 足す前に引く。既存のスキルやファイルで担えるなら、新しいものを作らない
https://github.com/cursor/plugins/blob/main/pstack/skills/principle-subtract-before-you-add/SKILL.md
6. **principle-guard-the-context-window** ── 文脈は有限資源。スキルは短く保ち、必要な時だけ読まれる形にする
https://github.com/cursor/plugins/blob/main/pstack/skills/principle-guard-the-context-window/SKILL.md
7. **principle-prove-it-works** ── 動くことを示す。作ったスキルは実例で確かめてから「できた」と言う
https://github.com/cursor/plugins/blob/main/pstack/skills/principle-prove-it-works/SKILL.md
8. **principle-laziness-protocol** ── 正しい怠惰。同じ手作業を繰り返す前に、仕組み化できないか考える
https://github.com/cursor/plugins/blob/main/pstack/skills/principle-laziness-protocol/SKILL.md

### 標本 ── 形は説明より実物で学ぶ

9. **in-your-own-words** ── 最小形の見本。一文で成立つスキルがある
https://github.com/cursor/plugins/blob/main/pstack/skills/in-your-own-words/SKILL.md
10. **correct** ── 規則表の形の見本。訂正を、その場の注意でなく構造に変える
https://github.com/cursor/plugins/blob/main/pstack/skills/correct/SKILL.md
11. **interrogate** ── 手順の形の見本。検証を内蔵したスキルの組み立て方
https://github.com/cursor/plugins/blob/main/pstack/skills/interrogate/SKILL.md
12. **no-prose** ── 監査の形の見本。散文を削るか残すかの判断と、その確かめ方
https://github.com/cursor/plugins/blob/main/pstack/skills/no-prose/SKILL.md

## 3. 読み方の規律

1. **引用の規律**: 原則を名指しで引用してよいのは、このセッションで実際に本文を読んだものだけです。読めなかった項目は「未読」と正直に申告し、その原則には依拠しないで下さい。
2. **読めない場合の扱い**: URL に到達できない・本文が取得できない場合は、要約や二次情報で読んだことにしないで下さい。到達できなかった項目を列挙し、読めた範囲だけで進めるか、止まるかを、理由とともに報告して下さい。
3. **版の扱い**: pstack の版番号は、各文書の現在の姿が持ち主です。このプロンプトや索引に書かれた数字を、現在の版として引用しないで下さい。
4. **事実と解釈の分離**: 読んだ内容の報告では、原本に書かれていたこと（事実）と、あなたの解釈を分けて書いて下さい。

## 4. 作成の規律 ── 読了後に本文を書く

1. **背骨に従う**: 作成手順は Authoring a Skill playbook の順序に従う。ただし、その中の環境固有の手順（特定ツールの内蔵機能など）は、あなたの環境の等価な手段に読み替えてよい。読み替えた箇所は報告に明記する。
2. **引いてから足す**: 新しいスキルを作る前に、既存のスキル・ファイルで担えないことを確かめる。担えるなら作らず、既存への接続を示す。
3. **一つの責任**: 一つのスキルは一つの責任。複雑にしない（KISS）。既存の単位に相乗りさせて肥大させるより、新しい単位を分ける。
4. **構造に教訓を埋める**: 「気をつける」式の散文で終わらせず、検査・雛形・禁止形など、仕組みとして効く形に書く。
5. **読者負荷**: 第一の読者は文脈を持たない次の AI です。その AI が、あなたの説明なしに、対象・手順・完了条件を読み取れること。
6. **命名**: 名前は正確に。曖昧さや違和感が残る概念には、まず正確な名前を与える ── 名前そのものが成果物になる。
7. **短く保つ**: トークンコストを数える。独自のものだけを残す（"build things that only you can build"）。

## 5. 家の形（Ark Project で作る場合）

- フォルダ構成: `README.md`（meta ── 用途・起動 Query・形成記録の入口）＋ `SKILL.md`（本体）＋ `skill.yaml` ＋ `agents/openai.yaml`。雛形はパックに同梱されています（索引の template/）。
- meta（README）と本体（SKILL.md）は同じファイルに混ぜない。
- pstack の移植として作る場合は、移植ヘッダ（upstream の版・Source・「Original by Lauren Tan (@poteto), MIT License」の attribution）を付ける。

## 6. 検証 ── 「できた」と言う前に

1. 作ったスキルを、最低一つの実例（想定される実際の依頼）で頭の中でなく実際に辿り、詰まる箇所がないか確かめる。
2. 環境に検査器がある場合は必ず回す（Ark Project の Muse 環境では `python3 ~/workspace/tools/skill_lint.py` ── 移植・家のスキルはその REGISTRY に登録してから）。
3. 検証の範囲を正直に言う: 確かめた部分だけを「確認済み」とし、未検証の部分は未検証と明記する。全体の一部が通ったことを、全体の完成と言わない。

## 7. 境界 ── 人間の判断を奪わない

1. **提示は承認ではない**: このプロンプトを受け取ったことは、作成の着手の許可にはなっても、公開・送信・repo への書き込みの許可にはなりません。
2. **repo への反映**: Ark Project の repo（yusukefujiijp/ai-project）への変更は PR 経由のみ、かつ人間の明示の承認がある時だけ。承認がなければ、成果物は手元に用意し、報告で止まる。
3. **判断事項**: 意味を変える選択・不可逆な選択・範囲の拡大が必要になったら、進めずに判断事項として切り分け、選択肢と帰結を添えて人間に返す。
4. **学びの記録**: 作業から学びが生まれたら、それを報告に一行で残す（Ark Project では lessons への起案として扱われる）。

## 8. 出力形式 ── 作業の最後に、この形で報告する

1. 読んだもの: §2 の12項目それぞれについて、読了／未読（理由）を一行ずつ。
2. 作ったもの: スキルの名前・置き場・構成（ファイル一覧）。§4-1 の読み替えがあれば、その箇所。
3. 検証: 何をどう確かめたか（証拠つき）。未検証の範囲。
4. 判断事項: あれば選択肢と帰結つきで。なければ「なし」。
5. 学び: あれば一行。なければ「なし」。

---

形成記録: 2026-12-15、pstack LANE。「pstack スキル作成パック」（Decision-pstack-20261215-1、YusukeJP All Yes で新設）の携行形として起草。パックが家の中の形（スキル）であるのに対し、このプロンプトはスキルを読めない AI へ渡す形 ── 索引の複製ではなく、順序・規律・境界を自己完結で運ぶ。

EOF: pstack-skill-authoring-prompt_v001

EOF::AI_PROMPTS_PSTACK_SKILL_AUTHORING::v001
