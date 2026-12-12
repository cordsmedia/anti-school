#!/usr/bin/env python3
"""
Replace an exact unique string in a file without rewriting neighboring lines.

Use this for spelling / one-line fixes on narrations so Cursor full-file Write
cannot wipe concurrent user edits.

Example:
  python scripts/surgical_replace.py \\
    --file narrations/new/foo.md \\
    --old 'persuing' \\
    --new 'pursuing'
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--file", required=True, type=Path)
    parser.add_argument("--old", required=True)
    parser.add_argument("--new", required=True)
    args = parser.parse_args()

    path: Path = args.file
    if not path.is_file():
        print(f"ERROR: file not found: {path}", file=sys.stderr)
        return 1

    old: str = args.old
    new: str = args.new
    if old == new:
        print("ERROR: --old and --new are identical", file=sys.stderr)
        return 1
    if not old:
        print("ERROR: --old is empty", file=sys.stderr)
        return 1

    text = path.read_text(encoding="utf-8")
    count = text.count(old)
    if count == 0:
        print(f"ERROR: old string not found in {path}", file=sys.stderr)
        return 1
    if count > 1:
        print(
            f"ERROR: old string found {count} times in {path}; make --old unique",
            file=sys.stderr,
        )
        return 1

    path.write_text(text.replace(old, new, 1), encoding="utf-8")
    print(f"OK: replaced 1 occurrence in {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
