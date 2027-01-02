---
title: "skill-lint ── 移植の完全性チェッカーの鏡"
version: v009
canonical_path: "ai/agents/muse/pstack-backup/skill-lint.md"
role: "Mirror of the local port-integrity checker ~/workspace/tools/skill_lint.py (canonical original stays local). Built in the audit step-2 chain (family F7, with F13 folded in) on 2026-12-06."
status: "mirror / restore by copying the fenced script back to ~/workspace/tools/skill_lint.py"
created: "2026-12-06"
updated: "2027-01-02"
repository: "yusukefujiijp/ai-project"
expected_eof: "EOF::PSTACK_BACKUP_SKILL_LINT::v009"
---

# skill-lint ── 移植の完全性チェッカー

pstack の41移植（原則24・プレイブック8・スキル7・ルーター1・アダプタ1）と、家のオリジナル「pstack スキル作成パック」、計42件の登録項目の機械的な完全性を検査するチェッカーの鏡。検査は ── フォルダ集合と台帳（スクリプト内の REGISTRY）の一致／頭注ブロッククォートの上流版・出典 URL・帰属行／skill.yaml の name とフォルダ名の一致／VERBATIM 項目については上流ベースライン・スナップショットの本文行が全て移植側に在ること。本文の定義は docstring が持ち主（ベースラインの front matter と各側の見出し行は形として除外）。分類は VERBATIM 38／ADAPTED 2（ルーターと no-prose ── 本文の完全性はその鏡と check_mirrors が担う）／ORIGINAL 2（アダプタとスキル作成パック）。使い方: `python3 ~/workspace/tools/skill_lint.py`。

v008（2026-12-15）: スキル作成パックを ORIGINAL として登録し、RESULT 行と docstring の分類記述を実態に合わせた（変更した検証器への /interrogate は1ラウンド ── 所見は文言の精度2件のみで、いずれも修正済み。verdict は SAFE TO SHIP）。使い方: `python3 ~/workspace/tools/skill_lint.py`。

初回実走（2026-12-06）: 実データ ALL PASS。ただし NOTE 7件 ── skill.yaml 7件（bug_fix, multi_phase_plan, pause_safely, prototype, experience_first, test_behavior_not_implementation, type_system_discipline）の description に引用符なしのコロンがあり厳密な YAML としては不正。Muse のローダーは許容して現に稼働しているため FAIL ではなく NOTE として可視化した（移植性の wart として台帳に残る）。フィクスチャは ~/workspace/pstack-port/skilltest/ に7件（版ドリフト／本文行の欠落／yaml 名不一致／未登録／欠落／帰属喪失）、全件正しく判定。


2027-01-02 の同期（pstack LANE）: Grok 5 性能プロンプト展開 A2 で、NoDupLoader の基底を libyaml がある環境では CSafeLoader に切り替えた（無い環境では従来の SafeLoader）。構築系は同じ SafeConstructor で、重複キー検査は従来どおり自前のコード。実在の全 skill.yaml でのパース結果一致と、異常系21ケースでの結果・例外型の一致を事前に確認済み。

````python
#!/usr/bin/env python3
"""skill_lint.py — mechanical integrity check for the pstack ports.

Usage: python3 ~/workspace/tools/skill_lint.py [--skills-dir DIR] [--upstream-dir DIR]

For every registered port folder under the skills dir it checks:
  (1) the folder set equals the registry set (missing / unregistered are named);
  (2) the SKILL.md header blockquote (the leading `>` block, starting
      within the first three lines, outside any code fence) carries the
      expected upstream version (every upstream-prefixed mention and
      every bare full-semver token in the block must equal the registry
      version), a Source: URL, and the attribution
      line (Skipped for ORIGINAL items). Fence tracking inside the
      block covers fences opened on list-item lines, with dedent
      closing; a fence opened on a list continuation line may lose its
      list context;
  (3) skill.yaml parses (duplicate mapping keys rejected) and its parsed
      name equals the folder name (an unparseable file falls back to a
      line check — a single unfolded name line as the first line — and is
      noted; the note means the top-level name is unverified, and the
      fallback does not detect name keys written with escapes or tags
      beyond the counted forms; a mapping anchor that itself contains a
      merge may be misreported as a duplicate when it is merged into
      even one other mapping, because flattening mutates the anchor
      before its own construction — a loud false failure, never a
      silent pass);
  (4) for VERBATIM items, every body line of the upstream baseline snapshot
      is present in the port. "Body" excludes the baseline's YAML front
      matter (the port carries it in skill.yaml), each side's first
      heading line outside code fences (the title, at whatever level
      that side uses — titles are form: each side names the item in its
      own convention; setext (underlined) titles are not excluded and
      are compared as body), and blank lines. All other lines are
      compared exactly.
Classes: VERBATIM (full body line-presence check — every upstream body
line present in the port; added lines are not detected, so equality with
the upstream body is proven at port time, not by this check), ADAPTED (the body is a
Muse adaptation by design — the router, and pstack_no_prose, whose single
adapted link points at the sibling mirror eval.md (read locally as the
Eval playbook port pstack_playbook_eval); their integrity layer
is their pstack-backup mirror, checked by check_mirrors.py), ORIGINAL (Muse-original items — the
adapter and the skill-authoring pack; no upstream body exists; existence, a readable
SKILL.md, and yaml only).
Exit 0 = ALL PASS, 1 = any failure. The registry below was derived from
the verified state of the ports on 2026-12-06 (audit step 2, family F7);
when a port is added or its baseline advances, update the registry in
the same bundle as the port change.
"""
import os
import re
import sys
from urllib.parse import urlsplit

try:
    import yaml
except ImportError:
    print("RESULT: UNKNOWN — PyYAML is required")
    sys.exit(1)

REGISTRY = {
    'pstack_correct': ('skill-correct.md', 'v0.15.48', 'VERBATIM'),
    'pstack_figure_it_out': ('skill-figure-it-out.md', 'v0.15.48', 'VERBATIM'),
    'pstack_interrogate': ('skill-interrogate.md', 'v0.15.51', 'VERBATIM'),
    'pstack_no_prose': ('skill-no-prose.md', 'v0.15.51', 'ADAPTED'),
    'pstack_in_your_own_words': ('skill-in-your-own-words.md', 'v0.15.51', 'VERBATIM'),
    'pstack_muse_adapter': (None, None, 'ORIGINAL'),
    'pstack_skill_authoring_pack': (None, None, 'ORIGINAL'),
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


_VALUE_KEY = object()


# Loader base (2027-01-02, pstack LANE — Grok 5 perf prompts rollout
# A2): the libyaml-backed CSafeLoader when the platform provides it,
# else the pure-Python SafeLoader. Only the scanner/parser engine
# differs; construction is the same SafeConstructor code either way
# (flatten_mapping and the construct_mapping override below run
# identically), and the duplicate-key scan is this class's own code.
# Parity was verified before adoption: identical parse results on
# every skill.yaml in the real tree, and identical outcomes
# (result or exception type) on a 21-case battery of malformed and
# merge/anchor edge inputs. The YAMLError branches in check() never
# print parser messages, so the engines' different error texts
# cannot reach this gate's output.
_LoaderBase = getattr(yaml, 'CSafeLoader', yaml.SafeLoader)


class NoDupLoader(_LoaderBase):
    """SafeLoader that rejects duplicate mapping keys (PyYAML otherwise
    silently keeps the last value, which lets a second `name:` line smuggle
    a wrong name past a first-match check)."""

    def construct_mapping(self, node, deep=False):
        self._scan_pairs(node)
        self.flatten_mapping(node)
        return super().construct_mapping(node, deep=deep)

    def _scan_pairs(self, node):
        """Reject duplicate explicit keys in this mapping and, recursively,
        inside inline merge operands (flattening would otherwise dissolve
        an operand's own duplicates before they are constructed). Merge
        vs explicit overrides stay legal per YAML spec; aliased operands
        are scanned at their anchor definition site."""
        keys = []
        merges = 0
        for key_node, value_node in node.value:
            if key_node.tag == "tag:yaml.org,2002:merge":
                merges += 1
                if merges > 1:
                    raise ValueError("duplicate key '<<' in mapping")
                operands = value_node.value if isinstance(value_node, yaml.SequenceNode) else [value_node]
                for operand in operands:
                    if isinstance(operand, yaml.MappingNode):
                        self._scan_pairs(operand)
                continue
            if key_node.value == "=" and key_node.tag in ("tag:yaml.org,2002:value", "tag:yaml.org,2002:str"):
                key = _VALUE_KEY
            else:
                key = self.construct_object(key_node, deep=True)
            if key in keys:
                raise ValueError(f"duplicate key {key!r} in mapping")
            keys.append(key)


def _strip_comments(text):
    """Remove HTML comments outside code fences, preserving line
    positions (a removed span leaves its newlines behind), so the
    header anchor still measures physical lines and a literal `<!--`
    inside a fence is left alone."""
    out = []
    fence = None
    fence_run_col = None
    in_comment = False
    for line in text.split("\n"):
        track = line
        qm = re.match(r"^ {0,3}>[ \t]?(.*)$", line)
        if qm:
            track = qm.group(1)
        if fence is not None and fence_run_col is not None and track.strip():
            lead = track[:len(track) - len(track.lstrip())]
            if len(lead.expandtabs(4)) < fence_run_col:
                fence, fence_run_col = None, None
        if not in_comment:
            new_fence, is_fence_line = _fence_transition(fence, track)
            if is_fence_line:
                if fence is None:
                    lm = re.match(r"^(\s*)(?:[-*+]|\d{1,9}[.)])\s+", track)
                    fence_run_col = len(track[:lm.end()].expandtabs(4)) if lm else None
                fence = new_fence
                out.append(line)
                continue
            if fence is not None:
                out.append(line)
                continue
        if in_comment:
            end = line.find("-->")
            if end < 0:
                out.append("")
                continue
            line = line[end + 3:]
            in_comment = False
        if fence is None:
            parts = []
            rest = line
            while True:
                start = rest.find("<!--")
                if start < 0:
                    parts.append(rest)
                    break
                end = rest.find("-->", start)
                parts.append(rest[:start])
                if end < 0:
                    in_comment = True
                    break
                rest = rest[end + 3:]
            line = "".join(parts)
        out.append(line)
        prev = fence
        fence, is_fence_line = _fence_transition(fence, line)
        if is_fence_line and prev is None and fence is not None:
            lm = re.match(r"^(\s*)(?:[-*+]|\d{1,9}[.)])\s+", line)
            fence_run_col = len(line[:lm.end()].expandtabs(4)) if lm else None
    return "\n".join(out)


def header_block(text):
    """The leading blockquote block (the port header). Header claims are
    searched here, not in the full text, so a version mentioned in prose
    or in the body cannot mask a wrong or absent header version."""
    lines = text.split("\n")
    start = next((i for i, l in enumerate(lines) if re.match(r"^ {0,3}>", l)), None)
    if start is None or start > 2:
        return ""
    state = None
    state_run_col = None
    for l in lines[:start]:
        if state is not None and state_run_col is not None and l.strip():
            lead = l[:len(l) - len(l.lstrip())]
            if len(lead.expandtabs(4)) < state_run_col:
                state, state_run_col = None, None
        prev = state
        state, is_fence_line = _fence_transition(state, l)
        if is_fence_line and prev is None and state is not None:
            lm = re.match(r"^(\s*)(?:[-*+]|\d{1,9}[.)])\s+", l)
            state_run_col = len(l[:lm.end()].expandtabs(4)) if lm else None
    if state is not None and state_run_col is not None:
        qlead = lines[start][:len(lines[start]) - len(lines[start].lstrip())]
        if len(qlead.expandtabs(4)) < state_run_col:
            state = None
    if state is not None:
        return ""
    out = []
    for l in lines[start:]:
        m = re.match(r"^ {0,3}>[ \t]?(.*)$", l)
        if not m:
            break
        out.append(m.group(1))
    return "\n".join(out)


def _fence_transition(fence, text):
    """CommonMark fence tracking: `fence` is (char, length, run column,
    opened-in-list) or None. Returns the new state after a line whose
    content (after any quote prefix) is `text`. A fence opens on a run
    of >= 3 backticks/tildes (after an optional list marker) and closes
    only on a run of the same char, at least as long, with nothing after
    it; a fence opened inside a list item may close at the item's
    content indentation."""
    lead = text[:len(text) - len(text.lstrip())]
    lead_cols = len(lead.expandtabs(4))
    stripped = text.lstrip()
    lm = None
    if fence is None:
        lm = re.match(r"^(?:[-*+]|\d{1,9}[.)])\s+", stripped)
    body = stripped[lm.end():] if lm else stripped
    m = re.match(r"^(`{3,}|~{3,})(.*)$", body)
    if fence is None:
        if lead_cols > 3:
            return fence, False
        if not m:
            return fence, False
        run, rest = m.group(1), m.group(2)
        if run[0] == "`" and "`" in rest:
            return fence, False
        run_col = lead_cols + (len(stripped) - len(body))
        return (run[0], len(run), run_col, bool(lm)), True
    char, length, run_col, in_list = fence
    if not m:
        return fence, False
    run, rest = m.group(1), m.group(2)
    indent_ok = lead_cols <= 3 or (in_list and lead_cols <= run_col + 3)
    if indent_ok and run[0] == char and len(run) >= length and not rest.strip():
        return None, True
    return fence, True


def unfenced(block):
    """Drop lines inside a quoted code fence (``` or ~~~) within the
    header block — claims quoted as code examples are not the header."""
    out, fence = [], None
    fence_list_indent = None
    for content in block.split("\n"):
        if content.lstrip().startswith(">"):
            continue
        if fence is not None and fence_list_indent is not None and content.strip():
            lead = content[:len(content) - len(content.lstrip())]
            if len(lead.expandtabs(4)) < fence_list_indent:
                fence, fence_list_indent = None, None
        prev_fence = fence
        fence, is_fence_line = _fence_transition(fence, content)
        if is_fence_line:
            if prev_fence is None and fence is not None:
                lm = re.match(r"^(\s*)(?:[-*+]|\d{1,9}[.)])\s+", content)
                fence_list_indent = len(content[:lm.end()].expandtabs(4)) if lm else None
            continue
        if fence is None:
            lead = content[:len(content) - len(content.lstrip())]
            if len(lead.expandtabs(4)) >= 4:
                continue
            out.append(content)
    return "\n".join(out)


def body_lines(text):
    lines = text.split("\n")
    if lines and lines[0].rstrip() == "---":
        for i in range(1, len(lines)):
            if lines[i].rstrip() == "---" and not lines[i][:1].isspace():
                lines = lines[i + 1:]
                break
    # Setext title: up to three consecutive text lines at the very start,
    # immediately followed (no blank line) by an underline of = or -.
    setext = False
    start = next((i for i, l in enumerate(lines) if l.strip()), None)
    if start is not None:
        j = start
        texts = 0
        fence_state = None
        while j < len(lines) and lines[j].strip() and not re.match(r"^ {0,3}#{1,6}(\s|$)", lines[j]) and not re.match(r"^ {0,3}>", lines[j]):
            if re.match(r"^ {0,3}(=+|-+)\s*$", lines[j]):
                break
            fence_state, is_fence_line = _fence_transition(fence_state, lines[j])
            if is_fence_line or fence_state is not None:
                texts = 0
                break
            texts += 1
            j += 1
        if texts and j < len(lines) and re.match(r"^ {0,3}(=+|-+)\s*$", lines[j]):
            setext = True
    out = [l for l in lines if l.strip()]
    if setext:
        return out
    fence = None
    fence_list_indent = None
    in_comment = False
    for i, l in enumerate(out):
        if fence is not None and fence_list_indent is not None:
            lead = l[:len(l) - len(l.lstrip())]
            if len(lead.expandtabs(4)) < fence_list_indent:
                fence, fence_list_indent = None, None
        prev_fence = fence
        fence, is_fence_line = _fence_transition(fence, l)
        if is_fence_line:
            if prev_fence is None and fence is not None:
                lm = re.match(r"^(\s*)(?:[-*+]|\d{1,9}[.)])\s+", l)
                fence_list_indent = len(l[:lm.end()].expandtabs(4)) if lm else None
            continue
        was_in_comment = in_comment
        if "<!--" in l and "-->" not in l.split("<!--", 1)[1]:
            in_comment = True
        elif "-->" in l:
            in_comment = False
        if fence is None and not was_in_comment and re.match(r"^ {0,3}#{1,6}(?:\s|$)", l):
            del out[i]
            break
    return out


def check(skills_dir, upstream_dir):
    failures = []
    notes = []
    fallbacks = 0
    try:
        present = {d for d in os.listdir(skills_dir)
                   if d.startswith("pstack_") and os.path.isdir(os.path.join(skills_dir, d))}
    except OSError as e:
        return [f"skills dir unreadable ({type(e).__name__})"], [], 0
    for name in sorted(set(REGISTRY) - present):
        failures.append(f"{name}: MISSING (registered port folder not found)")
    for name in sorted(present - set(REGISTRY)):
        failures.append(f"{name}: UNREGISTERED (folder not in the registry)")
    for folder, (base_file, version, cls) in sorted(REGISTRY.items()):
        path = os.path.join(skills_dir, folder)
        if not os.path.isdir(path):
            if folder in present:
                failures.append(f"{folder}: registered folder vanished before validation")
            continue
        skill_path = os.path.join(path, "SKILL.md")
        yaml_path = os.path.join(path, "skill.yaml")
        if not os.path.isfile(skill_path):
            failures.append(f"{folder}: SKILL.md missing")
            continue
        try:
            text = open(skill_path, encoding="utf-8").read()
        except (UnicodeDecodeError, OSError) as e:
            failures.append(f"{folder}: SKILL.md unreadable ({type(e).__name__})")
            continue
        if cls != "ORIGINAL":
            header = unfenced(header_block(_strip_comments(text)))
            versions = [v.rstrip("._") for v in re.findall(r"upstream[\s:]+[*_`]*?(v[0-9][\w.+-]*)", header)]
            versions += [v.rstrip("._") for v in re.findall(r"\b(v[0-9]+\.[0-9]+\.[0-9]+[\w.+-]*)", header)]
            if not versions:
                failures.append(f"{folder}: header carries no upstream version")
            elif any(v != version for v in versions):
                failures.append(f"{folder}: header version(s) {sorted(set(versions))} != registry {version}")
            src = re.search(r"Source: (https://\S+)", header)
            host = None
            if src:
                try:
                    parts = urlsplit(src.group(1))
                    host = parts.hostname
                    _ = parts.port
                    if host != "github.com" or not parts.path.startswith("/cursor/plugins/"):
                        host = None
                except ValueError:
                    host = None
            if not host:
                failures.append(f"{folder}: header carries no Source URL")
            attr = "Original by Lauren Tan (@poteto), MIT License"
            attr_ok = False
            for l in header.split("\n"):
                if attr in l:
                    pre = l.split(attr)[0]
                    if "`" not in pre and not re.search(r"\b(not|never|false|denied|denies|deny)\b|n['’]t\b", pre, re.I):
                        attr_ok = True
            if not attr_ok or "Not Original by" in header:
                failures.append(f"{folder}: header carries no attribution line")
        if not os.path.isfile(yaml_path):
            failures.append(f"{folder}: skill.yaml missing")
        else:
            try:
                ytext = open(yaml_path, encoding="utf-8").read()
            except (UnicodeDecodeError, OSError) as e:
                failures.append(f"{folder}: skill.yaml unreadable ({type(e).__name__})")
                ytext = None
            if ytext is not None:
                parsed = _UNSET = object()
                try:
                    docs = list(yaml.load_all(ytext, Loader=NoDupLoader))
                except ValueError as e:
                    failures.append(f"{folder}: skill.yaml {e}")
                except yaml.YAMLError:
                    ylines = re.split(r"\r\n|\r|\n|\x85|\u2028|\u2029", ytext)
                    strict = re.match(r"^(?:(?:&\S+|!\S+)\s+){0,2}(?:\"name\"|'name'|name)\s*:\s*(\S+?)\s*$", ylines[0]) if ylines else None
                    name_key = r"(?:(?:&\S+|!\S+)\s+){0,2}(?:\"name\"|'name'|name)"
                    loose = sum(1 for l in ylines
                                if re.match(r"^\s*(?:\?\s*)?" + name_key + r"\s*:", l)
                                or re.match(r"^\?\s+" + name_key + r"\s*(?:#.*)?$", l)
                                or re.match(r"^\s*\*\S+\s*:", l)
                                or re.match(r"^\?\s+\*\S+\s*(?:#.*)?$", l))
                    for i, l in enumerate(ylines):
                        if re.match(r"^\?\s*(?:(?:&\S+|!\S+)\s*){0,2}(?:[|>](?:[+-][1-9]?|[1-9][+-]?)?\s*)?(?:#.*)?$", l):
                            j = i + 1
                            while j < len(ylines) and (not ylines[j].strip() or ylines[j].lstrip().startswith("#")
                                                       or re.match(r"^\s*(?:(?:&\S+|!\S+)\s*){1,2}(?:#.*)?$", ylines[j])):
                                j += 1
                            if j < len(ylines) and re.match(r"^\s*\*\S+\s*(?:#.*)?$", ylines[j]):
                                loose += 1
                            elif j < len(ylines) and re.match(r"^\s*" + name_key + r"\s*(?:#.*)?$", ylines[j]):
                                loose += 1
                    folded = len(ylines) > 1 and ylines[1][:1] in (" ", "\t")
                    if strict is None or loose != 1 or folded:
                        failures.append(f"{folder}: skill.yaml name line is not a single unfolded first line (line check, unparseable file)")
                    elif strict.group(1) != folder:
                        failures.append(f"{folder}: skill.yaml name {strict.group(1)} != folder name")
                    else:
                        fallbacks += 1
                        notes.append(f"{folder}: skill.yaml is not strict YAML — name matched by line check only (top-level name unverified)")
                except Exception as e:
                    failures.append(f"{folder}: skill.yaml could not be parsed ({type(e).__name__})")
                else:
                    if len(docs) != 1:
                        failures.append(f"{folder}: skill.yaml holds {len(docs)} YAML documents")
                    else:
                        parsed = docs[0]
                if parsed is not _UNSET:
                    if not isinstance(parsed, dict) or "name" not in parsed:
                        failures.append(f"{folder}: skill.yaml carries no name field")
                    elif parsed["name"] != folder:
                        failures.append(f"{folder}: skill.yaml name {parsed['name']} != folder name")
        if cls == "VERBATIM":
            base_path = os.path.join(upstream_dir, base_file)
            if not os.path.isfile(base_path):
                failures.append(f"{folder}: baseline snapshot {base_file} missing")
                continue
            try:
                base = body_lines(open(base_path, encoding="utf-8").read())
            except (UnicodeDecodeError, OSError) as e:
                failures.append(f"{folder}: baseline snapshot {base_file} unreadable ({type(e).__name__})")
                continue
            port_set = set(body_lines(text))
            missing = [l for l in base if l not in port_set]
            if missing:
                failures.append(f"{folder}: {len(missing)} baseline body line(s) absent from the port, first: {missing[0][:80]!r}")
    return failures, notes, fallbacks


def main(argv):
    skills_dir = DEFAULT_SKILLS
    upstream_dir = DEFAULT_UPSTREAM
    args = argv[1:]
    while args:
        if args[0] in ("--skills-dir", "--upstream-dir"):
            if len(args) < 2 or args[1].startswith("--"):
                print(f"RESULT: FAIL ({args[0]} needs a value)")
                return 1
            if args[0] == "--skills-dir":
                skills_dir = args[1]
            else:
                upstream_dir = args[1]
            args = args[2:]
        else:
            print(f"unknown argument: {args[0]}")
            return 1
    failures, notes, fallbacks = check(skills_dir, upstream_dir)
    for f in failures:
        print("FAIL", f)
    for note in notes:
        print("NOTE", note)
    n = len(REGISTRY)
    if failures:
        fb = f", {fallbacks} by line-check fallback" if fallbacks else ""
        print(f"RESULT: FAIL ({len(failures)} problem(s) over {n} registered ports, {len(notes)} note(s){fb})")
        return 1
    originals = sum(1 for _, _, cls in REGISTRY.values() if cls == "ORIGINAL")
    yaml_part = f"yaml: {n - fallbacks} parsed, {fallbacks} by line-check fallback" if fallbacks else "yaml verified for all"
    print(f"RESULT: ALL PASS ({n} registered items: headers verified for {n - originals} (ORIGINAL items exempt), {yaml_part}; body line-presence verified for VERBATIM items; {len(notes)} note(s))")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
````

EOF::PSTACK_BACKUP_SKILL_LINT::v009
