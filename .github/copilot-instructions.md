# GitHub Copilot / AI instructions

Follow **`AGENTS.md`** and **`docs/NEVER_OVERWRITE_USER_EDITS.md`**.

**Hard rule — never overwrite user edits**, including unsaved editor-buffer text.

- Before narration edits: user must **Save (Cmd+S)** if they have unsaved changes.
- Re-read disk; change only the exact span requested.
- Spelling: `python scripts/surgical_replace.py`.
- Never restore an older AI draft over newer user text.

Cursor rule: `.cursor/rules/never-overwrite-user-edits.mdc`.  
Hooks: `guard_user_edits_pretool.py`, `restore_wiped_narration_lines.py`.
