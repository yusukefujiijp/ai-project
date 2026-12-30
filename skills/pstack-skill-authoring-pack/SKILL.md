---
name: pstack-skill-authoring-pack
description: "スキル作成・改訂の前に読む pstack 原本の索引。Authoring a Skill playbook、poteto-mode の書き方、principle 6件、標本4件、圧縮とコストの最新層を、順序と理由つきで指す。原本は複製しない。"
---

# pstack スキル作成パック

> Muse オリジナルの家のスキル（pstack の移植ではない）。2026-12-15、Decision-pstack-20261215-1（YusukeJP All Yes、pstack LANE）で新設。
> 役割: スキルを作る・改訂する前に読むべき pstack の原本を、読む順序と理由つきで一括して指す索引。原本のコピーは持たない ── 固定は自家製に、参照は原本へ。
> 原本は Lauren Tan (@poteto) の pstack（MIT License）。版は各移植のヘッダが所有する ── この索引は版の数字を持たない。

## いつ使うか

新しいスキルを作る時、既存スキルを改訂する時、他の AI にスキル作成を頼む前の準備として。下の順序で原本を読み終えてから、本文を書き始める。

## 読む順序

`~/` で始まるパスは Muse での参照先。共有版では、各項目の原本 URL から同じ順に読む。

### 背骨 ── 手順そのもの

1. **Authoring a Skill playbook** ── スキル作成の手順の背骨。まずこれを通読する
   - ローカル: `~/workspace/custom-skills/pstack_playbook_authoring_a_skill/SKILL.md`
   - 原本: https://github.com/cursor/plugins/blob/main/pstack/skills/poteto-mode/playbooks/authoring-a-skill.md
   - Muse での読み替え（移植ヘッダに明記済み）: 手順1の create-skill は Cursor 内蔵機能 ── Muse ではこのパック同梱の `template/` を使う。手順4の「Opening a PR」playbook は未移植 ── repo への反映は家の規律（PR 経由）に従う

### 文体と進め方

2. **poteto-mode** ── 特に「Writing the reply」節（短い宣言文、主張には証拠かラベル）と Non-negotiables。スキルの本文の書き方と、作業の進め方の物差し
   - ローカル: `~/workspace/custom-skills/pstack_poteto_mode/SKILL.md`
   - 原本: https://github.com/cursor/plugins/blob/main/pstack/skills/poteto-mode/SKILL.md
   - repo の鏡: `ai/agents/muse/pstack-backup/poteto-mode.md`

### 原則 ── スキル作成に直接効く6件

3. **principle-encode-lessons-in-structure** ── 教訓は散文でなく構造へ。スキルは「お願い」ではなく、仕組みとして書く
   - ローカル: `~/workspace/custom-skills/pstack_principle_encode_lessons_in_structure/SKILL.md`
   - 原本: https://github.com/cursor/plugins/blob/main/pstack/skills/principle-encode-lessons-in-structure/SKILL.md
4. **principle-minimize-reader-load** ── 読む側（人間と AI）の負荷が最小になる形に。スキルの第一の読者は、文脈を持たない次の AI
   - ローカル: `~/workspace/custom-skills/pstack_principle_minimize_reader_load/SKILL.md`
   - 原本: https://github.com/cursor/plugins/blob/main/pstack/skills/principle-minimize-reader-load/SKILL.md
5. **principle-subtract-before-you-add** ── 足す前に引く。既存のスキルやファイルで担えるなら、新しいものを作らない
   - ローカル: `~/workspace/custom-skills/pstack_principle_subtract_before_you_add/SKILL.md`
   - 原本: https://github.com/cursor/plugins/blob/main/pstack/skills/principle-subtract-before-you-add/SKILL.md
6. **principle-guard-the-context-window** ── 文脈は有限資源。スキルは短く保ち、必要な時だけ読まれる形（progressive disclosure）にする
   - ローカル: `~/workspace/custom-skills/pstack_principle_guard_the_context_window/SKILL.md`
   - 原本: https://github.com/cursor/plugins/blob/main/pstack/skills/principle-guard-the-context-window/SKILL.md
7. **principle-prove-it-works** ── 動くことを示す。作ったスキルは実例で確かめてから「できた」と言う
   - ローカル: `~/workspace/custom-skills/pstack_principle_prove_it_works/SKILL.md`
   - 原本: https://github.com/cursor/plugins/blob/main/pstack/skills/principle-prove-it-works/SKILL.md
8. **principle-laziness-protocol** ── 正しい怠惰。同じ手作業を繰り返す前に、仕組み化できないか考える
   - ローカル: `~/workspace/custom-skills/pstack_principle_laziness_protocol/SKILL.md`
   - 原本: https://github.com/cursor/plugins/blob/main/pstack/skills/principle-laziness-protocol/SKILL.md

### 標本 ── 形は説明より実物で学ぶ

9. **in-your-own-words** ── 最小形の見本（315バイト）。一文で成立つスキルがある
   - ローカル: `~/workspace/custom-skills/pstack_in_your_own_words/SKILL.md`
   - 原本: https://github.com/cursor/plugins/blob/main/pstack/skills/in-your-own-words/SKILL.md
10. **correct** ── 規則表の形の見本。訂正を、その場の注意でなく構造に変える
    - ローカル: `~/workspace/custom-skills/pstack_correct/SKILL.md`
    - 原本: https://github.com/cursor/plugins/blob/main/pstack/skills/correct/SKILL.md
11. **interrogate** ── 手順の形の見本。検証を内蔵したスキルの組み立て方
    - ローカル: `~/workspace/custom-skills/pstack_interrogate/SKILL.md`
    - 原本: https://github.com/cursor/plugins/blob/main/pstack/skills/interrogate/SKILL.md
12. **no-prose** ── 監査の形の見本。散文を削るか残すかの判断と、その確かめ方
    - ローカル: `~/workspace/custom-skills/pstack_no_prose/SKILL.md`
    - 原本: https://github.com/cursor/plugins/blob/main/pstack/skills/no-prose/SKILL.md

### 最新の物差し ── 圧縮とコスト（固定文でなく一次情報で確かめる）

この層だけは文章を固定しない。スキルを短く保つ圧力は彼女の現在の発信そのものだから、作る時点の最新の言説を一次情報で確認する:

- 日次ウォッチの記録: `~/workspace/goals/lauren-tan-poteto-pstack-daily-watch/hidden_files/state.md`（直近の run）
- 人物ファイル: `~/memory/people/lauren-tan.md`
- 2026-12-15 時点の物差し（時点を明記して置く）: スキルは短く保ち、トークンコストを数え、独自のものだけを残す ── "build things that only you can build"（2026-12-13）

## 家の形 ── この家でスキルを作る時の決まり

- フォルダ構成: `README.md`（meta ── 用途・起動 Query・形成記録の入口）＋ `SKILL.md`（本体）＋ `skill.yaml` ＋ `agents/openai.yaml`。雛形はこのパックの `template/` に同梱
- pstack の移植スキルを作る場合は、移植ヘッダ（upstream の版・Source・attribution）を付ける

### 検証の進め方

作成・改訂後は、使える検査器を実行し、検査対象外の項目は手作業で補う。検査器がなければ構造全体を手作業で確認する。

- **構造** ── `SKILL.md` 冒頭の `name` がフォルダ名・起動 Query の呼出し名と一致するか、`description` に用途が書かれているか、必要なファイルとリンク先が存在するかを確かめる。この repo の `skills/` では、ルートから `python3 tools/check_skill_structure.py` を実行すると、一覧への掲載、名前の一致、README の有無を検査できる。
- **実例** ── 想定される依頼を少なくとも一つ選び、実際にスキルの手順をたどって、期待した結果が得られるか確かめる。
- **Muse での追加検査** ── `skill_lint.py` が使える場合、移植・家のスキルはまず `REGISTRY` を確認する。未登録なら今回の権限に登録が含まれる場合だけ登録し、登録済みの状態で `python3 ~/workspace/tools/skill_lint.py` を実行する。
- **報告** ── 確認方法と結果を示し、実施できなかった項目は理由とともに未検証と明記する。Muse の検査器や登録権限がなくても構造と実例の確認は進め、Muse での登録状況や移植の完全性まで確認済みとしない。

### 学びと repo への反映

- 学びがあれば、報告に一行で起案する。[Skills lessons](../README.md#skills-lessons) などで担当原本を特定し、今回の保存権限と公開範囲を確認できた場合だけ反映する。Muse の lessons への追記や PR への同梱を前提にしない。
- repo への反映は人間が明示的に承認した範囲で PR 経由とし、main へ直接書かない。

## 呼びかけ文（定型）

スキル作成の前に、pstack スキル作成パックを熟読して下さい。
