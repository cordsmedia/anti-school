# Composition and layout

Sources: Rudolf Arnheim, *Art and Visual Perception*; Josef Müller-Brockmann, *Grid Systems in Graphic Design* (1981); James Gurney, *Color and Light*; Nielsen Norman Group eye-tracking studies. Canon is [C] and eye-tracking is [A].

## Focal hierarchy

The eye goes to the strongest contrast. In order of strength [C, Gurney; Arnheim]:

1. Value contrast (light against dark)
2. Edge sharpness (a hard edge among soft ones)
3. Saturation (a chromatic spot among neutrals)
4. Scale (the biggest thing)
5. Detail density (the most detailed area)
6. Faces and text (people read faces and words before anything else)
7. Motion (anything moving beats anything still)

**Stack all of these in one place, and remove them everywhere else.** Most "busy" frames have contrast spread evenly. The squint or blur test shows it: blur the frame, and the first blob you see is where the eye goes.

## Frame rules

- **One read per frame.** A frame says one thing. Two equal focal points split attention.
- **Odd numbers** (3, 5) of similar elements read as more dynamic than even ones [C, weak evidence].
- **Overlap creates depth.** Near objects overlap far ones with a clear T-junction.
- **Avoid tangents.** No edges that just touch each other or the frame edge. Overlap clearly or separate clearly [C].
- **Crop with intent.** Cutting through joints (wrists, knees) and just above the top of the head looks like an accident. Cut through the middle of limbs, or go bold and crop the forehead.
- **Lead the eye** with lines, gazes and motion direction toward the focal point, never off-frame unless you're setting up the next shot.
- **Negative space is active.** Give the subject room to look into and move into ("lead room").
- **Symmetry reads formal, iconic or confrontational.** Use it on purpose, not as the default center-everything layout.

## Grids

- Use a modular grid (Müller-Brockmann): columns, rows and gutters, with every element snapped to it. Consistency across frames is what makes a piece feel designed.
- For motion, keep elements on the same grid positions from scene to scene. Things that move should land on grid lines.
- **Margins:** at least 5–8% of the frame width in 16:9. In 9:16, use the safe-zone numbers below.

## Vertical 9:16 (1080 × 1920)

Platform interfaces cover parts of the frame, and the overlays change over time [C; no single official spec, check each platform's current safe-zone template]:

- **Top:** reserve roughly 120–220 px for the status area and header.
- **Bottom:** leave about 320–450 px for captions and account controls.
- **Right:** allow about 120 px for the action rail.
- **Practical safe box:** about 900 × 1300 px, centered slightly above the middle.
- **Faces** sit in the upper-middle third. **Captions** sit in the band around y ≈ 1100–1450.
- Compose in vertical stacks: top idea, middle subject, lower caption.

## Horizontal 16:9

- Leave title-safe margins of about 5–10% of the frame.
- Lower thirds sit inside them.
- Thirds placement for the subject and open space for type is the classic YouTube explainer frame.
- Text-heavy frames are scanned in an F-pattern [A, NN/g]. Put key words at line starts.

## Thumbnails

- Judge at about 150 px wide, and in both light and dark platform themes.
- **1–3 elements:**
  - one big subject (a face with a clear emotion, or an object with strangeness or scale)
  - optional 0–4 words
  - a simple ground
- **The value test:** the subject must separate from the ground in grayscale.
- Avoid the bottom-right corner, where the duration stamp sits.
- Hand the copy and pairing with the title to `packaging`.

## Layout for motion

- **Design the start, end and extreme frames first.** Each one must be a good composition.
- **The rest state matters most.** It's what's on screen longest.
- **Leave room for the move.** An element that slides in needs space to come from. An element that scales up needs space to grow into.
- **Continuity across cuts.** The focal point in the next shot should start near where the eye was at the end of the last shot (eye-trace editing) [C, Murch].
