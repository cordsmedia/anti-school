# Agent / AI notes

## Never overwrite user edits (hard rule — all tools)

**Postmortem:** `docs/NEVER_OVERWRITE_USER_EDITS.md`

The user edits files while agents run. **Do not clobber their changes.**

**Unsaved editor buffer:** Agents/hooks only see disk. Repo **forces Save** before narration edits: workspace autoSave (500ms) + hook Save All (⌥⌘S) then disk backup. If forced save fails, the hook asks you to Cmd+S before approve.

1. Rely on forced save / autoSave; if the hook asks, Save (Cmd+S) then approve.
2. **Re-read the target file from disk** immediately before every edit.
3. **Surgical patches only** — exact span asked for; never neighboring lines.
4. Spelling fixes: `python scripts/surgical_replace.py --file … --old 'typo' --new 'fix'`.
5. **KEEP** / user-authored wording stays **verbatim**.
6. After editing, spot-check that their recent lines are still there.

Cursor rule: `.cursor/rules/never-overwrite-user-edits.mdc`.  
Hooks: `force_editor_save.py` + `guard_user_edits_pretool.py` + `restore_wiped_narration_lines.py`.  
VO skill Pass 0: `.cursor/skills/fix-narration-vo/SKILL.md`.

---

- **Project values and narration substance:** `INTENT_AND_VALUES.md`, `.cursor/rules/anti-school-narrations.mdc`
- **Voiceover file shape (VO vs appendix, cues, template):** `narrations/README.md`, `.cursor/rules/narration-voiceover-format.mdc`
- **VO rhythm (no academic paragraph dumps; stagger quotes; layer research beats):** `.cursor/rules/narration-voiceover-format.mdc` → section **“VO rhythm and research blocks”** — applies when editing **any** narration markdown, including legacy `formatted/` scripts without `## VOICEOVER`.
- **Video ideas (single central doc):** `NARRATION_IDEAS_AND_RESEARCH.md`. Add every new idea there as the next numbered §; never create a separate ideas file.
- **New narration skeleton:** `narrations/TEMPLATE_voiceover.md`
- **Structural reference for timestamps and cues:** `narrations/new/formatted/school_profits_formatted.md`
- **Format check:** Project hook in **`.cursor/hooks.json`** runs after Agent/Tab edits when the file contains `## VOICEOVER` (see Hooks output). Manual: `python scripts/check_narration_format.py <file.md>`
- **VO writing (auto, no skill name required):** On any write/rewrite/fix of spoken narration, agents must follow **`write-narration-vo`** which loads **`script-writing`**, **`human-writing`**, and **`fix-narration-vo`** (under `.cursor/skills/`). Rule: `.cursor/rules/narration-vo-clarity.mdc` (globs `narrations/**/*.md`). Lint: `python scripts/lint_narration_vo_clarity.py <file.md>`. **Hard gate:** every new line must be natural English — verb must fit its object; read aloud before shipping. User does not need to type skill names. When updating clarity skill/rule/lint from a chat: abstract corrections into cross-topic concepts — never paste one video’s thesis or phrase bans into them. Finished scripts: `narrations/completed_videos/`.

Do not run `git commit` / `git push` unless the user asks. Work on one narration at a time under `narrations/`.

Do not read, search, or list `videos/` or `reference_videos/` (local media; excluded from Cursor context).
