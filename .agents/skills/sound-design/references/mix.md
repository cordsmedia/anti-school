# Mix and delivery

## Relative levels [C, starting points]

| Element | Level |
|---|---|
| VO / dialogue | The anchor. About −20 to −16 LUFS short-term inside a −14 LUFS mix |
| Music under VO | About 15–20 dB below the voice |
| Music without VO | Up to about 6–10 dB below where the voice would sit |
| SFX under VO | Peaks about 6–10 dB below VO peaks |
| Hero hit in a gap | Can reach the voice level; it's the loudest SFX moment |
| Ambience / room tone | Just audible; you notice it only when it stops |

## Ducking [C]

- Sidechain the music (and the SFX bus) from the VO.
- 4–8 dB of reduction for most beds, 10–12 dB for dense music.
- Attack 5–20 ms, release 200–500 ms. Shorter releases pump audibly.
- Cleaner alternative: a dynamic EQ on the music that dips 2–4 dB at 1–5 kHz only while VO plays. The music keeps its body and the voice gets its lane.

## EQ carve [C]

- VO: high-pass at 80–100 Hz. Presence lives at 2–5 kHz.
- Carve music and SFX at 2–5 kHz by 3–6 dB rather than boosting the voice.
- Mud lives at 200–500 Hz. If the mix feels thick, cut there on the music and the SFX before anything else.
- Each SFX layer owns one frequency slot (`spotting.md`).

## Loudness targets

| Destination | Integrated | True peak | Grade / source |
|---|---|---|---|
| YouTube, Shorts, TikTok, Reels, most social | about −14 LUFS | −1 dBTP | [C] Platforms normalize playback but publish no single official target. YouTube turns loud uploads down and does not turn quiet ones up. |
| Spotify | −14 LUFS default | −1 dBTP (−2 if the master is louder than −14) | [A] Spotify for Artists loudness normalization docs |
| Podcasts | about −16 LUFS | −1 dBTP | [C] Common delivery spec |
| Broadcast, Europe | −23 LUFS ±0.5 | −1 dBTP | [A] EBU R128 |
| Broadcast, US | −24 LKFS ±2 | −2 dBTP | [A] ATSC A/85 |

Mixing louder than the target doesn't make it louder for the viewer. The platform turns it down, and you've thrown away dynamics for nothing.

## Phone speakers

- Most phone speakers drop most of the signal below about 200–300 Hz [C]. Sub drops and 808 tails vanish.
- To make low end read on a phone:
  - Add harmonics with saturation, so the ear infers the missing fundamental [A, psychoacoustics].
  - Layer a 100–250 Hz knock on top of the sub.
- Check the mix in mono and on a phone at normal volume. Most short-form is heard this way, often with no sound at all, so the picture must still work muted.

## Measuring when you can't listen

An agent that can't hear the mix still has a meter. Measure, report, and say what wasn't heard [C, seen in a 2026-11 test production where three of four agent runs could not play their own audio].

| Check | How (ffmpeg) | Pass |
|---|---|---|
| Integrated loudness, true peak | `ffmpeg -i mix.wav -af ebur128=peak=true -f null -` | at target (table above) |
| Silence gaps | `-af silencedetect=noise=-50dB:d=0.3` | gaps only where the silence plan put them |
| Per-file level before comparing | `-af loudnorm=I=-16:TP=-1.5` on each candidate | every candidate at the same LUFS |
| Pitch of tonal sounds | a pitch tracker (`film-scoring.md`) | steady through the hold, on the target note |

**Level-match every audition.** Raw generated takes in one test spanned about 20 dB (−17 to −36 LUFS). The loudest take wins any comparison that isn't level-matched.

## Delivery checklist

- [ ] VO intelligible on a phone speaker, in mono.
- [ ] Integrated loudness and true peak measured with a meter, not estimated.
- [ ] No clipping or inter-sample peaks over target.
- [ ] Music edits clean (no clicks; crossfades of 2–10 frames on transients).
- [ ] Ending is a button (a final hit plus natural decay) or a deliberate fade, never a random cutoff.
- [ ] Stems saved if the host supports them (VO, music, SFX, ambience).
- [ ] Licenses and generation terms recorded.
- [ ] Anything not heard by a human or an agent is listed as "not heard" in the hand-off.
