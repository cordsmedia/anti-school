# Film scoring: harmony that carries feeling, built from generated tones

`music.md` covers briefing a track and cutting it to picture. This file covers *composing* one for a short. It picks the harmony for each line, ties notes to things on screen, and builds real-sounding notes from generated one-shots when you have no instrument library.

Grades: the harmony table is long-standing film and songwriting practice [C]. The "Seen in a test" notes come from one 2026-11 production where two agents scored the same 6-line script; they are observations from one production, not studies [C].

## 1. Think like the composer

- **Score the story, not the words.** Name the feeling of each sentence first, then pick the harmony that carries it. The voice says it; the music makes you believe it.
- **One idea, developed.** A short gets one musical idea, shown changing. It does not get a medley. A medley of moods reads as stock; one idea that keeps its promise is what people remember.
- **Tie notes to things on screen.** When an object *is* a note, the viewer hears the picture and sees the music. Two senses agree, and the moment hits harder than either alone.
- **Silence is a note.** The last chord dying into true silence is the punchline. Give it 2–3 s at least, and let the reverb tail decide when the silence starts, not a cut.
- **Let the music carry it, and clear the room.** When the music is the feeling, pull the SFX beds down or out. A roaring ambience under a fragile chord kills the chord.

### Worked example: "Candles"

A 6-line voice-over about wishes. Picture: a field of candles lighting one by one.

| Line's feeling | Harmony | On screen |
|---|---|---|
| Alone, listening | A single low G (cello) | One candle lit |
| Wealth, health, love land one by one | G → G+D → G B D → Gmaj7 (each new note enters on its stressed word) | Each new candle is one new chord tone |
| Doubt: "don't think it's too late" | Bass drops a major third to E; same notes on top (Gmaj7 becomes Em9) | The light dims |
| Wonder: "we all have time" | Bass moves to C with a #11 on top (Cmaj9#11, Lydian lift) | The field brightens and rises |
| Home: "while we're still alive" | Back to G | All candles steady |
| Ending | Notes leave one at a time, then 2–3 s of true silence | Candles go out one by one |

Seen in a test: this one-chord score was the strongest of four in the production. Removing a roaring "wave" SFX and an ember bed under it is what made the chord land.

## 2. What harmony tends to do to people [C]

| Sound | Tends to feel | Use it for |
|---|---|---|
| A single low drone note | alone, attentive, "listen" | the opening, one person speaking |
| Open fifth (root + 5th) | stable, plain, ancient | foundations, strength |
| Adding the major 3rd | warm, human, "yes" | comfort, arrival |
| Major 7th on top (G B D **F#**) | tender, bittersweet, longing | love, memory, beauty that will pass |
| add9 | open, hopeful, wide | hope, sky |
| Bass down a major 3rd, same notes on top (Gmaj7 → Em9) | the same world, darker; doubt | the shadow line |
| Bass to IV with a #11 (Cmaj9#11 under G material) | lift, wonder, light coming in | the turn toward hope |
| Back to I | home, resolve, peace | the ending line |
| Suspensions (sus2, sus4) that resolve | waiting, then relief | a held breath before the payoff |
| Minor iv in a major key (C minor in G) | nostalgia, "it used to be" | regret |
| Low register | weight, body, the ground | the speaker, the earth |
| High register | air, distance, the sky | things rising or leaving |
| Wide spacing (low root, high colour notes) | cinematic, spacious | big emotional moments |
| Close cluster (notes a step apart) | intimate, tense, shimmering | a crowd of small voices |

- **Move the bass under held notes.** It's the cheapest strong move in film scoring: the top notes stay, only their meaning changes. Move each voice by the smallest step (voice leading).
- **Harmonic rhythm.** In a 30 s short, change chord on the sentence, never on every word. Let single notes *enter* on stressed words.
- **Choose the key from your best sound.** Find the steadiest, best-sounding take, keep it unshifted, and move everything else to its key.
- **Under a voice,** keep music about 10–14 dB under the VO and out of 1–4 kHz, where speech lives. Let it rise about 5 dB when the voice stops (`mix.md` has the full table).

## 3. Depth, size and distance as pitch [C]

- Near and big means low and loud. Far and small means high and quiet. Give front rows of a crowd the lower notes and back rows the higher ones; the ear reads it as depth.
- Things leaving upward should *go up*. An octave-up shimmer (the tail pitched +12 into a long reverb) sounds like light rising.
- Things ending: stop the dry note and let only its reverb continue, so the note "becomes the room". It's the musical version of a flame turning into smoke.

## 4. How sampled instruments work [C, standard sampler practice]

- **Multisampling.** Libraries record many notes per instrument, often every note or every 2–3 semitones (one key zone each), at several loudnesses (velocity layers), with 2–4 takes per note (round robins) so repeats don't sound like a machine gun.
- **Why one sample can't cover everything.** Pitching by resampling moves the whole spectrum, including the *formants* (the body resonances that make a cello sound like a cello). Real instruments keep formants fixed as the note changes. Shift too far and a cello becomes a toy or a monster.
- **How far a note can move and still sound natural** (by ear, rule of thumb):

| Source | Plain resampling | With formant-preserving shift |
|---|---|---|
| Strong-bodied acoustic (cello, guitar) | about ±2–3 semitones | about ±5–7 |
| Voices and choirs (the most sensitive) | about ±2 | about ±4 |
| Pure tones (glass, bells, singing bowls, sine pads) | ±6 or more, even an octave | not needed |
| Noisy or percussive (puffs, wind, clicks) | free; higher reads as smaller | not needed |

  Pure tones forgive large shifts because there's almost no body resonance to give them away. That makes them the best raw material for a chord built from one generated sound.
- **Length changes with pitch** under plain resampling: up is shorter, down is longer. Accept it, or time-stretch to keep the length.
- **Sustain by looping.** A sampler holds a note by looping a steady middle section with a crossfade, then plays a release. Use equal-power crossfades and vary the loop entry point so the hold doesn't sound like a loop.
- **ADSR** (attack, decay, sustain, release) shapes every note. Slow attack is a swell, fast attack is a pluck or strike, long release is a ring-out.

## 5. Building notes from a sound-effect generator

A sound-effect model can't write a score, but it can make one steady note of one material. Seen in a test with ElevenLabs sound effects (2026-11):

1. **Ask for one sustained note of one material:** "a bowed glass, one continuous note, steady pitch, no vibrato, dry", about 20 s. Bowed glass and cello came back fully steady.
2. **Expect choirs to drift.** Generated choir takes held a steady pitch only about a quarter to a third of the time; they sing melodies even when told not to. Use them as texture only, or generate many and keep the steady one.
3. **Measure pitch before using a take as a note.** A prompted note name does not give that note. Run a pitch tracker over the file (for example `aubiopitch`, `librosa.pyin`, or Praat) and count the share of analysis windows within half a semitone of the median. Keep takes that are steady through most of the hold; drop the rest. Then shift each kept take to its exact target.
4. **Pair a strike with a sustain** (a glass bell at the onset, a rubbed glass for the hold). It reads as a played instrument, not a pad.
5. **Render the score offline into stems** (score, ending FX) and place them whole on the timeline. A video editor's timeline is not a sampler, so do the composing in code or a DAW and import the result.

## 6. Mix floor for a score

- Level every generated hit before placing it (loudness-normalize per file), then master the whole film once: about −14 LUFS and −1 dBTP for social (`mix.md`).
- Nothing is louder than the voice while it speaks.
- True silence at the end is allowed when it means something.

## Tooling a host would need to score in place

For anyone building an editor that scores inside the timeline, these are the pieces that matter:

- a sampler instrument: key zones, auto-detected root note, velocity layers, round robins, crossfaded loops, ADSR, formant-preserving pitch
- note clips keyed to events (a VO word, a layer appearing)
- a chord track that note tracks snap to
- reverb and shimmer sends, and ducking under the VO
- generate-to-sample: prompt one steady note, measure its pitch, map it to a key zone
