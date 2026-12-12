# Audition protocol and expression experiments

Picking a voice by listening to library previews is how everyone ends up with the same three voices. Audition on your own script, blind.

## Voice audition

1. **Pick a 15–25 second excerpt** with range: the hook, one emotional shift, one dry line.
2. **Shortlist 3 voices** that fit the casting brief. Include at least one you wouldn't have picked (a different age, texture or accent).
3. **Two settings each:** the model's expressive setting and its consistent setting (see the model card).
4. **Same markup for every take.** Only the voice and setting change.
5. **Level-match every take** to the same integrated loudness (for example −16 LUFS, with `ffmpeg -af loudnorm=I=-16:TP=-1.5`) before anyone listens. In one test production, nine raw auditions ranged from about −17 to −36 LUFS; unmatched, the loudest take wins by volume, not by performance [C].
6. **Label blind:** A1, A2, B1, B2, C1, C2. Don't tell the user which is which until after ranking.
7. **User ranks** top 2 and says one line on why. Listen for: believable? matches the casting brief? fatiguing over 60 seconds?
8. **Winner gets a long test:** a full 60-second chunk. Some voices drift or tire over length.
9. **Log it** (below) and lock the winner in the bible.

**If the agent can't hear.** It still runs steps 1–5 and measures each take (loudness, true peak, pause lengths). Then it says it did not listen, and the human ranks. An agent's guess at "warmest take" from a file name or a prompt is not an audition.

## Expression experiments

To learn how a model responds to direction, change one thing at a time on the same line. Run this grid once per new model or voice, and save the results.

Test line: `The company's fix was to paint it brown.`

| # | Variable | Variant |
|---|---|---|
| E1 | baseline | `The company's fix was to paint it brown.` |
| E2 | punctuation | `The company's fix... was to paint it brown.` |
| E3 | split | `The company's fix? Paint it brown.` |
| E4 | emphasis | `The company's fix was to paint it BROWN.` |
| E5 | preset tag | `[amused] The company's fix was to paint it brown.` |
| E6 | custom tag | `[trying not to laugh] The company's fix was to paint it brown.` |
| E7 | situational tag | `[telling a friend something unbelievable] The company's fix was to paint it brown.` |
| E8 | reaction | `The company's fix was to paint it brown. [laughs]` |
| E9 | shift | `[starting serious, then breaking into disbelief] The company's fix was to paint it brown.` |
| E10 | stability | E7 at the most expressive and the most consistent settings |

For each: does the tag change the performance? Does it overact? Is it consistent across 3 generations?

## Log format

Keep in `.creator/voice-log.md` (user project) or `calibration/voice/` (this repo):

```markdown
## 2026-10-19 · eleven_v4 · voice: <name/id>
| Take | Variant | Setting | Verdict | Notes |
|---|---|---|---|---|
| E5 | [amused] | expressive | ✓ | natural smile, not a laugh |
| E6 | [trying not to laugh] | expressive | ✓✓ | best; slight break on "brown" |
| E8 | [laughs] | expressive | ✗ | laugh sounds canned |
Rules learned: custom situational tags > emotion presets for this voice; avoid [laughs] at line end.
```

Rules learned go into the bible's `audio.voiceover.tag_vocabulary`, so future scripts use what works.
