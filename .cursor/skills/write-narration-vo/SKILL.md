---
name: write-narration-vo
description: >-
  Writes, drafts, rewrites, tightens, or punches up anti-school narration
  voiceover under narrations/. Use whenever the user asks to write, draft,
  rewrite, rephrase, fix, clean, improve, punch up, or replace spoken lines,
  beats, sections, outros, intros, or scripts in this repo — even if they do
  not name a skill. Also use for “make this sound better,” “this line sucks,”
  or any VO wording change.
---

# Write narration VO (auto stack)

Do **not** wait for the user to name skills. If they ask for spoken narration
wording in this repo, run this stack every time.

## Required reads (do these first, every time)

Read these files with the Read tool before drafting or editing VO lines:

1. `.cursor/skills/script-writing/SKILL.md` — write for the ear, breath lines, runtime
2. `.cursor/skills/human-writing/SKILL.md` — kill AI slop; concrete; read aloud
3. `.cursor/skills/fix-narration-vo/SKILL.md` — project clarity, causation, Pass 0
4. `INTENT_AND_VALUES.md` — do not soften project stance

Optional when delivery/cues matter: `.cursor/skills/voice-direction/SKILL.md`.

Also obey: `.cursor/rules/narration-voiceover-format.mdc`,
`.cursor/rules/never-overwrite-user-edits.mdc`, `AGENTS.md`.

## Conflict order

If instructions conflict:

1. User’s exact locked / KEEP / just-written lines (verbatim)
2. `INTENT_AND_VALUES.md` / anti-school rules (never soften)
3. `fix-narration-vo` (thesis, evidence, agents, anti-slop for this project)
4. `script-writing` + `human-writing` (spoken craft)
5. Format / cue layout rules

## Procedure

1. Save-first / Pass 0: protect unsaved user edits; re-read disk; surgical edits only.
2. **Skeleton from the user’s thesis:** section titles, title/filename intent, and first-30s claim before drafting prose. Mechanism/cost → proof → measurement. No researcher-frame spine.
3. Apply **script-writing** + **human-writing** to the spoken lines.
4. Apply **fix-narration-vo** passes (thesis/spine, agents, causation, attribution, quote budget, **natural English / verb–object fit**, lint).
5. **Spoken quotes:** before web hunting, run `python books/search_quotes.py` (see `AGENTS.md` and `books/quotes/OUTRO_QUERY_CHEATSHEET.md`). Use full bank text with id cited; no ellipsis mush; do not reuse a quote already in this VO unless the user asks. Default one strong quote per beat + narrator land line.
6. **Hard gate before shipping any new line:**
   - Say it aloud. Verb–object fit? Collocation finished?
   - Can a listener name every “that / those / the same / that age” from nearby lines?
   - Turn/bridge lines: full sentence that states **what happens**, not a topic pointer or bare setup.
   - If the user said replace / say something else / do not rephrase: ship a **different claim**, not a synonym.
   - No hollow “something …” placeholders; no false match between a study’s population and the people you name next.
   - Off-thesis research blocks: delete, do not park.
7. Run `python scripts/lint_narration_vo_clarity.py <file.md>` when editing a full file or large span; clear hits.
8. Spot-check that user-authored neighboring lines are still present unchanged.

## One narration at a time

Work on a single narration file/folder until done. Do not parallel-edit other scripts.
