# Building palettes from a story

## From story to palette in six questions

1. **What is the light?** Time of day, source and temperature, or "no light: graphic world".
2. **What is the emotional range?** Where does the piece start and where does it turn? This sets the color script before any hex.
3. **What is the subject's color?** The hero object, product, character or brand color. Everything else is chosen to make it sing.
4. **What is the ground?** Usually the largest area and the quietest color. Dark grounds make accents glow; light grounds make the piece feel open and editorial.
5. **What one thing gets the accent?** Name it: "the number", "the villain", "the CTA". If you can't name it, you don't need an accent yet.
6. **What is the reference?** Name one concrete source: a film, a print process, a decade, a material, a place. "1970s Swiss transit signage", "risograph on newsprint" and "sodium streetlight at 2 a.m." each make a palette. "Modern and clean" doesn't.

## Proportions

- **60 / 30 / 10** is interior-design lore [C]. Fine as a start, but too evenly loud for most motion work.
- **A stronger default for video and graphics:**
  - 70–90% ground and neutrals
  - 10–25% subject and secondary
  - ≤ 5–10% accent
- **Area scales inversely with brightness and chroma** (Itten's extension). A neon accent at 30% area stops being an accent.

## Palette patterns by school [C, starting points to bend]

| School | Ground | Subject | Accent | Notes |
|---|---|---|---|---|
| Editorial explainer | Off-white paper or deep ink | Two muted mids | One strong signal color | Data reads by value; the accent marks "the point" |
| Cinematic documentary | Low-key, desaturated, lifted blacks | Natural skin, earth tones | Story color only at the turn | Grade-led; grain unifies |
| Swiss / kinetic poster | Flat white or black | Black or white type | One pure hue (red, blue, yellow) | Hard edges; color as structure |
| Playful cartoon | Light, slightly warm | Saturated primaries at mid value | The hero's signature color | Triadic is fine when one hue dominates |
| Maximalist pop | Saturated clash, on purpose | Everything loud | Contrast by value, not hue | Still needs a value plan, or it turns to soup |
| Luxury minimal | Near-black or warm stone | Low-chroma neutrals | Metallic or one deep jewel tone | Chroma near zero; space does the work |
| Handmade / collage / riso | Paper tone | 2–3 spot inks | Overprint mixes | Misregistration and texture are part of the color |
| Retro (era-based) | Era's paper or film base | Era's dyes | One era-typical pop | Research the real era palette; avoid the meme version |
| Tech / data (non-cliché) | Dark neutral (not pure black) | Cool desaturated mids | One warm signal | Warm-on-cool reads human in a technical world |

## The AI-default palettes

These are what models produce when nobody decides [C, practitioner consensus 2025–26; Anthropic's frontend-design skill lists several]. They're not banned. They're just not allowed by default.

| Default | Why it reads as AI | If you keep it |
|---|---|---|
| Violet → blue or pink gradient on white or black | The SaaS/AI landing-page look since 2022 | Tie it to the subject, and make it a flat color, not a gradient wash |
| Neon cyan + magenta "future" | Every cyberpunk prompt | Pick one neon; ground it in a real light source (a sign, a screen) |
| Teal-orange on everything | The 2010s blockbuster grade | Keep skin natural and push only the backgrounds; dial it down |
| Cream ground + serif + terracotta accent | The "tasteful AI" look of 2025 | Change one variable hard: the ground value, the accent hue, or the type |
| Near-black + one acid green or vermilion accent | The "edgy AI" look | Make the accent mean something and keep it under 5% |
| Uniform high saturation, glow and bloom on everything | No chroma budget | Greys 70%+; glow only on emissive sources |

## Building procedure (with the script)

1. Pick the ground and the subject by value first, at least 0.35 apart in OKLCH L for a clear read.
2. Pick the accent hue: usually opposite or split-opposite to the ground's hue, or the brand color.
3. Set the accent's L so it pops against the ground. Set its C as high as the gamut allows; it should be the loudest color.
4. Tint the neutrals toward the ground's hue (C about 0.005–0.02).
5. Run `palette_check.py`. Fix:
   - any value collisions
   - more than two loud colors
   - an accent that isn't the loudest color
   - text below 4.5:1
6. Make ramps (`--ramp`) for any color that needs tints and shades (UI, charts, light and shadow sides).
7. View it on the actual output: a phone at 50% brightness, a thumbnail at 150 px wide, a Blender render under the scene's real lights.

## Palettes for data and charts

- **Sequential:** one hue, even steps in L.
- **Diverging:** two hues meeting at a neutral midpoint of equal L.
- **Categorical:** hues at similar L and C so no category shouts. Highlight one category by graying the others.
- Never use rainbow scales for ordered data. Their uneven lightness invents boundaries that aren't in the data [A, visualization research].

## Brand and series palettes

- Lock it as roles plus hex plus OKLCH, plus rules ("accent only on numbers and the CTA").
- Write the color-script rule for the series: "Every episode starts warm, turns cold at the reveal".
- Give a grade recipe so footage and renders match the graphics.
