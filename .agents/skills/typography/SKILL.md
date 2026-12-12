---
name: typography
description: Chooses and sets type like a senior typographer for video, motion, thumbnails, captions, titles and brands. Picks fonts by voice from open-license families instead of the overused defaults, pairs them, builds type scales, sets tracking and leading, and designs readable captions and lower thirds inside platform safe zones. Use when the user asks what font to use, wants captions, subtitles, title cards, lower thirds, thumbnail text or a type system, or says text looks generic, cheap, cramped, hard to read, AI-made or like every other channel.
license: MIT
metadata:
  version: "0.2.1"
  status: beta
  category: production
  pack: creator-skills
---

# Typography

Type is the voice of the words before anyone reads them. A typographer picks a face for what it *says*, then sets it so it reads without effort: the right size, spacing, line breaks and contrast. In motion, type also has to survive compression, small phone screens, moving backgrounds and a hold time of about a second.

## Depth and budget

Default `auto`: this file, plus `references/fonts.md` when choosing faces and `references/captions.md` for any on-video text. `lean` = this file. `deep` = all references. Check type on a rendered frame at phone size, batched with the other frames.

## The floor

1. **Pick by voice, not by habit.** Decide what the words should sound like (calm and literary, blunt and industrial, warm and human, urgent), then choose the classification that says it (`references/fonts.md`).
2. **Skip the defaults unless they're the point.** Inter, Roboto, Arial, Montserrat, Poppins, Bebas Neue and Space Grotesk are what everyone and every model reaches for [C; several are named in Anthropic's public frontend-design skill]. Using one is fine only when it's a choice you can defend.
3. **Two families at most.** Vary weight, size and case before adding a third.
4. **Hierarchy by contrast:** size, weight, case, color, in that order of strength. If two levels look almost the same, merge them or push them apart.
5. **Big type tightens, small type opens.** Display sizes track −1% to −3%. All caps and small caps track +5% to +12%. Body text stays at 0 [C, Bringhurst].
6. **Leading by size:** body 1.4–1.6, display 0.9–1.15, all-caps headlines 0.85–1.0 [C].
7. **Measure.** 45–75 characters per line for reading text, about 66 ideal (Bringhurst) [C]. Video text is far shorter: 2–6 words per screen.
8. **Readable on a phone.** On 1080 × 1920, main captions are about 70–110 px font size for a heavy sans, never under about 48 px. Keep text inside the safe zones (`references/captions.md`) [C].
9. **Contrast is measured.** At least 4.5:1 for text over its *worst* background frame. Use a stroke, shadow, box or scrim when footage varies. Check with `color-design`'s `palette_check.py`.
10. **Licenses are real.** For anything published, use open-license (SIL OFL) or properly licensed fonts. Many "free" fonts are free for personal use only. Check the license file, not a blog post.
11. **Break lines where the voice breathes.** Never strand one word on the last line (an orphan) of a title. Never split a name or a number from its unit.

## Procedure

1. **Read the look sheet** (school and dials from `art-direction`) and the script's on-screen text.
2. **Voice.** Write the type voice in one line: "Editorial and calm with one sharp edge", or "Loud, condensed, newspaper-urgent".
3. **Choose faces:** display, text and caption roles (one face can cover several). Use `references/fonts.md`, and record the license.
4. **Scale:** pick a modular ratio and derive the sizes (`references/layout.md`).
5. **Set:** tracking, leading, case, alignment, line breaks. Use tabular figures for numbers that change.
6. **Captions and lower thirds:** size, position, stroke or box, highlight rule, safe zones (`references/captions.md`).
7. **Hand off to motion:** the type spec goes to `motion-design` for kinetic treatment.
8. **Check** a rendered frame at phone size and at the worst background moment, in the same batch as the other review frames. Check caption hand-offs numerically, not by eye: list every caption's in and out time and confirm no two overlap, not even by one frame.

## Output shape: type spec

```markdown
## Type: <project>
Voice: <one line>
| Role | Font | Weight / opsz | Size @1080×1920 | Tracking | Leading | Case | License |
|---|---|---|---|---|---|---|---|
| Display | Instrument Serif | 400 | 160 px | −2% | 0.95 | Sentence | OFL |
| Caption | Archivo | 800, width 90 | 84 px | 0 | 1.05 | Sentence | OFL |
| Numbers | Archivo | 800, tabular | 200 px | −3% | 1.0 | — | OFL |
| Label | Space Mono | 400 | 40 px | +8% | 1.2 | CAPS | OFL |
Scale: 1.333 (perfect fourth) from 48 px
Caption rule: 1–3 words, bottom band y 1150–1450, accent box on the active word, 6 px stroke 60% black
Never: <e.g. no all-caps sentences, no emoji in captions>
```

## References

| File | Size | Read when | Depth |
|---|---|---|---|
| [references/fonts.md](references/fonts.md) | ~2k tokens | Choosing faces by voice; pairing; open-license alternatives to overused fonts | auto: choosing type |
| [references/layout.md](references/layout.md) | ~1.5k | Scales, spacing, hierarchy, titles, lower thirds, thumbnails | standard |
| [references/captions.md](references/captions.md) | ~1.5k | Any text over video: captions, subtitles, safe zones, legibility | auto: on-video text |

Related skills: `motion-design` (kinetic type and caption animation), `color-design` (text contrast), `art-direction` (school), `packaging` (thumbnail and title copy).

## Voice floor

Name fonts, sizes and numbers. "Archivo ExtraBold at 84 px, −1% tracking" beats "a bold modern font". Full rules: the `human-writing` skill.
