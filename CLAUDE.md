# Instructions for AI coding tools

Follow **`AGENTS.md`** and **`docs/NEVER_OVERWRITE_USER_EDITS.md`**.

**Hard rule:** never overwrite the user’s edits — including **unsaved editor-buffer** text. Before editing narrations, tell the user to **Save (Cmd+S)**. Re-read disk; surgical edits only; spelling via `scripts/surgical_replace.py`.

See: `.cursor/rules/never-overwrite-user-edits.mdc`, `.cursor/hooks/guard_user_edits_pretool.py`, `.cursor/hooks/restore_wiped_narration_lines.py`.
