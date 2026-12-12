# The vocabulary: feelings → pro terms → values

People say how they want it to *feel*. Studios speak in terms that map to decisions. This file translates both ways. Use it when the user is vague, when writing a look sheet, and when prompting image, video or sound models.

## Feelings → decisions

| They say | Pro terms | Concrete moves |
|---|---|---|
| "Punchy", "snappy" | expo-out arrivals, hard cuts on beats, hit-stop, scale punch | Arrivals 6–10 f with 75–95% landing influence; cut on transients; 2–4 f hold on hits |
| "Smooth", "premium", "expensive" | long sure eases, restraint, negative space, fine type | 600–1200 ms moves, no overshoot, few elements, light weights, generous tracking on caps |
| "Clean" | grid, alignment, limited palette, flat color | One grid, 2 type sizes, 1 accent, no texture |
| "Cinematic" | aspect and lensing, motivated light, depth of field, grade, score | Shallow focus, low-key light, lifted blacks, slow push, music with dynamics |
| "Raw", "real", "human" | handheld, imperfection, Foley, natural light, hand-drawn line | Ambient shake 1–4 px, line boil, grain, real recorded sounds, no glossy light |
| "Fun", "playful" | squash and stretch, overshoot, round shapes, saturated primaries | Springs ζ 0.4–0.6, circle-based shapes, tuned playful Foley |
| "Dark", "serious" | low key, desaturation, silence, slow cutting | Value range mostly in the darks, saturation −30%, long holds, drones |
| "Energetic", "hype" | beat-locked edit, kinetic type, impacts, density | Cut every 1–2 beats, word-synced captions, 1 big hit per section |
| "Nostalgic" | era-specific palette and type, film grain, warm grade | Name the decade, faded blacks, period type, tape or vinyl texture |
| "Futuristic" (non-cliché) | material and interface invention, not neon | Pick a real material (ceramic, frosted glass), restrained palette, precise motion |
| "Cozy" | warm temperature, soft light, rounded type, tactile textures | Warm key, soft shadows, paper or fabric texture, close-mic sound |
| "Minimal" | reduction, one focal element, hierarchy by scale | Remove until it breaks, then add one thing back |
| "Make it pop" | value contrast and chroma contrast at the focal point | Darken or desaturate the surround; don't saturate everything |
| "Not AI-looking" | specificity, imperfection with intent, motivated light, real references | See `crit.md` tells; name a real reference; grain; asymmetric composition |
| "Professional" | consistency, alignment, a locked system | One motion language, one type system, one palette, applied everywhere |

## Core terms (so you can say exactly what you mean)

### Composition and frame

- **Focal point / hierarchy:** what's seen first, second, third.
- **Negative space:** empty area that gives the subject room.
- **Rule of thirds, centered, symmetrical:** placement choices. Centered and symmetric reads formal or confrontational.
- **Tangent:** an edge that just kisses another edge or the frame. Avoid it.
- **Crop / bleed:** cutting a subject at the frame edge. A bold crop reads as confident.
- **Leading lines:** lines that point the eye.
- **Safe zones:** areas the platform's interface covers.
- **Thumbnail read:** whether it still works at 150 px wide.

### Camera and lens (for 3D, AI video and live action)

| Shots | Moves | Lenses | Angles |
|---|---|---|---|
| establishing | push-in / dolly in | wide 16–24 mm: space, distortion, energy | low angle: power |
| wide | pull-out | normal 35–50 mm: natural | high angle: vulnerability |
| medium | truck (sideways) | long 85–200 mm: compression, intimacy, isolation | overhead / top-down: map-like, design-y |
| close-up | pedestal (up/down) | macro: texture, tiny worlds | Dutch tilt: unease (use once) |
| extreme close-up | orbit / arc | | |
| insert | crane | | |
| | handheld | | |
| | locked-off | | |
| | whip pan | | |
| | crash zoom | | |
| | rack focus | | |
| | dolly zoom (vertigo) | | |

### Light

- **Key, fill, rim/back light.** The key/fill ratio sets mood: about 2:1 bright and comic, 4:1–8:1 dramatic [C, cinematography practice].
- **High key** (bright, low contrast) vs **low key** (dark, high contrast).
- **Motivated light:** it has a source in the scene.
- **Practical:** a visible lamp, screen or sign in the shot.
- **Golden hour, blue hour, overcast, tungsten, sodium vapor, fluorescent:** name the source and you get its color.
- **Hard light** gives sharp shadows; **soft light** gives gradual shadows.
- **Chiaroscuro:** strong light-dark modeling.
- **Silhouette, contre-jour (backlit), volumetric light (god rays):** use volumetrics with restraint.

### Color

- **Value, chroma, hue, temperature.**
- **Palette roles:** ground, subject, accent, signal.
- **Analogous, complementary, split-complementary, triadic, gamut mask, limited palette.**
- **Duotone, monochrome, spot color.**
- **Grade:** lifted blacks, crushed blacks, highlight roll-off, split toning, print emulation, skin line.

### Type

- **Serif** (old-style, transitional, Didone, slab), **sans** (grotesk, neo-grotesk, geometric, humanist), **mono, display, script.**
- **Tracking** (letter-spacing), **kerning** (spacing of one pair), **leading** (line spacing).
- **Optical size, variable axes, tabular figures.**
- **Hierarchy, type scale, measure** (line length).
- **Lower third, title card, kinetic type, karaoke captions.**

### Motion

- **Timing, spacing, easing:** ease-in, ease-out, expo, back.
- **Overshoot, settle, anticipation, follow-through, overlap, secondary action.**
- **Squash and stretch, arcs, smear, multiples, hit-stop, impact frame.**
- **On 1s / on 2s / stepped, pose to pose, straight ahead.**
- **Stagger, cascade, match cut, morph, mask reveal, hidden cut, push, whip pan, smash cut, J-cut, L-cut.**

### Texture and finish

- **Grain, noise, dither, halftone, Ben-Day dots, risograph misregistration.**
- **Paper, line boil, brush edge.**
- **Light wrap, contact shadow, ambient occlusion, atmospheric perspective, depth of field.**
- **Chromatic aberration, vignette, bloom, halation:** all of these with restraint.

### Sound

- **Foley, ambience / room tone, hard effects, design effects, stinger, riser, hit, whoosh, sub drop, bed, cue, button ending.**
- **Diegetic** (in the world) vs **non-diegetic** (score).
- **Ducking, sidechain, LUFS, true peak.**

## Prompt words that steer generation (image and video models)

Concrete nouns and processes beat adjectives. Swap the vague word for one of these:

| Vague | Specific |
|---|---|
| beautiful | name the light ("low sun through dusty window, warm key, cool shadow") |
| cinematic | lens + move + stock ("35 mm, slow dolly in, Kodak Portra 400 grain") |
| modern | a material or a design movement ("frosted glass and brushed aluminum", "Swiss International Style") |
| vintage | the decade + the process ("1974 offset print, faded magenta, halftone") |
| detailed | the detail that matters ("rivet heads with rust bloom") |
| epic | the scale reference ("a 15 m wall of molasses next to a three-story brick warehouse") |
| stylized | the school ("cel-shaded, flat color, colored shadows, ink outline") |

Hand model-specific syntax and current model behavior to `visual-prompting`. Model behavior changes monthly, and that skill keeps dated model cards.
