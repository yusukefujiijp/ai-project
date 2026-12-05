"""Mechanical probes for the ordinary Living Review → Next Step → Next Query contract.

These checks encode only format that a regex/parser can decide. Judgment quality,
authority, and whether None is appropriate remain out of scope.
"""

from __future__ import annotations

import re
from dataclasses import asdict, dataclass

SECTION = re.compile(
    r"【(?P<title>Living Review(?::[^】]*)?|Next Step|Next Query)】",
)
NONE_LINE = re.compile(r"^- None$", re.M)
DEST_LINE = re.compile(r"^宛先：.+$", re.M)
FENCE = re.compile(r"```(?:text)?\n.*?\n```", re.S)


@dataclass(frozen=True)
class FormatCheck:
    code: str
    status: str  # pass | fail
    detail: str


def probe_continuation(text: str) -> list[FormatCheck]:
    """Probe an ordinary continuation answer for the shared triad contract."""
    checks: list[FormatCheck] = []
    titles = [m.group("title") for m in SECTION.finditer(text)]
    normalized = []
    for title in titles:
        if title.startswith("Living Review"):
            normalized.append("Living Review")
        elif title == "Next Step":
            normalized.append("Next Step")
        elif title == "Next Query":
            normalized.append("Next Query")

    def add(code: str, ok: bool, detail: str) -> None:
        checks.append(FormatCheck(code=code, status="pass" if ok else "fail", detail=detail))

    add("triad-present",
        normalized.count("Living Review") >= 1 and "Next Step" in normalized and "Next Query" in normalized,
        f"found sections: {titles}")

    if "Living Review" in normalized and "Next Step" in normalized and "Next Query" in normalized:
        lr = normalized.index("Living Review")
        ns = normalized.index("Next Step")
        nq = normalized.index("Next Query")
        add("triad-order", lr < ns < nq, f"order indexes lr={lr} ns={ns} nq={nq}")
        add("next-query-final", normalized[-1] == "Next Query", f"last section={normalized[-1]!r}")
    else:
        add("triad-order", False, "cannot order missing sections")
        add("next-query-final", False, "Next Query missing")

    # Slice Next Query body after its heading
    nq_match = re.search(r"【Next Query】", text)
    if not nq_match:
        add("next-query-body", False, "no Next Query heading")
        return checks

    body = text[nq_match.end():]
    # Stop at a later top-level 【...】 if any
    later = re.search(r"\n【", body)
    if later:
        body = body[: later.start()]

    if NONE_LINE.search(body.strip()) and body.strip() == "- None":
        add("none-form", True, "empty Next Query uses exact '- None'")
        add("copy-fence", True, "None form does not use a fence")
        add("destination-line", True, "None form has no destination line")
        return checks

    if NONE_LINE.search(body) and body.strip() != "- None":
        add("none-form", False, "None must be the only body line when used")
    else:
        add("none-form", True, "non-None body")

    fence_ok = FENCE.search(body) is not None
    add("copy-fence", fence_ok, "usable Next Query body must be one fenced copy block")
    dest_ok = DEST_LINE.search(body) is not None
    add("destination-line", dest_ok, "宛先： line required outside or beside the copy unit for ordinary Next Query")
    return checks


def score_continuation(text: str) -> dict:
    checks = probe_continuation(text)
    passed = sum(1 for c in checks if c.status == "pass")
    return {
        "passed": passed,
        "total": len(checks),
        "all_passed": all(c.status == "pass" for c in checks),
        "checks": [asdict(c) for c in checks],
    }
