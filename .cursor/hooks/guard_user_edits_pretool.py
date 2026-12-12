#!/usr/bin/env python3
"""
preToolUse: protect narration files from agent clobbering.

Before any narration mutation:
1. Force Cursor Save All (flush unsaved editor buffers to disk)
2. Snapshot disk to .cursor/edit-backups/
3. Allow surgical edits; ask on full-file Write / huge spans
"""
from __future__ import annotations

import json
import sys
from pathlib import Path
from typing import Any

HOOK_DIR = Path(__file__).resolve().parent
if str(HOOK_DIR) not in sys.path:
    sys.path.insert(0, str(HOOK_DIR))

from force_editor_save import force_save_all  # noqa: E402
from narration_edit_backup import is_narration_path, save_backup  # noqa: E402

REMIND_SUBSTR = (
    "AGENTS.md",
    "INTENT_AND_VALUES.md",
    "NARRATION_IDEAS_AND_RESEARCH.md",
    "CLAUDE.md",
    "copilot-instructions.md",
    "NEVER_OVERWRITE_USER_EDITS.md",
)

MAX_SAFE_SPAN_LINES = 12

AGENT_REMINDER = (
    "USER-EDIT GUARD: Forced Save All before this edit when possible. "
    "Re-read disk immediately before editing. Spelling fixes: "
    "python scripts/surgical_replace.py --file FILE --old 'exact typo' "
    "--new 'fix'. Never rewrite neighboring lines. "
    "Backups: .cursor/edit-backups/"
)


def _norm(path: str) -> str:
    return path.replace("\\", "/")


def _is_remind_path(path: str) -> bool:
    lowered = _norm(path)
    return is_narration_path(path) or any(
        token in lowered for token in REMIND_SUBSTR
    )


def _tool_name(payload: dict[str, Any]) -> str:
    for key in ("tool_name", "toolName", "tool", "name"):
        value = payload.get(key)
        if isinstance(value, str) and value.strip():
            return value.strip()
    tool = payload.get("tool")
    if isinstance(tool, dict):
        for key in ("name", "tool_name", "toolName"):
            value = tool.get(key)
            if isinstance(value, str) and value.strip():
                return value.strip()
    return ""


def _tool_input(payload: dict[str, Any]) -> dict[str, Any]:
    for key in ("tool_input", "toolInput", "input", "arguments", "args"):
        value = payload.get(key)
        if isinstance(value, dict):
            return value
    tool = payload.get("tool")
    if isinstance(tool, dict):
        for key in ("input", "arguments", "args"):
            value = tool.get(key)
            if isinstance(value, dict):
                return value
    return {}


def _path_from_input(tool_input: dict[str, Any]) -> str:
    for key in ("path", "file_path", "filePath", "target_notebook"):
        value = tool_input.get(key)
        if isinstance(value, str):
            return value
    return ""


def _line_count(*chunks: str) -> int:
    total = 0
    for chunk in chunks:
        if not chunk:
            continue
        total += chunk.count("\n") + 1
    return total


def _ask(message: str) -> dict[str, str]:
    return {
        "permission": "ask",
        "user_message": message,
        "agent_message": message + " " + AGENT_REMINDER,
    }


def decide(payload: dict[str, Any]) -> dict[str, str]:
    name = _tool_name(payload)
    tool_input = _tool_input(payload)
    path_str = _path_from_input(tool_input)
    path = Path(path_str) if path_str else None

    mutating = {
        "Write",
        "TabWrite",
        "CreateFile",
        "create_file",
        "StrReplace",
        "ApplyPatch",
        "EditNotebook",
        "search_replace",
    }
    if name not in mutating:
        return {"permission": "allow"}

    if path is not None and is_narration_path(path):
        save_ok, save_detail = force_save_all()
        backup = save_backup(path)
        backup_note = f"Disk backup: {backup}" if backup else "No disk file to backup yet."
        save_note = (
            f"Forced Save All: OK ({save_detail})."
            if save_ok
            else (
                f"Forced Save All FAILED ({save_detail}). "
                "If macOS blocked Accessibility for osascript/Cursor, enable it "
                "under System Settings → Privacy & Security → Accessibility. "
                "Workspace autosave (afterDelay) is also on as a backup."
            )
        )

        old_text = str(
            tool_input.get("old_string") or tool_input.get("oldString") or ""
        )
        new_text = str(
            tool_input.get("new_string") or tool_input.get("newString") or ""
        )
        if name == "ApplyPatch":
            old_text = str(tool_input.get("patch") or tool_input.get("diff") or "")
            new_text = ""
        span_lines = _line_count(old_text, new_text)

        # Full-file Write / huge spans: still require explicit approve.
        if name in {"Write", "TabWrite", "CreateFile", "create_file"}:
            return _ask(
                f"About to FULL-WRITE narration file {path}. {save_note} "
                f"{backup_note} High wipe risk — approve only if intentional."
            )
        if span_lines > MAX_SAFE_SPAN_LINES * 2:
            return _ask(
                f"About to edit narration file {path} with large span "
                f"(~{span_lines} lines). {save_note} {backup_note}"
            )

        if not save_ok:
            # Without a forced flush, require human confirm before mutating.
            return _ask(
                f"About to edit narration {path}. {save_note} {backup_note} "
                "Press Cmd+S yourself, then approve."
            )

        return {
            "permission": "allow",
            "agent_message": (
                f"Narration edit on {path}. {save_note} {backup_note} "
                + AGENT_REMINDER
            ),
        }

    if path_str and _is_remind_path(path_str):
        return {
            "permission": "allow",
            "agent_message": (
                f"Prefer tiny StrReplace for {path_str}. " + AGENT_REMINDER
            ),
        }

    return {"permission": "allow"}


def main() -> None:
    raw = sys.stdin.read()
    try:
        payload = json.loads(raw) if raw.strip() else {}
    except json.JSONDecodeError:
        print(json.dumps({"permission": "allow"}))
        sys.exit(0)

    if not isinstance(payload, dict):
        print(json.dumps({"permission": "allow"}))
        sys.exit(0)

    print(json.dumps(decide(payload)))
    sys.exit(0)


if __name__ == "__main__":
    main()
