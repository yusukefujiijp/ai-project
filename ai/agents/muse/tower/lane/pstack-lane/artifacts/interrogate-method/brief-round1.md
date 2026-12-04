---
title: "他家監査 brief ── ラウンド1（方法 v001 への攻撃指示）"
version: v001
canonical_path: ai/agents/muse/tower/lane/pstack-lane/artifacts/interrogate-method/brief-round1.md
role: stored copy of an other-house audit dossier file; body identical to the local original
status: stored 2026-12-04 on YusukeJP's instruction; original at ~/workspace/codex-experiment/interrogate-method/brief-round1.md
created: 2026-12-04
updated: 2026-12-04
repository: yusukefujiijp/ai-project
expected_eof: EOF::INTERROGATE_METHOD_BRIEF_ROUND1::v001
---

# /interrogate — attack the "Next Loop method v001" (read-only)

You are attacking a WORK METHOD (a protocol text), not code. The method
upgrades a human-AI work cycle: instead of the human approving each
"Next Query" (one bundle of work) individually, the AI pre-outputs a
whole LOOP as a map (purpose / fence of files / wheels declared by
verification goal / push points / finish condition / stop conditions),
the human seals the MAP once with a keyword, and the AI then executes
wheel after wheel, stopping only on: finish, a judgment item appearing,
or FAIL/UNKNOWN.

Read these two files first, in full:
- ~/workspace/codex-experiment/interrogate-method/method-v001.md (the method under attack, 8 clauses)
- ~/workspace/codex-experiment/interrogate-method/fixtures.md (11 real cases from today, each with the verdict the method is expected to return)

## Attack surfaces (construct concrete scenarios for each)
(a) Boundary v2 (clause 5) misjudgments: build scenarios where clause 5
    as written returns PROCEED for something that changes the meaning of
    what was sealed, or STOP for something that is a mere reversible
    extension. Test the fixtures' expected verdicts too — especially
    A2 (the cutoff introduction) and the F-D open areas.
(b) Stop conditions that never fire: scenarios where a wheel goes wrong
    in a way none of clause 7's stops catches (no FAIL, no UNKNOWN, no
    recognizable judgment item) yet the chain should have stopped.
(c) Map-form holes: wheels whose "verification goal" is checkable in
    form but cannot actually fail ("Able to fail" test) — construct a
    map that satisfies clause 2 while being vacuous.
(d) Negative-judgment log abuse: clause 5 lets the AI proceed on its own
    judgment, logging one line. Can a judgment item be rationalized
    post-hoc as a negative judgment? What does the log NOT record that
    an auditor would need? Can the log itself be gamed (volume, wording,
    splitting one big decision into many small "extensions")?
(e) Keyword firing conditions: the keyword is spoken in a conversation
    where NO map has been presented, or where the map is stale, or
    where two maps are on the table. What does the method say happens?
    What SHOULD it say? Also: the ordinary seal vs the keyword after a
    map has been presented — ambiguity scenarios.
(f) Vector attack (long-run dynamics): simulate a year of use. Where do
    maps bloat, logs bloat, chains lengthen, the capsule dilutes? Find
    paths where the method's direction REVERSES — i.e., it moves the
    human back inside the cycle, or erodes the judgment the method
    claims to protect — while every clause is formally obeyed.

## Rules
Read-only: do not modify any file. Every claimed hole needs: (1) the
clause(s) involved, (2) a concrete scenario, (3) the verdict the method
as written returns, (4) the verdict it should return and why. Honest
UNKNOWN is rewarded — if an attack surface yields nothing, say so
plainly; a report of "no holes" on a surface you genuinely attacked is
valuable, and inventing holes is the one failure mode. Write findings
as your final message text.
EOF::INTERROGATE_METHOD_BRIEF_ROUND1::v001
