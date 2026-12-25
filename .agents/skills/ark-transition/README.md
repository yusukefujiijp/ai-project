---
title: "Ark Transition｜移行と受入れ"
canonical_path: ".agents/skills/ark-transition/README.md"
version: "v003"
status: "Pilot"
expected_eof: "EOF::ARK_TRANSITION_README"
---

# Ark Transition｜移行と受入れ

**明示的に選んで「移行準備しよう！」と伝えてください。** 名前で呼び出せる環境では `$ark-transition 移行準備しよう！` でも同じです。元Threadの転機をGoogle Driveへ残す方法と、次Threadで協働を再開する方法を一度に計画します。この入力で保存や送信は行いません。

**Pilot** は試験段階を示します。呼出し名は `ark-transition`。旧版の `prepare-ark-transition` と区別して明示的に選びます。初期設定は `allow_implicit_invocation: false`。GitHubへの配置、各環境への登録、呼出しの成立、通常利用の切替はそれぞれ独立しています。

## 1. どこまで任せますか

対象と公開範囲がすでに決まっている場面の、本人が伝える言葉の例です。選んだSkillに添えて使います。

| 今回の目的 | 入力の例 | 終わり方 |
|---|---|---|
| まず考える | 移行準備しよう！ | 記録の要否・保存先と移行計画、一括実行用の依頼案まで。 |
| 元Threadだけ記録する | このThreadの対話記録を指定のDriveに保存して照合まで。 | 既存記録と照合し、本文の再取得と検索の結果を報告。移行しない。 |
| 保存で区切る | 採用案の三原本を指定先に保存して照合まで。送信はしないで。 | 保存先の実体を確認。送達は保留。 |
| 一度で進める | 採用案の範囲で元Threadの記録と移行結果の追記、引継ぎ原本の保存・照合、同じProject内で起動・送信・受入れ確認と活動先の切替までお願いします。 | 許可と経路が揃った範囲を見届け、本人だけに必要な残操作を返す。 |
| 中断から戻る | 前の送信で止まりました。実際の結果を確認して承認済みの続きから。 | すでに届いていれば応答を確認。結果が不明なら再送を保留。 |

元Threadの記録を後で見直すときは、元番号や当時困っていたことから探せます。移行後に大切な訂正が生まれたら、同じ記録の更新範囲を指定できます。権限の広がる操作や、適用されるPR規約で別の判断を要する操作は区別します。上の例を読んだだけでは何も実行しません。

## 2. 共有して使う計画用Query

別のThreadへコピーできる読取専用の入口です。Pilotの手順一式は確認済みのcommitに固定しました。共通移行契約は実行時のmainで確認し、案件固有の固定指定を保持します。

```text
【Ark Transition: 移行準備】
宛先：このQueryをHumanが直接入力するThreadのCurrent AI
Version：v003｜Plan-only

- $ark-transition 移行準備しよう！ 元Threadの記録と移行の計画、一括実行用の未送信依頼を一件。
- 登録版は、下記の共有原本と本文・必要な同梱資料の一致を確認できる場合に使ってください。直接利用できない場合や版違い・同一性不明の場合は、次の共有SKILL.mdを全文読んで適用してください。
  https://github.com/yusukefujiijp/ai-project/blob/bbc662877519edd4449241ff8775844a63e95c41/.agents/skills/ark-transition/SKILL.md
- 共通移行契約は、SKILL.mdが示すCurrent mainの原本を冒頭から宣言EOFまで全文読んでください。該当するreferencesはSKILL.mdと同じ固定commitから取得し、各工程の前に全文読んでください。
- 必須Source・依存関係・読取順・Identity・Binding・Exact EOFを守り、表示切れは同じ実体の未読位置から回収してください。必須資料の不足・不一致は該当契約に従い、影響する工程を止め、未確認範囲・影響・最小の回復方法を示してください。
```

この計画文を移行先の起動本文として送らないでください。受け手には、実際の宛先・原本・確定Title・担当・最初の一手を反映した本文を準備します。

## 3. 何をどこで確認するか

- [SKILL.md](SKILL.md) が依頼を読み分け、[計画](references/planning.md)・[対話記録](references/thread-record.md)・[準備](references/preparation.md)・[送達](references/delivery.md)・[受入れ](references/reception.md)・[復旧](references/recovery.md)のうち必要な手順へ案内します。配布時はファイルの相対配置を保ちます。
- 移行の成立条件は[共通移行契約](https://github.com/yusukefujiijp/ai-project/blob/main/prompts/ai-next-thread-handoff.md)、案件固有の読解・役割はその場の原本が所有します。共通契約も独立に更新されるため、実際に読んだ版を区別します。
- 旧版の[手順](https://github.com/yusukefujiijp/ai-project/blob/2a69f2006dda1d5105a40c7b6d80671908789e3e/skills/prepare-ark-transition/SKILL.md)と[形成記録](https://github.com/yusukefujiijp/ai-project/blob/2a69f2006dda1d5105a40c7b6d80671908789e3e/skills/prepare-ark-transition/README.md)は固定版で参照できます。送達の審査で詰まった経験を踏まえ、権限の確認、結果不明からの復旧、受け手の確認を分けました。[再利用する学び](https://github.com/yusukefujiijp/ai-project/blob/main/skills/_references/lessons.jsonl)は[共有の運用方針](https://github.com/yusukefujiijp/ai-project/blob/main/skills/README.md#skills-lessons)に従います。

## 4. Pilotを評価するとき

- v002で、元Threadの対話記録を計画時から扱うようにしました。次のThreadに引き継げても、元の発見の理由や移行後の訂正をたどれない場合があるためです。記録の保存・検索・復元と、次Threadの受入れは別々に確認します。
- 元の会話を知らない読み手が、重要な訂正、保留中の案、保存・送信の境界を復元し、正しい次の一手を選べるかを確かめます。テスト用の架空の出来事を本人の経験として記録しません。
- 実際の切替には、選択された版、同梱資料の取得、表示名、明示呼出し、通常相談での誤起動、旧版との混同を確認します。試験のためだけに本番Threadを作りません。
- 利用切替後は新Skillへ一本化し、旧版へ自動で戻りません。旧版の退役とArchive化は別に判断します。固定Binding、当時の原本と復旧経路を保ち、安定確認後に扱います。

EOF::ARK_TRANSITION_README
