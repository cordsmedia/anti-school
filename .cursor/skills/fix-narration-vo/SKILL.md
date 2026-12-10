---
name: fix-narration-vo
description: >-
  Reviews and rewrites anti-school narration voiceover markdown for clear English,
  real causal chains, accurate attribution, and anti-AI-slop style. Use when the user
  asks to fix, clean, review, or rewrite a narration/script under narrations/; after
  drafting VO; or when a script sounds vague, circular, academic, or soft.
---

# Fix narration VO (clarity pass)

Work on **one** narration file. Do not soften `INTENT_AND_VALUES.md`.

These rules apply to **any** anti-school script.

## When updating this skill (or the clarity rule / lint / examples)

Chat corrections are fuel for **general** rules. Do not commit the last script’s vocabulary into the skill.

**Wrong (do not do this again):**
- Paste one video’s thesis, headings, or narrator lines into the skill as universal law
- Add lint bans / skill tables for specific phrases from the latest pass (topic words, study jargon from that file, one-off AI flubs unique to that draft)
- Turn “user rejected wording X on script Y” into “all scripts must say Z instead of X”

**Right:**
1. Read the user’s corrections across the chat
2. **Abstract** each one into a concept that would still matter on a different topic (profits, slavery, health, China, mobility, …)
3. Update the skill / rule / lint / examples with that concept only
4. If an example needs a concrete bad line, put it in `examples.md` under a **general** heading — never as a global ban list in `SKILL.md` or as a one-phrase lint rule unless the pattern recurs across many scripts

**Smell test:** If the new skill text would be nonsense or irrelevant on a script that is not about that topic, it does not belong here. Apply it only in the session for that file.

Same bar for `narration-vo-clarity.mdc`, `scripts/lint_narration_vo_clarity.py`, and `examples.md`.

## Pass 0 — Protect the user’s draft (do this every edit)

User edits get overwritten constantly; stop that.

1. **Re-read the file from disk** immediately before every patch. Do not edit from a stale buffer or an earlier turn’s copy.
2. **Surgical edits only** (`StrReplace` on the exact span). Never rewrite a whole section when fixing one line.
3. If the user says **KEEP**, pastes exact wording, or locks a line, keep that wording. Clarify around it; do not “improve” it away.
4. Do **not** hard-wrap blockquotes into one-word / half-phrase lines. Quotes stay readable as normal quoted lines.
5. Clarifying ≠ lengthening. Prefer a shorter clear line over a longer “explained” one.
6. After VO changes that add/drop studies or claims: **sync** NOTES, academic refs, books list, and claim checklist in the same turn.

## Run this first

```bash
python scripts/lint_narration_vo_clarity.py path/to/narration.md
```

Fix every hit. Re-run until clean. Then do the judgment passes below (the lint cannot catch all of them).

## Pass 1 — Plain English (no fake phrases)

Kill narrator coinages that are not normal English or have no clear referent.

| Ban / fix | Replace with |
|-----------|----------------|
| Invented metaphors (wreckage, shutdown, machinery, pipeline, costume, capture, habit of mind, thin slice of the mind, exam fear, …) | Name the concrete thing the listener already knows |
| Stats/paper voice (went with, related inversely, associated with, path/model jargon) | Plain verbs: had, scored lower, showed more, barely moved… |
| Field jargon (trait labels, methods slang, insider nouns) | Ordinary spoken words for the same fact |
| under higher pressure / under that fear | when pressure was higher / facing that fear |
| blank / freeze / hold back (as if kids quit trying) | Kids are trying; fear/shame/system pressure take capacity from the work |
| “the work”, “trying”, “those emotions”, “keeps”, “it”, “that” with no nearby noun | Name the object; **repeat the subject** |

**Institutions are not speakers.** Do not write “school talks / thinks / wants” as if the building had a mouth. Name the actors: adults, teachers, the system, the report card, the law, researchers.

**Referents the listener can hear:** Do not force the listener to remember the start of a long sentence to parse the end. If a verb or pronoun is far from its noun, repeat the noun.

**Honor the user’s framing.** If they correct belief vs emotion, identity vs mood, or any other precise wording, use **their** words. Do not swap in a softer near-synonym.

**Test:** If a listener asks “what does that mean?” or “what does ‘it/keeps/that’ point to?”, the line fails.

## Pass 2 — Grammar and agents

- Every sentence needs a clear **who did what**.
- No dangling “then mistook…”, “named what…”, “changed how they can try”.
- Prefer short spoken lines; full sentences over fragment stacks that don’t parse aloud.
- No colon+list that looks like it defines the wrong thing.
- When combining studies, state authorship honestly (who ran which study). Do not merge two papers under one name by accident.
- Strip empty hedges the user rejects (e.g. pointless “just”) when they weaken a hard claim.

## Pass 3 — Thesis, causation, and evidence scope

**Keep the user’s fundamentals central.** When they name a core claim for the script, that claim stays structural — intro, spine, research, outro. Do not bury it under a secondary theme pile.

**Causal order must match the mechanism.** Do not reverse cause and effect. Do not write circular lines (effect explained only by fear of the effect).

**Research must serve the current claim.** Adjacent “school is bad” studies are not automatic fits. If a beat does not advance the claim on screen, cut it — even if the paper is real and harmful-sounding.

**No half-measure evidence.** If the user asks for research that supports a specific claim, find strong sources for that claim, or cut the beat. Do not pad with weak proxies.

**Match evidence type to the claim.** If the claim is about mind, ability, or real outcomes, prefer measures that fit (domain skill, real-world achievement, subject-specific strength) over stacking more of a narrow proxy the user already rejected as insufficient.

**Prefer patterns that generalize** over one-off outlier anecdotes unless the user wants the vignette.

**Do not contradict the project or the script.** Do not write lines that imply school content, ranking, or compulsory study produces the goods the project denies (e.g. that schoolwork “makes them smarter”) unless the user explicitly wants that framing.

**Author metaphors ≠ narrator facts.** Vivid phrases inside quotes stay in quotes. Narrator paraphrase uses ordinary language that matches the script’s framing.

## Pass 4 — Attribution and evidence

- Do not invent “teachers named X” for anti-school phrases; name the critic.
- State roles accurately once; do not repeat.
- Paraphrases must match the source; when a claim is surprising, prefer the author’s own sentence as a quote.
- Quotes that depend on a prior sentence need a **spoken setup** so words like “opposite,” “that,” or “this” have a referent.
- Define necessary jargon once in plain words, then use the plain phrase. No journal voice in VO.
- VO usually does not need exact study counts; say “almost all” unless the number is the point.
- Do not insert soft caveats the user did not ask for when the beat is meant to hit.

## Pass 5 — Anti-AI rhetoric

Ban the “This is not X. It is Y.” / “Not a soft… That is…” pattern. State the point once.

Ban soft brochure opens (“Look at a child…”, “Parents are sold…”, toddler-curiosity montages) unless the user asked for that angle. Open on a hard claim.

Kids are **trying**; do not imply laziness (hold back / freeze / won’t try).

Outros: prefer lasting harm and one hard closing quote over name-drop montage + study bullet dump, unless the user wants another shape.

## Pass 6 — Still obey existing project rules

- Values: `INTENT_AND_VALUES.md`, `.cursor/rules/anti-school-narrations.mdc`
- VO rhythm/cues: `.cursor/rules/narration-voiceover-format.mdc`
- Format layout (if `## VOICEOVER` present): `python scripts/check_narration_format.py <file.md>`
- When the user says a script is complete / asks to move it: `narrations/completed_videos/`

## Done when

1. Lint is clean.
2. Every line has a clear referent and agent.
3. Causal chain matches the evidence and the user’s stated mechanism.
4. The user’s fundamental claims are still central.
5. Quotes are attributed; surprising claims are sourced; refs match current VO.
6. Script still sounds spoken (short lines, pauses), not a paper.
7. No user-locked lines were overwritten.

## Examples

See [examples.md](examples.md) for before→after that illustrate these general rules.
