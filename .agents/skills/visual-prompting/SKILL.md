---
name: visual-prompting
description: Writes prompts for AI image and video generators that produce specific, consistent, non-generic visuals, and runs an iteration loop that doesn't get stuck. Use when the user wants prompts for Midjourney, GPT Image, Gemini or Nano Banana, Imagen, Flux, Ideogram, Veo, Sora, Kling, Runway, Seedance or any image or video model, needs thumbnails, keyframes, B-roll or character sheets generated, or says generations look like AI slop, are inconsistent, or keep failing.
license: MIT
metadata:
  version: "0.2.0"
  status: alpha
  category: production
  pack: creator-skills
---

# Visual Prompting

A prompt is a brief to a very fast, very literal illustrator who has seen everything and has no taste of its own. Vague briefs get the average of everything, which is the "AI look". Specific briefs get specific images.

Input: a storyboard row (from `storyboarding`) and the bible's style block. Output: a prompt pack per shot.

## The floor

1. **Check the model card first.** Read [references/models.md](references/models.md). If the model's card is missing or older than 60 days, fetch the official prompting guide and update the card before writing prompts. Models change monthly; old tricks break.
2. **Describe the shot, not the vibe.** Subject, action, setting, shot size, angle, lens, light source, palette, medium, era. "Cinematic" alone means nothing.
3. **One subject, one action per shot.** Especially for video. Multi-action prompts make models choose randomly.
4. **Natural language for modern models.** Write like briefing a photographer, in full sentences. Keyword soup ("8k, ultra-detailed, masterpiece, trending") is a habit from old Stable Diffusion; it adds noise.
5. **Lock consistency on purpose.** Same style block, same references, same model for a whole project. Character sheets before scenes.
6. **Image first, then motion.** For video, generate and approve the keyframe as an image, then animate with image-to-video. Text-to-video per shot makes characters drift.
7. **Iterate one block at a time, max three rounds** (loop below). Then change strategy, not wording.
8. **Never upscale to fill.** Generated images often arrive smaller than the size you asked for. Read the real pixel size of every output and plan the frame around it. Use plates at or below native size. Put them where softness is natural (blurred depth, dark falloff), or composite several native-size layers. An enlarged plate reads soft and cheap next to sharp type.
9. **Check every frame for tells:** garbled text, extra fingers, melted objects, plastic skin, impossible light.

## Prompt anatomy

**Image**
```
[Subject, specific: who/what, age, clothing, material, condition]
[Action or pose]
[Setting: place, era, time of day, weather]
[Shot: size, angle, lens, depth of field]
[Light: source, direction, quality, color temperature]
[Color: palette from the bible]
[Medium/style: photo, film stock, illustration style, 3D, archival]
[Texture/imperfection: grain, wear, dust, motion blur]
[Text in image, if any, in quotes, and only on models that render text well]
```

**Video** (add to the image anatomy)
```
[Motion: what moves, how fast, in what direction, over how many seconds]
[Camera: static | slow push in | handheld follow | crane up ...]
[Duration and pacing]
[Audio, for models that generate sound: ambience, SFX, dialogue in quotes]
[Start/end frame: if the model supports keyframes]
```

## The iteration loop (anti-stuck)

1. **Generate 4** (or the model's batch).
2. **Diagnose against the storyboard intent.** What's wrong: subject, composition, light, style, or motion? Name one block.
3. **Change that block only.** Keep everything else identical, including the seed if the model has one.
4. **Round 3 still wrong?** Stop rewording. Switch strategy:
   - add a reference image (style or subject)
   - inpaint/edit the good parts instead of regenerating everything
   - simplify the shot (fewer subjects, less motion)
   - try a model that's better at this specific thing (text, hands, motion, realism)
   - change the storyboard: some shots are cheaper to film, find, or animate
5. **Log every round:** prompt, model, seed, refs, verdict. The log is how the bible's style block improves.

## Output: prompt pack

```markdown
## Prompt pack: <title>
Model: <id> (card verified YYYY-MM-DD)    Style block: <from bible>
References: <character sheet, style ref>

### Shot 3 · 0:12–0:16 · intent: show
Storyboard: CU, a neighbor holding a glass jar under a drip on a riveted steel tank
Prompt:
<full prompt>
Negative / avoid (if the model supports it): <...>
Settings: <aspect, seed, duration, motion strength...>
Check for: <text garbling, hands on jar, period accuracy>
```

## References

| File | Read when |
|---|---|
| [references/models.md](references/models.md) | Before prompting any named model: card status, strengths, refresh procedure |
| [references/anti-ai-look.md](references/anti-ai-look.md) | Generations look generic, plastic, over-lit, too clean, or "AI" |
