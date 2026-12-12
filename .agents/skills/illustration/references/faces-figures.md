# Faces, eyes, bodies, hands, and characters that animate

Sources:
- Gary Faigin, *The Artist's Complete Guide to Facial Expression* (1990)
- Loomis
- Richard Williams, *The Animator's Survival Kit*
- Preston Blair, *Cartoon Animation*
- Ekman and Friesen's Facial Action Coding System
- Whalen et al. 2004 (*Science*, exposed sclera and fear)
- Hu, Guo & Lyu 2021 (corneal highlights in GAN faces)

## Eyes

- **Placement.**
  - On a realistic head the eyes sit at the vertical midpoint. Beginners put them too high.
  - The gap between the eyes is about one eye-width, and the head is about five eye-widths across [C, Loomis].
  - Cartoon heads move the eyes lower for youth and cuteness.
- **Lids:**
  - In a relaxed eye, the upper lid cuts across the top of the iris and the lower lid meets or just touches its bottom.
  - White showing all around the iris reads only as shock or fear [A, Whalen et al. 2004]. Never use it for a neutral face.
  - The upper lid is a thick, tapered shape that casts a little shadow on the eye.
- **Pupils converge.** Both pupils aim at the same point. For near targets, turn them in slightly. Diverging pupils give the "wall-eyed" stare [C].
- **Catchlights:** one per light source, at the same clock position in both eyes, on the side toward the light. Mismatched highlights are a measured tell of generated faces [A, Hu et al. 2021].
- **The dead stare.** Centered irises, full sclera, no lid overlap and symmetric brows produce the dead stare. Fix it with lid overlap, a slight gaze direction, brow asymmetry and a catchlight.

### Vector eye recipe (SVG, 2D rigs)

Layers from back to front:

1. Sclera shape
2. Iris and pupil group, clipped to the sclera so it can slide
3. Catchlight
4. Upper lid (a thick tapered shape that also masks the top of the eye)
5. Lower lid (thinner)
6. Brow (a separate layer, offset above)

- **Blink:** animate the lid shape closing, not the eye scaling. Keep it closed 2–4 frames at 24 fps. Offset blinks from head turns, or put a blink *on* a head turn to hide a pose change [C, Williams].

## Expression

- **Brows and lids carry most of the emotion; the mouth confirms it** [C, Faigin].
  - Inner brow ends up: sadness or worry.
  - Brows down and together: anger or focus.
  - Brows up: surprise or interest.
- **Mouth corners:** up into the cheeks for joy, down and out for sadness. A real smile also squints the lower lids (the Duchenne marker) [A, FACS research].
- **Asymmetry is life:** one brow higher, one mouth corner pulled. Perfectly mirrored faces read as masks.
- **Expression sheet:** 6–8 expressions that cover the character's range in the story, not a generic happy, sad and angry set.

## Bodies and weight

- **Contrapposto.** With weight on one leg, the pelvis tilts up on the weight side and the shoulders tilt the opposite way. The spine curves between them [C, classical; Loomis].
- **Balance.** A plumb line from the pit of the neck falls on the weight-bearing foot, or between the feet if the weight is shared. A figure that fails this looks like it's falling [C].
- **Twist.** The ribcage box and the pelvis box turn against each other. Two boxes facing the same way look stiff [C, Hampton].
- **No twinning.** Arms and legs never mirror each other in pose or timing [C, Thomas & Johnston].
- **Weight in poses:** heavy things compress their support (bent knees, a squashed belly). Light things barely touch.

## Hands

- **Construction:** start with a mitten (a palm box plus a thumb wedge), then split the fingers into a fan of tapered cylinders. The knuckles form an arc, not a straight line. The middle finger is longest, and the pinky starts lower [C, Loomis].
- **Cartoon hands** often use four fingers. It reads clean and is standard.
- **Pose hands with intent:** holding a clear prop, pointing, resting with weight. Undefined "floating" hands look wrong.
- **AI hand failures:** extra or fused fingers, ambiguous joints, impossible bends, hands melting into objects. Count the fingers. If they fail, redraw them, crop them, or pose them around a prop.

## Characters built for animation and rigging

- **Simple primary shapes, limited detail.** Every line is redrawn or deformed on every frame.
- **Separate the parts at the joints:** upper and lower arm, hand, head, jaw, eyes, brows, mouth.
- **Overlap padding:** a round cap under each upper part, so rotation doesn't open gaps at the joint.
- **Pivots** sit at the joint centers, set before animating.
- **Avoid patterns and stripes that cross joints.** They break when the joint bends.
- **Mouth set** for lip sync, from Preston Blair's classic chart:
  - A/I, E, O, U
  - C/D/G/K/N/R/S/TH/Y/Z
  - F/V, L, M/B/P, W/Q, rest
  - Lead the sound by 1–2 frames. Hold M/B/P closed for at least 1–2 frames.
  - Automatic tools based on this chart (such as Rhubarb Lip Sync's nine shapes) speed it up [C].
- **Turnaround:** front, 3/4, side, back (plus 3/4 back), with horizontal guide lines for the eyes, chin, shoulders, waist and knees so the proportions stay locked.
- **Color callout card:** every fill and shadow color as hex, with the shadow rule.
