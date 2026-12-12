# Schemas: teardown, creator, pattern

Markdown with YAML front matter, so files are readable by people and greppable by tools. Tags use a fixed vocabulary so search works.

## Teardown

File: `teardowns/<platform>-<creator-slug>-<video-id>.md`

```markdown
---
type: teardown
id: yt-<video-id>
url: https://www.youtube.com/watch?v=<id>
creator: <name>
platform: youtube | shorts | tiktok | reels
format: short | long-form | doc | explainer | vlog | challenge | animation | skit | ad
duration: "12:34"
published: YYYY-MM-DD
captured: YYYY-MM-DD
views_at_capture: 1234567
outlier_score: 4.2            # views / channel median, or null
sources_used: [metadata, transcript, heatmap, frames, full-watch, video-model]
hook: [weird-fact, villain]   # archetype tags (see vocabulary)
structure: mystery-chain      # structure tag
devices: [open-loop, rehook, callback, pattern-break]
analyst: <name or model>
---

## Package
Title: "<title>"
Thumbnail: <description>
Promise: <what the viewer expects>
Split: <what the title says vs. what the thumbnail shows>

## Hook (0:00–0:30)
First frame: <description>
First line (≤ 25 words): "<quote>"
Question opened: <question>
Mechanism: <why it works, grade it>

## Beat map
| Time | Beat | Turn / device | Question opened / closed |
|------|------|---------------|--------------------------|

## Heatmap peaks
| Time | What happens | Why people rewatch (interpretation) |

## Craft
- Pacing: <cuts per minute if measured; feel if not>
- Voice: <delivery, energy, profanity, humor>
- Visuals: <style, recurring shots, text>
- Sound: <music use, silence, SFX>

## Observed vs. interpreted
Observed: <timestamped facts only>
Interpreted: <your reading, marked as such>

## Transferable
- <move anyone could use>
## Not transferable
- <what depends on fame, budget, access, timing>

## Gaps
<what this teardown couldn't see, e.g. "transcript only: no pacing data">
```

## Creator profile

File: `creators/<creator-slug>.md`

```markdown
---
type: creator
name: <name>
platforms: [youtube]
niche: <...>
teardowns: [yt-abc, yt-def, yt-ghi]
updated: YYYY-MM-DD
---

## Signature moves
- <move> · evidence: [yt-abc, yt-def] · grade: B if ≥ 3 teardowns

## Structure template
## Voice
## Packaging style
## What to steal (mechanisms) / what not to (their unfair advantages)
```

## Pattern

File: `patterns/<pattern-slug>.md`

```markdown
---
type: pattern
name: <short name>
grade: B
evidence: [yt-abc, yt-def, tt-xyz]     # ≥ 3 teardowns, ≥ 2 creators
creators: [<a>, <b>]
counter_examples: []
updated: YYYY-MM-DD
---

## The move
## Why it works (mechanism, with grade)
## When it fails
## How to use it (instructions a skill can include)
```

## Tag vocabulary

**hook:** `weird-fact` `contradiction` `stakes` `in-medias-res` `result-first` `villain` `question` `challenge` `behind-curtain` `callout` `countdown` `before-after` `confession` `spectacle`

**structure:** `one-turn` `abt` `story-spine` `kishotenketsu` `story-circle` `three-act` `mystery-chain` `list` `tutorial` `challenge-arc` `vlog-arc`

**devices:** `open-loop` `rehook` `callback` `pattern-break` `escalation` `payoff-ladder` `flash-forward` `loop-ending` `direct-address` `running-gag` `misconception-first` `silence-drop` `specificity-spike`

Add a tag only by editing this vocabulary in the same PR.
