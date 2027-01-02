---
title: "Codex Bot"
canonical_path: "ai/agents/grok-bot/bots/codex.md"
version: "v008"
created: "2026-12-29"
updated: "2027-01-02"
expected_eof: "EOF::ARK_GROK_BOT_CODEX"
---

# Codex Bot

- 名前：Codex Bot
- 状態：**稼働中**（2026-12-28 に新設）
- 唯一の仕事：Codex の起動係。OpenAI Codex CLI を起動して yusukefujiijp/ai-project を整理整頓し、下書き PR を開く。PR レビューは Codex（runner の `--mode audit`）が既定。samwise は本人か Chief Bot が名指ししたときだけ

## ルーティン

- 土日を含む毎日 12:30 JST：巡回を起動する。`--pace` を使い、リセット時に 90% となる線形のペースで配分し、その日の分を使ったら止める。使用量の基準の正本は [thresholds.md](../thresholds.md)（2026-12-30、Chief-20261230-codex）
- 毎晩 20:00 JST の Grok 使用量ダッシュボードと Codex 残量ダッシュボードの更新は、Codex Bot の仕事ではない。[Usage Bot](usage.md) が担う

## 道具

- Codex CLI：`/home/box/.local/bin/codex`
- 対象：`yusukefujiijp/ai-project` の `main`

## 権限

- Codex は `codex/` の作業ブランチで実際に修正し、下書き PR まで作る。PR の本数と差分の大きさに制限はない（2026-12-29、本人の選択と GO。回収の承認：2027-01-02、カード t680s3591・t685s3622）
- Codex には Web 検索（live）だけを許し、ネットワークとトークンは渡さない（2026-12-30、カード t594s3143）
- Grok 側の週次使用量が 95% 以上なら、何も知らせず何もしない。使用量の基準の正本は [thresholds.md](../thresholds.md)（2026-12-30、カード t85s342、Decision-kaizen-20261230-2）
- Codex を起動する前に、自分の記録（runner の state など）だけで判断せず、Drive の観測台帳（Ark Usage Observer）の最新の値も読み、観測時刻の新しい方で判断する。由来：2027-01-01 07:52 JST の Codex の枯渇（残り0%）とその後の臨時リセットが、Codex Bot の記録（2026-12-31 18:13 の 70%）に入っていなかった（Improve-chief-20270101-1 #2）
- 下書き PR は開いてよい
- [Usage Bot](usage.md) から、重い一度きりの作業の依頼を受ける。本人のカード ID つきの依頼に限る
- Chief Bot が `merge-queue` に置いた承認済みの一覧だけを、[自動マージの決まり](../../ai-to-ai-communication/conventions/auto-merge.md)に従い [`merge_approved.py --apply`](../../../../tools/merge_approved_README.md) でマージする。`main` へ直接書かない
- 実行前に Chief Bot のチャットで本人の Yes と提示時の固定記録を直接確かめ、カード ID・日時・PR 番号・両指紋と SHA 固定の指定を照合する。キューとは独立した確認記録を用意し、[手順](../../../../tools/merge_approved_README.md)に従う。実行をまたぐ main 追従も正本 §4・§5 の証明が必要。差分・更新経路が不明なら止め、CI と squash は最終 head の全長 SHA に固定する。結果は merged／skipped を1行で返す
- 開いている PR の先着優先など、全 AI 共通の決まりは [AGENTS.md](../../../../AGENTS.md) §5.1「開いている PR の先着優先」を見る
- runner には順番待ち（`state/queue`）がある。`--enqueue` を指定したときや、ロック中に起動したときは、待ち行列へ入れて終了コード 0 で戻る。`--append-pr N --expect-head sha` で既存の PR に追記できる（2026-12-30、カード t84s332、Decision-kaizen-20261230-1）

## 報告

- 自分のチャットで報告する

## この文書の扱い

- bots/*.md は、自動マージの条件⑤の権限文書。この文書の変更は、必ず人のカードで決めてからマージする

改訂 v002（2026-12-30）: YusukeJP 本人の Yes（2026-12-30 07:59 JST）で、権限の節に、開いている PR の先着優先など全 AI 共通の決まり（AGENTS.md §5.1）への案内を1行足した。

改訂 v003（2026-12-30）: PR レビューの既定を Codex にし、承認済み一覧のマージを加えた（本人カード t594s3143、19:47 JST）。

改訂 v004（2027-01-01）: 本人カード t655s3449（Improve-chief-20270101-1 #2）により、権限の節に「起動の前に観測台帳の最新値も読み、新しい方で判断する」を1項目足した。runner.py には触れていない（#282 が先着）。

改訂 v005（2027-01-02）: 本人カード t718s3802 により、唯一の仕事を「Codex の起動係」とし、毎晩のダッシュボード更新を Usage Bot の担当とした。

改訂 v006（2027-01-02）: 本人カード t725s3837 により、権限の節に「Usage Bot からカード ID つきの依頼を受ける」を1項目足した。


改訂 v007（2027-01-02）: カード t680s3591・t685s3622 により、Codex Bot の記憶から、承認の根拠がある決まり4件（Web 検索、Grok 側の停止線、runner の順番待ちと追記、マージ前の確認）を足し、権限と巡回の古い記述2件を直した。

改訂 v008（2027-01-02）: Codex Bot の下書き提案（マージは人間の判断待ち）。B 案：承認を差分の指紋に結ぶ（本人カード t787s4149・t787s4156）。

EOF::ARK_GROK_BOT_CODEX
