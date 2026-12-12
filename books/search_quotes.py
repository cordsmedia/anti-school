#!/usr/bin/env python3
"""
Search the local anti-school quote bank (JSONL) before any web quote hunt.

Examples:
  python books/search_quotes.py --author Holt --theme fear --limit 5
  python books/search_quotes.py --q "curiosity" --limit 10
  python books/search_quotes.py --intent high --json --limit 20
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Iterator, TextIO

SCRIPT_DIR = Path(__file__).resolve().parent
DEFAULT_JSONL = SCRIPT_DIR / "quotes" / "anti_school_quotes.jsonl"


def load_quotes(path: Path) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    with path.open(encoding="utf-8") as handle:
        for line_number, line in enumerate(handle, start=1):
            stripped = line.strip()
            if not stripped:
                continue
            try:
                row = json.loads(stripped)
            except json.JSONDecodeError as exc:
                raise SystemExit(
                    f"Invalid JSON on line {line_number} of {path}: {exc}"
                ) from exc
            if not isinstance(row, dict):
                raise SystemExit(
                    f"Expected object on line {line_number} of {path}, got {type(row).__name__}"
                )
            rows.append(row)
    return rows


def _haystack(value: Any) -> str:
    if value is None:
        return ""
    return str(value)


def _contains_ci(haystack: str, needle: str) -> bool:
    return needle.casefold() in haystack.casefold()


def _themes_of(row: dict[str, Any]) -> list[str]:
    raw = row.get("themes") or []
    if not isinstance(raw, list):
        return []
    return [str(item) for item in raw]


def row_matches(
    row: dict[str, Any],
    *,
    query: str | None,
    author: str | None,
    source: str | None,
    themes: list[str],
    tone: str | None,
    length: str | None,
    quote_type: str | None,
    extraction_pass: str | None,
    min_confidence: float | None,
    intent_fit: str | None,
) -> bool:
    text = _haystack(row.get("text"))
    if query and not _contains_ci(text, query):
        return False
    if author and not _contains_ci(_haystack(row.get("author")), author):
        return False
    if source and not _contains_ci(_haystack(row.get("source")), source):
        return False
    if themes:
        row_themes = [label.casefold() for label in _themes_of(row)]
        for required in themes:
            if required.casefold() not in row_themes:
                return False
    if tone and not _contains_ci(_haystack(row.get("tone")), tone):
        return False
    if length and not _contains_ci(_haystack(row.get("length")), length):
        return False
    if quote_type and not _contains_ci(_haystack(row.get("type")), quote_type):
        return False
    if extraction_pass and not _contains_ci(
        _haystack(row.get("extraction_pass")), extraction_pass
    ):
        return False
    if min_confidence is not None:
        raw_confidence = row.get("confidence")
        if raw_confidence is None:
            return False
        try:
            confidence_value = float(raw_confidence)
        except (TypeError, ValueError):
            return False
        if confidence_value < min_confidence:
            return False
    if intent_fit is not None:
        # Rows without intent_fit never match an explicit --intent filter.
        row_intent = row.get("intent_fit")
        if row_intent is None:
            return False
        if not _contains_ci(_haystack(row_intent), intent_fit):
            return False
    return True


def filter_quotes(
    rows: list[dict[str, Any]],
    *,
    query: str | None = None,
    author: str | None = None,
    source: str | None = None,
    themes: list[str] | None = None,
    tone: str | None = None,
    length: str | None = None,
    quote_type: str | None = None,
    extraction_pass: str | None = None,
    min_confidence: float | None = None,
    intent_fit: str | None = None,
    limit: int | None = None,
) -> list[dict[str, Any]]:
    theme_filters = themes or []
    matched: list[dict[str, Any]] = []
    for row in rows:
        if not row_matches(
            row,
            query=query,
            author=author,
            source=source,
            themes=theme_filters,
            tone=tone,
            length=length,
            quote_type=quote_type,
            extraction_pass=extraction_pass,
            min_confidence=min_confidence,
            intent_fit=intent_fit,
        ):
            continue
        matched.append(row)
        if limit is not None and limit >= 0 and len(matched) >= limit:
            break
    return matched


def format_human(row: dict[str, Any]) -> str:
    quote_id = _haystack(row.get("id")) or "?"
    author = _haystack(row.get("author")) or "?"
    source = _haystack(row.get("source")) or "?"
    themes = ", ".join(_themes_of(row)) or "(none)"
    text = _haystack(row.get("text"))
    # Full text — never truncate or ellipsize.
    lines = [
        f"id: {quote_id}",
        f"author: {author}",
        f"source: {source}",
        f"themes: {themes}",
        "text:",
        text,
    ]
    extras: list[str] = []
    for key in ("tone", "length", "type", "extraction_pass", "confidence", "intent_fit"):
        if key in row and row[key] is not None:
            extras.append(f"{key}: {row[key]}")
    if extras:
        lines.insert(4, " | ".join(extras))
    sentence_before = row.get("sentence_before")
    sentence_after = row.get("sentence_after")
    if sentence_before:
        lines.extend(["sentence_before:", str(sentence_before)])
    if sentence_after:
        lines.extend(["sentence_after:", str(sentence_after)])
    return "\n".join(lines)


def iter_output_blocks(rows: list[dict[str, Any]]) -> Iterator[str]:
    for index, row in enumerate(rows):
        if index:
            yield "\n---\n"
        yield format_human(row)


def print_results(
    rows: list[dict[str, Any]],
    *,
    as_json: bool,
    out: TextIO,
) -> None:
    if as_json:
        json.dump(rows, out, ensure_ascii=False, indent=2)
        out.write("\n")
        return
    if not rows:
        print("(no matches)", file=out)
        return
    for block in iter_output_blocks(rows):
        out.write(block)
    out.write("\n")


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="search_quotes.py",
        description=(
            "Search books/quotes/anti_school_quotes.jsonl. "
            "Use this before web quote hunting. Prints full quote text (no ellipses)."
        ),
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=(
            "Examples:\n"
            "  python books/search_quotes.py --author Holt --theme fear --limit 5\n"
            "  python books/search_quotes.py --q curiosity --limit 10\n"
            "  python books/search_quotes.py --theme coercion --theme curiosity --intent high\n"
        ),
    )
    parser.add_argument(
        "--jsonl",
        type=Path,
        default=DEFAULT_JSONL,
        help=f"Quote bank path (default: {DEFAULT_JSONL})",
    )
    parser.add_argument(
        "--q",
        "--query",
        dest="query",
        default=None,
        help="Substring / phrase match against quote text (case-insensitive)",
    )
    parser.add_argument(
        "--author",
        default=None,
        help="Substring match on author (case-insensitive)",
    )
    parser.add_argument(
        "--source",
        default=None,
        help="Substring match on source / book title (case-insensitive)",
    )
    parser.add_argument(
        "--theme",
        action="append",
        default=None,
        dest="themes",
        help="Require this theme label (repeatable; all must match)",
    )
    parser.add_argument(
        "--tone",
        default=None,
        help="Filter by tone (e.g. critical, reflective, provocative)",
    )
    parser.add_argument(
        "--length",
        default=None,
        help="Filter by length (e.g. short, medium)",
    )
    parser.add_argument(
        "--type",
        dest="quote_type",
        default=None,
        help="Filter by type (e.g. quote, passage)",
    )
    parser.add_argument(
        "--extraction-pass",
        default=None,
        help="Filter by extraction_pass (e.g. legacy, recall, manual)",
    )
    parser.add_argument(
        "--min-confidence",
        type=float,
        default=None,
        help="Minimum confidence (0.0–1.0); rows without confidence are excluded",
    )
    parser.add_argument(
        "--intent",
        "--intent-fit",
        dest="intent_fit",
        default=None,
        help="Filter by intent_fit when present (e.g. high, medium, low)",
    )
    parser.add_argument(
        "--limit",
        type=int,
        default=None,
        help="Max rows to return",
    )
    parser.add_argument(
        "--json",
        action="store_true",
        help="Emit matching rows as a JSON array (full text, agent-friendly)",
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    jsonl_path: Path = args.jsonl
    if not jsonl_path.is_file():
        print(f"Quote bank not found: {jsonl_path}", file=sys.stderr)
        return 1
    rows = load_quotes(jsonl_path)
    matched = filter_quotes(
        rows,
        query=args.query,
        author=args.author,
        source=args.source,
        themes=args.themes,
        tone=args.tone,
        length=args.length,
        quote_type=args.quote_type,
        extraction_pass=args.extraction_pass,
        min_confidence=args.min_confidence,
        intent_fit=args.intent_fit,
        limit=args.limit,
    )
    print_results(matched, as_json=args.json, out=sys.stdout)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
