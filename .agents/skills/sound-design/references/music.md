# Music: direction, AI prompts, editing to picture

```
verified: 2026-11-27
sources:
  - https://elevenlabs.io/docs/overview/capabilities/music/best-practices
  - https://ai.google.dev/gemini-api/docs/models/lyria-realtime-exp
  - https://musicbusinessworldwide.com/suno-v6-ai-music-models-launch-in-partnership-with-wmg-bmg-and-believe
  - https://www.musicbusinessworldwide.com/warner-music-group-settles-with-suno/
  - https://www.musicbusinessworldwide.com/universal-music-settles-udio-lawsuit-strikes-deal-for-licensed-ai-music-platform
```

## Music direction

Music has a job. Name it before choosing a sound:

- set the era or place
- carry emotion the picture can't
- give the edit a pulse
- play against the picture (anempathetic)
- brand the channel

Then brief it like a composer would want:

| Slot | Example |
|---|---|
| Job | "Ironic lightness that turns ominous at the turn" |
| Energy curve | "Sparse 0:00–0:20, builds 0:20–0:27, drops out 0:27.5, returns low at 0:29" |
| Tempo | "92 BPM" (so the edit can snap to the grid) |
| Key | "D minor" (so tonal SFX can match) |
| Instrumentation | 3–5 instruments, named: "upright piano, brushed snare, upright bass, low strings at the turn" |
| Texture | "recorded in a small wooden room, slight tape hiss, close and dry" |
| Era / reference | "1910s ragtime feel played straight" (describe qualities; don't name living artists) |
| Structure | Sections with durations matched to the edit |
| Ending | "button ending: final hit plus natural decay, no fade-out" |
| Vocals | "instrumental only" (say it explicitly) |

### Avoiding the stock sound

The ukulele-glockenspiel-claps "inspirational" bed and the piano-arpeggio "emotional corporate" bed are the most-used stock genres there are [C]. To avoid them:

- Ask for **sparser arrangements** and **fewer instruments**.
- Ask for **texture over genre**: "a single cello with bow noise", "a detuned upright piano", "a drum machine through a guitar amp".
- Ask for **a pulse or drone instead of a song** under heavy VO.
- Or no music at all, with ambience carrying the piece. Strong VO often sounds better alone.

## AI music generators (as of the verified date)

Status changes fast. Re-check before relying on any of this.

- **Suno:**
  - v6 launched globally in September 2026. Suno says v6 was trained with licensed data under partnerships with WMG, BMG and Believe.
  - Warner settled with Suno in November 2025. Other label litigation was reported ongoing.
  - Downloads require a paid plan.
  - Prompts use a style field (genre, era, instruments, BPM, mood) plus structure tags in the lyrics field: `[Intro] [Verse] [Chorus] [Bridge] [Instrumental] [Break] [Outro] [End]`.
- **Udio:** settled with UMG (October 2025) and WMG (November 2025) and moved toward a licensed, more closed creation platform. Check current download and usage terms.
- **ElevenLabs Music:**
  - The docs recommend detailed prompts, "instrumental only" for no vocals, and section-by-section descriptions.
  - Composition plans with section durations let you match the edit.
- **Google Lyria:** Lyria RealTime (experimental) streams music steered by weighted prompts and controls for BPM, density and brightness. Google marks all output with SynthID.
- **Stable Audio:** good for loops, textures and beds.

**Universal prompt habits:**

- BPM and key
- "instrumental only"
- 3–5 instruments
- sections with durations
- "hard button ending, no fade"

Generate several takes and cut the best section to picture. Don't expect the right structure in one take.

## Editing music to picture [C, standard editor practice]

- **Frames per beat** = fps × 60 / BPM. At 120 BPM and 30 fps that's 15 frames.
- **Cut and reveal on downbeats** and phrase changes (every 4 or 8 bars), not on every beat.
- **Secondary moves** go on beats 2 and 4, or on the off-beat hats.
- **Music edits:** cut on a transient or a downbeat where the harmony matches. Crossfade 2–10 frames, and hide edits under an SFX hit.
- **Back-time the ending.** Place the music's real ending on the last frame, then edit backwards to fit. A button ending lands; a fade-out apologizes.
- **Let it breathe.** Leave 1–2 bars of music alone between VO thoughts.
- **Drop out before the key line;** return on the payoff.

## Sonic logos and series identity

- **One hummable gesture, 1–3 s,** that works on a phone speaker and in mono [C]. The Netflix "ta-dum" works because you can hum it.
- **Build it from the channel's motif or key.** Make short, long and sting variants from the same DNA.
- **Same position every time** (open or close). Never more than once per video.
- **Lock it in the series bible** with key, BPM, instruments and file names.

## Rights

- Record where every track came from: library and license ID, or generator plus plan plus date plus prompt.
- AI music terms differ by plan and changed repeatedly in 2025–26. Check the current terms at generation time, especially for commercial and client work.
- Don't prompt "in the style of <living artist>". Describe the musical qualities instead.
