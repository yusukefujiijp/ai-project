"""Identify fenced Markdown lines for the link and version checks."""
import re
from collections.abc import Iterable, Iterator

FENCE = re.compile(r" {0,3}(`{3,}|~{3,})")


def mark_fences(lines: Iterable[str]) -> Iterator[tuple[str, bool]]:
    """Mark both delimiters and their contents, through EOF if unclosed."""
    fence = ""
    for line in lines:
        match = FENCE.match(line)
        if not match:
            yield line, bool(fence)
            continue

        marker = match.group(1)
        tail = line[match.end():]
        if fence:
            # A closer must use the same character at least as many times.
            if marker.startswith(fence) and not tail.strip(" \t\r\n"):
                fence = ""
            yield line, True
        else:
            # Backtick fences cannot have backticks in their info string.
            if marker[0] == "~" or "`" not in tail:
                fence = marker
            yield line, bool(fence)
