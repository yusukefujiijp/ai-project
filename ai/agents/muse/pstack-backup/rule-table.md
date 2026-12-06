---
title: /correct 対応表（規則↔執行者）の鏡
version: v003
canonical_path: ai/agents/muse/pstack-backup/rule-table.md
role: ~/AGENTS.md の Correction rule table 節の鏡。編集の本命は ~/AGENTS.md。
status: backup-mirror
created: 2026-11-27
updated: 2026-12-06
repository: yusukefujiijp/ai-project
expected_eof: EOF::PSTACK_BACKUP_RULE_TABLE::v003
---

# Correction rule table — 鏡

## Correction rule table (pstack /correct, v1 — 2026-11-27)

Mistake classes that YusukeJP has corrected at least twice, each paired with what enforces the rule. This table lives here (Muse's own instruction file) because the GitHub side involves many AIs; a mirror for restoration sits in the repo at `ai/agents/muse/pstack-backup/rule-table.md`. When corrected again: fix the mistake, and if the rule was already here with nothing enforcing it, raise the enforcement level in the same change. Drop a rule once its mistake can't happen.

Effect measurement (adopted 2026-12-05 via the muse-agent-operations-kit incarnation, designed in the Ops LANE): each class carries an observable regression check and an effect state （未測定 / 効果確認済み / 再発で差し戻し）. Marking 効果確認済み requires two or more independent evidences, at least one of them a naturally occurring case; a same-class recurrence returns the class to 未測定 regardless of the reasons offered. States are updated when a class recurs or when work touching that class closes — there is no separate measurement job.

| # | Mistake class (evidence) | Rule | Enforced by | 回帰チェック（観測可能な事実） | 効果 |
|---|---|---|---|---|---|
| 1 | Verification-scope overclaim — reported a whole complete while a part was unverified (deck brushup, 2026-11-03, caught by his screenshot; CONTROL v015 alignment claim, caught by hash check) | Verify the finished artifact itself, every part, before claiming completion; harness passes are never device proof | verify_repo_writes skill (read-back + hash compare); scripted checks over the delivered file | 完了宣言の前に、成果物そのものの全数照合（ハッシュ照合・全ページ／全カードの点検）の記録が報告内に実在すること。再発の観測点 = 完了宣言の後に未検証部分が人間の指摘で判明した件数 | 未測定 |
| 2 | Reading implied approval as execution permission (expiring-link sharing direction; browser posting direction — both corrected) | Execute only on an explicit instruction naming target and scope; presentation and praise are not approval | The seal discipline: his fixed one-line seal executes a presented Next Query, nothing else does | 実行を伴う応答の直前に、対象と範囲を名指した明示の指示が会話記録に実在すること。再発の観測点 = 提示や称賛を実行許可と読み替えた実行の件数 | 未測定 |
| 3 | Answering the wrong referent ("this" taken at the wrong scope — 2026-11-05 twice, 2026-11-06; the "which AGENTS.md?" question, 2026-11-27) | When a referent is ambiguous and the scope changes the answer, name the referent before working | Two layers (adopted 2026-11-27 in pstack LANE, YusukeJP's judgment 1): A — restatement-first by default: when an instruction has two or more live candidate referents, the reply's opening line names the one taken ("対象は X として進めます") before any work; B — for high-cost actions only (writes, pushes, long runs), fix the referent with a tappable options choice before starting. Layer A costs one line; layer B is rationed so it never trains tap-without-reading | 候補が2つ以上ある指示への応答が、対象の明示（層A）または選択肢での確定（層B）から始まっていること。再発の観測点 = 対象の取り違えの指摘件数 | 未測定 |
| 4 | Fossilized volatile facts — pinned version left behind upstream (yomiyasu 2.5.0 vs 3.1.0); the same volatile number owned in two places (question counts); a secondary-source count repeated unverified (playbooks 23 vs real 22) | Volatile numbers have one owner and are pointed to elsewhere; living references are checked against the original at each use; counts come from the primary source | Living-reference rule (fixed is homemade, references go to the original); single-owner convention in the canon | 揮発性の数値・版を引用する応答に、原本照合の痕跡（版番号と照合の時点）が併記されていること。再発の観測点 = 古い版・二重所有の数値の使用が判明した件数 | 未測定 |
| 5 | Judgment items buried in prose (corrected 2026-11-03: "判断事項がわかりづらい！") | Write every open decision out as a judgment task with options and consequences | Judgment-task list format (herd-cards/judgment-tasks.md is the standing example) | 判断事項を含む提示が、選択肢と帰結つきの判断Taskの形になっていること。再発の観測点 = 判断事項の埋没の指摘件数 | 未測定 |
| 6 | Proposing a new file before proving an existing one can't carry it (LANE.md separation and the common LANE.md — both overruled 2026-11-15) | Before proposing any new file, prove no existing file can carry it; run the exception-generalisation test | Standard 001 v002 (exception-generalisation test) and Standard 002 in the GitHub LANE standards | 新規ファイルの提案に、既存で担えないことの証明と例外一般化テストの結果が先行していること。再発の観測点 = 既存で担えた新規提案の却下件数 | 未測定 |
| 7 | Single scattered GitHub writes; approval cards expiring untapped (2026-11-06 timeout; Standard 002 bundle interruption) | Batch repo writes into one push while he is present; state the recognition count (= 1 + deletions) up front | Standard 003 (one bundle, one recognition); verify_repo_writes skill | repo 書き込みの提示に認識回数（1＋削除数）の先行表示と bundle_lint ALL PASS の記録があること。再発の観測点 = 単発の分散書き込み・承認カード期限切れの発生件数 | 未測定 |
| 8 | Loop-state invisibility — whether a Loop is running is not visible on the surface and can only be inferred (seal re-arrivals in the Ops LANE room and YusukeJP having to ask whether a state meant "no Next Loop needed", 2026-12-05; TOWER status reports likewise listed lane activity, not Loop state) | A Loop's state is shown as a surface signal, never left to inference: a room with a live Loop carries a state line, Loop start/finish is announced explicitly, and the TOWER keeps one state board | The state-signal mechanism (state line + explicit start/finish announcement + TOWER state board) — design v001 (2026-12-05, under audit with the AI-Loop LANE and the Ops LANE) | Loop の状態に触れる報告・返信に、状態行または状態板の記載が実在し、両者が一致すること。再発の観測点 = 状態を推論で確認する質問の件数と、封の再到着の件数（帰属は「状態不明に起因／意図的／未分類」の3区分で記録し、推測で寄せない）。効果の判定窓は、仕組みの下で完走した Loop の次の3件 | 未測定 |

EOF::PSTACK_BACKUP_RULE_TABLE::v003
