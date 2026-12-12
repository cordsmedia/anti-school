# Captions and text over video

Most short-form is watched with the sound off, at least at first [C]. For half the audience, the captions are the script.

## Sizes on 1080 × 1920 [C, common practice; test on a device]

| Element | Font size | Notes |
|---|---|---|
| Main caption (heavy sans) | 70–110 px | Cap height about 50–80 px |
| Emphasis word | 1.2–1.5× the caption | One per line at most |
| Minimum for any text | about 48 px | Smaller vanishes after compression |
| Line width | ≤ 850–900 px | Leaves the side margins clear |
| Lines | 1–2 | Three lines is a paragraph |
| Words on screen | 1–3 punchy, up to ~6 calm | Reading pace ≤ 3–4 words per second |

For 16:9 at 1920 × 1080: captions about 48–64 px, bottom-centered within title safe, 1–2 lines of up to about 42 characters [C, common subtitle practice].

## Safe zones (9:16)

Platform overlays move and differ by app. No single official spec exists [C; check each platform's current template]:

| Zone | Avoid |
|---|---|
| Top | ~120–220 px (status bar, headers) |
| Bottom | ~320–450 px (username, caption text, buttons). Some ad layouts cover more. |
| Right | ~120 px (like, comment and share rail) |
| Left | ~60 px |

**Practical rule:** captions in the band y ≈ 1100–1450, x ≈ 90–960. Faces in the upper-middle. Test with a private upload in each app before a series locks its layout.

## Legibility over moving footage

Choose one treatment and use it everywhere:

| Treatment | Settings [C] | Feel |
|---|---|---|
| Stroke | 4–10 px outside the fill (about 6–8% of font size), usually black | Punchy, social |
| Soft shadow | 0–4 px offset, 8–20 px blur, 50–80% black | Cleaner, editorial |
| Box behind words | 8–16 px padding, radius matched to the system, 70–90% opacity | Most readable; calm |
| Scrim (gradient under the text area) | 30–60% black gradient | Cinematic; keeps type thin |

Contrast must pass 4.5:1 against the *worst* frame behind the text. A white caption with no treatment over a sky shot fails.

## Highlight strategies

- **Active word (karaoke):** the spoken word changes color or gets a box. Change it in 0–2 frames, synced to word timestamps from a transcript.
- **Key word only:** one meaningful word per line gets the accent. This is calmer and reads more designed than highlighting every word.
- **Never both at full strength.** If the active word is highlighted, the key word uses weight, not a second color.

## Caption style families (2025–26) [C]

| Family | Look | Fits | Risk |
|---|---|---|---|
| Bold pop | Heavy sans, caps, thick stroke, colored active word, pops | Hype, commentary, finance | The most copied look; reads generic |
| Clean box | Sentence case, medium weight, rounded box on the active word | Education, lifestyle | Low |
| Editorial | Serif or mono, sentence case, small, soft shadow | Essays, docs, premium | Can be too small; test the size |
| Kinetic | Words placed around the subject, varied scale, hard cuts | Music, stories, high energy | Unreadable when overdone |
| Subtitle | Classic bottom subtitles, two lines, no animation | Docs, interviews, film | Feels long-form; good for trust |

The trend in 2025–26 moved toward cleaner sentence-case and editorial captions, partly to escape the bold-pop look [C]. Let the school and dials decide.

## Rules

- **Caption text equals the spoken words.** Edit fillers out only if the profile allows, and never change meaning.
- **Spell numbers the way they're said** ("2.3 million", not "2,300,000"), unless the number is the visual hero.
- **One emoji maximum per caption,** and only if it carries meaning (taste dials can override).
- **One band, clean hand-offs.** Keep the position fixed in a single caption band. Move captions only on a cut, to dodge a face or a key graphic. Captions that jump around the frame read worse than one steady band [C, seen in a 2026-11 test production].
- **No overlaps, checked by numbers.** Each caption's out time is at or before the next one's in time. Check every boundary from the timeline data; a one-frame overlap shows two captions stacked and is easy to miss on a contact sheet.
- **Animation rules** live in `motion-design` (kinetic type).
