# Not AI, not low effort: review and fixes

Use this for a one-pass review of a drawing or a sheet. All [C] (practitioner consensus 2025–26) unless marked.

## Tells and fixes

| Tell | Why it reads AI or cheap | Fix |
|---|---|---|
| Plastic, airbrushed rendering | Smooth gradients with no material | Flat value bands, real texture, some hard edges |
| Detail spread evenly everywhere | No focal hierarchy | Detail, contrast and saturation at the focal point; simplify the rest (lost and found edges, Gurney) |
| All edges the same (all mushy or all razor) | No depth or focus | Mix hard, soft and lost edges on purpose |
| Centered, frontal, symmetric pose | The default composition | 3/4 view, off-center, overlap, a line of action |
| Dead stare (full iris, centered, no lid) | The face doesn't act | Lid over the iris, gaze direction, brow asymmetry, consistent catchlights |
| Mirrored face and pose | No life | Asymmetry in brows, mouth and limbs; no twinning |
| Uniform monoline strokes | Clip art | Weight hierarchy and tapered ends |
| Melted or extra fingers, garbled text, repeated objects that drift | Generation artifacts | Count, check and redraw; set text by hand |
| Corporate Memphis (noodle limbs, tiny heads, purple bodies) | Stock illustration of the 2010s | Real shape language and proportions; a palette chosen from the story |
| Random sparkles, glow, bokeh | Decoration without a source | Effects only from motivated light |
| Gradients with banding | Unfinished | Fewer, stepped tones; dither or grain [A, dithering removes banding] |
| Inconsistent light direction across elements | Collage of sources | One light, checked on every element |
| Over-rendered background competing with the subject | No staging | Lower the background's contrast and detail; atmospheric perspective |
| Generic "cute" (big eyes on everything) | Baby schema as a default | Proportions chosen for the character's role |
| Off-model drift across a pose set (scale jumps, wrong emotion, mirrored pairs) | Generated in batches without a check; seen in a 40-pose batch in a 2026-11 test production | Review pose by pose against the prompt list and one reference pose before rigging |

## The 60-second sheet review

1. **Silhouette:** fill it black. Does it read?
2. **Gesture:** is there a line of action, or does it stand like a mannequin?
3. **Eyes:** lids over the iris? Pupils converging? Catchlights consistent?
4. **Asymmetry:** anything mirrored that shouldn't be?
5. **Line:** weight variation and taper?
6. **Hierarchy:** where does the eye land? Is that the point?
7. **Light:** one direction, colored shadows?
8. **Hands and text:** counted and checked?
9. **Specificity:** could this character belong to any brand? If yes, add one signature detail from the story.

## Fixing generated art (when the pipeline uses image models)

- Generate at the composition level and fix at the detail level. Inpaint or redraw the eyes, hands and text.
- Grade it down: lower saturation, roll off highlights, remove halos, add grain (`color-design`).
- Re-draw outlines over generated shapes with real line-weight rules when the school is line-based.
- Keep a style reference sheet and use the same references for every generation in a series, to stop drift.
- Never pass off generated "evidence" (fake documents, fake photos of real events) as real. Label reconstructions.
