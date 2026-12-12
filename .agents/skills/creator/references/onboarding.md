# Onboarding and taste calibration

## Creating `.creator/`

Make the folder in the user's project root (or `~/.creator/` for a global default). Three files to start:

| File | Holds | Who writes it |
|---|---|---|
| `profile.md` | Who they are, audience, platforms, voice dials, red lines | Onboarding, then the user |
| `taste.md` | Verdicts on real output: liked, hated, rules | The `creator` skill, after every reaction |
| `bible.md` | Series format, look, sound, voice IDs | The `series-bible` skill |
| `kill-list.txt` (optional) | Their own banned words, read by `slop_check.py` | The user or the `creator` skill |

## The six questions

Ask in one message. Accept short answers. Fill the rest with defaults and say which ones you assumed.

1. **What do you make, and where?** (niche, platforms, typical length)
2. **Who's it for?** (one specific viewer: age, what they already know, why they watch)
3. **Three creators or videos you love, and what you love about them.** (taste anchors)
4. **One thing AI writing does that you hate.** (seeds the kill list)
5. **How do you talk?** Swearing (none / some / a lot), energy (calm / chatty / fast / chaotic), humor (none / dry / playful / comedy).
6. **Anything off-limits?** (topics, words, claims, brand rules)

Then write `profile.md` from the template and show it in a short summary for confirmation.

## Calibration round (teach the pack your taste)

Reading a profile tells you what someone *thinks* they like. Reactions tell you what they actually like. A calibration round gets reactions fast.

1. **Pick one topic** the user cares about, or a neutral true story.
2. **Write 6–8 short variants** (30–60 s each) that differ on one or two dials at a time: structure, energy, profanity, humor, point of view, length. Label each with what's different.
3. **Ask for fast verdicts:** for each variant, love / fine / hate + one line on why. Also: "which line did you like most, which line made you cringe?"
4. **Extract rules.** Turn each verdict into a rule in `taste.md`. Examples:
   - "Liked the bar version because it swears on the reveal" → `RULE: profanity 2, placed on reveals, not in hooks`
   - "Hated the second-person one, feels like an ad" → `RULE: avoid 'you' framing in narrative pieces`
5. **Update dials** in `profile.md` if the verdicts contradict them. Taste wins.
6. **Repeat** after ~10 pieces, or when the user's taste shifts. Keep old entries; mark superseded rules instead of deleting them.

This repo keeps a worked example of a calibration round in `calibration/` (dev-only, not installed with the skill).

## Updating over time

- Every "love this" or "hate this" → one line in `taste.md`, same session.
- When `taste.md` passes ~60 entries, consolidate: merge duplicates into rules, keep the five best examples of each rule, archive the rest under a dated heading.
- Never silently change `profile.md`. Show the diff and ask.
