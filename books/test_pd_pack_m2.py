#!/usr/bin/env python3
"""M2 acceptance: PD text sources registered in BOOKS and present in the quote bank."""

from __future__ import annotations

import json
import unittest
from collections import Counter
from pathlib import Path

from extract_quotes import BOOKS, TEXTS_DIR, book_source_path

# Keys added for the public-domain / open-text pack (must stay registered).
PD_PACK_KEYS: tuple[str, ...] = (
    "russell_education_and_the_good_life.txt",
    "whitehead_organisation_of_thought.txt",
    "tolstoy_popular_education.txt",
    "tagore_education_essays.txt",
    "rousseau_emile_books_i_ii.txt",
)

# Author substring → minimum non-trivial bank count after extract.
PD_AUTHOR_MIN: dict[str, int] = {
    "Bertrand Russell": 20,
    "Alfred North Whitehead": 10,
    "Leo Tolstoy": 10,
    "Rabindranath Tagore": 10,
    "Jean-Jacques Rousseau": 20,
}

QUOTES_JSONL = Path(__file__).resolve().parent / "quotes" / "anti_school_quotes.jsonl"


class PublicDomainPackM2Tests(unittest.TestCase):
    def test_at_least_four_pd_sources_registered_with_texts(self) -> None:
        present: list[str] = []
        for key in PD_PACK_KEYS:
            self.assertIn(key, BOOKS, msg=f"missing BOOKS key: {key}")
            meta = BOOKS[key]
            self.assertTrue(meta.get("text_path"), msg=f"no text_path: {key}")
            source_path = book_source_path(key)
            self.assertTrue(
                source_path.exists(),
                msg=f"text file missing under books/texts/: {source_path.name}",
            )
            self.assertTrue(
                str(source_path).startswith(str(TEXTS_DIR)),
                msg=f"text_path not under TEXTS_DIR: {source_path}",
            )
            present.append(key)
        self.assertGreaterEqual(len(present), 4)

    def test_new_authors_have_nontrivial_bank_counts(self) -> None:
        self.assertTrue(QUOTES_JSONL.exists(), msg="quote bank missing")
        counts: Counter[str] = Counter()
        with QUOTES_JSONL.open(encoding="utf-8") as handle:
            for line in handle:
                line = line.strip()
                if not line:
                    continue
                row = json.loads(line)
                author = str(row.get("author") or "")
                if author in PD_AUTHOR_MIN:
                    counts[author] += 1
        for author, minimum in PD_AUTHOR_MIN.items():
            self.assertGreaterEqual(
                counts[author],
                minimum,
                msg=f"{author}: got {counts[author]}, need >= {minimum}",
            )


if __name__ == "__main__":
    unittest.main()
