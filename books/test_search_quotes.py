#!/usr/bin/env python3
"""Unit tests for books/search_quotes.py — fails if filters or full-text output regress."""

from __future__ import annotations

import json
import tempfile
import unittest
from pathlib import Path

from search_quotes import filter_quotes, format_human, load_quotes, main


FIXTURE_ROWS: list[dict] = [
    {
        "id": "t1",
        "author": "John Holt",
        "source": "How Children Fail",
        "type": "quote",
        "text": "Fear of failure blocks curiosity in school.",
        "themes": ["fear", "curiosity"],
        "tone": "critical",
        "length": "short",
        "extraction_pass": "legacy",
        "confidence": 0.9,
        "intent_fit": "high",
    },
    {
        "id": "t2",
        "author": "Ivan Illich",
        "source": "Deschooling Society",
        "type": "passage",
        "text": "Compulsory schooling crowds out self-directed learning.",
        "themes": ["coercion", "freedom"],
        "tone": "provocative",
        "length": "medium",
        "extraction_pass": "recall",
        "confidence": 0.4,
    },
]


class SearchQuotesTests(unittest.TestCase):
    def test_filter_author_theme_and_query(self) -> None:
        matched = filter_quotes(
            FIXTURE_ROWS,
            author="holt",
            themes=["fear"],
            query="curiosity",
        )
        self.assertEqual([row["id"] for row in matched], ["t1"])

    def test_intent_excludes_missing(self) -> None:
        matched = filter_quotes(FIXTURE_ROWS, intent_fit="high")
        self.assertEqual([row["id"] for row in matched], ["t1"])

    def test_min_confidence(self) -> None:
        matched = filter_quotes(FIXTURE_ROWS, min_confidence=0.5)
        self.assertEqual([row["id"] for row in matched], ["t1"])

    def test_limit(self) -> None:
        matched = filter_quotes(FIXTURE_ROWS, limit=1)
        self.assertEqual(len(matched), 1)

    def test_format_human_keeps_full_text_no_ellipsis(self) -> None:
        long_text = "A" * 400
        rendered = format_human(
            {
                "id": "long",
                "author": "X",
                "source": "Y",
                "themes": ["z"],
                "text": long_text,
            }
        )
        self.assertIn(long_text, rendered)
        self.assertNotIn("...", rendered)
        self.assertNotIn("…", rendered)

    def test_cli_json_and_load(self) -> None:
        with tempfile.TemporaryDirectory() as temp_dir:
            path = Path(temp_dir) / "quotes.jsonl"
            with path.open("w", encoding="utf-8") as handle:
                for row in FIXTURE_ROWS:
                    handle.write(json.dumps(row) + "\n")
            loaded = load_quotes(path)
            self.assertEqual(len(loaded), 2)
            exit_code = main(
                ["--jsonl", str(path), "--author", "Illich", "--json", "--limit", "5"]
            )
            self.assertEqual(exit_code, 0)


if __name__ == "__main__":
    unittest.main()
