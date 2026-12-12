---
name: motion-design
description: Directs and builds motion like a senior motion designer, covering timing, spacing, easing, springs, the 12 principles, kinetic typography, animated captions, transitions, impacts, explosions and action beats, and turns them into frame-exact specs for any tool (After Effects, Blender, Remotion, CSS, Lottie, AtomCut, AI video). Use when the user wants animation, motion graphics, kinetic type, a transition, an impact or hit, easing or spring values, a motion language for a channel, or says motion feels janky, floaty, cheap, templated, robotic or AI-made.
license: MIT
metadata:
  version: "0.2.1"
  status: beta
  category: production
  pack: creator-skills
---

# Motion Design

Motion is meaning over time. A senior motion designer decides what the eye sees first, how long it stays, and how each change should feel: heavy or light, sure or nervous, funny or serious. Juniors animate properties. Seniors animate intent, then pick the properties that carry it.

The test of good motion: mute it and freeze any frame. The frozen frame is a good composition, and the motion between frames has a reason you can say in one line.

## Depth and budget

Default depth is `auto`: this file plus only the references the task touches. `lean` = this file only. `standard` = add principles, timing-easing and cheap-tells. `deep` = all of them, plus a written reason for every move. Look at work in batches: render the key frames of the whole piece as one contact sheet, judge it in one pass, fix in one pass. Never screenshot after every tweak.

## The floor

1. **Every move has a job:** direct attention, show a relationship, show cause and effect, show a change of state, or give personality. A move with no job stays still. Stillness is a choice, not an absence.
2. **Pose first, motion second.** Design the key frames as good still compositions (start, end, the extreme). Motion is the trip between good poses, never a fix for a weak layout.
3. **Spacing is the feel.** Duration says how long; spacing (how far it moves each frame) says how it feels. Same 12 frames, different spacing: a punch or a sigh.
4. **Never the default ease.** Symmetric ease-in-out on everything is the sound of a template. Use asymmetric curves chosen by role: arrivals decelerate hard (fast out of the gate, long settle), exits accelerate, moves across the frame favor the landing [C].
5. **Vary by role.** Hero moves get time and character. Support moves are short and quiet. Exits run about 30% faster than entrances [C]. If every layer has the same duration and curve, nothing leads.
6. **One hero per moment.** Stage it: the hero moves, the support follows 2–4 frames later, the background barely breathes. Three things bouncing at once means none of them matter.
7. **Hold to be read.** A settled state needs about half a second before anything else moves [C]. Text needs reading time (see kinetic type). Rhythm is moves *and* holds.
8. **Hit the sound.** Impacts land on transients within one frame. Text lands on the stressed syllable. Cuts land on beats or on the breath. Off-sync motion feels wrong even when nobody can say why.
9. **Arcs for living things, straight lines for machines.** Organic objects travel on curves. Straight paths and linear speed only where mechanical is the point.
10. **Overshoot is spice.** At most 5–10% on hero arrivals, 0–5% for UI. Over about 20% reads as a toy unless cartoon is the school [C].
11. **Commit to a frame rate.** Smooth on 1s, or stepped on 2s with strong poses and smears. Posterized floaty tweens are the worst of both.
12. **Lock the language** (curves, duration scale, transition policy, signature move) in the look sheet or series bible, and reuse it. Consistency is what makes a channel look designed.

## Procedure

1. **Read the brief, script, storyboard and look sheet** (from `art-direction` if present). Note the school and dials; they set how loud the motion may be.
2. **Motion map.** Go through the timeline and tag every moment: `HERO` (the beat the piece is about: a reveal, a number, an impact, a punchline), `LINK` (connective tissue between ideas), `HOLD` (let it land), `QUIET` (voice carries it, motion stays out of the way). Aim for one HERO per 5–10 seconds of short-form and one per scene in long-form. A piece where everything is HERO has no HERO.
3. **Motion language.** Write the six-line language block (output shape below). Use `scripts/motion_calc.py` to turn curves and springs into frames.
4. **Block.** Key poses only, on the timing you think is right, with holds. Check the rhythm against the VO or music before any polish. Most motion problems are blocking problems.
5. **Spacing pass.** Set curves by role. Check the speed graph: a sharp early peak with a long tail is a confident arrival; a symmetric hill is generic.
6. **Overlap and secondary pass.** Offset children 2–4 frames, settle shadows and tags after their parent, add one secondary action per hero at most.
7. **Sync pass.** Snap hits to transients, text to syllables, cuts to beats. Hand the moment list to `sound-design` so sound and motion are spotted together.
8. **Contact-sheet crit.** One batch of frames at the HERO moments plus the midpoints of the biggest moves. Add one full-resolution frame at the peak of every zoom, cropped at 100% around glows and blurs: soft layers can clip at their bounds while scaling. Judge against the floor and `references/cheap-tells.md`. One fix pass.
9. **Deliver** the spec, and the build if the host can animate.

## Starting values [C, tune by eye]

| Move | ms | 24 fps | 30 fps | 60 fps |
|---|---|---|---|---|
| Micro feedback (tick, highlight) | 100–200 | 3–5f | 3–6f | 6–12f |
| Small pop / word in | 170–250 | 4–6f | 5–8f | 10–15f |
| Element enter | 300–500 | 8–12f | 10–15f | 18–30f |
| Full-frame transition | 500–800 | 12–20f | 15–24f | 30–48f |
| Settle after overshoot | 130–270 | 3–6f | 4–8f | 8–16f |
| Stagger between siblings | 30–80 | 1–2f | 1–2f | 2–5f |
| Total stagger for a group | ≤ 400–500 | ≤ 12f | ≤ 15f | ≤ 30f |
| Hold on a settled state | ≥ 500 | ≥ 12f | ≥ 15f | ≥ 30f |

Bigger and heavier things take longer. Distance scales duration, but not linearly: double the distance needs about 1.3–1.5× the time, not 2× [C].

## Curves by role

| Role | cubic-bezier | Feel |
|---|---|---|
| Arrival, confident (expo-out) | `0.16, 1, 0.3, 1` | Snaps in, long soft landing. The workhorse. |
| Arrival, softer (quint-out) | `0.22, 1, 0.36, 1` | Same, less aggressive |
| Exit | `0.7, 0, 0.84, 0` | Leaves with intent, no lingering |
| Move across, emphasized | `0.2, 0, 0, 1` (Material 3 emphasized) | Purposeful travel |
| Productive UI | `0.2, 0, 0.38, 0.9` (IBM Carbon) | Efficient, no drama |
| Wind-up / anticipation | `0.6, -0.28, 0.74, 0.05` | Pulls back before going |
| Mechanical, drift, loops | linear | Only on purpose |

In After Effects terms, a confident arrival is about 0–20% outgoing influence on the first key and 75–95% incoming on the last [C]. In Blender, the same shape comes from dragging the F-curve handle on the landing key long and flat. In CSS and Remotion, paste the bezier or use a spring.

**Springs** feel physical and handle interruption well. Damping ratio sets character: 0.7–0.85 confident UI, 0.4–0.6 playful, below 0.3 jelly [C]. Library defaults differ a lot (some are bouncy out of the box), so always set values explicitly. Check with `motion_calc.py spring`.

## The fastest upgrades (from `references/cheap-tells.md`)

- Replace the fade entrance with a move that has direction, a mask reveal, or a cut.
- Replace uniform stagger with a front-loaded stagger, or start from the hero outward.
- Replace "everything floats" with stillness plus decisive moves.
- Replace the default ease with the role table above.
- Cut more, transition less. A hard cut on the beat is the most underused transition there is.

## Output shape: motion spec

```markdown
## Motion spec: <title>
Language
- School / dials: <from look sheet, e.g. editorial explainer · energy 6 · finish polished>
- Curves: arrive 0.16,1,0.3,1 · exit 0.7,0,0.84,0 · across 0.2,0,0,1 · springs ζ 0.75
- Durations: enter 12f · exit 8f · stagger 2f front-loaded · hold ≥ 15f @30fps
- Frame rate: 30 on 1s (or: characters on 2s, camera on 1s)
- Transitions: hard cuts on beats; one match cut per scene max; no whip pans
- Signature move: <the one move that is ours, e.g. "numbers land with 6% overshoot and a 1-frame accent-color flash">

| # | Time | Tag | Element | Move | Frames | Curve | Sync | Why |
|---|------|-----|---------|------|--------|-------|------|-----|
| 1 | 0:00.0 | HERO | "2.3 MILLION" | scale 92→100%, y +40→0 | 10f | expo-out, 6% overshoot | VO "million" | land the number |
```

Values in numbers, never adjectives. "Slides up 40 px over 10 frames, expo-out" beats "smooth, dynamic entrance".

## References

| File | Size | Read when | Depth |
|---|---|---|---|
| [references/principles.md](references/principles.md) | ~2k tokens | The 12 principles with numbers: spacing, favoring, anticipation, overlap, squash | standard |
| [references/timing-easing.md](references/timing-easing.md) | ~2k | Graph editor thinking, springs, stepped frame rates, tool mapping | standard |
| [references/transitions.md](references/transitions.md) | ~1.5k | Choosing a transition by what the cut means | auto: any transition |
| [references/kinetic-type.md](references/kinetic-type.md) | ~1.5k | Kinetic typography, animated captions, word sync | auto: any moving text |
| [references/impact.md](references/impact.md) | ~1.5k | Hits, explosions, hit-stop, smears, shake, flashes, FX | auto: any action beat |
| [references/cheap-tells.md](references/cheap-tells.md) | ~1.5k | Crit pass; "feels cheap / templated / AI" | standard, and every crit |
| `scripts/motion_calc.py` | run it | ms↔frames, bake bezier per frame, spring overshoot and settle, stagger, decaying shake | any time numbers matter |

Related skills: `art-direction` (the look this motion serves), `typography` (type before it moves), `sound-design` (spotted together), `color-design` (color changes over time), `illustration` (character animation-ready design).

## Voice floor

Specs in plain words with real values. Name the reason for each move in one short line. Full rules: the `human-writing` skill.
