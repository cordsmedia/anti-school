#!/usr/bin/env python3
"""
Shared backup helpers for narration edit guards.

Backups live in .cursor/edit-backups/ (gitignored).
"""
from __future__ import annotations

import re
import time
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent.parent
BACKUP_DIR = REPO_ROOT / ".cursor" / "edit-backups"


def is_narration_path(path: str | Path) -> bool:
    lowered = str(path).replace("\\", "/")
    if "/narrations/" in lowered:
        return True
    parts = [part for part in lowered.split("/") if part]
    return "narrations" in parts


def backup_dir() -> Path:
    BACKUP_DIR.mkdir(parents=True, exist_ok=True)
    return BACKUP_DIR


def latest_backup_path(target: Path) -> Path:
    return backup_dir() / f"{target.name}.latest.md"


def save_backup(target: Path) -> Path | None:
    if not target.is_file():
        return None
    backup_dir()
    stamp = time.strftime("%Y%m%d-%H%M%S")
    stamped = backup_dir() / f"{target.name}.{stamp}.pre.md"
    data = target.read_bytes()
    stamped.write_bytes(data)
    latest = latest_backup_path(target)
    latest.write_bytes(data)
    # keep only the newest ~20 stamped backups per file
    stamped_backups = sorted(
        backup_dir().glob(f"{target.name}.*.pre.md"),
        key=lambda item: item.stat().st_mtime,
        reverse=True,
    )
    for stale in stamped_backups[20:]:
        try:
            stale.unlink()
        except OSError:
            pass
    return latest


_CONTENT_LINE = re.compile(r"[A-Za-z0-9\"']")


def substantial_lines(text: str) -> list[str]:
    result: list[str] = []
    for line in text.splitlines():
        stripped = line.strip()
        if len(stripped) < 8:
            continue
        if not _CONTENT_LINE.search(stripped):
            continue
        # Skip pure production cues
        if stripped.startswith("**[") and stripped.endswith("]**"):
            continue
        result.append(line.rstrip("\n"))
    return result


def missing_substantial_lines(before: str, after: str) -> list[str]:
    after_set = set(after.splitlines())
    missing: list[str] = []
    for line in substantial_lines(before):
        if line not in after_set:
            missing.append(line)
    return missing
