#!/usr/bin/env python3
"""Check Recall Portal references and report newer source revisions for review.

Usage: python3 tools/check_recall_sources.py [--root DIR]
Reads the working tree only. Review notices do not fail the check.
"""
from __future__ import annotations

import argparse
import json
from collections.abc import Container
from functools import cache
from pathlib import Path

if __package__:
    from .check_json import no_duplicate_keys
else:
    from check_json import no_duplicate_keys

ITEMS = "ark-recall-portal/items.json"


def read_object(root: Path, rel: str) -> dict:
    path = Path(rel)
    if path.is_absolute() or ".." in path.parts or path.as_posix() != rel:
        raise ValueError("expected a repository-relative path")
    target = (root / path).resolve()
    if not target.is_relative_to(root) or not target.is_file():
        raise ValueError("path does not resolve to a file inside the repository")
    data = json.loads(target.read_text(encoding="utf-8"), object_pairs_hook=no_duplicate_keys)
    if not isinstance(data, dict):
        raise ValueError("expected a JSON object")
    return data


def valid_id(value: object) -> bool:
    return isinstance(value, str) and bool(value.strip())


def objects(rows, where: str, errors: list[str], *, required: bool = True):
    if not isinstance(rows, list) or (required and not rows):
        errors.append(f"{where}: expected {'a non-empty' if required else 'an'} array")
        return
    for i, row in enumerate(rows):
        if isinstance(row, dict):
            yield f"{where}[{i}]", row
        else:
            errors.append(f"{where}[{i}]: expected an object")


def index_by_id(rows, where: str, errors: list[str]) -> dict:
    index = {}
    for location, row in objects(rows, where, errors):
        key = row.get("id")
        if not valid_id(key):
            errors.append(f"{location}: missing or invalid id")
        elif key in index:
            errors.append(f"{location}: duplicate id {key!r}")
        else:
            index[key] = row
    return index


def check_ids(ids, targets: Container[str], where: str, errors: list[str]) -> None:
    if not isinstance(ids, list) or not ids:
        errors.append(f"{where}: expected a non-empty array of IDs")
        return
    for key in ids:
        if not valid_id(key) or key not in targets:
            errors.append(f"{where}: unresolved ID {key!r}")


def check(root: Path) -> tuple[list[str], list[str]]:
    root = root.resolve()
    errors, reviews = [], []
    try:
        portal = read_object(root, ITEMS)
    except (OSError, ValueError, RuntimeError) as exc:
        return [f"{ITEMS}: {exc}"], []
    scenes = index_by_id(portal.get("scenes"), f"{ITEMS}: scenes", errors)
    items = index_by_id(portal.get("items"), f"{ITEMS}: items", errors)

    @cache
    def load_record(path: str) -> tuple[object, object, frozenset[str], frozenset[str]] | str:
        # Cache validation messages for this check only. Let later references retry I/O errors.
        try:
            record = read_object(root, path)
        except ValueError as exc:
            return str(exc)
        context = record.get("source_context", {})
        if not isinstance(context, dict) or context.get("canonical_path", path) != path:
            return "path differs from source_context.canonical_path"
        # Keep only lookup fields, so the cache doesn't retain record bodies or rows.
        nodes = frozenset(index_by_id(record.get("nodes"), f"{path}: nodes", errors))
        sources = frozenset(index_by_id(record.get("sources"), f"{path}: sources", errors))
        return record.get("record_id"), record.get("revision"), nodes, sources

    def check_refs(owner: dict, location: str) -> None:
        for where, ref in objects(owner.get("source_refs"), f"{location}.source_refs", errors):
            path = ref.get("path")
            if not valid_id(path):
                errors.append(f"{where}: missing or invalid path")
                continue
            where = f"{where} -> {path}"
            try:
                loaded = load_record(path)
            except (OSError, RuntimeError) as exc:
                loaded = str(exc)
            if isinstance(loaded, str):
                errors.append(f"{where}: {loaded}")
                continue
            current_id, current, nodes, sources = loaded
            record_id = ref.get("record_id")
            if not valid_id(record_id) or record_id != current_id:
                errors.append(f"{where}: record_id {record_id!r} does not match {current_id!r}")
                continue
            check_ids(ref.get("node_ids"), nodes, f"{where} node_ids", errors)
            check_ids(ref.get("source_ids"), sources, f"{where} source_ids", errors)
            reviewed = ref.get("reviewed_revision")
            if any(type(n) is not int or n < 1 for n in (reviewed, current)):
                errors.append(f"{where}: reviewed_revision and revision must be positive integers")
            elif reviewed > current:
                errors.append(f"{where}: reviewed_revision {reviewed} exceeds revision {current}")
            elif reviewed < current:
                reviews.append(f"{where}: reviewed_revision {reviewed} -> revision {current}")

    for item_id, item in items.items():
        location = f"{ITEMS}: {item_id}"
        check_ids(item.get("scene_ids"), scenes, f"{location}.scene_ids", errors)
        check_refs(item, location)
        for field in ("episode_overrides", "corrections"):
            for where, entry in objects(item.get(field, []), f"{location}.{field}", errors, required=False):
                check_refs(entry, where)
    return errors, reviews


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[1])
    errors, reviews = check(parser.parse_args(argv).root)
    for error in errors:
        print(f"recall-sources: error: {error}")
    for review in reviews:
        print(f"recall-sources: review (要確認): {review}")
    return int(bool(errors))


if __name__ == "__main__":
    raise SystemExit(main())
