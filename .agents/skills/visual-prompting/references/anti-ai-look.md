# Killing the AI look

The "AI look" is the model's average image: centered, symmetrical, over-lit, over-saturated, too clean, plastic. It's what you get when the prompt leaves decisions to the model. Make the decisions.

| Symptom | Cause | Fix in the prompt |
|---|---|---|
| Plastic, poreless skin | Default beauty bias | "natural skin texture, visible pores, slight blemishes, unretouched" + a real lighting setup |
| Everything glows | No light source specified | Name the source: "single tungsten bulb from the left", "overcast daylight through a window" |
| Teal and orange everything | Default "cinematic" grade | Give a palette from the bible, or name a film stock or era |
| Centered, symmetrical subject | Default composition | "subject on the left third, negative space right", "shot from slightly below" |
| Too clean, too new | No wear specified | "worn", "dusty", "chipped paint", "fingerprints", "clutter on the desk" |
| Generic faces | No specificity | Age, ethnicity, build, expression, clothing details, an object they hold |
| Floating particles, light rays | "Cinematic/epic" keywords | Drop those words; describe the actual air (humid haze, dust in one shaft of light) |
| Fantasy-perfect everything | Style words like "masterpiece", "stunning" | Remove praise words. Describe, don't rate. |
| Garbled text | Model can't render text | Use a text-capable model, or add the text in editing |
| Same shot every time | Same lens and distance in every prompt | Vary shot size and angle per the storyboard |

## Period and documentary realism

For history and documentary content:
- Name the era's photographic process: "1910s glass-plate photograph", "1970s Kodachrome slide", "VHS camcorder 1994".
- Name real, period-accurate objects, clothes and signage.
- Add the imperfections of the medium: scratches, light leaks, uneven exposure, motion blur.
- Label reconstructions as reconstructions in the final video. Never pass generated images off as archival.

## Illustration and animation styles

Name the style precisely: "flat vector with limited palette of four colors, thick outlines, no gradients" beats "cartoon style". Reference movements, techniques and media rather than living artists' names.
