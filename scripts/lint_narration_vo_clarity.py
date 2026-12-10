#!/usr/bin/env python3
"""
Heuristic clarity lint for anti-school narration VO markdown.

Catches common AI-slop patterns from real correction passes.
Does not edit files. Exit 0 if clean, 1 if findings.

Usage:
  python scripts/lint_narration_vo_clarity.py path/to/narration.md
  python scripts/lint_narration_vo_clarity.py narrations/new/formatted/*.md

When adding rules: only pattern classes that recur across scripts.
Do not add one-off bans from a single chat/topic (no script-specific
thesis wording or phrase lists). Abstract first; see fix-narration-vo
skill section "When updating this skill".
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path


Rule = tuple[str, re.Pattern[str], str]


def spoken_regions(text: str) -> list[tuple[int, str]]:
    """Return (start_line_1based, line) for lines that are likely spoken VO."""
    lines = text.splitlines()
    regions: list[tuple[int, str]] = []
    in_blockquote = False
    skip_prefixes = (
        "**[",
        "|",
        "- Overall",
        "- Longer",
        "- Slow",
        "- Split",
        "- Final",
        "*Narration:",
        "http://",
        "https://",
    )
    for index, line in enumerate(lines, start=1):
        stripped = line.strip()
        if not stripped:
            continue
        if stripped.startswith(">"):
            in_blockquote = True
            continue
        if in_blockquote and not stripped.startswith(">"):
            in_blockquote = False
        if in_blockquote:
            continue
        upper = stripped.upper()
        # Stop at producer / notes / references appendix.
        if stripped.startswith("#") and (
            "NOTES" in upper
            or "REFERENCES" in upper
            or "SOURCES" in upper
            or "📚" in stripped
        ):
            break
        if stripped.startswith("## ") or stripped.startswith("# "):
            continue
        if stripped.startswith(skip_prefixes):
            continue
        regions.append((index, stripped))
    return regions


RULES: list[Rule] = [
    (
        "invented_noun",
        re.compile(
            r"\b(the wreckage|that wreckage|the shutdown|that shutdown|"
            r"the machinery|same machinery|habit of mind|thin slice of the mind|"
            r"exam fear|fear under testing|psychological capture|"
            r"wearing the costume|more threat\.?$|the pipeline)\b",
            re.IGNORECASE,
        ),
        "Invented / empty metaphor — name the concrete thing instead.",
    ),
    (
        "not_this_it_that",
        re.compile(
            r"^(That is not |This is not |It is not a |It was not a |"
            r"Not a soft |Not a one-bad-day|Not a real defect|"
            r"do not treat that as |School did not merely |"
            r"is not an accident |is not loose metaphor|"
            r"is not poetry )",
            re.IGNORECASE,
        ),
        "AI 'not X / it is Y' rhetoric — state the point once.",
    ),
    (
        "stats_jargon",
        re.compile(
            r"\b(related inversely|negatively related|positively related|"
            r"went with|associated with|strong predictor of|"
            r"positive association)\b",
            re.IGNORECASE,
        ),
        "Stats jargon — use plain verbs (had, scored lower, showed more).",
    ),
    (
        "under_pressure_phrase",
        re.compile(
            r"\bunder (higher |more |that |constant )?(academic )?pressure\b|"
            r"\bunder (that |more of that )?(testing )?fear\b|"
            r"\bunder fear\b|"
            r"\bunder evaluation\b",
            re.IGNORECASE,
        ),
        "Awkward 'under X' — rewrite (when pressure was higher / facing fear).",
    ),
    (
        "kids_not_trying",
        re.compile(
            r"\b(hold back|holding back|go blank|goes blank|went blank|"
            r"blanks thinking|the freeze|trained the freeze|"
            r"freeze when judged|still freeze)\b",
            re.IGNORECASE,
        ),
        "Implies kids quit trying — they are trying; shame/fear divert capacity.",
    ),
    (
        "unclear_school_props",
        re.compile(
            r"\b(worksheets are gone|the worksheets|age-grading|"
            r"harder-feeling|locked on|pulls (the child.?s )?attention onto|"
            r"pulls most of their attention)\b",
            re.IGNORECASE,
        ),
        "Unclear or non-English phrasing — use ordinary words.",
    ),
    (
        "author_metaphor_as_narrator_fact",
        re.compile(
            r"(?<!\")\b(learn to be stupid|learning to be stupid|"
            r"children learn to be stupid)\b(?!\")",
            re.IGNORECASE,
        ),
        "Narrator asserting an author's vivid metaphor as fact — "
        "paraphrase in ordinary terms that match this script's framing, "
        "or keep only inside the quote.",
    ),
    (
        "teachers_named_critique",
        re.compile(
            r"\bTeachers who (watched|named|gave)\b",
            re.IGNORECASE,
        ),
        "Do not credit generic teachers for anti-school coinages — name the critic.",
    ),
    (
        "vague_referent_stubs",
        re.compile(
            r"\b(trying —|still trying\.|the work\.|those emotions|"
            r"more of those emotions|changed how they can try|"
            r"then mistook for who)\b",
            re.IGNORECASE,
        ),
        "Missing object/agent — say trying to learn / schoolwork / name emotions / who mistook.",
    ),
]


def lint_file(path: Path) -> list[str]:
    text = path.read_text(encoding="utf-8", errors="replace")
    findings: list[str] = []
    for line_number, line in spoken_regions(text):
        for rule_id, pattern, message in RULES:
            if pattern.search(line):
                findings.append(
                    f"{path}:{line_number}: [{rule_id}] {message}\n  → {line}"
                )
    return findings


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Lint narration VO for clarity / anti-AI-slop patterns."
    )
    parser.add_argument(
        "paths",
        nargs="+",
        type=Path,
        help="Narration markdown file(s)",
    )
    args = parser.parse_args()

    all_findings: list[str] = []
    for path in args.paths:
        if not path.is_file():
            print(f"error: not a file: {path}", file=sys.stderr)
            return 2
        all_findings.extend(lint_file(path))

    if all_findings:
        print("\n".join(all_findings))
        print(f"\n{len(all_findings)} finding(s).", file=sys.stderr)
        return 1

    print("OK: no clarity-lint hits.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
