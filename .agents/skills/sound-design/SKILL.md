---
name: sound-design
description: Designs sound like a senior sound designer. It spots the exact moments that need a sound and the ones that need silence, builds layered SFX that aren't cliché, plans music and mix levels, composes simple scores from harmony, and writes precise prompts for AI sound-effect and music generators (ElevenLabs, Stable Audio, Suno and others). Use when the user needs SFX, a sound pass, music for a video or animation, a score, a cue sheet, a mix or loudness plan, a sonic logo, prompts for AI SFX or music, or says the audio feels cheesy, generic, AI, too loud, annoying, cluttered or flat.
license: MIT
metadata:
  version: "0.3.0"
  status: beta
  category: production
  pack: creator-skills
---

# Sound Design

Sound tells the viewer how to feel about what they see, and it does it before they've decided anything. Michel Chion calls this *added value*: sound changes what we think we saw (*Audio-Vision*, 1990) [C]. A senior sound designer's main skill is choosing **which few moments** get a sound, **what that sound is made of**, and **where silence does more**.

What amateurs and AI tend to produce:

- a whoosh on every cut
- a riser into every transition
- a do-re-mi ping for every list item
- a ukulele bed under everything
- all of it 6 dB too loud

That's the opposite of this skill.

## Depth and budget

Default `auto`: this file, plus `references/spotting.md` for any sound pass and `references/ai-prompting.md` when generating. `lean` = this file only. `deep` = all references. Listen in one pass with picture, at the end of a section, not after every placed sound.

## The floor

1. **Voice is king.** Nothing masks a word. Music ducks under VO. SFX peak about 6–10 dB below VO peaks, except deliberate hits in gaps [C].
2. **Sound the cause, not the motion.** A sound goes on the moment something *lands, locks, breaks, reveals or changes state*. It doesn't go on every frame something travels. Travel gets at most one soft movement sound, and only when the speed or distance matters [C].
3. **Budget the hits.** Under VO, about 3–5 deliberate SFX per 10 seconds; without VO, about 6–8. Leave a gap of 0.5 s or more every 10–15 s. These are starting heuristics [D]: calibrate by ear and by taste.
4. **Two and a half streams.** Listeners track about 2–3 distinct sound streams at once (Walter Murch's "dense clarity, clear density") [C]. Voice + music + one effect layer is the usual ceiling. When the music carries the feeling, pull the SFX beds and ambiences down or out so it can land.
5. **Silence is the biggest hit.** Drop the music before the key line or the reveal, then bring it back on the payoff. Plan the silences first.
6. **Sync on the frame.** Impact transients land on the contact frame or 1 frame after it, never more than about 1 frame before. Audio arriving early is detected sooner than audio arriving late: ITU-R BT.1359 finds detectability at about 45 ms early vs 125 ms late [A].
7. **Match the material.** A paper graphic sounds like paper, a glass card like glass, a metal number like metal. The visual's material decides the sound's source.
8. **Tune it to the music.** Tonal SFX (pings, swells, stings) sit in the music's key, or they're un-pitched. Random pitches clash with the score and make it sound cheap. A generated tone is not the note its prompt named: measure its pitch before using it as a note (`references/film-scoring.md`).
9. **Vary repeated sounds.** Never fire the same sample twice in a row. Rotate 3–5 variants and randomize pitch by ±1–3 semitones and gain by ±1–2 dB [C, game-audio practice].
10. **It must survive a phone speaker.** Phone speakers drop most of what's below about 200 Hz. Give sub hits a 100–250 Hz knock or harmonic saturation so they read on phones [C; missing-fundamental effect, A].
11. **Loudness to the destination.** Short-form and YouTube: about −14 LUFS integrated, −1 dBTP true peak. Broadcast: EBU R128 −23 LUFS or ATSC A/85 −24 LKFS [A for the broadcast specs, C for platform playback targets].
12. **Can't hear it? Measure it and say so.** An agent without ears measures what it can: integrated LUFS, true peak, silence gaps, and pitch steadiness of tonal sounds. It states plainly what it did not hear, and hands the human a level-matched audition of 2–3 options instead of picking one by its description.
13. **Level-match before any comparison.** Louder sounds better. Normalize every candidate (voices, music takes, SFX options) to the same loudness, for example −16 LUFS, before anyone compares them, blind or not.
14. **Rights are real.** Use library, licensed or generated audio under a plan that grants commercial use. AI music licensing changed a lot in 2025–26 (see `references/music.md`). Check current terms.

## Procedure

1. **Read** the script, storyboard, motion map (HERO/LINK/HOLD/QUIET from `motion-design`) and look sheet (sound palette from `art-direction`).
2. **Sonic world.** In one sentence: materials, space, era, music texture. "Wood, paper and brass in a dry small room; sparse upright piano and brushed snare; no synths."
3. **Silence plan first.** Mark where the music drops out and where the room tone alone holds. These are usually the turn, the reveal, and the line before the punchline.
4. **Spot the hits** (`references/spotting.md`). Tag each candidate HERO, SUPPORT or NO, with a reason. Cut every SUPPORT that doesn't earn its place. Count against the budget.
5. **Design each hit:** transient + body + tail, each from a different source, matched to the material, tuned to the key.
6. **Music:** one idea, developed, not a medley. Cue in, change, drop and out points on downbeats and phrase changes. Write the prompt or brief (`references/music.md`), or compose it from harmony and generated tones (`references/film-scoring.md`).
7. **Generate or select** (`references/ai-prompting.md`). Small batches, short one-shots, layered by hand.
8. **Mix** (`references/mix.md`): VO anchor, ducking, EQ carve, loudness.
9. **One listen** with picture, on headphones and on a phone speaker. Fix the top 3 problems. Done. If you can't listen, run the floor-12 measurements instead and report what wasn't heard.

## Output shape: cue sheet

```markdown
## Cue sheet: <title>
Sonic world: <one sentence>     Key / BPM: D minor · 92     Loudness: −14 LUFS · −1 dBTP
Silence plan: 0:27.5–0:29.0 music out, room tone only (before the reveal)
Budget: 11 SFX in 45 s (VO present) · gaps at 0:09, 0:27, 0:38

| Time | Frame | Type | Sound (layers) | Job | Level / notes |
|---|---|---|---|---|---|
| 0:00.0 | f0 | MUSIC in | upright piano + brushed snare, sparse | era + irony | −20 dB under VO |
| 0:12.4 | f372 | SFX SUPPORT | pen tick (transient) + paper slap (body), dry | number lands | −12 dB rel. VO, pitch-varied |
| 0:28.0 | f840 | SFX HERO | rivet crack ×3: metal snap + low thump + street reverb tail | the tank fails | in the silence, loudest SFX of the piece |
| 0:29.0 | f870 | MUSIC back | low strings swell in, D minor | aftermath | ducked under VO from 0:30 |
```

Every row has a job. If the job column says "transition" or "energy", ask what in the story changed at that frame. If nothing did, cut the row.

## References

| File | Size | Read when | Depth |
|---|---|---|---|
| [references/spotting.md](references/spotting.md) | ~1.5k tokens | Deciding which moments get sound; layering; designing a hit | auto: any sound pass |
| [references/cliches.md](references/cliches.md) | ~1.5k | Crit pass; "sounds cheesy / AI / stock"; replacing a cliché | standard, every crit |
| [references/mix.md](references/mix.md) | ~1.5k | Levels, ducking, EQ, loudness, phone translation | auto: mixing or delivery |
| [references/ai-prompting.md](references/ai-prompting.md) | ~2k | Writing prompts for AI SFX and video-to-audio models | auto: generating SFX |
| [references/music.md](references/music.md) | ~2k | Music direction, AI music prompts, cutting music to picture, sonic logos, rights | auto: music |
| [references/film-scoring.md](references/film-scoring.md) | ~2.5k | Composing a score: harmony by feeling, notes tied to picture, pitch-shift limits, building notes from generated tones | auto: composing music, not just briefing it |

Related skills: `motion-design` (spotted together), `art-direction` (sound palette), `voice-direction` (VO), `series-bible` (sonic identity).

## Voice floor

Describe sounds by source, material, action, space and size. "A wooden ruler snapped close to the mic, dry, short" beats "a satisfying impact sound". Full rules: the `human-writing` skill.
