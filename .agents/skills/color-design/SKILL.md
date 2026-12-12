---
name: color-design
description: Thinks like a color theorist and colorist. Builds palettes with roles from value structure, chroma budget and temperature, plans color scripts across a story, directs grades, and checks contrast with real numbers (OKLCH, WCAG, APCA). Works in any medium, from motion graphics, video and thumbnails to Blender scenes, illustration and brand systems. Use when the user needs a palette, color scheme, color grade or LUT direction, thumbnail colors, a color script, brand colors, or says colors look muddy, garish, flat, cheap, inconsistent, too saturated or AI-generated.
license: MIT
metadata:
  version: "0.2.0"
  status: beta
  category: production
  pack: creator-skills
---

# Color Design

A color theorist doesn't pick pretty colors. They decide three things, in this order:

1. **Value:** where the light and dark sit.
2. **Chroma:** where the saturation is spent.
3. **Temperature and hue:** what light the world is in.

Hue comes last and matters least. Most "bad color" is a value problem or a chroma problem wearing a hue costume.

Josef Albers' lesson is the one to keep: color is the most relative medium there is. A color has no fixed look. It looks the way its neighbors, its area and the light make it look (*Interaction of Color*, 1963) [C]. So you design relationships, not swatches.

## Depth and budget

Default `auto`: this file, plus `references/theory.md` when diagnosing and `references/palettes.md` when building. `lean` = this file and the script. `deep` = all references plus a written rationale per color. Check palettes with the script, not by eye alone, and look at rendered frames as one contact sheet.

## The floor

1. **Value first.** Convert to grayscale or squint. The subject must separate from the background in value alone. Plan 3–5 value groups. If it fails in gray, no hue will save it [C, Gurney, Dow's notan].
2. **Chroma is a budget.** Most of the frame is greyed or neutral. Full saturation goes where the eye must land, and almost nowhere else. Two loud colors fight; one loud color leads [C].
3. **One light, one temperature logic.** Decide the light (warm sun with cool shadows, cool moonlight with warm firelight, flat studio). Every color in the scene bends toward it. Mismatched temperatures read as pasted together [C, Gurney].
4. **Every color has a role:** ground, subject, secondary, accent, text, signal. A palette without roles is a mood board.
5. **Neutrals are the glue.** Use chromatic grays, tinted toward the palette's hue, instead of dead #808080. They make the accent look more saturated for free (simultaneous contrast) [C, Albers].
6. **Use perceptual numbers.** Build and adjust in OKLCH, where L tracks how light a color *looks*. HSL lightness lies: pure yellow and pure blue are both "50%" in HSL and wildly different in perceived lightness [A, Ottosson 2020].
7. **Contrast is measured, not guessed.** Text meets WCAG 2.x 4.5:1, or 3:1 for large text [A, W3C]. Also report APCA Lc as a design aid: about 75+ for captions and body, 60+ for content, 45+ for big headlines [C, APCA guidance; WCAG 3 is still a draft as of 2026-11]. Run `scripts/palette_check.py`.
8. **Never color alone.** About 1 in 12 men has a color-vision deficiency [A]. Pair color with value, shape or labels, and never encode meaning in red vs green only.
9. **Color follows story.** Plan how color changes across the piece (a color script), and save the "story color" for the turn.
10. **Protect skin.** Skin tones sit on the vectorscope's skin line [A, broadcast standard]. Push the look in the shadows, highlights and background, not in faces, unless stylization is the point.
11. **Choose, don't default.** The violet-to-blue gradient, neon cyan/magenta "future", teal-orange everything, and the cream + terracotta "tasteful AI" palette are what models produce when nobody decides. Use them only when the story asks for them, and say why.

## Procedure

1. **Read the brief and look sheet** (from `art-direction`): school, dials, emotion per beat, medium, where it will be seen (phone, TV, print, thumbnail, Blender render).
2. **Decide the light and world.** One sentence: "Late afternoon sun, warm key, blue-sky shadows, dusty air." Or: "Flat graphic world, no light source; color is pure signal."
3. **Value plan.** Assign the 3–5 value groups to ground, subject and accent. Sketch it as a notan (two or three values) before choosing a single hue.
4. **Gamut.** Choose the slice of color this world is allowed to use: a gamut mask (Gurney), a limited palette (Zorn, two-ink riso, duotone), or a dominant hue family plus neutrals. Constraints create harmony [C].
5. **Roles and hex.** Pick dominant, secondary, accent, text and signal. Area follows brightness: bright, loud colors take small areas; dark, quiet colors take large ones (Itten's contrast of extension) [C].
6. **Check.** Run `python3 scripts/palette_check.py "#hex:role" ...`. Fix value collisions, an accent that isn't the loudest color, and contrast failures.
7. **Color script** across the beats (below).
8. **Grade direction** for footage or renders, in concrete terms.
9. **Write it into the look sheet or bible.**

## Fast diagnosis

| Symptom | Usually | Fix |
|---|---|---|
| Muddy | Values too close in the midtones; complements mixed into everything | Separate values; keep mixes clean in the focal area |
| Garish | Too many high-chroma colors at equal area | Greys 70–90% of the frame; one accent at 5–10% |
| Flat | One value group, or all midtones | Add a true dark and a true light; push the value range |
| Cheap / AI | Uniform saturation, glow on everything, default gradients | Chroma budget, one motivated light, a named reference (a film, a print process, a decade) |
| Inconsistent across shots | No world light and no palette lock | Gamut mask + roles in the bible; grade shots to a hero frame |
| Text hard to read on video | Background value changes under the text | A scrim, shadow or box; measure against the worst frame, not the average |

## Color script

A strip of small frames showing each beat's dominant color and value, the way Pixar plans whole films before production. The known authors are Ralph Eggleston and Lou Romano [C].

```
HOOK          SETUP          ESCALATION       TURN               BUTTON
warm gold     amber, soft    sickly olive,    near-black,        cold gray +
high key      mid key        low key, dense   one accent only    one gold accent
curious       nostalgic      oppressive       shock              aftermath
```

Rules:

- Shift by beat, not by shot.
- Keep one story color for the turn.
- A full temperature flip is the strongest move there is. Use it once.

## Output shape

```markdown
## Color: <project>
World light: <one sentence>      Gamut: <mask / limited palette / hue family + neutrals>
| Role | Hex | OKLCH (L C h) | Area | Use |
|---|---|---|---|---|
| Ground | #1B1A17 | 0.22 0.006 85 | 60–70% | backgrounds, scenes |
| Subject | #C9B79A | 0.77 0.04 80 | 15–25% | characters, props |
| Accent | #FF5A1F | 0.68 0.20 40 | ≤ 8% | the number, the turn, the CTA |
| Text | #F2EEE7 | 0.95 0.01 85 | — | WCAG 15.4:1 on ground · APCA Lc −95 |
Value groups: 3 (0.22 / 0.77 / 0.95) · loud colors: 1 (accent)
Color script: <strip>
Grade: <concrete notes, e.g. "black point lifted 3%, highlights roll off, shadows toward 220° hue, skin on the line, saturation −10%">
Why: <two lines tying the choices to the story>
```

Report the script's numbers. Never invent contrast ratios.

## References

| File | Size | Read when | Depth |
|---|---|---|---|
| [references/theory.md](references/theory.md) | ~2k tokens | Diagnosing; teaching; how colorists think (value, chroma, temperature, Albers, Itten, OKLCH, gamut masks) | auto: diagnosis |
| [references/palettes.md](references/palettes.md) | ~2k | Building a palette from a story; limited palettes; school palettes; AI-palette clichés | auto: building |
| [references/script-and-grade.md](references/script-and-grade.md) | ~1.5k | Color over time, grading footage or renders, phones, HDR, flashes | auto: video, grading |
| `scripts/palette_check.py` | run it | OKLCH, WCAG and APCA contrast, value groups, collisions, chroma budget, even-lightness ramps | every palette |

Related skills: `art-direction` (school and look sheet), `typography` (text color and contrast on video), `illustration` (shading and light), `visual-prompting` (color words for image and video models).

## Voice floor

Concrete words and numbers. "Shadows toward blue, saturation down 15%, skin natural" beats "moody cinematic vibe". Full rules: the `human-writing` skill.
