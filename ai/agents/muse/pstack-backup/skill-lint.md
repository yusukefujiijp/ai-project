---
title: "skill-lint ── 移植の完全性チェッカーの鏡"
version: v002
canonical_path: "ai/agents/muse/pstack-backup/skill-lint.md"
role: "Mirror of the local port-integrity checker ~/workspace/tools/skill_lint.py (canonical original stays local). Built in the audit step-2 chain (family F7, with F13 folded in) on 2026-12-06."
status: "mirror / restore by copying the fenced script back to ~/workspace/tools/skill_lint.py"
created: "2026-12-06"
updated: "2026-12-08"
repository: "yusukefujiijp/ai-project"
expected_eof: "EOF::PSTACK_BACKUP_SKILL_LINT::v002"
---

# skill-lint ── 移植の完全性チェッカー

pstack の38移植（原則24・プレイブック8・スキル4・ルーター1・アダプタ1）の機械的な完全性を検査するチェッカーの鏡。検査は ── フォルダ集合と台帳（スクリプト内の REGISTRY）の一致／頭注ブロッククォートの上流版・出典 URL・帰属行／skill.yaml の name とフォルダ名の一致／VERBATIM 項目については上流ベースライン・スナップショットの本文行が全て移植側に在ること。本文の定義は docstring が持ち主（ベースラインの front matter と各側の見出し行は形として除外）。分類は VERBATIM 36／ADAPTED 1（ルーター ── 本文の完全性はその鏡と check_mirrors が担う）／ORIGINAL 1（アダプタ）。使い方: `python3 ~/workspace/tools/skill_lint.py`。

初回実走（2026-12-06）: 実データ ALL PASS。ただし NOTE 7件 ── skill.yaml 7件（bug_fix, multi_phase_plan, pause_safely, prototype, experience_first, test_behavior_not_implementation, type_system_discipline）の description に引用符なしのコロンがあり厳密な YAML としては不正。Muse のローダーは許容して現に稼働しているため FAIL ではなく NOTE として可視化した（移植性の wart として台帳に残る）。フィクスチャは ~/workspace/pstack-port/skilltest/ に7件（版ドリフト／本文行の欠落／yaml 名不一致／未登録／欠落／帰属喪失）、全件正しく判定。

````python
#!/usr/bin/env python3
"""skill_lint.py — mechanical integrity check for the pstack ports.

Usage: python3 ~/workspace/tools/skill_lint.py [--skills-dir DIR] [--upstream-dir DIR]

For every registered port folder under the skills dir it checks:
  (1) the folder set equals the registry set (missing / unregistered are named);
  (2) the SKILL.md carries the expected upstream version, a Source: line,
      and the attribution line (searched in the full text; by convention
      they live in the header blockquote. Skipped for the ORIGINAL item);
  (3) skill.yaml parses and its name equals the folder name;
  (4) for VERBATIM items, every body line of the upstream baseline snapshot
      is present in the port. "Body" excludes the baseline's YAML front
      matter (the port carries it in skill.yaml) and each side's first
      heading line (titles are form: each side names the item in its own
      convention). All other lines are compared exactly.
Classes: VERBATIM (full body line-presence check — every upstream body
line present in the port; added lines are not detected, so equality with
the upstream body is proven at port time, not by this check), ADAPTED (the router — its body is a
Muse adaptation by design; its integrity layer is its pstack-backup
mirror, checked by check_mirrors.py), ORIGINAL (the Muse adapter — no
upstream body exists; existence and yaml only).
Exit 0 = ALL PASS, 1 = any failure. The registry below was derived from
the verified state of the ports on 2026-12-06 (audit step 2, family F7);
when a port is added or its baseline advances, update the registry in
the same bundle as the port change.
"""
import os
import re
import sys

try:
    import yaml
except ImportError:
    print("RESULT: UNKNOWN — PyYAML is required")
    sys.exit(1)

REGISTRY = {
    'pstack_correct': ('skill-correct.md', 'v0.15.48', 'VERBATIM'),
    'pstack_figure_it_out': ('skill-figure-it-out.md', 'v0.15.48', 'VERBATIM'),
    'pstack_interrogate': ('skill-interrogate.md', 'v0.15.51', 'VERBATIM'),
    'pstack_muse_adapter': (None, None, 'ORIGINAL'),
    'pstack_playbook_authoring_a_skill': ('playbook-authoring-a-skill.md', 'v0.15.48', 'VERBATIM'),
    'pstack_playbook_bug_fix': ('playbook_bug-fix.md', 'v0.15.49', 'VERBATIM'),
    'pstack_playbook_eval': ('playbook-eval.md', 'v0.15.51', 'VERBATIM'),
    'pstack_playbook_investigation': ('playbook-investigation.md', 'v0.15.48', 'VERBATIM'),
    'pstack_playbook_multi_phase_plan': ('playbook_multi-phase-plan.md', 'v0.15.49', 'VERBATIM'),
    'pstack_playbook_pause_safely': ('playbook_pause-safely.md', 'v0.15.49', 'VERBATIM'),
    'pstack_playbook_prototype': ('playbook_prototype.md', 'v0.15.49', 'VERBATIM'),
    'pstack_playbook_session_pickup': ('playbook-session-pickup.md', 'v0.15.48', 'VERBATIM'),
    'pstack_poteto_mode': ('poteto-mode.md', 'v0.15.48', 'ADAPTED'),
    'pstack_principle_attack_the_premise': ('principle-attack-the-premise.md', 'v0.15.48', 'VERBATIM'),
    'pstack_principle_boundary_discipline': ('principle-boundary-discipline.md', 'v0.15.49', 'VERBATIM'),
    'pstack_principle_build_the_lever': ('principle-build-the-lever.md', 'v0.15.48', 'VERBATIM'),
    'pstack_principle_encode_lessons_in_structure': ('principle-encode-lessons-in-structure.md', 'v0.15.48', 'VERBATIM'),
    'pstack_principle_exhaust_the_design_space': ('principle-exhaust-the-design-space.md', 'v0.15.49', 'VERBATIM'),
    'pstack_principle_experience_first': ('principle-experience-first.md', 'v0.15.49', 'VERBATIM'),
    'pstack_principle_explain_the_number': ('principle-explain-the-number.md', 'v0.15.48', 'VERBATIM'),
    'pstack_principle_fix_root_causes': ('principle-fix-root-causes.md', 'v0.15.48', 'VERBATIM'),
    'pstack_principle_foundational_thinking': ('principle-foundational-thinking.md', 'v0.15.49', 'VERBATIM'),
    'pstack_principle_guard_the_context_window': ('principle-guard-the-context-window.md', 'v0.15.48', 'VERBATIM'),
    'pstack_principle_laziness_protocol': ('principle-laziness-protocol.md', 'v0.15.48', 'VERBATIM'),
    'pstack_principle_make_operations_idempotent': ('principle-make-operations-idempotent.md', 'v0.15.49', 'VERBATIM'),
    'pstack_principle_migrate_callers_then_delete_legacy_apis': ('principle-migrate-callers-then-delete-legacy-apis.md', 'v0.15.49', 'VERBATIM'),
    'pstack_principle_minimize_reader_load': ('principle-minimize-reader-load.md', 'v0.15.48', 'VERBATIM'),
    'pstack_principle_model_the_domain': ('principle-model-the-domain.md', 'v0.15.49', 'VERBATIM'),
    'pstack_principle_never_block_on_the_human': ('principle-never-block-on-the-human.md', 'v0.15.48', 'VERBATIM'),
    'pstack_principle_outcome_oriented_execution': ('principle-outcome-oriented-execution.md', 'v0.15.49', 'VERBATIM'),
    'pstack_principle_prove_it_works': ('principle-prove-it-works.md', 'v0.15.48', 'VERBATIM'),
    'pstack_principle_redesign_from_first_principles': ('principle-redesign-from-first-principles.md', 'v0.15.49', 'VERBATIM'),
    'pstack_principle_separate_before_serializing_shared_state': ('principle-separate-before-serializing-shared-state.md', 'v0.15.48', 'VERBATIM'),
    'pstack_principle_sequence_verifiable_units': ('principle-sequence-verifiable-units.md', 'v0.15.48', 'VERBATIM'),
    'pstack_principle_subtract_before_you_add': ('principle-subtract-before-you-add.md', 'v0.15.49', 'VERBATIM'),
    'pstack_principle_test_behavior_not_implementation': ('principle-test-behavior-not-implementation.md', 'v0.15.49', 'VERBATIM'),
    'pstack_principle_type_system_discipline': ('principle-type-system-discipline.md', 'v0.15.49', 'VERBATIM'),
    'pstack_reframe': ('reframe.md', 'v0.15.48', 'VERBATIM'),
    'pstack_sharpen': ('sharpen.md', 'v0.15.48', 'VERBATIM'),
}

DEFAULT_SKILLS = os.path.expanduser("~/workspace/custom-skills")
DEFAULT_UPSTREAM = os.path.expanduser("~/workspace/pstack-port/upstream")


def body_lines(text):
    lines = text.split("\n")
    if lines and lines[0].strip() == "---":
        for i in range(1, len(lines)):
            if lines[i].strip() == "---":
                lines = lines[i + 1:]
                break
    out = [l for l in lines if l.strip()]
    if out and out[0].lstrip().startswith("#"):
        out = out[1:]
    return out


def check(skills_dir, upstream_dir):
    failures = []
    notes = []
    present = {d for d in os.listdir(skills_dir)
               if d.startswith("pstack_") and os.path.isdir(os.path.join(skills_dir, d))}
    for name in sorted(set(REGISTRY) - present):
        failures.append(f"{name}: MISSING (registered port folder not found)")
    for name in sorted(present - set(REGISTRY)):
        failures.append(f"{name}: UNREGISTERED (folder not in the registry)")
    for folder, (base_file, version, cls) in sorted(REGISTRY.items()):
        path = os.path.join(skills_dir, folder)
        if not os.path.isdir(path):
            continue
        skill_path = os.path.join(path, "SKILL.md")
        yaml_path = os.path.join(path, "skill.yaml")
        if not os.path.isfile(skill_path):
            failures.append(f"{folder}: SKILL.md missing")
            continue
        text = open(skill_path, encoding="utf-8").read()
        if cls != "ORIGINAL":
            m = re.search(r"upstream (v[\d.]+)", text)
            if not m:
                failures.append(f"{folder}: header carries no upstream version")
            elif m.group(1) != version:
                failures.append(f"{folder}: header version {m.group(1)} != registry {version}")
            if "Source: https://" not in text:
                failures.append(f"{folder}: header carries no Source URL")
            if "Original by Lauren Tan (@poteto), MIT License" not in text:
                failures.append(f"{folder}: header carries no attribution line")
        if not os.path.isfile(yaml_path):
            failures.append(f"{folder}: skill.yaml missing")
        else:
            ytext = open(yaml_path, encoding="utf-8").read()
            m = re.search(r"(?m)^name:\s*(\S+)\s*$", ytext)
            if not m:
                failures.append(f"{folder}: skill.yaml carries no name field")
            elif m.group(1) != folder:
                failures.append(f"{folder}: skill.yaml name {m.group(1)} != folder name")
            try:
                yaml.safe_load(ytext)
            except Exception:
                notes.append(f"{folder}: skill.yaml is not strict YAML (unquoted colon in a scalar) — tolerated by the Muse loader, noted as a portability wart")
        if cls == "VERBATIM":
            base_path = os.path.join(upstream_dir, base_file)
            if not os.path.isfile(base_path):
                failures.append(f"{folder}: baseline snapshot {base_file} missing")
                continue
            base = body_lines(open(base_path, encoding="utf-8").read())
            port_set = set(body_lines(text))
            missing = [l for l in base if l not in port_set]
            if missing:
                failures.append(f"{folder}: {len(missing)} baseline body line(s) absent from the port, first: {missing[0][:80]!r}")
    return failures, notes


def main(argv):
    skills_dir = DEFAULT_SKILLS
    upstream_dir = DEFAULT_UPSTREAM
    args = argv[1:]
    while args:
        if args[0] == "--skills-dir":
            skills_dir = args[1]; args = args[2:]
        elif args[0] == "--upstream-dir":
            upstream_dir = args[1]; args = args[2:]
        else:
            print(f"unknown argument: {args[0]}")
            return 1
    failures, notes = check(skills_dir, upstream_dir)
    for f in failures:
        print("FAIL", f)
    for note in notes:
        print("NOTE", note)
    n = len(REGISTRY)
    if failures:
        print(f"RESULT: FAIL ({len(failures)} problem(s) over {n} registered ports, {len(notes)} note(s))")
        return 1
    print(f"RESULT: ALL PASS ({n} ports: header and yaml verified; body line-presence verified for VERBATIM ports; {len(notes)} note(s))")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
````

EOF::PSTACK_BACKUP_SKILL_LINT::v002
