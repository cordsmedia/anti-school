# How color theorists think

Sources: James Gurney, *Color and Light* (2010); Josef Albers, *Interaction of Color* (1963); Johannes Itten, *The Art of Color* (1961); Arthur Wesley Dow, *Composition* (1899); Richard Schmid, *Alla Prima*; Björn Ottosson, "A perceptual color space for image processing" (2020). Painting and design canon is [C]. Psychophysics and color math are [A].

## The three dimensions, in order of importance

1. **Value (lightness).** The eye reads value first and fastest. Composition, depth, focus and legibility all live here.
2. **Chroma (saturation, colorfulness).** It draws attention, and it's a budget: spend it in one place.
3. **Hue.** It gives mood and meaning, but only after value and chroma are working.

A grayscale test answers most color questions. If a design works in gray, color can only add to it. If it fails in gray, color can't fix it.

## Value structure

- **Notan** is the two-value (light/dark) design under any image (Dow). Design it first.
- **3–5 value groups:** light, mid, dark, and maybe a highlight and an accent dark. Each group holds a narrow range so the image reads in big shapes. More than about 6 groups reads busy.
- **High key** (mostly light) feels open, comic or clinical. **Low key** (mostly dark) feels dramatic, intimate or ominous. **Full range** feels punchy and commercial.
- **The focal point gets the biggest value contrast** in the image. If something else has more contrast, the eye goes there instead.

## Chroma

- Saturation reads relative to its neighbors. A moderately saturated orange surrounded by grays looks louder than a fully saturated orange surrounded by other saturated colors [C, Albers].
- **The chroma budget:** neutrals and low-chroma colors (OKLCH C below about 0.05–0.08) cover most of the frame. One accent goes high (C 0.15+). Sometimes a secondary sits in the middle.
- **Helmholtz–Kohlrausch effect:** saturated colors, especially reds, magentas and blues, look brighter than their measured luminance [A]. A saturated red word can feel heavier than its contrast ratio suggests.

## Temperature and light

- **Warm light, cool shadows.** Outdoors in sun, shadows pick up blue skylight. Under overcast or cool light, shadows read relatively warm. Indoors at night, the lamp side is warm and the window side cool [C, Gurney].
- **Light color multiplies local color.** Under orange light a blue shirt goes gray-violet, not "blue plus orange glow". Every object in a scene shifts toward the light's hue. This is why mismatched elements look pasted in.
- **Colored light as mood:** put a warm key against a cool fill, or cool moonlight against a warm practical light. Pick one pairing for the whole scene.

## Albers: relativity

- **Simultaneous contrast:** a color pushes its neighbor toward its own complement. A gray on red looks greenish; on green it looks reddish. Use it to make neutrals feel tinted without tinting them.
- **One color can look like two, and two can look like one,** depending on the ground. Never judge a swatch alone. Judge it in place, at its real area.
- **Bezold effect:** changing one color in a fine pattern (an outline color, a thin stripe) shifts the whole field's look.
- **Vibrating boundaries:** two complements at equal value (red/green, blue/orange) shimmer where they meet. They're unreadable for text. Use them on purpose for energy in posters, never under captions.

## Itten's seven contrasts

| Contrast | Use it for |
|---|---|
| Hue | Playful, primary energy (toys, kids, pop) |
| Light–dark | Drama, clarity, hierarchy (the most powerful) |
| Cold–warm | Depth (warm advances, cool recedes), emotion, light logic |
| Complementary | Maximum pop between subject and ground |
| Simultaneous | Making neutrals and accents look tinted or louder |
| Saturation | Focus: one saturated thing in a muted world |
| Extension (area) | Balance: bright colors need less area than dark ones. Itten gives yellow about 1/3 the area of violet. |

## Harmony that holds up

The color wheel's harmonies are starting points, not answers. What works in practice [C]:

- **Gamut masking (Gurney):** draw a shape (often a triangle) on a color wheel and use only colors inside it. The mask's center sets the mood, and leaving colors out is what makes the world feel unified.
- **Dominant hue + neutrals + one accent:** the backbone of most professional palettes.
- **Analogous with a value range:** calm, cohesive. It needs strong value contrast to avoid mush.
- **Complementary at unequal area and unequal chroma:** one side dominant and muted, the other small and loud. Equal areas of equal chroma fight.
- **Limited palettes:**
  - Zorn: ochre, vermilion, black, white. It gives skin tones and a natural world.
  - Two-ink riso: fluoro pink and blue, with the overprint as the third color.
  - Duotone: black plus one spot color.
  - A constraint forces value design and gives unity for free.

## Perceptual color numbers

- **OKLCH:** L is perceived lightness (0–1), C is chroma (0 to about 0.37), h is the hue angle. It is built so that equal steps look equal, and blues keep their hue when lightened [A, Ottosson 2020; CSS Color 4 `oklch()` works in all major browsers].
- **Ramps.** Step L evenly (for example 0.97 down to about 0.2). Lower C toward both ends, as real pigment does. Shift the hue slightly across the ramp so yellows warm toward orange in the darks and blues move toward cyan in the lights [C]. `palette_check.py --ramp` builds one.
- **Why not HSL:** HSL "L 50%" yellow has an OKLCH L of about 0.97; HSL "L 50%" blue is about 0.45. Palettes built in HSL have value chaos baked in.
- **Contrast standards:**
  - WCAG 2.x ratios (4.5:1 body, 3:1 large) are the compliance standard [A].
  - APCA Lc handles dark mode and polarity better. Treat it as a design aid while WCAG 3 is a working draft (status checked 2026-11) [A for draft status].

## Local color vs perceived color

Local color is the object's "true" color. Perceived color is what light, atmosphere and neighbors make of it. Beginners paint local color everywhere, and the result looks like a sticker book. Seniors paint perceived color, which changes from one part of an object to the next:

- the warm light side
- the cool shadow side
- the bounce light from the colored floor
- the hazier, bluer far distance (atmospheric perspective: lifted blacks, less contrast, less saturation, shifted toward the sky color)
