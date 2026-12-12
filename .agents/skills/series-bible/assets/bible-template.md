# Series bible: <series name>

<!-- Copy to .creator/bible.md. Every skill in the creator pack reads it. Concrete values only. -->

```yaml
version: 0.1.0
updated: YYYY-MM-DD
```

## Identity

- **Premise:** <one sentence: what every episode is>
- **Promise to the viewer:** <what they get every time>
- **Audience:** <one specific person>
- **Why us:** <why this creator, not anyone else>

## Format

```yaml
runtime: 45s
aspect: "9:16"
wpm: 170
beats:                      # template every episode follows
  - { name: hook,       time: "0:00-0:03", rule: "strangest true fact, no question openers" }
  - { name: setup,      time: "0:03-0:12", rule: "one or two lines of context" }
  - { name: escalation, time: "0:12-0:30", rule: "each line a new fact, getting worse" }
  - { name: turn,       time: "0:30-0:40", rule: "the reveal; music drops" }
  - { name: button,     time: "0:40-0:45", rule: "dry one-liner, callback to the hook" }
recurring_segments: []
opener: "none; cold open on the hook"
closer: "button line, no CTA"
```

**Example episode:** <link or title>

## Voice

```yaml
profanity: 2              # never in the first 3 seconds
energy: punchy
humor: dry
person: third
signature_phrases: []
banned: ["ever wondered", "let's dive in"]
```

**Example lines:** <two or three lines that sound exactly right>

## Characters

| Name | Look | Personality | Voice | Reference |
|---|---|---|---|---|
| | | | | <path to character sheet> |

## Visual

```yaml
palette:
  background: "#1E1A16"
  secondary:  "#6B4A2B"
  accent:     "#E8B04A"   # numbers, key words, focal points only
  text:       "#F4EFE6"
typography:
  display: "<font>, <weight>"
  body:    "<font>, <weight>"
  captions: "<font>, <size>, <position>"
framing:
  - "subject on thirds; faces never cut by platform UI"
thumbnail_template: "<layout description or file>"
style_block: >
  <the exact text pasted into every image/video prompt: medium, era, lens, light, palette, grain>
```

## Motion

```yaml
enter: { duration_ms: 350, easing: "cubic-bezier(0,0,0.2,1)" }
exit:  { duration_ms: 250, easing: "cubic-bezier(0.4,0,1,1)" }
stagger_ms: 50
transitions: ["hard cut", "cut to black on turns", "max one whip-pan per video"]
signature_move: "<e.g., numbers slam in with 3% overshoot>"
```

## Audio

```yaml
voiceover:
  model: eleven_v4
  voice_id: ""
  voice_name: ""
  settings: {}
  tag_vocabulary: ["[amused]", "[quietly]", "[trying not to laugh]"]
  avoid_tags: ["[laughs] at line end"]
  pronunciations: { "Puleo": "Poo-LAY-oh" }
music:
  style: "<genre, era, instrumentation, bpm range>"
  rules: ["drops out at the turn"]
stings: []
sfx_palette: []
loudness: { integrated_lufs: -14, true_peak_dbtp: -1 }
```

## Generation

```yaml
image_model: ""
video_model: ""
references: []            # character sheets, style refs
seeds: {}
avoid: ["teal-orange grade", "floating particles", "plastic skin"]
```

## Changelog

- YYYY-MM-DD · v0.1.0 · created from <episodes / interview>
