# TTS markup: preparing a script for any voice model

The script that reads well on the page often trips a TTS model. This pass converts a production script into text a model will perform well.

## 1. Strip production tags

Keep only spoken lines. Drop `VISUAL:`, `SFX:`, `ON-SCREEN:` and friends. Keep bracketed delivery cues only if the target model supports audio tags.

## 2. Normalize

| Write | Instead of | Why |
|---|---|---|
| nineteen nineteen | 1919 | Years get read as numbers ("one thousand nine hundred...") by some models |
| twenty-one | 21 | Consistency across models |
| two point three million | 2.3M / 2,300,000 | Abbreviations and long digits get mangled |
| percent | % | Symbols are skipped or misread |
| versus | vs. | |
| for example | e.g. | |
| Doctor Smith | Dr. Smith | |
| January fifteenth | Jan 15 | |

Multilingual v2 normalizes numbers well; expressive models can still slip. Normalize anyway; it costs nothing.

## 3. Pronunciation

- Respell names phonetically when a model gets them wrong: "Puleo" → "Poo-LAY-oh". Keep a pronunciation list in the bible.
- Some models support IPA or pronunciation dictionaries; check the model card.
- Test the hardest names first, alone, before generating the whole script.

## 4. Pacing with punctuation

| Mark | Effect (typical) |
|---|---|
| `.` | Full stop, falling pitch |
| `,` | Short breath |
| `...` | Hesitation, trailing, suspense |
| `—` | Interruption or sharp turn |
| Line break / new paragraph | A beat; often a slightly longer pause |
| `?` | Rising pitch; use only for real questions |
| CAPS on one word | Emphasis in models that support it (v3/v4); one word, not a whole line |

## 5. Audio tags: where they earn their place

Use tags at **turns**, not everywhere:
- The hook: usually no tag, or one that sets the overall attitude.
- A shift in emotion: `[quietly]` when the story hits the deaths.
- A reaction: `[laughs]`, `[sighs]` where a real narrator would actually do it.
- A pause before a reveal: `[pause]` or `...`.

Over-tagged (overacts):
<!-- slop:off -->
`[excited] In 1919 [dramatic] a wave of [scared] molasses [sad] killed twenty-one people [shocked].`
<!-- slop:on -->

Directed:
`In nineteen nineteen... a wave of molasses killed twenty-one people.`
`[amused] The company's fix? Paint it brown.`
`[quietly] Twenty-one people.`

## 6. Chunking

- One chunk = one scene or beat, roughly 1–4 sentences.
- Keep context: include the previous sentence if the model supports continuity features, or keep chunks in one request when tone must match.
- Regenerate chunks, not whole scripts.

## 7. Delivery notes per chunk

Write one line of direction above each chunk for the human reviewing takes, even if the model never sees it: "Deadpan. Land 'brown'." It's how you judge a take.
