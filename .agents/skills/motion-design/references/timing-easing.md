# Timing, easing, springs and frame rates

## Graph editor thinking (any tool)

- **Value graph:** position over time. Its slope is speed. Shape it for the overall arc of the move.
- **Speed graph:** velocity over time. The area under it is the distance. Read it to find intent.
  - A tall, early peak with a long tail is a confident arrival.
  - A symmetric hill is a generic move.
  - A spike or a dent is a bug.
- **Why the default ease looks amateur.** The usual one-click ease (After Effects F9 is 33.33% influence both sides) makes a symmetric bell. Every move breathes the same way and none says anything [C].
- **The senior move: asymmetric influence.**
  - Arrivals: outgoing influence 0–20% on the first key, incoming 75–95% on the last. Leave fast, land long.
  - Exits: reverse it. Start slow, leave fast. Exits can skip the settle completely.
  - Moves across the frame: favor the landing a little (about 30/70).
  - [C, Ben Marriott, Jake Bartlett, School of Motion graph-editor teaching]

In Blender the same shapes come from F-curve handles: a long, flat incoming handle on the landing key. Set Bézier interpolation and "Ease Out" or "Ease In" on the right keys instead of Auto Clamped everywhere. In CSS and Remotion, use the beziers below or springs.

## Curve library

| Name | cubic-bezier | Use |
|---|---|---|
| expo-out | `0.16, 1, 0.3, 1` | Hero arrivals, numbers, cards landing |
| quint-out | `0.22, 1, 0.36, 1` | Softer arrivals, captions |
| quart-in | `0.5, 0, 0.75, 0` | Exits |
| expo-in | `0.7, 0, 0.84, 0` | Fast exits, things being yanked away |
| emphasized (M3) | `0.2, 0, 0, 1` | Purposeful travel across frame |
| productive (Carbon) | `0.2, 0, 0.38, 0.9` | UI, data, no drama |
| expressive (Carbon) | `0.4, 0.14, 0.3, 1` | Brand moments |
| back-in (anticipation) | `0.6, -0.28, 0.74, 0.05` | Wind-up before a launch |
| back-out (overshoot) | `0.34, 1.56, 0.64, 1` | Playful arrival, ~10% overshoot. Use sparingly. |
| linear | `0, 0, 1, 1` | Drift, rotation loops, scrolling credits, machines |

Bezier sources: easings.net, Material 3 motion spec, IBM Carbon motion tokens [A for the published values]. Bake any curve into per-frame values with `scripts/motion_calc.py bezier`.

## Springs

A spring is set by stiffness (k), damping (c) and mass (m). What you feel is the **damping ratio** ζ = c / (2√(km)):

| ζ | Feel | Use |
|---|---|---|
| < 0.3 | jelly, wobble | almost never; cartoon gags |
| 0.4–0.6 | lively, one or two visible bounces | playful brands, characters, stickers |
| 0.7–0.85 | confident, tiny overshoot | UI, captions, cards, most motion graphics |
| ≥ 1 | no overshoot, heavy | big objects, camera, serious tone |

[C for the feel mapping.] Library defaults differ a lot. Some popular libraries default to a bouncy spring (around stiffness 100, damping 10, mass 1, which is ζ ≈ 0.5). Others default near tension 170, friction 26 (ζ ≈ 1). Always set values explicitly and check them in that library's docs. `motion_calc.py spring` prints overshoot %, settle time and per-frame values for any k, c, m.

Springs beat beziers when a move can be interrupted (UI), when many objects must feel physically related, or when you want overshoot without hand-keying it.

## Duration rules

- Bigger and heavier objects take longer. Smaller and lighter ones are quicker.
- Distance scales duration sub-linearly: twice the distance needs about 1.3–1.5× the time, not 2× [C; Material guidance also scales duration with distance].
- Exits are about 30% shorter than entrances.
- Short-form runs fast and long-form breathes, but both need holds.
- On music, derive durations from the beat. Frames per beat = fps × 60 / BPM (120 BPM at 30 fps = 15 f). Snap hero moves to beats and use half-beats for support moves.

## Frame rates and stepping

- **24 fps** reads cinematic. **30 fps** is the social default. **60 fps** suits UI, product, gameplay and smooth screen recordings.
- **On 1s / 2s / 3s.** On 2s means a new pose every 2 frames: 12 drawings per second at 24 fps. Classic hand animation uses 2s as the default and 1s for fast action and camera pans [C, Williams].
- **Stepped 3D.** *Spider-Man: Into the Spider-Verse* (2018) animated characters mostly on 2s and switched to 1s as Miles gains control. It replaced motion blur with smears and multiples [C, Sony Imageworks interviews].
- **When stepped motion feels premium:**
  - strong poses and good spacing
  - smears on fast moves
  - the camera on 1s or still
  - texture that boils on the same step
  - one rate held consistently through a shot
- **When stepped motion feels cheap:**
  - a floaty ease that was simply posterized
  - mushy slow moves on 2s
  - 1s and 2s mixed by accident
  - a smooth camera pan stepped so the background strobes
- **Rules of thumb:**
  - Camera moves and pans stay on 1s.
  - Lip sync and kinetic text can step.
  - UI stays on 1s.

## Motion blur

- A 180° shutter equivalent gives natural blur in smooth schools [C, film convention].
- Stepped, graphic and pixel schools use no blur. They use smears, speed lines or nothing.
- No blur on fast smooth moves reads as a strobing video game. Too much reads as smeared AI video.

## Tool mapping cheat sheet

| Intent | After Effects | Blender | CSS / web | Remotion | Lottie |
|---|---|---|---|---|---|
| Expo-out arrival | Keyframe velocity: in-influence ~85–95%, out ~0–15% | F-curve: long flat handle into the last key | `cubic-bezier(0.16,1,0.3,1)` | `interpolate` + `Easing.bezier(0.16,1,0.3,1)` | bezier tangents on keys |
| Spring | Expression or plug-in | Bake from `motion_calc.py` | `linear()` easing from baked values, or JS | `spring({ config: {stiffness, damping, mass} })` | baked keys |
| Stepped 2s | Posterize Time, or hold keys every 2f | Constant interpolation, or the Stepped F-modifier | `steps()` | `Math.floor(frame/2)*2` | hold keys |
| Shake | Wiggle × decay | Noise F-modifier × decay | keyframes from `motion_calc.py shake` | same | baked keys |

Check exact API names in your tool's current docs. The intent column is what matters.
