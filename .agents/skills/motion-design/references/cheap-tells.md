# Cheap tells: what makes motion read as template, amateur or AI

Use this in the crit pass. Find the tell, apply the fix, move on. All [C] (practitioner consensus) unless marked.

| # | Tell | Why it reads cheap | Fix |
|---|---|---|---|
| 1 | Every layer has the same duration and the same curve | Nothing leads; it looks auto-generated | Vary by role: hero long expo-out, support short, exits ~30% faster |
| 2 | Symmetric default ease-in-out everywhere | Every move breathes the same; no intent | Asymmetric influence (see `timing-easing.md`) |
| 3 | Fade-in / fade-out as the entrance and exit for everything | A fade has no direction and says nothing | Directional moves, mask reveals, or cuts. Keep fades for time and memory. |
| 4 | Fade-slide-up on every element ("the AI entrance") | The most generated motion on the internet | One orchestrated entrance per scene; everything else is already there or cuts in |
| 5 | Uniform linear stagger, same direction, every list | Reads like a metronome | Front-loaded stagger (`motion_calc.py stagger`), or hero first then the rest |
| 6 | Constant gentle float or drift on every layer | Nothing commits; the "AI screensaver" feel | Stillness, then decisive moves. Drift only in a deliberate ambient school. |
| 7 | Elastic overshoot on everything | Toy-like, cheap bounce | Overshoot only on hero arrivals, ≤ 10% |
| 8 | Everything moves at once | No staging, no hierarchy | Stage: hero, then support 2–4 frames later, background still |
| 9 | No holds | The viewer never gets to read or feel | ≥ 0.5 s settled before the next move; reading time for text |
| 10 | Typewriter text and per-letter fly-ins on sentences | Slow, dated, hard to read | Per-word or per-line reveals timed to the voice |
| 11 | Stock effects left at default (drop shadow, bevel, lens flare, default glow, light burst) | Instantly recognizable defaults | Build the look, or don't use it |
| 12 | Template moves (stacked color wipes, spinning logo stings, particle logo reveals, light-leak glue) | Seen in thousands of template packs | A transition motivated by the concept, or a cut |
| 13 | Straight-line paths on organic things | Feels robotic | Arcs; even a slight curve reads alive |
| 14 | Heavy things bouncing like light things | Physics lie | Long ease-in, hard stop, small or no overshoot, a shake on contact |
| 15 | Off-sync hits | Feels wrong without the viewer knowing why | Snap transients to contact frames within ±1 frame |
| 16 | Posterized floaty tweens labeled "stepped style" | Neither smooth nor designed | Real poses on 2s with smears, or go back to 1s |
| 17 | Motion blur missing on fast smooth moves, or too much on everything | Strobing, or smeared mush | ~180° shutter equivalent in smooth schools; none in stepped ones |
| 18 | Camera constantly pushing in slowly | A lazy way to fake energy | Camera moves with motivation; locked shots are strong |
| 19 | Ken Burns on every still, same speed, same direction | Documentary template | Vary the direction by composition; some stills hold; cut on the beat |
| 20 | Transitions inside a thought | Interrupts the idea | Transitions only at structure changes |
| 21 | Shake, flash and chromatic split on every hit | Numbs the viewer; seizure risk | One big hit per scene; ≤ 3 flashes per second [A, WCAG 2.3.1] |
| 22 | Loops that pop at the seam | Visible restart | Match the first and last frames; use cyclic noise |
| 23 | A glow, flame or blur with a straight cut edge during a zoom | The renderer clipped the soft layer at its bounds; reads as broken | Pad bounds by blur radius × max scale; build sources at ~1.5× display size; check a 100% crop at the zoom peak |

## AI video tells (generated clips)

- **Identity and texture drift:** faces, logos or text morph over the clip. Cut before the drift, lock style references, and keep clips short.
- **Floaty camera with no intent:** a slow orbit or push on everything. Name a camera move and a reason in the prompt, or lock it off.
- **Physics soup:** liquids, hands and cloth that move like syrup. Choose actions the model does well, hide the weak moments behind cuts, and layer real sound to sell weight.
- **Everything slow motion:** generated clips default to a dreamy speed. Retime to real speed and add cuts.
- **The same glossy light on every shot:** grade it down, add grain, and match shots to each other (the `color-design` skill).

## The 10-second self-crit

Run this on the contact sheet before calling it done:

1. Where does my eye go first in each frame? Is that the hero?
2. Can I name the job of every move?
3. Is there one move I'd remember? (the signature)
4. Is there a hold after every hero moment?
5. Would a designer recognize any move from a template pack?
6. Does it still look intentional with the sound off? Does it feel right with the sound on?
