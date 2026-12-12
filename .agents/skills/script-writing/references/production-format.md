# Production format (v1)

The shared script format for the pack. `script-writing` produces it; `storyboarding`, `voice-direction`, `sound-design` and `series-bible` consume it. It's plain Markdown, so it reads fine in any editor and diffs cleanly in git.

Changing a tag name or the header shape is a **breaking change** (see the repo's architecture doc).

## Header

```markdown
# <Title>
Format: <Short | Long-form | Ad | Skit | Animation | Talking head> · <runtime> · <aspect> · ~<words> words · profanity <0-3> · energy <value>
Series: <bible name, optional>
```

## Scenes

```markdown
## <n> · <BEAT NAME> (<start>–<end>)
```

`<n>` is the scene number. `<BEAT NAME>` matches the beat sheet. Times are `m:ss`.

## Line tags

One tag per line, uppercase, followed by a colon. Lines without a tag are treated as VO by the tools, but always tag in final scripts.

| Tag | Meaning | Spoken? |
|---|---|---|
| `VO:` | Voiceover narration | yes |
| `NAME:` (any caps name, e.g. `SAM:`) | A character or on-camera speaker | yes |
| `NAME (direction):` | Speaker with a delivery note: `SAM (whispering):` | yes |
| `VISUAL:` | What we see. Specific. One shot or one change. | no |
| `ACTION:` | What moves (animation, skits) | no |
| `ON-SCREEN:` | Text on screen, exact words | no |
| `B-ROLL:` | Insert footage over the talking head | no |
| `CUT:` | Edit instruction: jump cut, smash cut, match cut | no |
| `SFX:` | A sound effect with a job | no |
| `MUSIC:` | Music cue: in, out, change, drop, silence | no |
| `NOTE:` | For the team. Never produced. | no |

Inline delivery inside spoken lines uses square brackets, which TTS models with audio tags can read directly and other tools strip: `VO: [quietly] Twenty-one people.` Keep bracket cues short and only where delivery matters. `voice-direction` adds model-specific markup later.

## Footer

```markdown
---
Sources: <one per line, for any real fact>
Word count: <spoken words> · Est. runtime: <m:ss> at <wpm> wpm
Open loops: <Q1 opened 0:00 → closed 0:38>, ...
```

## Timing math

```
words budget = runtime_seconds / 60 × wpm
section time = section_words / wpm × 60
```

| Delivery | wpm [C] |
|---|---|
| Calm documentary | 120–140 |
| Conversational | 145–160 |
| Punchy Short | 165–185 |
| Hype / fast-talker | 190+ (hard to follow; use sparingly) |

Pauses add time. Add ~0.5 s per deliberate beat pause, and leave room for any visual-only moment (`VISUAL:` with no VO next to it).

## Example (complete, 45 s)

```markdown
# The Molasses Wave
Format: Short · 45 s · 9:16 · ~125 words · profanity 1 · energy punchy

## 1 · HOOK (0:00–0:03)
VO: In 1919, a wave of molasses killed twenty-one people.
VISUAL: Archival-style street, Boston 1919. A brown wall enters frame left.
ON-SCREEN: 2.3 MILLION GALLONS

## 2 · SETUP (0:03–0:12)
VO: The tank was fifty feet tall, on the Boston waterfront. And it leaked from day one.
VISUAL: Tank, low angle. Brown streaks down the steel.

## 3 · ESCALATION (0:12–0:28)
VO: Neighbors collected the drips to take home. The company's fix? Paint it brown. So you couldn't see the leaks.
VISUAL: A neighbor holding a jar under a drip. Then a painter's brush covering a streak.
SFX: Slow drip, getting louder.

## 4 · TURN (0:28–0:40)
VO: January fifteenth. Warm day. The rivets started popping like gunfire. Then the whole thing split.
VISUAL: Rivet shoots out. Cut to black.
SFX: Rivet pops, three fast. Silence.
MUSIC: Drops out.

## 5 · BUTTON (0:40–0:45)
VO: [dry] Brown paint. That was the safety plan.
VISUAL: Paint can on the ground, molasses rolling past it.

---
Sources: https://en.wikipedia.org/wiki/Great_Molasses_Flood ; Stephen Puleo, Dark Tide (2003)
Word count: 79 · Est. runtime: 0:30 at 160 wpm (+ pauses and visual beats ≈ 0:40)
Open loops: Q1 "how does molasses kill people?" opened 0:00 → closed 0:40
```
