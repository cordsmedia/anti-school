# Agent / AI notes

- **Project values and narration substance:** `INTENT_AND_VALUES.md`, `.cursor/rules/anti-school-narrations.mdc`
- **Voiceover file shape (VO vs appendix, cues, template):** `narrations/README.md`, `.cursor/rules/narration-voiceover-format.mdc`
- **VO rhythm (no academic paragraph dumps; stagger quotes; layer research beats):** `.cursor/rules/narration-voiceover-format.mdc` → section **“VO rhythm and research blocks”** — applies when editing **any** narration markdown, including legacy `formatted/` scripts without `## VOICEOVER`.
- **Video ideas (single central doc):** `NARRATION_IDEAS_AND_RESEARCH.md`. Add every new idea there as the next numbered §; never create a separate ideas file.
- **New narration skeleton:** `narrations/TEMPLATE_voiceover.md`
- **Structural reference for timestamps and cues:** `narrations/new/formatted/school_profits_formatted.md`
- **Format check:** Project hook in **`.cursor/hooks.json`** runs after Agent/Tab edits when the file contains `## VOICEOVER` (see Hooks output). Manual: `python scripts/check_narration_format.py <file.md>`
- **Clarity / anti-AI-slop pass:** Skill **`fix-narration-vo`** (`.cursor/skills/fix-narration-vo/SKILL.md`). Lint: `python scripts/lint_narration_vo_clarity.py <file.md>`. Rule: `.cursor/rules/narration-vo-clarity.mdc` (globs `narrations/**/*.md`). General for any anti-school script. When updating that skill/rule/lint from a chat: abstract corrections into cross-topic concepts — never paste one video’s thesis or phrase bans into them (see skill section **“When updating this skill”**). Finished scripts: `narrations/completed_videos/`.

Do not run `git commit` / `git push` unless the user asks. Work on one narration at a time under `narrations/`.

Do not read, search, or list `videos/` or `reference_videos/` (local media; excluded from Cursor context).
