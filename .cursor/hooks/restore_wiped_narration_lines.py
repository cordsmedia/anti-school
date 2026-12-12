#!/usr/bin/env python3
"""
afterFileEdit: if a narration file lost substantial lines vs the pre-edit backup,
restore the file from that backup so user lines are not permanently deleted.

Intentional large deletions by the user via the agent will also restore — that is
the safer failure mode given repeated accidental wipes. Re-apply intentional cuts
after confirming.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

HOOK_DIR = Path(__file__).resolve().parent
if str(HOOK_DIR) not in sys.path:
    sys.path.insert(0, str(HOOK_DIR))

from narration_edit_backup import (  # noqa: E402
    is_narration_path,
    latest_backup_path,
    missing_substantial_lines,
)


def main() -> None:
    raw = sys.stdin.read()
    try:
        data = json.loads(raw) if raw.strip() else {}
    except json.JSONDecodeError:
        sys.exit(0)

    file_path = data.get("file_path") or data.get("path") or ""
    if not file_path or not is_narration_path(file_path):
        sys.exit(0)

    target = Path(file_path)
    if not target.is_file():
        sys.exit(0)

    backup = latest_backup_path(target)
    if not backup.is_file():
        print(
            f"narration-edit-guard: no backup at {backup}",
            file=sys.stderr,
        )
        sys.exit(0)

    before = backup.read_text(encoding="utf-8", errors="replace")
    after = target.read_text(encoding="utf-8", errors="replace")
    missing = missing_substantial_lines(before, after)
    if not missing:
        sys.exit(0)

    # Wipe detected — restore disk from pre-edit backup
    target.write_text(before, encoding="utf-8")
    preview = " | ".join(line.strip()[:80] for line in missing[:5])
    print(
        "narration-edit-guard: RESTORED file from backup after detecting "
        f"{len(missing)} wiped substantial line(s). "
        f"Examples: {preview}. "
        "NOTE: unsaved editor-buffer-only lines cannot be restored from disk backup — "
        "always Save (Cmd+S) before approving agent edits.",
        file=sys.stderr,
    )
    sys.exit(0)


if __name__ == "__main__":
    main()
