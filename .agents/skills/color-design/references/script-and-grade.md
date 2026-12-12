# Color over time and grading

## Color scripts

Pixar and Disney plan a whole film's color as a strip of thumbnails before production. Two well-known examples [C, *The Art of* books]:

- In *Up*, Carl and Ellie's life is warm and saturated. After her death the world drains to gray, and color comes back through Russell and the balloons.
- In *WALL-E*, a dusty orange Earth meets the cold white-blue Axiom, and green (the plant) is the story color.

Rules for video:

- **Shift by beat, not by shot.** Each section owns a color state. Changes inside a section look like mistakes.
- **One story color.** Reserve a hue for the turn or the payoff. If it appears earlier, it loses its power.
- **Temperature flips are the strongest move.** Warm to cold (or the reverse) at the turn. Use it once.
- **Saturation as energy.** Drain saturation for loss, tension and flashbacks. Restore it for resolution.
- **Wayfinding.** Give each place, speaker, chapter or "side" of an argument its own color and keep it consistent. The viewer learns it in seconds.

## Color in motion

- **Accent flash on a hit:** 1–2 frames of the accent color or white at contact. Keep it to 3 flashes per second or fewer [A, WCAG 2.3.1].
- **Animate color changes on the beat,** and fast (2–6 frames), or very slowly (over a whole section). A medium-speed color fade looks like a rendering glitch.
- **Hue-rotating gradients** cycling behind everything are the AI screensaver look. Hold color still; let value and composition move.

## Grading (footage, AI clips, 3D renders)

Order of work [C, Alexis Van Hurkman, *Color Correction Handbook*]:

1. **Balance.** Set the black point, the white point, and neutral grays so whites are white. Do this per shot.
2. **Match.** Match every shot to a chosen hero frame: blacks, whites, skin, then overall hue.
3. **Look.** Only now push the creative look.
4. **Finish.** Vignette (gentle), grain (one pass over everything), sharpening for the delivery size.

Look vocabulary that means something:

- **Lifted blacks** (about 2–5%) give a film or fade feel; crushed blacks feel punchy and digital.
- **Highlight roll-off** gives soft, filmic highlights instead of clipped white.
- **Split toning:** shadows toward one hue, highlights toward its opposite. Teal-orange is the overused version. Try olive/rose, blue/amber at low strength, or monochrome tints.
- **Print film emulation** (for example the Kodak 2383 look) gives dense blacks, warm mids and cyan-green shadows. Apply it after a proper log transform, not on top of an already-graded image [C].
- **Saturation by range:** lower saturation in shadows and highlights, keep it in the mids. This looks expensive.
- **Skin stays on the skin line** of the vectorscope (about 11 o'clock), whatever the look [A].

Amateur tells:

- oversaturation
- clipped whites and crushed blacks with no reason
- orange skin
- a LUT slapped on ungraded footage
- shots that don't match
- a heavy vignette
- teal everywhere

## Grading AI-generated images and clips

Generated media tends to arrive too glossy, too saturated, too even and too clean [C]. Default fixes:

- Saturation −10% to −25%, more in the shadows.
- Roll off the highlights. Remove the halo glow around subjects.
- Unify the light temperature across clips.
- Add one pass of fine grain over the whole edit.
- Match every clip to one hero frame.

## Delivery surfaces

- **Phones:**
  - OLED crushes near-black, so keep important detail above about 5% luminance.
  - Auto-brightness and night modes warm and dim the image.
  - Check at 50% brightness.
- **Thumbnails:** judge at about 150 px wide, next to the platform's own interface in light and dark mode.
- **HDR:** HDR uploads tone-map unpredictably across apps. SDR Rec.709 / sRGB is the safe default for short-form unless HDR is the point [C].
- **Text over video:** measure contrast against the *worst* frame behind the text, not the average. Use a scrim, a box, or a shadow when the footage varies.
- **Blender and 3D:**
  - Set the view transform deliberately (AgX or Filmic-style transforms roll off highlights; Standard clips them).
  - Material colors live on shader inputs.
  - Light color does more than material color for mood.
  - Check exact names in your Blender version's docs.
