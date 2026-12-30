# pstack スキル作成パック ── README（meta）

入口はこのファイル、本体は [SKILL.md](SKILL.md)。この README は用途・起動 Query・形成記録の入口だけを持ち、本体の索引とは役割を分ける。

## 用途

Ark Project の AI 側がスキルを新規作成・改訂する前に、pstack（Lauren Tan @poteto）の原本のうちスキル作成に効く部分集合を、順序と理由つきで一括して読むための索引スキル。原本のコピーは持たず、既存の移植と上流を指す。

## 起動 Query

- 共有版は [SKILL.md](SKILL.md) の `name` と同じハイフン表記で、`$pstack-skill-authoring-pack` と呼び出します。
- Muse ローカル版の保存先は `~/workspace/custom-skills/pstack_skill_authoring_pack/SKILL.md` です。共有版の利用にこの配置は不要です。
- Muse の検査器がなくても、[検証の進め方](SKILL.md#検証の進め方)に沿って構造を確認し、実例を試せます。学びはまず報告に一行で起案し、保存先と権限を確認してから反映します。

短い形（家の定型）:

```text
スキル作成の前に、pstack スキル作成パック（$pstack-skill-authoring-pack）を熟読して下さい。
直接利用できない場合は、次の共有原本を開き、SKILL.md を全文読んで適用して下さい。
https://github.com/yusukefujiijp/ai-project/blob/main/skills/pstack-skill-authoring-pack/SKILL.md
必須の原本は索引の順に読んで下さい。表示切れは未読箇所から補い、取得できなければ不足箇所と影響、再開に必要な資料を示して下さい。
```

対象を指定する形:

```text
対象スキル: （作るスキルの名前と目的をここに）
作成前に $pstack-skill-authoring-pack を使って下さい。直接利用できない場合は、次の共有原本を開き、SKILL.md を全文読んで適用して下さい。
https://github.com/yusukefujiijp/ai-project/blob/main/skills/pstack-skill-authoring-pack/SKILL.md
必須の原本は索引の順に読み、各原本が指定する文書の識別情報・適用条件・末尾（EOF）を確認して下さい。
表示切れは未読箇所から補い、取得できなければ不足箇所と影響、再開に必要な資料を示して下さい。
読了後、パック同梱の template/ を雛形に、家の形（README.md＋SKILL.md＋skill.yaml＋agents/openai.yaml）で対象スキルを作成して下さい。
```

## 携行形 ── スキルを読めない AI へ渡す形

スキル機構を持たない AI（ChatGPT・Grok・別環境の AI・将来の AI）へ渡す時は、自己完結の AI-Prompt を使う ── 読む順序・規律・境界を文章そのものが運ぶ形:

- 実体: `~/workspace/your_files/pstack-skill-authoring-prompt_v001.md`
- repo 保存: [携行形の AI-Prompt](../../ai/agents/muse/artifacts/ai-prompts/pstack-skill-authoring-prompt_v001.md)（§6 で検証、§7 で学びの起案と書き込みの権限を扱う）
- 2026-12-15、Decision-pstack-20261215-2 で家の定型として採用

## 方向形 ── 課題を問わず効くベクトル

スキル作成に限らず、あらゆる仕事の方向として pstack を効かせる時は、方向そのものを運ぶ AI-Prompt を使う ── 課題でなくベクトルを渡す形:

- 実体: `~/workspace/your_files/pstack-direction-prompt_v001.md`
- repo 保存: `ai/agents/muse/artifacts/ai-prompts/pstack-direction-prompt_v001.md`
- Query 定型（短い形）: 「pstack の方向で進めて下さい。」── 明示形は Prompt 本文に収録
- 2026-12-19、Decision-tower-20261216（YusukeJP All Yes）で家の定型として採用

## 形成記録

- 2026-12-15: YusukeJP の発案（pstack LANE）──「スキル作成時に pstack を参考にして欲しい時が多々ある。一括で『熟読して下さい』と言える束が欲しい」。設計相談（部分集合の選択・索引型・三点セット）を経て、判断表 Decision-pstack-20261215-1 の6行すべてに All Yes を得て新設。判断の内訳: 1 パックの新設と repo 入口（PR 経由）／2 部分集合の構成／3 読者の範囲（他の AI・Future AI 込み）／4 三点セット（索引＋雛形＋skill_lint）／5 日次ウォッチへの相乗り／6 名前と呼びかけ文の定型化。
- 索引の維持: 部分集合の項目に上流差分が出たら、日次ウォッチが「パック関係分」として報告する。索引側の書き換えが要るのは「理由」の一行が古くなった時だけ。
- 2026-12-15: 携行形の AI-Prompt（最高品質）v001 を起草し、Decision-pstack-20261215-2 の All Yes で家の定型として採用。この README に携行形の案内を接続し、repo の artifacts/ai-prompts/ へ保存した（後続 PR）。
- 2026-12-16: YusukeJP の問い（方向や方向性＝ベクトルへの AI-Prompt や Query はどうなったか）を受け、方向形の AI-Prompt v001 を起草 ── 課題専用だった二形に対し、課題を問わず効く方向そのものを運ぶ三つ目の形。
- 2026-12-19: 方向形を家の定型として採用し、この README に接続した（Decision-tower-20261216 の All Yes、TOWER 経由で実行）。repo へは後続 PR で保存。
