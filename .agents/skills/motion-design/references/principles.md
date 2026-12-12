# The principles, with numbers

Sources: Frank Thomas & Ollie Johnston, *The Illusion of Life* (1981); Richard Williams, *The Animator's Survival Kit* (2001); Issara Willenskomer, "UX in Motion Manifesto" (2016); Material Design 3 motion; IBM Carbon motion. The principles are canon [C]. The numbers are practitioner starting points [C] unless marked; tune them by eye.

## Spacing is the real tool

Timing is how many frames. Spacing is where the object sits on each of those frames. Williams teaches the spacing chart before anything else: the ticks between two keys show where each in-between lands.

- **Even ticks** = constant speed = mechanical.
- **Ticks bunched at the end** = slows into the pose (ease-out, an arrival).
- **Ticks bunched at the start** = starts slow, speeds away (ease-in, an exit or a fall).
- **Favoring:** place the breakdown at 1/3 or 1/4 of the way instead of halfway. That single choice turns a generic move into a specific one.

When a move feels wrong and you can't say why, draw its spacing chart. Nine times in ten it's evenly spaced or symmetrically eased.

## Breakdowns decide the arc

The breakdown is the frame between two keys that says *how* it gets there. It never sits on the straight line between keys for anything organic: it dips, lifts or overshoots. In mograph, that means a curved motion path (spatial bezier) or an offset that pushes the middle of the move off the line.

## The twelve, for motion graphics

| Principle | What it means on screen | Numbers to start from |
|---|---|---|
| **Squash and stretch** | Volume stays the same: scaleX × scaleY ≈ 1 | Stretch 10–30% along the travel on fast moves; squash 1–2 frames on contact |
| **Anticipation** | A small opposite move before the main one tells the eye where to look | Pull back 10–20% of the main distance over 15–25% of its duration. UI: 2–5% scale-down or 4–8 px |
| **Staging** | One clear idea per moment; everything else gets out of the way | Support elements dim, blur or hold while the hero moves |
| **Straight ahead vs pose to pose** | Mograph is almost always pose to pose: keys first, then in-betweens | Use straight-ahead only for fire, smoke, liquids and chaos |
| **Follow-through and overlap** | Parts stop at different times; loose parts keep going | Children 2–4 frames behind their parent at 24/30 fps |
| **Slow in and slow out** | Easing. The *amount* and *asymmetry* carry the feel | See `timing-easing.md` |
| **Arcs** | Living things travel on curves | Even a 5–10% bow in a path reads as alive |
| **Secondary action** | A smaller action that supports the main one | One per hero move, starting after the hero commits (60–70% through its move) |
| **Timing** | Frame count sets weight and mood | Heavy = more frames to start and stop; light = fewer |
| **Exaggeration** | Push key poses past real so they read at speed | Push the extreme 10–20% further than "correct" |
| **Solid drawing** | In mograph: consistent perspective, light, and volume across the move | A card that rotates must keep its thickness and shadow logic |
| **Appeal** | Clear shapes, clear silhouettes, a design you want to look at | Test the silhouette at thumbnail size |

## Overshoot and settle

- Hero arrivals: 5–10% past target, one rebound at 30–50% of the first, then settle.
- UI: 0–5%, one rebound or none.
- Over about 20%, or more than two rebounds, reads as cartoon. Fine if cartoon is the school, cheap otherwise.
- After-Effects-style inertial bounce expressions with amplitude about 0.05, frequency 2–4, decay 4–8 land in a sane range [C].

## Staging and choreography

- **Order by importance.** The element that matters most moves first or moves biggest. The viewer reads motion order as importance order.
- **Offset and delay** (Willenskomer): related things move together with small offsets so they read as a group; unrelated things move separately so they read as separate.
- **Parenting** reads as belonging: if the tag follows the card, the tag belongs to the card.
- **Direction carries meaning.** In left-to-right reading cultures, left→right reads as progress and forward time; right→left reads as going back. Up reads as growth, down as loss. Pick on purpose; reverse only to make a point [C].
- **Continuity of direction across cuts.** If an object exits right, it enters the next shot from the left. Breaking this reads as a jump.

## Weight

The eye judges weight from how hard something is to start and stop.

- Heavy: long ease-in (slow to get going), short hard stop with a squash or a camera shake, little overshoot.
- Light: quick start, floaty landing, more overshoot, more follow-through on loose parts.
- A heavy object that bounces like a light one is the most common physics lie in mograph.

## Holds

- **Moving hold:** a "held" pose that drifts 1–3% so it doesn't die. Good in long-form.
- **Dead hold:** fully still. Strong in stepped and graphic schools, and for emphasis right after a hit.
- A settled state needs about 0.5 s before the next move; a readable line needs its reading time (`kinetic-type.md`).

## Official UI motion values [A, published design-system specs]

Useful when the piece is UI-like or product motion.

- **Material 3 durations:** short 50–200 ms, medium 250–400 ms, long 450–600 ms, extra long 700–1000 ms.
- **Material 3 emphasized easing:** `0.2, 0, 0, 1`. Decelerate is `0.05, 0.7, 0.1, 1`; accelerate is `0.3, 0, 0.8, 0.15`.
- **IBM Carbon durations:** fast-01 70 ms, fast-02 110 ms, moderate-01 150 ms, moderate-02 240 ms, slow-01 400 ms, slow-02 700 ms.
- **IBM Carbon easing:** productive standard `0.2, 0, 0.38, 0.9`; expressive standard `0.4, 0.14, 0.3, 1`.
- **Both systems:** exits are shorter than entrances, and duration scales with distance.
- **Apple:** brief, purposeful motion that respects Reduce Motion. SwiftUI's default spring is about response 0.5 s and damping fraction about 0.8.
