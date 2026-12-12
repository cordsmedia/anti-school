---
name: illustration
description: Draws and directs illustration and characters like a senior illustrator, so results don't look AI-made or low effort. Covers gesture, construction, shape language, line weight, faces and eyes that act, bodies with weight, hands, character design that rigs and animates well, in SVG code, 2D tools, Blender or image prompts. Use when the user wants a character, mascot, illustration, icon set, scene drawing, a style for drawn assets, a character sheet or turnaround, or says drawings look stiff, dead-eyed, generic, flat, sloppy, corporate or AI-generated.
license: MIT
metadata:
  version: "0.3.0"
  status: beta
  category: production
  pack: creator-skills
---

# Illustration

An illustrator draws *ideas* through *forms*. Amateur and AI drawings copy surfaces: outlines, gradients, shine. Senior drawings start from the gesture (what the pose is doing), build volumes you could hold, and then spend detail only where the eye should go. The result reads at thumbnail size and still rewards a close look.

## Depth and budget

Default `auto`: this file, plus `references/faces-figures.md` for any character and `references/not-ai.md` at review. Read `references/fundamentals.md` when drawing anything new or teaching. `lean` = this file. `deep` = all references. Review drawings as one sheet (all poses and expressions together), not one at a time.

## The floor

1. **Gesture first.** Lay one line of action (a C, S or I curve) through the whole pose before any detail. Stiffness comes from starting with outlines [C, Stanchfield, *Drawn to Life*; Vilppu].
2. **Build from volumes.** Spheres, boxes and cylinders, overlapped, then carved. Everything has a front, a side and a turn, even in a flat style [C, Loomis].
3. **Shape language says personality.** Circles are friendly and soft. Squares are stable and stubborn. Triangles are dynamic and dangerous. One shape leads, the others support [C, Bancroft; the bouba/kiki shape-sound effect is measured, A].
4. **Silhouette test.** Fill the drawing solid black. The pose and character must still read. Open negative space between the limbs and the body [C].
5. **Line weight varies.** Thicker on the outer silhouette, the shadow side and under overlaps. Thinner on inner detail. Taper the stroke ends. A uniform monoline reads as clip art [C].
6. **Straights against curves.** One side of a form is straighter, the other curved. Parallel curves make sausage limbs [C, Preston Blair].
7. **Eyes act.** The upper lid cuts the top of the iris. Brows carry most of the emotion. Both pupils aim at the same point. Catchlights are consistent with one light [C, Faigin; mismatched corneal highlights are a measured tell of generated faces, A].
8. **No twins.** Don't mirror limbs or features. Give a slight asymmetry to brows, lids, mouth corners and pose.
9. **Detail lives at the focal point.** Simplify everything else. Even detail everywhere is the AI look.
10. **Draw for the medium.** A character that will be animated needs simple shapes, separable parts and clean joints. Every extra line gets redrawn or deformed on every frame.
11. **Original only.** Never reproduce existing characters, mascots or a living artist's signature style. Design from shape language and the brief.

## Procedure

1. **Read** the look sheet (school and dials) and the story job of each drawn element.
2. **Thumbnails.** 3–6 tiny silhouettes for each character or scene. Pick by readability and personality, not by detail.
3. **Construct.** Gesture → volumes → proportions (heads tall: 2–4 for cartoon, about 7.5 for realistic adults) → overlaps.
4. **Design.** Shape language, a limited palette with colored shadows (`color-design`), and one or two signature details that make it *this* character.
5. **Line and render.** Line weight rules, 2–3 value bands for shading, one light direction.
6. **Sheet.** For characters: turnaround (front, 3/4, side, back), an expression sheet (6–8 expressions), a mouth chart if it talks, and color callouts with hex values.
7. **Review** the sheet against `references/not-ai.md` in one pass.
8. **Pose sets: check each pose against its prompt list before rigging.** Generated or batch-drawn pose sets drift. Go pose by pose. Check scale against one reference pose. Check the emotion reads as named (a "waking up" pose can read as crying). Check left/right facing matches the list (pairs come out mirrored). Fix or regenerate the misses now; a rig built on a drifted pose carries the error into every shot.

## Executing in different media

- **SVG / vector code:**
  - Build from layered shapes, not a single path soup.
  - Name the groups (head, eye_L, lid_L, pupil_L, mouth, arm_upper_L...).
  - Put pivot points at the joints. Clip pupils inside the eye shape.
  - Use variable-width strokes, or filled shapes for lines, to get taper.
  - Round the coordinates; avoid thousands of nodes.
- **2D animation tools:**
  - Separate the parts at the joints, with overlap padding (a round cap under the upper part) so rotations don't open gaps.
  - Keep mouths and eyes on their own layers or swap sets.
- **Blender:**
  - Model to the construction, not to the outline.
  - For a toon look, use a 2–3 band ramp with constant interpolation, colored shadows, and Line Art or an inverted-hull outline with varied thickness.
  - Check exact node names in the docs for your version.
- **Image models:**
  - Describe shape language, line quality, proportions (in heads), the shading model, and the palette.
  - Never name a living artist.
  - Hand the prompt to `visual-prompting` and inspect the eyes, hands and repeated details before accepting.

## Output shape: character sheet

```markdown
## Character: <name>
Story job: <what they do in the piece>
Shape language: <dominant + support>, e.g. square body (stubborn), circle face (kind)
Proportions: <n> heads tall · head:body ratio · eye placement
Silhouette notes: <what makes it readable in black>
Palette: <roles + hex> · shadow rule: <hue shift>
Line: <weight range, taper, color of line>
Signature details: <1–2>
Expressions: <list of 6–8 with brow/lid/mouth notes>
Rig notes: <parts, pivots, overlaps, mouth set>
Never: <e.g. no symmetric smile, no full iris on neutral, no gradient skin>
```

## References

| File | Size | Read when | Depth |
|---|---|---|---|
| [references/fundamentals.md](references/fundamentals.md) | ~1.5k tokens | Gesture, construction, shape language, line, proportion, appeal | auto: new drawings |
| [references/faces-figures.md](references/faces-figures.md) | ~2k | Eyes, faces, expressions, bodies, weight, hands, rigging, mouth charts | auto: any character |
| [references/not-ai.md](references/not-ai.md) | ~1.5k | Review; "looks AI / generic / low effort"; fixing generated art | every review |

Related skills: `art-direction` (school, composition and finish), `color-design` (palette and light), `motion-design` (animating it), `visual-prompting` (image models).

## Voice floor

Describe drawings with shapes, proportions and numbers. "A square torso, 3 heads tall, brows angled 20° inward" beats "a cute, expressive character". Full rules: the `human-writing` skill.
