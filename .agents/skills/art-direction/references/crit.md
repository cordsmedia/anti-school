# The crit: one pass, ranked fixes

A studio crit is fast, specific and ranked. It looks at the whole piece at once, names the biggest problem first, and gives a fix you can act on. It never says "make it pop" without saying how.

## Budget

- Capture a **contact sheet**: 6–12 frames in one batch.
  - the first frame
  - each HERO moment at its peak
  - the midpoint of the biggest move
  - one typical rest frame per scene
  - the last frame
- Add **one full-resolution frame at the peak of every zoom** (camera or layer scale), cropped at 100% around the soft shapes: glows, flames, blurs, smoke. A small contact sheet hides edge problems.
- Listen once with picture if sound exists.
- **One crit, one fix pass.** A second crit only if a floor rule still fails or the user asks.
- If the host can't render, crit the spec instead and list what a render must confirm.

## Contact sheets can lie

A sheet is a tool, and it has its own bugs [C, seen in a 2026-11 test production]:

- **Flatten cut-outs onto mid-grey** before tiling. Transparent images tiled on black make dark subjects vanish; on white, light ones do.
- **Size the grid to the image count.** Some tiling tools silently drop cells when the grid is bigger than the number of images. Count the tiles in the result.
- **Build the sheet one image at a time** (place each frame explicitly) rather than trusting one batch command over a folder, then check every expected frame is there.
- **Soft layers can clip mid-zoom.** Some renderers cut a blurred or glowing layer at its bounds while it or the camera scales, leaving straight edges on a flame or a glow. Pad each soft layer's bounds by its blur radius × its maximum scale, and build sources at about 1.5× the size they're shown at. Then check the 100% crop above.

## Order of review (biggest first)

1. **Concept.** Does the piece say one thing? Is the device visible? Is the obvious version beaten?
2. **Read.** In each frame, where does the eye go first? Is that the right thing? (Blur or squint test.)
3. **Value.** Does it work in grayscale? 3–5 value groups?
4. **Hierarchy and type.** Can every word be read in its hold time, inside the safe zones?
5. **Motion.** Does every move have a job? Is there a hold after each hero moment? Is the curve set varied by role?
6. **Color.** One accent? Chroma budget? Light logic consistent?
7. **Finish.** Contact shadows, matched edges, one grain pass, effects motivated?
8. **Sound.** Voice clear? Hits in sync? Silence used? Nothing annoying on a second listen?
9. **Consistency.** Does every frame look like the same world and the same school?

## The AI and template tells (visual)

[C, practitioner consensus 2025–26; several also appear in Anthropic's public frontend-design skill]

| Tell | Fix |
|---|---|
| Uniform detail and contrast everywhere, no focal point | Concentrate contrast, detail and saturation at the focal point; simplify the rest (lost and found edges) |
| Centered, symmetric, frontal composition by default | Off-center the subject, use a 3/4 view, add overlap and depth |
| Plastic, airbrushed surfaces | Flatter shading bands, real texture, some hard edges |
| Glow, bloom and sparkles on everything | Glow only on emissive sources; remove the particles |
| Violet gradient, neon cyan/magenta, teal-orange, cream + terracotta defaults | Choose the palette from the story (`color-design`) |
| The same rounded card with a soft shadow, repeated | Vary scale and shape by importance; use real layout hierarchy |
| Fade-slide-up on every element | One orchestrated entrance; hard cuts |
| Garbled text, melted hands, objects repeated inconsistently | Set text by hand; fix or hide hands; check repeated structures |
| Generic symbols (lightbulb, rocket, brain, globe) | Climb the cliché ladder (`concept.md`) |
| Corporate Memphis characters | Real shape language and proportion (`illustration`) |
| Stock-library sound: whoosh on every cut, ukulele bed | Spot sound to the story (`sound-design`) |
| Everything slow motion or floating | Real timing, stillness, decisive moves |
| Tracked-out caps eyebrows and decorative labels everywhere ("template chrome") | Remove labels that don't carry information |

## Writing the crit

Rank fixes by how much better the piece gets per unit of effort. Write each as:

```markdown
1. [Read] Frame 4: the eye goes to the bright logo, not the number. → Darken the logo to the ground's value; move the accent to the number. (2 min)
2. [Motion] Every card enters with the same 12f fade-up. → Hero card expo-out 10f from below; the rest cut on. (5 min)
3. [Sound] Whoosh on all 9 cuts. → Keep the one on the zoom at 0:31; others cut on the beat. (2 min)
```

End with:

- **The one thing:** if they fix only one item, which one.
- **Keep:** 1–2 things that are working, so the fix pass doesn't break them.

## Taste feedback loop

When the user reacts, translate the reaction into the taste model and write it down:

- "Too much": density or energy −2.
- "Boring": energy +2, or add a signature move, or a bolder crop.
- "Cheap": find the craft-floor failure (usually the default easing, defaults left on, or no hierarchy).
- "Not me": wrong school. Offer two alternatives from `schools.md`.
- "Love it": record the school, the dials and the specific thing they pointed at.
