#!/usr/bin/env python3
"""Validate MAIYA AI task handoff JSON. Standard library only."""
from pathlib import Path
import json
import sys

ROOT = Path(__file__).resolve().parents[1]
REQUEST_KEYS = {"schema_version", "task_id", "created_at", "from", "to", "title", "goal", "constraints", "output_file"}
RESULT_KEYS = {"schema_version", "task_id", "from", "to", "status", "finished_at", "summary", "sources", "limitations"}

def validate(path, category):
    try:
        item = json.loads(path.read_text(encoding="utf-8"))
    except (ValueError, UnicodeError) as exc:
        return [f"{path}: invalid JSON: {exc}"]
    if not isinstance(item, dict):
        return [f"{path}: not an object"]
    errs = []
    keys = REQUEST_KEYS if category == "inbox" else RESULT_KEYS
    if missing := (keys - set(item)):
        errs.append(f"{path}: missing {sorted(missing)}")
    if item.get("schema_version") != "1.0":
        errs.append(f"{path}: unexpected schema version")
    if item.get("task_id") != path.stem:
        errs.append(f"{path}: task_id differs from filename")
    if category == "inbox":
        if item.get("from") != "chatgpt" or item.get("to") != "grokbot":
            errs.append(f"{path}: incorrect task direction")
        if item.get("output_file") != f"outbox/{path.name}":
            errs.append(f"{path}: incorrect output path")
    else:
        if item.get("from") != "grokbot" or item.get("to") != "chatgpt":
            errs.append(f"{path}: incorrect result direction")
        if item.get("status") not in {"completed", "blocked", "failed"}:
            errs.append(f"{path}: incorrect status")
    return errs

def main():
    errors = []
    count = 0
    for folder in ("inbox", "outbox"):
        for path in sorted((ROOT / folder).glob("*.json")):
            count += 1
            errors.extend(validate(path, folder))
    if errors:
        print("\n".join(errors), file=sys.stderr)
        return 1
    print(f"Validation passed: {count} JSON files")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
