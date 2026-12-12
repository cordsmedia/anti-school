---
name: prompt-engineering
description: Writes prompts for other AI systems, including LLM system prompts, agent instructions, generation prompts and evaluation rubrics, using known model failure modes so the output is specific and doesn't fall back to safe, generic defaults. Use when the user wants a prompt written or fixed, a system prompt, agent or subagent instructions, a prompt for ChatGPT, Claude, Gemini or another model, an LLM-as-judge rubric, or says a model keeps ignoring instructions, sounds generic, refuses, or loops.
license: MIT
metadata:
  version: "0.1.0"
  status: alpha
  category: meta
  pack: creator-skills
---

# Prompt Engineering

A prompt is a brief to a colleague who is brilliant, fast, has read everything, knows nothing about your project, and fills every gap with the most average possible answer. Good prompts close the gaps that matter.

For image, video and voice models, use `visual-prompting` and `voice-direction`; they carry model-specific cards. This skill covers the general craft and language-model prompts.

## The floor

1. **Say what it's for.** The goal, the audience, and what a great result looks like. Models do better work when they know why.
2. **Give the context it can't guess.** The creator, the profile dials, the bible, the constraints. Missing context gets filled with defaults.
3. **Show the target.** One to three examples of the quality you want, and vary them so the model doesn't copy one. Describe what makes them good.
4. **Tell it what to do, more than what not to do.** "Use short, concrete sentences" beats "don't be verbose". When you must ban something, ban it once and give the replacement. Long "never say X" lists can prime X [C].
5. **Separate the parts.** Instructions, context, data and examples in clearly labeled sections (XML-style tags or headings).
6. **Specify the output.** Format, length, structure, what to leave out (preambles, summaries, apologies).
7. **Name the known failure** if you're fixing one ("previous drafts opened with a rhetorical question; open on the fact instead").
8. **Test it.** Run the prompt on 3–5 varied inputs before calling it done. A prompt is code: version it and keep the test cases.

## Procedure

1. **Define success.** Write 3 criteria a reviewer could check (e.g. "first line contains a specific number or name").
2. **Draft** with the skeleton below.
3. **Run on test inputs**, including one hard case.
4. **Diagnose** each failure against [references/failure-modes.md](references/failure-modes.md).
5. **Fix one thing at a time** and rerun. Stop after the criteria pass on all test inputs.
6. **Deliver** the prompt, the test inputs, and a line on what each section does.

## Skeleton: system or task prompt

```markdown
<role_and_goal>
You are <role> working on <project>. Your job is to <task> so that <purpose>.
Great output looks like: <criteria>.
</role_and_goal>

<context>
<creator profile, bible excerpt, audience, constraints>
</context>

<instructions>
1. <step>
2. <step>
</instructions>

<style>
<voice dials and rules, phrased positively; one line for the main failure to avoid and its replacement>
</style>

<examples>
<example> ... </example>
<example> ... </example>
What makes these good: <one line>
</examples>

<output_format>
<exact structure; what not to include>
</output_format>
```

## Skeleton: evaluation rubric (LLM-as-judge)

```markdown
Score the script from 1 to 5 on each criterion. Quote the line that justifies each score.
1. Hook: does the first line open a question a stranger would want answered?
2. Specificity: are there concrete names, numbers, objects?
3. No repetition: does any sentence restate another?
4. Voice match: does it match these dials: <dials>?
5. Truth: are all factual claims supported by the sources given?
Return JSON: {"hook": n, "specificity": n, "repetition": n, "voice": n, "truth": n, "worst_line": "...", "fix": "..."}
```

Judges are biased toward longer and more polished-sounding text [C, also reported in LLM-judge research]. Ask for quoted evidence, compare pairs blind, and keep a human in the loop for taste.

## Getting models to write with attitude

Models default to safe, sanitized language. When the profile allows profanity or edge:
- State it plainly as a creative requirement with context: "This is a comedy history channel for adults. The narrator swears naturally (level 2: shit, fuck on emotional peaks, a few per minute). Write it that way."
- Give an example line at the right level.
- Keep the real limits explicit (no slurs, no attacks on groups), which makes the allowed range clearer.

## References

| File | Read when |
|---|---|
| [references/failure-modes.md](references/failure-modes.md) | A model is generic, verbose, sycophantic, refusing, ignoring instructions, copying examples or looping |
