# next-loop-loop / AI-Loop を1単位として回す

AI-Loop（Next Loop）そのものを1単位として、地図の提示・封・輪の実行と検証・完走報告から次の Loop への連鎖を回すスキルです。

この README は利用案内、共通起動 Query、形成記録の入口です。手順は [SKILL.md](SKILL.md)、表示情報と Skill 呼出し時に差し込む短い起動文は [agents/openai.yaml](agents/openai.yaml)、定義の正本は Seed（`ai/agents/ai-to-ai-communication/seeds/seed.jsonl` の id `next-loop-loop`）と [Next Loop の方法](../../ai/agents/muse/tower/lane/ai-loop-lane/artifacts/next-loop-method.md) が持ちます。

## 起動 Query

以下は定数形です ── 仕事ごとに調整しません。対象は、渡す会話の中で直近に提示された仕事が持ちます。

```text
Next Loop Loop のスキルを起動して下さい。

GitHub リポジトリ yusukefujiijp/ai-project の skills/next-loop-loop/SKILL.md を読み込んで下さい。
スキルを直接利用できない場合は、次の共有原本（SKILL.md）を全文読んで適用してください。
https://github.com/yusukefujiijp/ai-project/blob/main/skills/next-loop-loop/SKILL.md
取得・表示が途中で切れたら未読箇所から続きを読み、指定された必須資料・読取順・Identity・Binding・EOFを守ってください。
必須資料を取得できない場合は、該当するFailure契約に従い、未確認範囲・影響・最小の回復方法を示してください。

定義の正本は同リポジトリの ai/agents/ai-to-ai-communication/seeds/seed.jsonl（id: next-loop-loop）と ai/agents/muse/tower/lane/ai-loop-lane/artifacts/next-loop-method.md です。検証には方法原本 §1 第2条を適用し、スキルと原本が食い違う場合は原本を優先して下さい。読み込めなければ、止まってその旨を報告して下さい ── 即興で補って進めないで下さい。読み込めたら、地図の提示の前に、読み込んだスキルと正本を1行で報告して下さい。

対象は、この会話で直近に提示された仕事です。その仕事を Next Loop Loop の地図（目的／柵／輪の列 ── 各輪は検証目標で宣言／承認点とその回数 ── 私の総タップ数を確定させること／終了条件 ── チェック可能な述語／停止条件／決定ログの置き場所）として提示して下さい。対象が一意に定まらなければ、実行せず、候補を挙げて差し戻して下さい。

地図の提示は承認の要求ではありません。私が封じるまで、実行を始めないで下さい。
```

## 形成記録

- 2026-12-05: AI-Loop LANE で作成。Seed 本文と方法 v001 を原本として手順化し、文脈を持たない AI（Codex）にスキルだけを渡す冷ロードテストで、意味のずれゼロを確認した。
- 2026-12-05: TOWER の監査（F3）を受け、起動 Query に「読み込めなければ止まって報告する」「読み込んだ原本の一行報告」を補強した。読み込み失敗時の行動の実証は、repo に届かない環境での観測に残る（UNKNOWN）。
- 2026-12-06: 棚の形へ完成 ── 起動 Query を本 README へ分離し（メタと本体の分離）、agents/openai.yaml と Skills Hub 登録を備えた。
- 2026-12-30: Codex Bot の下書き提案（マージは人間の判断待ち）。方法原本 §1 第2条に沿って、地図の網羅性、各輪の前提と走査証拠、公開・終了時の不変条件を確認する手順を追加。
