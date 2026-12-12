# Model failure modes and fixes

Common across current large language models [C, from practice; behavior varies by model and version, so test].

| Failure | Looks like | Fix |
|---|---|---|
| **Regression to the mean** | Generic, could-be-anyone output | More context about the specific creator and audience; concrete examples; ask for 10 options and pick |
| **Slop vocabulary** | delve, tapestry, testament, "not just X but Y" <!-- slop:ignore --> | Positive style rules + a replacement; run `slop_check` after; one short ban list, not fifty items |
| **Verbosity** | Preambles, summaries, restating the question | "Return only the script." Specify length in words. Show a short example. |
| **Hedging and balance** | "However, some argue...", "It's important to consider..." | "Take a clear position. No caveats unless factually required." |
| **Sycophancy** | Praises the user's idea, agrees with wrong premises | "Critique honestly. Name the weakest part first." Ask for a score with evidence. |
| **Over-caution** | Sanitized language, refusals of mild edge, swears turned into "darn" | Give the creative context and audience; state the allowed level with an example; keep real limits explicit |
| **List-ification** | Everything becomes bullets and headers | "Write in spoken paragraphs. No lists, no headers." |
| **Copying examples** | Output mirrors an example's structure or phrases | Give 2–3 varied examples; say "match the quality, not the content"; describe what makes them good |
| **Ignoring late instructions** | Rules at the bottom of a long prompt get dropped | Put critical rules near the top and repeat the single most important one at the end |
| **Ironic rebound** | Mentioning a banned phrase makes it appear | Ban once, give the replacement behavior, rely on a post-check |
| **Instruction collision** | Two rules conflict and the model picks randomly | Rank them: "If X and Y conflict, X wins." |
| **Fabrication** | Invented quotes, numbers, sources | Provide sources; "Use only facts from <sources>. If a fact isn't there, write [NEEDS SOURCE]." |
| **Format drift** | JSON broken, extra prose around output | Exact schema; "Output only the JSON"; validate and retry with the error |
| **Loops in agents** | Same failing action repeated | Cap retries; require a different approach after N failures; log attempts |
| **Long-context drift** | Tone or rules fade over long outputs | Generate in sections; restate the style block per section |

## Debugging order

1. Is the goal clear? Rewrite the first two lines.
2. Is the needed context there? Add it.
3. Is there an example of the target? Add one.
4. Is the output format exact? Specify it.
5. Only then, add rules for the specific failure.
