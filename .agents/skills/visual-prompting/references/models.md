# Model cards: image and video

**Status of this file:** index only. As of 2026-10-19 no card below has been verified against official docs. Everything in the "Known as of" column comes from training-time knowledge and may be out of date. **Run the refresh procedure before relying on any card.**

## Index

| Family | Type | Known as of mid-2026 (unverified) | Typical strengths [C] | Card verified |
|---|---|---|---|---|
| OpenAI GPT Image | image | `gpt-image-*` series via API and ChatGPT | Instruction following, text rendering, edits. Seen 2026-11: outputs about 1250–1920 px on the long side when 2048 was asked; read the real size | never |
| Google Gemini image ("Nano Banana") | image | Gemini Flash Image / Pro Image models | Edits, character consistency across edits, text | never |
| Google Imagen | image | Imagen 4 generation | Photoreal, prompt adherence | never |
| Midjourney | image | V7 era; style and object references, `--ar`, `--stylize`, `--sref` | Aesthetics, art direction, style refs | never |
| Black Forest Labs FLUX | image | FLUX.1 Kontext, FLUX.2 | Photoreal, editing with context, open weights options | never |
| Ideogram | image | v3 era | Typography and text in images | never |
| Recraft | image | V3 era | Vector, brand graphics, icons | never |
| ByteDance Seedream | image | v4 era | Photoreal, editing | never |
| Google Veo | video | Veo 3 / 3.1, native audio | Realism, physics, audio + dialogue | never |
| OpenAI Sora | video | Sora 2, native audio | Narrative shots, audio, cameo features | never |
| Kling | video | 2.x series | Motion, image-to-video, value | never |
| Runway | video | Gen-4 era, references, editing tools | Consistency via references, editing | never |
| Luma | video | Ray series | Camera moves, keyframes | never |
| MiniMax Hailuo | video | 02 era | Motion, physics | never |
| ByteDance Seedance | video | 1.x | Multi-shot, motion | never |
| Alibaba Wan | video | 2.x, open weights | Local/open pipelines | never |

## Card template

Create `models/<family>.md`-style sections below (keep them in this file until it passes ~250 lines, then split into one file per family and update the SKILL.md table).

```markdown
### <Family> · <model id>
verified: YYYY-MM-DD
sources: <official docs URL>, <official prompting guide URL>
stale_after: <verified + 60 days>

- Input: text | image refs (how many) | video refs | start/end frames
- Output: resolution, aspect ratios, duration (video), audio (y/n)
- Prompt style: natural language | keywords + parameters
- Parameters that matter: <name: what it does>
- Consistency tools: <seed, style ref, character ref, edit mode>
- Text rendering: good | ok | bad
- Known failure modes: <hands, text, physics, drift...>
- Prompting rules from the official guide: <bullets>
- Our tested notes: <link to calibration / eval results>
```

## Refresh procedure

1. Search for the model's **official** documentation and prompting guide (vendor domain, not blogs).
2. Fill the template. Anything you can't find in official sources: mark "unverified".
3. Run a 4-prompt smoke test if the user has access: one portrait, one scene with text, one product shot, one motion shot (video). Note failures.
4. Set `verified` to today, `stale_after` to +60 days.
5. Update the index row.
