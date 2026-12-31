"""Identify fenced Markdown lines for the link and version checks."""
import re
from collections.abc import Iterable, Iterator

FENCE = re.compile(r" {0,3}(`{3,}|~{3,})")


def mark_fences(lines: Iterable[str]) -> Iterator[tuple[str, bool]]:
    """Mark both delimiters and their contents, through EOF if unclosed."""
    fence = None
    for line in lines:
        # Only a space or a marker can start a fence. Skip the regex for prose.
        match = FENCE.match(line) if line and line[0] in " `~" else None
        if not match:
            yield line, fence is not None
            continue

        marker = match[1]
        tail = line[match.end():]
        if fence is not None:
            # A closer must use the same character at least as many times.
            if marker.startswith(fence) and not tail.strip(" \t\r\n"):
                fence = None
            yield line, True
        else:
            # Backtick fences cannot have backticks in their info string.
            if marker[0] == "~" or "`" not in tail:
                fence = marker
            yield line, fence is not None
