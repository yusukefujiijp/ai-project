---
title: "Ark Transition｜移行と受入れ"
canonical_path: ".agents/skills/ark-transition/README.md"
version: "v001"
status: "Pilot"
expected_eof: "EOF::ARK_TRANSITION_README::v001"
---

# Ark Transition｜移行と受入れ

次のThreadで、前の会話を説明し直さずに続きを始めたいときに使います。今回の行き先、どこまで任せるか、変わった点を伝えてください。すでに確定したことは会話と確認できる原本から引き継ぎます。

**Pilot** は試験段階を示します。呼出し名は `ark-transition`。旧版の `prepare-ark-transition` と区別して明示的に選びます。初期設定は `allow_implicit_invocation: false`。GitHubへの配置、各環境への登録、呼出しの成立、通常利用の切替はそれぞれ独立しています。

## 1. どこまで任せますか

対象と公開範囲がすでに決まっている場面の、本人が伝える言葉の例です。選んだSkillに添えて使います。

| 今回の目的 | 入力の例 | 終わり方 |
|---|---|---|
| まず考える | 次のThreadへの引継ぎを計画だけ。 | 読み取りと計画、次の依頼案まで。 |
| 保存で区切る | 採用案の三原本を指定先に保存して照合まで。送信はしないで。 | 保存先の実体を確認。送達は保留。 |
| 一度で進める | 採用案どおり、同じProject内で保存・起動・送信・受入れ確認と活動先の切替までお願いします。 | 許可と経路が揃った範囲を見届け、本人だけに必要な残操作を返す。 |
| 中断から戻る | 前の送信で止まりました。実際の結果を確認して承認済みの続きから。 | すでに届いていれば応答を確認。結果が不明なら再送を保留。 |

「計画だけ」の後に、本人がその計画を採用し実行範囲を示せば、決まったことから再開します。権限の広がる操作や、適用されるPR規約で別の判断を要する操作は区別します。上の例を読んだだけでは何も実行しません。

## 2. 共有して使う計画用Query

Pilotの作業Branchを参照する、読取専用の入口です。このBranchでの試験に限定し、共有前にリンクと使用する版を確認します。通常利用へ切り替える際は、実際に取得できる正式な共有元に更新します。

```text
【Ark Transition: 引継ぎ計画】
宛先：この依頼を受け取る現ThreadのCurrent AI
Version：v001

- $ark-transition で、最新の訂正を踏まえ次のThreadへの引継ぎを計画してください。読取と提案のみ。
- 直接使えなければ共有SKILL.mdを全文読み、同じ版の同梱手順を適用してください。
https://github.com/yusukefujiijp/ai-project/blob/work/ark-transition-pilot/.agents/skills/ark-transition/SKILL.md
- 必須依存・読取順・Identity・Binding・Exact EOFを守り、取得・表示切れは未読位置から回収。不足時は契約に従い未確認範囲・影響・最小回復を明示。
- 通常は【Living Review: 改善の余地】→【Next Step】→【Next Query】で未送信の次の依頼まで。STOP・専用形式を優先。
```

この計画文を移行先の起動本文として送らないでください。受け手には、実際の宛先・原本・確定Title・担当・最初の一手を反映した本文を準備します。

## 3. 何をどこで確認するか

- [SKILL.md](SKILL.md) が依頼を読み分け、[計画](references/planning.md)・[準備](references/preparation.md)・[送達](references/delivery.md)・[受入れ](references/reception.md)・[復旧](references/recovery.md)のうち必要な手順へ案内します。配布時はファイルの相対配置を保ちます。
- 移行の成立条件は[共通移行契約](https://github.com/yusukefujiijp/ai-project/blob/main/prompts/ai-next-thread-handoff.md)、案件固有の読解・役割はその場の原本が所有します。共通契約も独立に更新されるため、実際に読んだ版を区別します。
- 旧版の[手順](https://github.com/yusukefujiijp/ai-project/blob/2a69f2006dda1d5105a40c7b6d80671908789e3e/skills/prepare-ark-transition/SKILL.md)と[形成記録](https://github.com/yusukefujiijp/ai-project/blob/2a69f2006dda1d5105a40c7b6d80671908789e3e/skills/prepare-ark-transition/README.md)は固定版で参照できます。送達の審査で詰まった経験を踏まえ、権限の確認、結果不明からの復旧、受け手の確認を分けました。[再利用する学び](https://github.com/yusukefujiijp/ai-project/blob/main/skills/_references/lessons.jsonl)は[共有の運用方針](https://github.com/yusukefujiijp/ai-project/blob/main/skills/README.md#skills-lessons)に従います。

## 4. Pilotを評価するとき

- 元の会話を知らない読み手が、重要な訂正、保留中の案、保存・送信の境界を復元し、正しい次の一手を選べるかを確かめます。テスト用の架空の出来事を本人の経験として記録しません。
- 実際の切替には、選択された版、同梱資料の取得、表示名、明示呼出し、通常相談での誤起動、旧版との混同を確認します。試験のためだけに本番Threadを作りません。
- 利用切替後は新Skillへ一本化し、旧版へ自動で戻りません。旧版の退役とArchive化は別に判断します。固定Binding、当時の原本と復旧経路を保ち、安定確認後に扱います。

EOF::ARK_TRANSITION_README::v001
