# Prompting AI sound effects

```
verified: 2026-11-27
sources:
  - https://elevenlabs.io/docs/capabilities/sound-effects
  - https://elevenlabs.io/docs/eleven-creative/playground/sound-effects
  - https://github.com/Tencent-Hunyuan/HunyuanVideo-Foley
  - https://arxiv.org/abs/2508.16930
  - https://stability-ai.github.io/foleycontrol.github.io
```

Model details change monthly. Treat anything here older than 60 days as stale and re-check the official docs before relying on version-specific limits.

## How a senior writes an SFX prompt

One sound per prompt. Generate short one-shots and layer them yourself. A single prompt for a "big dramatic disaster sound" gives mush.

**Anatomy:** source + action + material + size/weight + space + perspective + character + duration + exclusions.

| Slot | Examples |
|---|---|
| Source | "a wooden ruler", "a steel rivet", "a cardboard box" |
| Action | "snapped in half", "bursting out of a tank wall", "dropped flat on a table" |
| Material detail | "dry oak", "rusted thick steel", "corrugated, slightly damp" |
| Size / weight | "small", "heavy", "a 3-meter steel door" |
| Space | "dry, no reverb", "small tiled bathroom", "outdoors on a city street", "large empty warehouse" |
| Perspective | "close-mic", "from 10 meters away", "through a wall" |
| Character | "sharp crack with fast decay", "low thud with a short rattle", onomatopoeia like "a crisp 'tk'" |
| Duration | "0.4 seconds", "single one-shot" |
| Exclusions | "no music", "no voice", "single hit, not repeated" |

### Examples

```
Close-mic single wooden block tap, dry oak, crisp 'tk' with very short decay,
no reverb, no music, single one-shot, 0.3 seconds.
```

```
Three thick steel rivets bursting out of a riveted metal tank in quick succession,
sharp gunshot-like cracks with metallic ring, outdoors on a 1919 city street,
medium distance, 1.5 seconds, no music.
```

```
Heavy hardcover book dropped flat onto a wooden table from 30 cm, low thump with
a short papery slap, small dry room, close perspective, 0.6 seconds.
```

## ElevenLabs Sound Effects (as of the verified date)

- **Model:** Sound Effects v2 (API id `eleven_text_to_sound_v2`).
- **Duration:** set it explicitly. The docs list 0.1–30 s; some third-party wrappers cap it lower. Shorter settings give tighter one-shots.
- **Looping:** a boolean for loops that repeat without a click. Use it for ambiences and room tones, not hits.
- **Prompt influence:** 0–1, default about 0.3. Raise it (0.6–0.8) for literal hits that must match the words. Lower it for textures where variety helps.
- **Batch:** generate about 4 variants per call and pick by ear. Never keep the first one without comparing.

## Failure modes and fixes [C]

| Failure | Fix |
|---|---|
| Several hits when you asked for one | Add "single one-shot"; shorten the duration; trim |
| Reverb baked in that doesn't fit | Ask for "dry, no reverb, close-mic"; add your own matched room |
| Musical tones creeping into UI sounds | Add "no music, non-tonal"; or pitch the result to the key |
| Weak, soft transient | Layer a separate generated or recorded transient on top |
| Muddy low end | High-pass the layer; let one sub layer own the lows |
| Same sound every time | Generate variants; randomize pitch and gain at placement |

## Video-to-audio models

Some models generate Foley from the video itself. Examples:

- HunyuanVideo-Foley (open weights, Tencent, 2025)
- MMAudio (open research, 2025)
- research such as Stability's Foley Control

How to use them:

- **Good for:** a rough ambience and Foley pass on generated or live footage.
- **Weak at:** frame-exact sync and hierarchy. They tend to sound everything at once.
- **Senior use:**
  1. Run v2a for the bed.
  2. Cut it down hard.
  3. Hand-place the HERO hits on exact frames.
  4. Re-align transients by hand.

## Other generators

- **Stable Audio Open** (open weights) is good for textures and SFX.
- **Adobe Firefly** offers sound effects with a vocal-timing guide, where you voice the rhythm.

Check each one's current availability and license before recommending it. These change often.

## Hand-placement rules after generation

1. Trim every one-shot to start exactly on its transient.
2. Place the transient on the contact frame, or 1 frame after.
3. Fade tails out naturally; never cut a tail at a hard edit.
4. Level each SFX against the voice, not against other SFX.
