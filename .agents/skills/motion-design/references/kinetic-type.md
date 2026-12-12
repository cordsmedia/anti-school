# Kinetic typography and animated captions

Type in motion is still type. Choose the face, size and layout first (the `typography` skill), then animate. A beautiful move on a badly set word is still badly set.

## Reading time is a hard limit

- A viewer reads about 3–4 words per second comfortably on screen; less when they're also listening to different words [C].
- Hold a line for its reading time plus about 0.3 s after it fully lands.
- Captions: 1–3 words per screen for punchy short-form, up to about 6 for calm or editorial styles. At most 2 lines.
- If VO says one thing and the screen says another, the viewer reads neither well. On-screen text either matches the VO exactly (captions) or is short enough to absorb in a glance (a label, a number, three words).

## Sync

- Land each word on its **stressed syllable**, not its first sound. Pull the cue 0–1 frame early so the eye arrives with the ear.
- For word-by-word captions, time from a transcript with word timestamps. Never estimate by dividing the duration evenly.
- Emphasis words land on the music beat when the edit allows. Nudge the word, not the voice.

## Emphasis: one word, one tool

Pick the one word per line that carries the meaning. Mark it with **one** of these:

- **Scale:** 1.2–1.5× the line.
- **Weight:** step up two weights.
- **Color:** the accent. This is the accent's whole job.
- **Motion:** it arrives last or harder, or gets a tiny overshoot.
- **Space:** it gets its own card.

Using several tools on the same word is shouting. Highlighting every third word is noise.

## Reveal vocabulary

| Reveal | Feel | Notes |
|---|---|---|
| Per-word pop (scale 85–92% → 100%, 4–6 f) | Punchy, spoken | The short-form default; fine when tuned, generic when bouncy |
| Per-line slide up through a mask (y +40–60% of cap height → 0, expo-out, 8–12 f) | Editorial, confident | Use a clipping mask so the line rises out of a baseline, not out of thin air |
| Per-letter cascade (1 f stagger) | Display, titles | Only on short words of 3–8 letters at display size. Never on body text. |
| Hard cut on (no animation) | Swiss, brutal, serious | Underrated. Very strong on beats. |
| Tracking in (letter-spacing +20% → 0) | Cinematic title | One time per piece |
| Weight or width animation (variable fonts) | Alive, musical | Animate within a fixed box so neighbors don't reflow and jitter |
| Write-on (stroke reveal) | Handmade, signature | Only for script or line fonts; match the pen order |
| Typewriter (one character at a time) | — | Cliché unless the story is literally typing. Use per-word instead. |

Exits are faster and simpler than entrances: a 4–6 frame fade or a cut. Two exit styles in one piece is a smell.

## Type as image

The kinetic poster school treats words as shapes. Scale jumps, crop words past the frame edge, stack lines so the counters line up, and let a word become the mask for the next shot. Rules still apply: one hero word per card, and the reading order stays obvious.

## Animated captions (short-form)

Static design (font, size, stroke, safe zones) lives in the `typography` skill's caption reference. Motion rules:

- **Active-word highlight:** change color or put a box behind the word currently spoken. Make the change in 0–2 frames; slow color fades lag the voice.
- **Pop size:** 85–95% → 100% over 4–6 frames, overshoot at most 5%. Big bouncy pops on every word are the 2023 template look.
- **Position is fixed.** Captions that jump around the frame make the eye hunt. Move them only to dodge the subject's face or a key graphic, and do it on a cut.
- **Emphasis moments:** 1–2 per 15 s get special treatment (bigger, accent, a hit). The rest stay calm so those land.
- **No emoji confetti by default.** One emoji that means something beats five that decorate. Taste dials can override this.

## Numbers

Numbers are the most common HERO in explainers.

- **Count-up** from 0, or from a reference value, on an expo-out curve, so most digits roll early and the final digits land slowly. Total about 0.6–1.2 s.
- Use **tabular figures** (fixed width) so the number doesn't wobble as it counts. Check that the font supports them.
- **Land the final value on the VO word.** Hold it at least 1 s.
- Units and labels arrive after the number, smaller, 2–4 frames later.
