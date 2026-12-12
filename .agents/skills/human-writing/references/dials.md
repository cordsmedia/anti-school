# Dials

Dials are the shared tone controls for every writing skill in the pack. They live in `.creator/profile.md` under `voice:`. A dial set in `.creator/taste.md` or in the current request wins.

```yaml
voice:
  profanity: 1        # 0-3
  energy: punchy      # calm | conversational | punchy | unhinged
  humor: dry          # none | dry | playful | comedic
  formality: casual   # street | casual | neutral | formal
  reading_grade: 6    # 3-12
```

## profanity

The same beat at each level. Topic: the 1919 Boston molasses tank that leaked so badly the company painted it brown.

| Level | Name | Rules | Example |
|---|---|---|---|
| 0 | clean | No swearing. Strength comes from facts and rhythm. | "They knew the tank leaked. Their fix was paint. Brown paint, so the leaks wouldn't show." |
| 1 | mild | damn, hell, crap, sucks, pissed. Sparing. | "They knew the damn thing leaked. Their fix? Brown paint. So the leaks wouldn't show." |
| 2 | strong | shit, fuck, bullshit, asshole when it lands. A few per minute at most. | "They knew it leaked. Everyone knew it leaked. People took it home in jars. And the company's fix was to paint it brown so nobody could see. That was the whole fucking plan." |
| 3 | unfiltered | No cap on strength or frequency, as long as it sounds like the creator and not like a bot doing an impression of a sailor. | "A two-million-gallon tank is pissing molasses onto the street, and some suit looks at it and says, 'Make it match.' Brown paint. Problem solved. Holy shit." |

Rules at every level:
- Swear **at** something or **about** something: anger, disbelief, surprise, emphasis on a fact that deserves it.
- Put it where the emotion peaks. That's usually the reveal or the reaction to it.
- One strong word per beat. Stacking them ("holy fucking shit, this is fucking insane") reads as trying too hard, unless that's exactly the creator's thing.
- No slurs, no punching down at groups. That rule sits outside the dial: out at every level.
- Don't swear to cover a weak line. If the line only works with "fuck" in it, the line doesn't work.

**Platform note** [C, verify before relying on it]: YouTube's advertiser-friendly guidelines have treated strong profanity in titles, thumbnails, and the opening seconds of a video more harshly than profanity later in the body, and the rules have changed several times since 2023. Before a level-2+ script goes into a title, thumbnail or the first lines, check the current [advertiser-friendly content guidelines](https://support.google.com/youtube/answer/6162278). When unsure, keep the hook clean and swear in the body.

## energy

| Value | Sounds like | Sentence shape |
|---|---|---|
| calm | A documentary narrator at night. Unhurried, certain. | Longer sentences, few fragments, pauses do the work |
| conversational | A friend telling you something over coffee | Mixed; asides; "honestly"; "right?" |
| punchy | A creator with 15 seconds to make you care | Short lines, fragments, hard stops, fast turns |
| unhinged | Someone who can't believe what they just learned | Run-ons that collapse into one-word lines; interruptions; self-corrections |

## humor

| Value | Means |
|---|---|
| none | Played straight. The material carries it. |
| dry | Understatement and deadpan. The joke is never announced. "Twenty-one people died. The company's position was that this was anarchists." |
| playful | Light jokes, callbacks, a wink. Doesn't undercut the stakes. |
| comedic | Comedy is the point. Hand off to `comedy-writing` for joke construction. |

Dark material at `playful` or above: the joke targets the powerful or the absurd, never the victims.

## formality

| Value | Means |
|---|---|
| street | Slang, dropped words, regional voice. Only if it's the creator's real voice. Faked slang is worse than none. |
| casual | Contractions, fragments, "kinda", "pretty much". The default for most video. |
| neutral | Clean and clear. Explainers, brand work, education. |
| formal | Full sentences, no contractions. Rarely right for video unless it's a character. |

## reading_grade

Target grade level of the words and sentences. Spoken video for a general audience lands best around grade 5–7 [C]. This is about the words, never the ideas: a grade-5 script can explain quantum tunnelling. Higher grades are for expert audiences who want the precise term.

Fast check: if a word has a shorter synonym your audience knows, use it. If a sentence needs a comma to breathe twice, split it.
