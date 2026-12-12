# Finish: texture, light and compositing

Finish is what makes separate layers feel like one world. These are principles, not software features. They apply the same in After Effects, Nuke, Fusion, Blender, a browser canvas or an AI pipeline.

Sources: Steve Wright, *Digital Compositing for Film and Video*; Ron Brinkmann, *The Art and Science of Digital Compositing*; James Gurney, *Color and Light*; Blain Brown, *Motion Picture and Video Lighting*. Canon is [C] and optics is [A].

## Light logic

1. **One world, one light plan.**
   - Decide where the key light comes from, its color and its hardness.
   - Every element agrees: shading side, shadow direction, highlight position, catchlights.
   - Wrong light direction is the most common tell of a paste-in [C].
2. **Motivated light.** Every light has a source: a window, a lamp, a screen, the sky, an explosion. Its color comes from that source.
3. **Key/fill ratio sets mood.**
   - About 2:1 is bright and friendly.
   - 4:1–8:1 is dramatic.
   - A rim light separates the subject when its value matches the background.
4. **Shadows carry color.**
   - Outdoors, shadows pick up the sky (cooler).
   - Bounce light picks up the floor's color.
   - Never shade by adding black alone. Shift hue and lower value.
5. **Shadow edges match the light's size.** A hard sun casts sharp shadows; an overcast sky or a big softbox casts soft ones. Keep it consistent across elements [A, optics].
6. **Toon and flat schools:** 2–3 hard bands (light, shadow, optional core shadow) plus a rim. Put the terminator where the form turns. Color the shadows with a hue shift.

## Making layers belong (compositing)

1. **Match black and white levels first.** The darkest and brightest values of an inserted element match the plate. Then match midtones, then color, channel by channel [C, Wright].
2. **Match edges.** Inserted elements are usually too sharp. Match edge softness and defocus to the plate at that depth.
3. **Light wrap.** Bleed a little blurred background light onto foreground edges, mostly on the bright side. Keep it subtle [C, Foundry Nuke docs].
4. **Contact shadows.** Every grounded object gets a tight dark shadow where it touches, plus a soft falloff. Without one, objects float [C].
5. **Atmospheric perspective.** Far layers have lifted blacks, less contrast, less saturation, and a shift toward the sky or haze color. Insert elements with the haze for their depth [C, Gurney].
6. **Depth of field is consistent.** Blur grows with distance from the focal plane, the same for every layer. Never blur one layer alone [A].
7. **Spill and bounce.** Remove green or blue spill. Add the environment's color to the element's shadow side.
8. **Work in linear light** for blurs, glows and additive light, where the tool allows. Otherwise glows look gray and edges go dark [C, Brinkmann].
9. **Grain once, over everything.** Degrain the elements if needed, then apply one matched grain pass over the whole composite. Different grain on different layers gives away the comp [C, Wright].
10. **Motion blur matches the shutter** (about a 180° equivalent) on every moving layer, unless the school is stepped.

## Texture

- **Grain:**
  - Subtle: barely visible at 100% zoom.
  - Sized for the delivery, because phone compression eats fine grain.
  - Animated per frame for video. Static grain over motion looks like dirt on the lens [C].
- **Grain and dither fix banding** in smooth gradients [A, signal processing]. Always add noise to large dark gradients.
- **Paper and halftone:**
  - Use multiply or overlay at low opacity.
  - Keep halftone dots coarse enough to survive downscaling, or they moiré [A].
- **Riso:**
  - 2–3 spot colors.
  - 1–3 px misregistration per ink.
  - Uneven ink density.
  - Overprint (multiply) where inks overlap.
- **Line boil:** redraw or jitter lines every 2 frames at about 1 px amplitude at 1080p.
- **Imperfect shapes:** slightly uneven corners and wobble separate handmade work from vector defaults. Imperfection must be consistent, or it reads as mistakes.
- **One texture system per piece.** Texture muddies when it sits over small text, fights the focal contrast, or comes at a different scale on every layer.

## Effects restraint

| Effect | Use when | Tell when overused |
|---|---|---|
| Glow / bloom | On emissive sources only (screens, fire, lamps) | Everything glows; the AI look |
| Lens flare | A real bright source crosses the lens, in a lensy school | Flares in a flat graphic world |
| Chromatic aberration | 1–3 frames on impacts, or a lens school, at the plate's real strength | A permanent RGB fringe |
| Vignette | Gentle, to hold the eye | Visible dark corners |
| Particles / sparkles / dust | Motivated (a dust beam, sparks from a weld) | Random floating particles everywhere |
| Volumetric light | One motivated beam | God rays in every shot |
| Depth of field | To isolate a subject | Everything blurred except a thin slice, on every shot |

## Finish checklist (contact-sheet pass)

- [ ] Light direction and color agree across all elements.
- [ ] Blacks and whites match across layers and shots.
- [ ] Every grounded object has a contact shadow.
- [ ] Edges match the plate's softness.
- [ ] One grain pass over everything; no banding.
- [ ] Every effect has a source or a story reason.
