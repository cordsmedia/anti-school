---
name: fix-narration-vo
description: >-
  Reviews and rewrites anti-school narration voiceover markdown for clear English,
  real causal chains, accurate attribution, and anti-AI-slop style. Use when the user
  asks to write, draft, fix, clean, review, rewrite, rephrase, punch up, or improve
  a narration/script under narrations/; after drafting VO; or when a script sounds
  vague, circular, academic, soft, or AI-written. Pair with script-writing and
  human-writing via write-narration-vo — user need not name skills.
---

# Fix narration VO (clarity pass)

Work on **one** narration file. Do not soften `INTENT_AND_VALUES.md`.

These rules apply to **any** anti-school script.

When this skill runs as part of a write/rewrite, also load
`.cursor/skills/script-writing/SKILL.md` and
`.cursor/skills/human-writing/SKILL.md` first (or use the umbrella
`write-narration-vo`). The user should not need to name any skill.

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

User edits get overwritten constantly; stop that. See `docs/NEVER_OVERWRITE_USER_EDITS.md`, `.cursor/rules/never-overwrite-user-edits.mdc`, `AGENTS.md`.

**Main causes:** (1) large section replaces from memory; (2) **unsaved editor buffer** wiped when agent writes disk — hooks cannot see unsaved text.

1. **Save-first:** if the user may have unsaved editor changes, tell them to Save (Cmd+S) before you edit.
2. **Re-read the file from disk** immediately before every patch.
3. **Surgical edits only.** Spelling: `python scripts/surgical_replace.py --file … --old 'typo' --new 'fix'`. Never include neighboring lines.
4. If `old_string` does not match disk, **stop** — re-read and patch current text.
5. User-authored / KEEP wording stays **verbatim**.
6. After the patch, spot-check that their recent lines are still unchanged.

Also while editing VO:

- Do **not** hard-wrap blockquotes into one-word / half-phrase lines. Quotes stay readable as normal quoted lines.
- Clarifying ≠ lengthening. Prefer a shorter clear line over a longer “explained” one.
- After VO changes that add/drop studies or claims: **sync** NOTES, academic refs, books list, and claim checklist in the same turn.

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

**No orphan demonstratives.** Do not say “that X,” “this Y,” or “the same stretch / those years / that age” unless the listener can name the referent from the lines just above. If they would ask “which one?” or “what age?”, put the noun (and number/range if needed) in the line.

**No hollow placeholders.** Do not park meaning on empty abstractions the ear cannot picture (e.g. “something real,” “something useful,” or a vague stand-in for effort). Either **name the concrete thing** or use a **clear general noun** that still carries content. Vague + soft is not “more general.”

**Poetic time / place metaphors must decode.** Lines about years “waiting,” “going quiet,” being “saved,” and similar only pass if a listener can restate the concrete claim in plain words. If they cannot, state the fact instead of the metaphor.

**Honor the user’s framing.** If they correct belief vs emotion, identity vs mood, or any other precise wording, use **their** words. Do not swap in a softer near-synonym.

**Test:** If a listener asks “what does that mean?” or “what does ‘it/keeps/that’ point to?”, the line fails.

## Pass 2 — Grammar, agents, and natural English

- Every sentence needs a clear **who did what**.
- No dangling “then mistook…”, “named what…”, “changed how they can try”.
- Prefer short spoken lines; full sentences over fragment stacks that don’t parse aloud.
- No colon+list that looks like it defines the wrong thing.
- When combining studies, state authorship honestly (who ran which study). Do not merge two papers under one name by accident.
- Strip empty hedges the user rejects (e.g. pointless “just”) when they weaken a hard claim.

**Natural English (hard gate — do this before keeping any new line):**

1. **Verb–object fit.** The verb must be one a native speaker would actually use with that object. If the pairing sounds wrong when said aloud, rewrite the verb (or the object) — do not keep a “clever” parallel that breaks English.
2. **Finish the collocation.** Phrasal verbs and fixed phrases need their ordinary completion (particle, preposition, or object). A truncated phrase that “almost” sounds right is still broken English.
3. **No empty possession.** Do not write “got his / got hers / got theirs” + a time-span or abstract noun unless the noun is named in that sentence (what did they get?). Prefer plain “had / spent / was free for …” with the thing named.
4. **Ordinary collocations over forced symmetry.** Parallel stacks are fine only when each line is grammatical on its own. Never stretch a verb across objects it cannot take just to keep a pattern. Prefer a plain noun + ordinary verb over a forced verb+adverb that no one would say.
5. **Turn lines state the outcome.** A bridge, button, or pivot after evidence must be a **full spoken sentence that says what happens** — not a tour-guide fragment (“look at X”), not a bare imperative with no result, not a restatement that only echoes the beat above.
6. **Replace means replace.** When the user rejects a line and says rewrite / replace / say something else / do not rephrase: **do not** ship a synonym of the same claim. Advance the beat with a **different** concrete claim.
7. **Read-aloud fail = rewrite.** If you would not say the line to a person across a table, it is not VO-ready. Fix it before the user has to. Load this skill stack before shipping; do not guess lines from memory of “what sounds punchy.”

**Test:** For every new or edited spoken line, ask: “Would a careful native speaker say this exact verb with this exact object?” If no, change it. Also ask: “If they ask what ‘that/those/the same’ refers to, can I answer from this line alone?”

## Pass 3 — Thesis, causation, and evidence scope

**Skeleton before prose.** Before drafting full VO, write the section titles from the **user’s** indictment. Title, filename, intro, spine, research, and outro must all serve that same claim. If a section is named after a researcher’s frame, a secondary metaphor, or “what the literature measures,” kill or rename it until the outline only advances the user’s point.

**Keep the user’s fundamentals central.** When they name a core claim for the script, that claim stays structural — intro, spine, research, outro, **filename/title, and section order**. Do not lead with a secondary frame when they named a primary one. Reorder and rename to match their framing. A polished mini-lecture around the wrong center is a failed draft.

**Open on the indictment.** The first spoken lines state the hard claim in plain verbs (what the system does to the child / the years / the mind). No atmosphere tour, no “this video asks,” no brochure warm-up, unless the user asked for that shape.

**Spine order (default):**

1. **Mechanism / concrete cost early** — what school does, and the life/time cost the listener can picture, before journal theater or century trends.
2. **Proof of the mechanism** — cases, critics, or lived pattern that make *free of school → result* (or *system act → harm*) unmistakable.
3. **Measurement that serves that claim** — studies and stats that prove the beat on screen.
4. **Rival academic explanations are not a section** — name them only if the user wants the contrast; never let the researcher’s preferred frame become the video’s spine.

**Causal order must match the mechanism.** Do not reverse cause and effect. Do not write circular lines (effect explained only by fear of the effect).

**Research must serve the current claim.** Adjacent “school is bad” studies are not automatic fits. If a beat does not advance the claim on screen, **delete the whole block** — even if the paper is real and harmful-sounding. “Also about school harm” is not enough. Prefer cutting minutes over stacking parallel research piles.

**No journal theater.** Do not open a research beat with venue, year, affiliation, or “their paper appeared in…”. Lead with the plain claim and the number the ear needs; name the author/venue only as needed for credibility, after the point lands.

**Stats sections must land the thesis link.** A research block that only reports ages, rates, or trends — with no spoken link to the script’s mechanism — is incomplete. Make the correlation explicit. Do **not** invent a false match: an age band, population, or institution in the paper must be the same kind of thing you name in the VO.

**No half-measure evidence.** If the user asks for research that supports a specific claim, find strong sources for that claim, or cut the beat. Do not pad with weak proxies. **Magnitude must match the claim** — a tiny effect is not evidence for a large structural cost.

**Match evidence type to the claim.** If the claim is about mind, ability, or real outcomes, prefer measures that fit (domain skill, real-world achievement, subject-specific strength) over stacking more of a narrow proxy the user already rejected as insufficient.

**Prefer patterns that generalize** over one-off outlier anecdotes unless the user wants the vignette. Cut “examples” that are not impressive enough to carry the claim.

**Case beats prove the mechanism.** For named people: (1) a result the listener respects, (2) free of school / free of the classroom, (3) an explicit land line that ties those years to that result. Do not open on biography logistics alone, and do not dump a résumé that never lands the thesis.

**Numbers: summarize unless the count is the point.** When the user asks for a summary, give the span and the load in a few lines — do not walk the arithmetic on air. When they give the correct inputs (years, day length, homework), use those; do not silently shrink the indictment.

**Do not contradict the project or the script.** Do not write lines that imply school content, ranking, or compulsory study produces the goods the project denies unless the user explicitly wants that framing. Do not insert the researcher’s rival explanation as if it were the video’s point, and do not “both-sides” a beat the user told you to cut.

**Author metaphors ≠ narrator facts.** Vivid phrases inside quotes stay in quotes. Narrator paraphrase uses ordinary language that matches the script’s framing.

## Pass 4 — Attribution and evidence

- Do not invent “teachers named X” for anti-school phrases; name the critic.
- State roles accurately once; do not repeat.
- Paraphrases must match the source; when a claim is surprising, prefer the author’s own sentence as a quote.
- Quotes that depend on a prior sentence need a **spoken setup** so words like “opposite,” “that,” or “this” have a referent.
- **Quote budget:** default **one strong quote per beat**. Prefer the full line that carries the claim over a critic montage. After the quote, the narrator lands the thesis in ordinary words (do not leave the quote to do all the work, and do not dilute it with soft paraphrase).
- Define necessary jargon once in plain words, then use the plain phrase. No journal voice in VO.
- VO usually does not need exact study counts; say “almost all” unless the number is the point.
- Do not insert soft caveats the user did not ask for when the beat is meant to hit.

## Pass 5 — Anti-AI rhetoric

Ban the “This is not X. It is Y.” / “Not a soft… That is…” pattern. State the point once. Costume / “wearing the mask of…” outros fail the same test — end on lasting harm or one hard attributed quote.

Ban soft brochure opens (“Look at a child…”, “Parents are sold…”, toddler-curiosity montages) unless the user asked for that angle. Open on a hard claim.

Kids are **trying**; do not imply laziness (hold back / freeze / won’t try).

Outros: prefer lasting harm and **one** hard closing quote over name-drop montage + study bullet dump, unless the user wants another shape.

## Pass 6 — Still obey existing project rules

- Values: `INTENT_AND_VALUES.md`, `.cursor/rules/anti-school-narrations.mdc`
- VO rhythm/cues: `.cursor/rules/narration-voiceover-format.mdc`
- Format layout (if `## VOICEOVER` present): `python scripts/check_narration_format.py <file.md>`
- When the user says a script is complete / asks to move it: `narrations/completed_videos/`

## Done when

1. Lint is clean.
2. Every line has a clear referent and agent — no orphan “that / those / the same / that age.”
3. Every new/edited line passes the **verb–object / natural English** gate (Pass 2), including finished collocations and full-sentence turn lines.
4. Causal chain matches the evidence and the user’s stated mechanism; research blocks state the thesis link without false category matches.
5. The user’s fundamental claims are still central — **title, section order, intro, and first 30s**, not only the outro. No section is built around a rival researcher frame.
6. Spine order is mechanism/cost → proof → measurement that earns its minutes; off-thesis research blocks were deleted, not parked.
7. Quotes are attributed, budgeted (not a montage), and followed by a narrator land line where needed; refs match current VO.
8. Script still sounds spoken (short lines, pauses), not a paper — and not a long hours-arithmetic dump unless asked.
9. No user-locked lines were overwritten.
10. Rejected lines were **replaced with a different claim**, not synonym-paraphrased.

## Examples

See [examples.md](examples.md) for before→after that illustrate these general rules.
