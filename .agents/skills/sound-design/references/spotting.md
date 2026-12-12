# Spotting and designing hits

Spotting is deciding where sound goes. Film sound teams do it in a spotting session with the director before anyone records or edits a single effect.

## Which moments get sound

Go through the picture and tag every candidate moment:

| Tag | Means | Examples |
|---|---|---|
| HERO | The story turns here; the sound is part of the meaning | The reveal, the failure, the punchline, the big number |
| SUPPORT | Helps a visual read physically or rhythmically | A card landing, a label locking, a page turning |
| AMBIENT | Places us in a world | Room tone, street, wind, the hum of a machine |
| NO | Moves but doesn't need sound | Drifts, small repositions, the 4th through 9th item in a list |

Then:

1. Keep every HERO. Give each one space: duck or drop the music around it.
2. Keep SUPPORT sounds only where the picture feels dead without them. Mute them all, add back one at a time, and stop when it feels alive.
3. In a list, give sound to the first item and the last (or the odd one out). Let the middle ride on the music.
4. Lay AMBIENT in continuously, low, and let it carry the silences. True digital silence feels like a dropout; room tone feels like held breath.

## Principles from film sound [C]

- **Synchresis (Chion):** a sound and an image that happen together fuse into one event. That's why a small tick makes a pixel feel solid. It also means a sound that isn't in sync breaks the illusion.
- **Empathetic vs anempathetic (Chion):**
  - Empathetic sound matches the feeling of the scene.
  - Anempathetic sound stays indifferent to it: a music box over chaos, or a steady clock under panic.
  - The indifferent choice is often the more powerful and less clichéd one.
- **Design for sound (Randy Thom):** a picture leaves room for sound when it has slow moments, things heard but not seen, and quiet before loud. Ask `motion-design` for those moments.
- **Organic sources make invented things believable.** Ben Burtt built many famous *Star Wars* sounds from everyday recordings: projector hum, a tapped guy-wire. Record or generate real objects, then process them.

## Anatomy of a designed hit

Build each hero sound from three layers in time, each from a different source [C]:

| Layer | Time | Job | Typical sources |
|---|---|---|---|
| Transient | 0–30 ms | Sync and definition, the "click" of contact | Snap, click, tick, crack, clap, wood tap |
| Body | 30–300 ms | Weight and material | Thump, knock, tone, metal ring, paper slap |
| Tail | 300 ms+ | Space, size and aftermath | Room reverb, debris, rattle, ring-out |

Then place them in frequency slots, with one layer owning each slot:

| Slot | Range | Notes |
|---|---|---|
| Sub | 30–60 Hz | Felt, not heard. Vanishes on phones, so pair it with a knock. |
| Punch | 60–200 Hz | Weight |
| Body | 200–800 Hz | Material. Gets muddy if every layer fills it. |
| Presence | 2–5 kHz | Voice territory. Carve SFX here when VO is playing. |
| Air | 8–16 kHz | Detail and sparkle |

Glue the layers with a shared short reverb or bus compression so they read as one event.

## Bespoke from everyday sources [C]

Turning plain sounds into UI and mograph sounds:

| Need | Source to record or generate | Processing |
|---|---|---|
| UI tick | Pen click, fingernail on a glass | Pitch up, shorten, high-pass |
| Swipe | Zipper, fabric flick, card dealt on felt | Trim, fade, vary pitch |
| Toggle or lock | Bottle cap, camera shutter, seatbelt click | Two-part: click + soft thump |
| Notification | Water drop, wine-glass flick | Pitched to the music key |
| Pop-in | Cork, finger mouth-pop, bubble wrap | Short, varied pitch |
| Glitch | Bit-crushed tick, a tape stop | 1–4 frames only |
| Heavy landing | A book dropped on a table, a door thud | Add a low knock and a short room |

## Sync rules

- The transient sits on the contact frame, or 1 frame after.
- Pre-sounds (a whoosh in, an inhale, a suck-back reverse) may lead, but the hit lands on contact.
- Long sounds (risers, swells) are cut so they *end* on the hit. Back-time them from the hit, never forward from the start.
- When a word and a hit coincide, the word wins. Shift the hit to the gap after the word.

## Density over time

- Short-form under VO: about 3–5 deliberate SFX per 10 s, with one silence pocket every 10–15 s [D, calibrate].
- The density follows the story's energy curve: sparse in setup, denser in escalation, near-silence at the turn, then the hero hit.
- If everything has a sound, nothing does. When in doubt, mute it and see if anyone misses it.
