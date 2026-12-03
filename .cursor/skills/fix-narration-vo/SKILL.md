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

## Run this first

```bash
python scripts/lint_narration_vo_clarity.py path/to/narration.md
```

Fix every hit. Re-run until clean. Then do the judgment passes below (the lint cannot catch all of them).

## Pass 1 — Plain English (no fake phrases)

Kill narrator coinages that are not normal English or have no clear referent.

| Ban / fix | Replace with |
|-----------|----------------|
| wreckage, shutdown, machinery, pipeline, costume, capture, habit of mind, thin slice of the mind, exam fear, fear under testing | Name the real thing: fear, shame, score, ranking, blank stare, etc. |
| locked on, pulls onto, went with, related inversely/negatively/positively, associated with | Real verbs: had, scored lower, showed more… |
| under higher pressure / under that fear | when pressure was higher / facing that fear |
| blank / freeze / hold back (as if kids quit trying) | Kids are trying; shame/fear take attention; they feel stupid |
| worksheets, age-grading, harder-feeling tests | schoolwork / leave school; year groups; tests students found harder |
| “the work”, “trying”, “those emotions”, “more threat” with no object | Name the object every time |

**Test:** If a listener asks “what does that mean?” the line fails.

## Pass 2 — Grammar and agents

- Every sentence needs a clear **who did what**.
- No dangling “then mistook…”, “named what…”, “changed how they can try”.
- Prefer short spoken lines; full sentences over fragment stacks that don’t parse aloud.
- No colon+list that looks like it defines the wrong thing (pressure: depression… → say “showed more depression…”).

## Pass 3 — Causal order (do not reverse)

Common AI reversal to reject:

- Wrong: fear → feel stupid
- Right (when shame/scores are the mechanism): **public scoring / ranking / shame → feel stupid → then fear of the next wrong answer**

Do not write circular lines (“feel stupid” built by “fear of looking stupid”).

Narrator must not treat “stupidity” as a real innate trait. Prefer **feel stupid** / trained shame. Keep Holt’s “learn to be stupid” **only inside his quote**, not as narrator fact.

## Pass 4 — Attribution and evidence

- Do not invent “teachers named X” for anti-school phrases; name the critic (Holt, Dennison, Gatto…).
- State roles accurately (e.g. Holt taught fifth grade) once; do not repeat.
- Paraphrases must match the source; when a claim is surprising, prefer the author’s own sentence as a quote.
- Research: define jargon once in plain words (what studies call “test anxiety” = fear of failing and being judged strong enough to wreck thinking/scores). Then use the plain phrase.
- VO usually does not need exact study counts (52 / 48); say “almost all” unless the number is the point.
- Do not insert soft caveats the user did not ask for (“cannot prove causation”) when the beat is meant to hit.

## Pass 5 — Anti-AI rhetoric

Ban the “This is not X. It is Y.” / “Not a soft… That is…” pattern. State the point once.

Ban soft brochure opens (“Look at a child…”, “Parents are sold…”, toddler-curiosity montages) unless the user asked for that angle. Open on a hard claim.

Kids are **trying**; do not imply laziness (hold back / freeze / won’t try).

Outros: permanent damage / lasting harm — not “I’m bad at math” performance self-talk — unless the user wants that angle. Prefer one hard closing quote over name-drop montage + study bullet dump.

## Pass 6 — Still obey existing project rules

- Values: `INTENT_AND_VALUES.md`, `.cursor/rules/anti-school-narrations.mdc`
- VO rhythm/cues: `.cursor/rules/narration-voiceover-format.mdc`
- Format layout (if `## VOICEOVER` present): `python scripts/check_narration_format.py <file.md>`

## Done when

1. Lint is clean.
2. Every line has a clear referent and agent.
3. Causal chain matches the evidence and the user’s stated mechanism.
4. Quotes are attributed; surprising claims are sourced.
5. Script still sounds spoken (short lines, pauses), not a paper.

## Examples

See [examples.md](examples.md) for before→after from real correction passes.
