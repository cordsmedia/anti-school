# Why user edits keep getting deleted (and how we stop it)

## What happened

The user edits narration markdown in the IDE while the agent also patches the same file. Repeatedly, the user’s lines disappeared and older agent wording came back.

## Root causes

### 1. Section rewrite from memory

Large multi-line replace built from an earlier draft **re-pastes old agent wording** onto lines the user already fixed.

### 2. Stale read → patch

Patch planned from an earlier Read / memory instead of disk right now.

### 3. Full-file `Write`

Cursor often applies even a small StrReplace by writing the whole file. Anything not in that write is gone.

### 4. Unsaved editor buffer (critical)

**Hooks and agents cannot see unsaved editor text.** They only see disk.

If the user typed line 501 in the editor but has **not pressed Save**, and the agent writes to disk, the IDE can reload from disk and **destroy the unsaved buffer**. From the user’s point of view the agent “deleted” their line — and **no disk backup can restore it**, because it never hit disk.

## Hard rules

1. **Save is forced** before narration edits (autoSave + hook Save All). Do not edit hoping the buffer is already on disk.
2. Re-read disk immediately before the edit.
3. Surgical replace only — exact lines asked for.
4. Spelling: `python scripts/surgical_replace.py --file FILE --old 'typo' --new 'fix'`.
5. Spot-check user’s recent lines after every edit.
6. Restore user wording verbatim when they report a wipe.

## Repo enforcement

| Mechanism | Role |
|-----------|------|
| `.vscode/settings.json` | `files.autoSave: afterDelay` (500ms) — continuous buffer flush |
| `.cursor/hooks/force_editor_save.py` | AppleScript **Save All (⌥⌘S)** into Cursor |
| `.cursor/hooks/guard_user_edits_pretool.py` | Force save → disk backup → allow surgical edits; **ask** if save failed or edit is a full Write / huge span |
| `.cursor/hooks/restore_wiped_narration_lines.py` | After edit: if substantial **on-disk** lines vanished vs backup, restore from backup |
| `scripts/surgical_replace.py` | Unique one-string replace for typos |
| `.vscode/tasks.json` | Manual “Force Save All” task |

### Limits (honest)

- Forced Save All needs macOS **Accessibility** permission for `osascript` controlling Cursor. If denied, the hook falls back to ask + Cmd+S.
- Auto-restore only covers lines that were already on disk in the pre-edit backup.
