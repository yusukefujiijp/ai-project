"""Exact UTF-8 source ingestion and local evidence storage. No network calls."""

from __future__ import annotations

import hashlib
import json
import os
import tempfile
from bisect import bisect_right
from datetime import datetime, timezone
from pathlib import Path

from .contracts import LineRange, ReadMark, Snapshot, SourceInput, SourceRecord, TreeEntry, json_loads, repo_path


def now() -> str:
    return datetime.now(timezone.utc).isoformat(timespec="seconds").replace("+00:00", "Z")


def sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def file_sha256(path: Path) -> str:
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def git_blob_sha(data: bytes) -> str:
    return hashlib.sha1(b"blob " + str(len(data)).encode("ascii") + b"\0" + data).hexdigest()


def json_bytes(value) -> bytes:
    if hasattr(value, "to_dict"):
        value = type(value).from_dict(value.to_dict()).to_dict()
    return (json.dumps(value, ensure_ascii=False, indent=2, allow_nan=False) + "\n").encode("utf-8")


def local_path(root: Path, relative: str) -> Path:
    repo_path(relative)
    root = root.resolve()
    path = root
    for part in relative.split("/"):
        path = path / part
        if path.is_symlink():
            raise ValueError(f"symlink is not allowed in run storage: {relative}")
    if not path.resolve().is_relative_to(root):
        raise ValueError("path escapes run directory")
    return path


def atomic_bytes(path: Path, data: bytes) -> None:
    if path.is_symlink():
        raise ValueError("refusing to replace a symlink")
    path.parent.mkdir(parents=True, exist_ok=True)
    fd, temporary = tempfile.mkstemp(prefix=".ark-write-", dir=path.parent)
    try:
        with os.fdopen(fd, "wb") as stream:
            stream.write(data)
            stream.flush()
            os.fsync(stream.fileno())
        os.replace(temporary, path)
    finally:
        if os.path.exists(temporary):
            os.unlink(temporary)


def write_json(root: Path, name: str, value) -> None:
    atomic_bytes(local_path(root, name), json_bytes(value))


def read_model(root: Path, name: str, model):
    return model.from_dict(json_loads(local_path(root, name).read_text(encoding="utf-8")))


def merged_ranges(ranges: list[LineRange]) -> list[tuple[int, int]]:
    merged: list[tuple[int, int]] = []
    for r in sorted(ranges, key=lambda item: (item.start, item.end)):
        if merged and r.start <= merged[-1][1] + 1:
            merged[-1] = (merged[-1][0], max(merged[-1][1], r.end))
        else:
            merged.append((r.start, r.end))
    return merged


class DeclaredReading:
    """Snapshot of one source's declarations, merging marks only within each reviewer."""

    def __init__(self, record: SourceRecord):
        by_reviewer: dict[str, list[LineRange]] = {}
        for mark in record.read_marks:
            by_reviewer.setdefault(mark.reviewer, []).extend(mark.ranges)
        self._ranges = [merged_ranges(ranges) for ranges in by_reviewer.values()]
        if not record.read_marks:
            self.coverage = "not-declared"
        elif record.line_count == 0 or any((1, record.line_count) in ranges for ranges in self._ranges):
            self.coverage = "full-declared"
        else:
            self.coverage = "partial-declared"

    def covers(self, lines: LineRange) -> bool:
        for ranges in self._ranges:
            # Disjoint per reviewer: only the last range starting at or before the citation can cover it.
            i = bisect_right(ranges, lines.start, key=lambda pair: pair[0])
            if i and lines.start <= lines.end <= ranges[i - 1][1]:
                return True
        return False


def read_coverage(record: SourceRecord) -> str:
    return DeclaredReading(record).coverage


def covers(record: SourceRecord, lines: LineRange) -> bool:
    return DeclaredReading(record).covers(lines)


def check_mark(record: SourceRecord, mark: ReadMark) -> None:
    if mark.source_id != record.source_id:
        raise ValueError("read mark source identity mismatch")
    if record.line_count and not mark.ranges:
        raise ValueError("nonempty source needs explicit read ranges")
    if any(r.end > record.line_count for r in mark.ranges):
        raise ValueError("read range exceeds source")


class SourceTree:
    """Look up paths in one validated snapshot for the duration of one command."""

    def __init__(self, snapshot: Snapshot):
        self.repository = snapshot.repository
        self.commit = snapshot.commit
        self._remaining = iter(snapshot.entries)
        self._seen: dict[str, TreeEntry] = {}

    def find(self, path: str) -> TreeEntry | None:
        # Snapshot.check ensures unique paths. Only index as far as the command needs.
        if path not in self._seen:
            for entry in self._remaining:
                self._seen[entry.path] = entry
                if entry.path == path:
                    break
        return self._seen.get(path)


def build_source(snapshot: Snapshot | SourceTree, incoming: SourceInput) -> tuple[SourceRecord, bytes]:
    if incoming.repository != snapshot.repository or incoming.commit != snapshot.commit:
        raise ValueError("source repository/commit differs from snapshot")
    if isinstance(snapshot, SourceTree):
        entry = snapshot.find(incoming.path)
    else:
        entry = next((e for e in snapshot.entries if e.path == incoming.path), None)
    if entry is None:
        raise ValueError("source path is absent from the supplied complete snapshot")
    if entry.type != "blob" or entry.mode not in ("100644", "100755"):
        raise ValueError("only regular UTF-8 blobs are supported; symlinks/submodules are not followed")
    data = incoming.content.encode("utf-8")
    if incoming.blob_sha != entry.sha or git_blob_sha(data) != entry.sha:
        raise ValueError("Git blob mismatch: partial, normalized or different content is not a full source")
    if entry.size is not None and len(data) != entry.size:
        raise ValueError("source byte count differs from tree")
    record = SourceRecord(
        source_id=f"{incoming.commit}:{incoming.path}", repository=incoming.repository,
        commit=incoming.commit, path=incoming.path, blob_sha=incoming.blob_sha,
        sha256=sha256(data), byte_count=len(data), line_count=len(incoming.content.splitlines()),
        role=incoming.role, purpose=incoming.purpose,
    )
    return record, data


def verify_source(root: Path, snapshot: Snapshot | SourceTree, record: SourceRecord) -> None:
    data = local_path(root, f"objects/{record.blob_sha}").read_bytes()
    rebuilt, _ = build_source(snapshot, SourceInput(
        schema_version=1, repository=record.repository, commit=record.commit,
        path=record.path, blob_sha=record.blob_sha, content=data.decode("utf-8"),
        role=record.role, purpose=record.purpose,
    ))
    for key in ("source_id", "sha256", "byte_count", "line_count"):
        if getattr(rebuilt, key) != getattr(record, key):
            raise ValueError(f"source record mismatch: {record.path}: {key}")
    for mark in record.read_marks:
        check_mark(record, mark)
