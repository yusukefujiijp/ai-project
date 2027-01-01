"""Identify fenced Markdown lines for the link and version checks."""
import re
from collections.abc import Iterable, Iterator

FENCE = re.compile(r" {0,3}(`{3,}|~{3,})")
CLOSING_SPACE = re.compile(r"[ \t\r\n]*")


def mark_fences(lines: Iterable[str]) -> Iterator[tuple[str, bool]]:
    """Mark both delimiters and their contents, through EOF if unclosed."""
    fence = None
    for line in lines:
        # Only a space or a marker can start a fence. Skip the regex for prose.
        if not line or line[0] not in " `~" or not (match := FENCE.match(line)):
            yield line, fence is not None
            continue

        # Keep only offsets. A match would retain the whole line across skipped prose.
        start, end = match.span(1)
        del match
        marker = line[start]
        width = end - start
        if fence is not None:
            # A closer must use the same character at least as many times.
            opener, minimum = fence
            if marker == opener and width >= minimum:
                # Check where whitespace stops without backtracking on a bad suffix.
                if end == len(line) or CLOSING_SPACE.match(line, end).end() == len(line):
                    fence = None
            yield line, True
        else:
            # Backtick fences cannot have backticks in their info string.
            if marker == "~" or line.find("`", end) == -1:
                fence = marker, width
            yield line, fence is not None
