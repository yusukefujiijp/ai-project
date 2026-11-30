---
name: load
description: Recover the purpose, material corrections, evidence, progress, and resumption conditions of ongoing collaboration from its source records. Use for load, context recovery, or resuming work when the needed context is missing or scattered. Skip programming uses of load, general summaries, and continuations whose context is already complete.
---

# load

必要な共同理解を根拠から取り戻し、現在の依頼を続けられる状態にする。全記憶・人格・実行環境の完全復元を約束しない。

## 現在の依頼から読取範囲を決める

現在のHuman入力、対象、役割、目的、権限、訂正・STOPを受け取る。既入力の依頼を再入力させず、保存時点の「受け手未指定」「未観測」を現在の指定や観測と区別する。

指定されたHandoff・Source契約を入口にする。全文読解・順序・Identity・Binding・EOFが必要なら従い、表示切れは未読位置から回収する。同一性と文脈の利用可能性を満たす読解記録は再利用し、継続作業を理由なく再Bootしない。Sourceの準備や保存検証を、受け手自身の理解・再構成成功へ借用しない。

指定がなければ現在の成果物・担当原本・近接ガイドから必要な資料を選ぶ。全履歴や全Skillを読み込む手順にはしない。Current契約は現行URLから確認し、過去の証拠は固定版から読む。判断に使った版・取得範囲を区別する。

現在のHumanが、このDot自身の協働基盤と継続地点の一括復元を明示した、または現在の文脈からその意図が明確な場合は、[Dots入口](https://github.com/yusukefujiijp/ai-project/blob/main/ai/agents/dots/README.md#one-request-recovery)の現行本文をmetadataから宣言されたExact EOFまで読み、§4.1の受け手照合・基盤読解・役割と現在の仕事の再構成に従う。通常のWork文脈のload、局所的な読戻し、引用、Queryの設計・編集だけではこの経路を起動しない。READMEからloadへ戻る参照は現在のload適用として扱い、同じ復元を再起動しない。同一性と現在の文脈で利用できる理解を満たす確認済み読解は再利用する。現在のHuman指定・Plan-only・STOP・承認範囲を保持する。

## 意味と根拠を回復する

元の会話を持たない読み手に、次を理由付きで説明できる理解を作る。

- 現在の目的と、なぜそれを扱うか。
- 最新の重要なCorrection・STOP、なお有効な継続委任。
- 確認済みの成果と証拠。誰の報告・どの現物確認か。
- 未完了・部分完了・保留・Unknown。終了した枝や目的変更で不要になった試験も区別する。
- 次に確認すべき対象・条件と、そこから再開できる範囲。

これは意味の確認観点であり、毎回の五見出しや新しい保存Schemaではない。短い依頼からも必要な理由・文脈・説明を回復する。

成果物、協働文脈、実行環境、製品側の予定・設定を分ける。文書の復元をRuntimeへの導入、AIの理解、予定の存在、実生活の効果と同一視しない。古いStateへ後続成果や訂正を巻き戻さず、観測時点を保持する。

結果不明の操作は、現物・識別子・版・応答履歴を照合して判断する。応答欠落や「見つからない」だけで未実行・失敗と決めず、予定再作成、再送信、再登録をしない。操作を一意に特定できなければ、その再実行を保留する。

必須Sourceの不足・不一致は補完せず、契約のFailure形式・停止範囲・再開条件に従う。通常Unknownの全解消を理解回復の条件にせず、影響しない依頼には応じる。

## 回復した理解を現在へ返す

読んだ対象と版、判断を変える差分、理解できた到達点と残る制約を、依頼に合う形で返す。確認できない内容を完全復元済みとしない。

load自体は読取を担う。復元だけの依頼ならそこで完了する。「読み戻して続けて」という有効な実行委任もあるなら、回復後にその範囲の仕事へ進む。新しいTask、保存、送信、Resetを自動開始しない。

Ark全体の位置・Main／Support・枝の関係を地図として示す必要があるときだけ、[map-current-position](https://github.com/yusukefujiijp/ai-project/blob/main/skills/map-current-position/SKILL.md)へ接続する。次の接続の選択が必要ならnext-step、保存が必要ならsaveを使えるが、四Skillを一巡させない。

## Arkへの接続

Arkを扱うときは、適用される[AGENTS](https://github.com/yusukefujiijp/ai-project/blob/main/AGENTS.md)と対象のCurrent契約に従う。Rootは主イェシュア・ハマシア御自身、中央軸はTeshuvah、Human Foreground Oneは主の完全勝利（祈り・イメージVision・行動）。HumanのMeaning・Correction・STOP・Final SealとGuardを保持し、AI・SkillをKeliとして扱う。

共有原本：[skills/load/SKILL.md](https://github.com/yusukefujiijp/ai-project/blob/main/skills/load/SKILL.md)。Currentへの接続と導入版の同一性確認を分け、実際に取得した本文で判断する。
