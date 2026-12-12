# Titles, descriptions, chapters and tags that don't read as AI

```
verified: 2026-11-27
sources:
  - https://support.google.com/youtube/answer/12948449   (titles and descriptions)
  - https://support.google.com/youtube/answer/146402     (tags)
  - https://support.google.com/youtube/answer/6390658    (hashtags)
  - https://support.google.com/youtube/answer/9884579    (chapters)
```

## What YouTube says [A, YouTube Help]

- Titles can be up to 100 characters, but they get cut off in many places, so put the important words first.
- Tags play a minimal role in discovery. They mainly help with common misspellings.
- Hashtags: the first three from the description can appear near the title. A video with more than 60 hashtags has all of them ignored.
- Chapters: the first timestamp is 0:00, there are at least three, and each is at least 10 seconds long.
- YouTube staff have repeatedly said that what drives recommendations is viewer satisfaction and whether people click and keep watching, not keyword stuffing [A, YouTube Creator Insider statements].

## Practice [C]

- **Title length:** about 40–60 characters survives most surfaces. Front-load the subject and the stake.
- **Description:**
  - The first 100–150 characters show in search and above the fold. Make them a plain sentence that says what the video is, with the words people would actually search.
  - Then add context, sources (for factual videos), chapters and links.
- **Keyword use:** say the thing people search for once, naturally, in the title or the first description line. Never repeat it three times.

## Title and description tells that read as AI

| Tell | Instead |
|---|---|
| "Unlocking", "Unleash", "Delve into", "Mastering the Art of" | Name the actual thing: "How a 15 m wave of molasses killed 21 people" |
| "The Ultimate Guide to...", "A Deep Dive into..." | The result or the stake: "I tried X for 30 days. Here's what broke." |
| "X: The Y" colon titles on every video | One clean clause. Use a colon only when it's natural speech. |
| Title Case On Every Word + emoji spam | Sentence case or natural title case; one emoji only if the channel's voice uses them |
| Triple adjectives, "game-changer", "revolutionize" | A number, a name, a place or a consequence |
| Description opening "In this video, we'll explore..." | A first line that tells the story or the stake, like a person would |
| Hashtag walls | 0–3 relevant hashtags |

Run `slop_check.py` (the `human-writing` skill) on titles and descriptions.

## Description template

```
<one plain sentence: what happened / what you'll get, with the main search words>
<one or two sentences of context or stakes, in the creator's voice>

Chapters
0:00 <plain chapter name>
0:42 <...>
...

Sources
- <publication, title, date, URL>

<credits, music license, links>
```

## Shorts captions (the text under a Short, Reel or TikTok)

- Add what the video doesn't say: context, a second hook, or a question people will actually answer.
- Put the main search words in naturally. Platform search reads captions and on-screen text [C].
- Use 0–3 hashtags, specific to the topic, not generic (#fyp adds nothing measurable [C]).
