# Model card: ElevenLabs text to speech

```
verified: 2026-10-19
sources:
  - https://elevenlabs.io/docs/overview/models
  - https://elevenlabs.io/blog/elevenlabs-audio-tags-list
  - https://unite.ai/elevenlabs-launches-eleven-v4-with-low-latency-turbo-variant   (secondary)
stale_after: 2026-12-18
```

If today is past `stale_after`, re-read the official sources before relying on anything below, and update this card.

## Models

| model_id | For | Notes |
|---|---|---|
| `eleven_v4` | Most expressive narration, characters, audiobooks, multi-speaker dialogue | Launched 2026-09-28. 90+ languages. 10,000 characters per request. Recommended by ElevenLabs for expressive narration. |
| `eleven_v4_turbo` | Real-time / agents | ~100 ms model latency (vendor figure). Supports audio tags. |
| `eleven_v3` | Previous expressive generation | 70+ languages, 5,000 chars. Scripts written for v3 tags work on v4. |
| `eleven_v3_conversational` | Previous real-time expressive | ~280 ms |
| `eleven_multilingual_v2` | Stable long-form, predictable delivery | 29 languages, 10,000 chars. Good at normalizing numbers. |
| `eleven_flash_v2_5` | Fast, cheap, real-time | ~75 ms, 32 languages, 40,000 chars. Text normalization off by default. |
| `eleven_flash_v2` | Fast, English only | ~75 ms |

Deprecated: `eleven_turbo_v2_5`, `eleven_turbo_v2` (use the Flash equivalents).

**Default for creator voiceover:** `eleven_v4`. Fall back to `eleven_multilingual_v2` when you need the most predictable, even read across a long script and expressiveness matters less.

## Audio tags (v3, v4, v4 Turbo)

Natural-language cues in **square brackets** placed before the words they affect. Not a fixed list: you can write custom tags.

| Category | Examples |
|---|---|
| Emotion, high energy | `[excited]` `[playful]` `[amazed]` `[proud]` |
| Emotion, heated | `[mad]` `[aggressive]` `[bitter]` |
| Emotion, tense | `[anxious]` `[scared]` `[confused]` |
| Emotion, low energy | `[tired]` `[bored]` `[despair]` `[let down]` |
| Emotion, calm | `[peaceful]` `[content]` `[thoughtful]` |
| Delivery / volume | `[whispers]` `[shouts]` `[softly]` `[quietly]` `[low, threatening]` |
| Pacing | `[slowly]` `[rushed]` `[pause]` `[long pause]` `[drawn out]` |
| Reactions | `[laughs]` `[sighs]` `[gasps]` `[clears throat]` `[crying]` |
| Accents / characters | `[British accent]` `[Australian accent]` `[pirate voice]` |
| Sound effects | `[thunder rumbling]` `[footsteps]` `[door creaking]` `[clapping]` |
| Custom | `[whispering, fearful]` `[like a sports commentator, speeding up]` `[out of breath after running up the stairs]` `[starting calm, then losing patience]` |

Rules from the official guide:
- A tag affects what follows and **carries forward** until another tag.
- **One tag per clause.** Contradictory tags on the same words blur the performance.
- Several cues go in **one bracket, comma-separated**: `[nervous, trying to sound confident]`.
- Start with a common tag, then add specifics.
- Use **square brackets only**. A malformed tag, or a tag on a model that doesn't support tags, gets read aloud.
- Pacing also comes from punctuation: ellipses, dashes, capitals.
- Give context: longer passages give the model more to infer delivery from.

v4 adds small human touches (stammers, groans) on its own and follows tags more consistently than v3, per ElevenLabs.

## SSML

`<break time="..."/>` and other SSML are **not** the control mechanism on v3/v4; secondary reporting says SSML is disabled on v4 [verify]. Use `[pause]`, punctuation, and line breaks. On `eleven_multilingual_v2` and Flash models, `<break>` has historically worked; confirm in current docs before relying on it.

## Voice settings

Not covered in the sources above; check the API reference before setting values. Historically: **stability** (lower = more expressive and variable, higher = more consistent and flatter), **similarity boost**, **style exaggeration**, **speaker boost**, and **speed**. On v3 the stability control was presented as three presets (Creative / Natural / Robust). Treat any numeric defaults you remember as unverified for v4.

Starting point to test [D]: the most expressive stability that stays consistent across three takes of the same chunk.

## Unverified, check before use

- Inline IPA pronunciation on v4 (reported by a third-party model host).
- Exact multi-speaker formatting for the Text to Dialogue API.
- Pricing and credits per model.

## How to refresh this card

1. Fetch the sources above, plus the API reference for text-to-speech and voice settings.
2. Update the table and the tag rules. Mark anything you couldn't confirm as unverified.
3. Set `verified` to today and `stale_after` to today + 60 days.
4. Note changes in the repo `CHANGELOG.md`.
