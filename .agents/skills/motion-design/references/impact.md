# Impacts, action and FX

An impact is a story beat compressed into a few frames. It needs a build, a hit and an aftermath. Skip any of the three and it reads weak or fake.

## Anatomy of a hit

1. **Anticipation (4–8 f).** Contraction, wind-up, a glow building, or a held breath of stillness. Smaller hits need less.
2. **Contact (1 f).** The frame of impact. Make it the most extreme frame in the sequence: biggest squash, brightest value, sharpest shape.
3. **Hit-stop (2–4 f at 24/30 fps; up to 6 f for the biggest hit of the piece).** Freeze, or nearly freeze, at contact so the brain registers it. Fighting games freeze both characters for roughly 8–13 frames at 60 fps on heavy hits and 3–6 on light ones [C, game frame-data communities]. Halve that for video.
4. **Release.** Explode out fast: about 80% of the expansion in the first 20% of the time [C, Gilland]. Debris, shockwave and shake all start here.
5. **Aftermath.** Settle, smoke, dust, a rebound of 10–20% that settles in 4–8 frames. Sound tails live here too.

## Tools inside a hit

- **Impact frame.** 1–3 frames of inverted, high-contrast black/white or a two-tone silhouette, often with jagged speed lines, then back to normal. Comes from anime. Use it 1–2 times per sequence or it dulls [C].
- **Flash frame.** 1–2 frames of white or a bright tint at contact. Photosensitivity: never more than 3 flashes in any 1 second [A, WCAG 2.3.1]. Big full-screen saturated-red flashes are the riskiest.
- **Smears and multiples.**
  - A smear is one frame of stretched geometry along the path.
  - Multiples are 2–4 ghost copies.
  - Use them when an object moves more than about a quarter of the frame width per frame.
  - They replace motion blur in stepped and 2D schools [C, Williams; *Spider-Verse*].
- **Speed lines.** Parallel lines along the travel direction, or radial lines toward the impact. They read as speed, not as decoration, only when the object is actually fast.
- **Camera shake.**
  - Impact shake at 1080p: amplitude 10–40 px, frequency 8–15 Hz, exponential decay to zero in 6–15 frames.
  - The first frame is the largest displacement. No ease in.
  - Add 0.5–2° of rotation; position-only shake reads digital.
  - Ambient handheld: 1–4 px at 0.5–2 Hz.
  - `motion_calc.py shake` gives per-frame values [C].
- **Scale punch.** The whole frame scales 102–106% on contact and eases back over 6–10 frames. A cheap, effective shake substitute for graphics. Overuse makes the piece seasick.
- **Chromatic split.** 1–3 frames of RGB offset on contact. Fits glitch and tech schools; in other schools it reads as a filter.

## Explosions and FX animation

From Joseph Gilland, *Elemental Magic* (vol. 1 2009, vol. 2 2011), the standard text on hand-drawn effects [C]:

- **Build, peak, dissipate.** Every effect has a life cycle: build, peak, dissipate.
- **Energy is fast in, slow out.** It explodes outward quickly and lingers on the way out.
- **Shapes break down.** Big shapes become smaller shapes as they decay. A plume breaks into puffs; puffs break into wisps.
- **Secondary debris.** It travels on arcs with gravity, with different sizes and spins. Stagger the pieces 1–3 frames, and keep a few tumbling after the main blast stops.
- **Smoke is slow and layered.** The core is darker, the edges lighter. It rises and spreads, and its edges curl.
- **Fire.** Shapes flicker upward on a 2–4 frame cycle with no straight edges. The base is the hottest and lightest color and the tips are darker. Never use a looping gradient blob.
- **Liquids.** They overshoot, form crowns and droplets, and droplets pull into spheres. Viscosity is timing: water is fast, honey is slow, molasses is slower still.
- **Light from the FX lights the scene.** An explosion that doesn't brighten nearby surfaces looks pasted on. See `art-direction` compositing.

## Action beats in graphics (no characters)

- **A stat slams in:** anticipation (a tiny scale-down to 96%), contact (it lands at 104%), a 2-frame hold, a settle to 100%, a 1-frame accent-color flash on the number, and a subtle 4-frame scale punch on the frame.
- **A chart line spikes:** draw the line on expo-in toward the spike (it accelerates), then hit-stop at the peak with a small shake. The label lands after.
- **A crack or break:** 1 frame where the crack fully appears, then the pieces separate with a 2–3 frame stagger and fall on gravity arcs.

## Restraint

- One big hit per scene. Several small hits build toward it; they don't compete with it.
- Bigger hits get more silence before them. Hand the hit list to `sound-design` so the quiet and the boom are planned together.
- A hit with no story weight is noise. Ask what changed in the story at that frame.
