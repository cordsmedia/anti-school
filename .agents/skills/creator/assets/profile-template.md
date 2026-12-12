# Creator profile

<!-- Copy to .creator/profile.md in your project (or ~/.creator/profile.md for all projects). -->
<!-- Every skill in the creator pack reads this. Edit freely; keep the keys. -->

## Who

```yaml
name: ""                 # how you sign off, or your channel name
niche: ""                # e.g. weird history, indie game dev, personal finance for nurses
platforms: [youtube, shorts]   # youtube | shorts | tiktok | reels | x | linkedin | podcast
typical_length: "45s"    # or "12m"
languages: [en]
```

## Audience

```yaml
viewer: ""               # one specific person: age, what they know, why they watch
they_already_know: ""
they_want: ""            # entertainment, a skill, a feeling, status, an answer
```

## Voice

```yaml
voice:
  profanity: 1           # 0 clean | 1 mild | 2 strong | 3 unfiltered
  energy: punchy         # calm | conversational | punchy | unhinged
  humor: dry             # none | dry | playful | comedic
  formality: casual      # street | casual | neutral | formal
  reading_grade: 6       # 3-12
  person: first          # first (I) | second (you) | third (narrator)
signature_phrases: []    # things you actually say
never_say: []            # words and openers you hate (also add them to .creator/kill-list.txt)
```

## Taste anchors

```yaml
loves:                   # creators, videos, films, and WHY
  - who: ""
    why: ""
hates:
  - what: ""
    why: ""
```

## Red lines

```yaml
off_limits: []           # topics, claims, brands, people
fact_standard: "every factual claim sourced"   # or "opinion piece, clearly labeled"
```

## Look and depth

```yaml
depth: auto              # lean | auto | standard | deep  (how much craft knowledge skills load)
school: ""               # a default style school, e.g. "editorial explainer" (see art-direction)
dials:                   # 1-10, defaults for art-direction
  density: 5
  finish: 7
  energy: 6
  temperature: 6
  realism: 3
  humor: 4
  era: ""                # e.g. "1970s print", or blank for timeless
```

## Production defaults

```yaml
aspect: "9:16"
wpm: 170
voiceover: "elevenlabs"  # elevenlabs | self | other
image_model: ""
video_model: ""
series_bible: ".creator/bible.md"
```
