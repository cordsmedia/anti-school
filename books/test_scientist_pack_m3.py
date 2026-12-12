#!/usr/bin/env python3
"""M3 acceptance: verified scientist/essay manual packs exist and are searchable in the bank."""

from __future__ import annotations

import json
import unittest
from collections import Counter
from pathlib import Path

MANUAL_DIR = Path(__file__).resolve().parent / "manual"
QUOTES_JSONL = Path(__file__).resolve().parent / "quotes" / "anti_school_quotes.jsonl"

M3_MANUAL_FILES: tuple[str, ...] = (
    "einstein_education.jsonl",
    "flexner_useless_knowledge.jsonl",
    "mencken_education.jsonl",
    "grant_allen_education.jsonl",
    "feynman_brazil_education.jsonl",
    "montessori_method_education.jsonl",
)

# Required searchable authors after import (P0 + P1 pack voices).
REQUIRED_AUTHOR_MIN: dict[str, int] = {
    "Albert Einstein": 5,
    "H. L. Mencken": 3,
    "Abraham Flexner": 5,
    "Grant Allen": 5,
    "Richard Feynman": 5,
    "Maria Montessori": 10,
}

# Pack-wide floor from milestone Done when (80–150).
PACK_MIN_ROWS = 80
PACK_MAX_ROWS = 200


class ScientistPackM3Tests(unittest.TestCase):
    def test_manual_jsonl_files_exist_with_verification_fields(self) -> None:
        total_rows = 0
        for filename in M3_MANUAL_FILES:
            path = MANUAL_DIR / filename
            self.assertTrue(path.is_file(), msg=f"missing manual file: {filename}")
            file_rows = 0
            with path.open(encoding="utf-8") as handle:
                for line in handle:
                    line = line.strip()
                    if not line:
                        continue
                    row = json.loads(line)
                    file_rows += 1
                    for required in ("author", "source", "text", "themes", "verification"):
                        self.assertIn(required, row, msg=f"{filename} missing {required}")
                    self.assertTrue(
                        row.get("source_url") or row.get("page"),
                        msg=f"{filename} needs source_url and/or page",
                    )
                    self.assertGreaterEqual(len(str(row.get("text") or "")), 20)
            self.assertGreater(file_rows, 0, msg=f"{filename} empty")
            total_rows += file_rows
        self.assertGreaterEqual(total_rows, PACK_MIN_ROWS)
        self.assertLessEqual(total_rows, PACK_MAX_ROWS)

    def test_required_authors_searchable_in_bank(self) -> None:
        self.assertTrue(QUOTES_JSONL.exists(), msg="quote bank missing")
        counts: Counter[str] = Counter()
        verified = 0
        with QUOTES_JSONL.open(encoding="utf-8") as handle:
            for line in handle:
                line = line.strip()
                if not line:
                    continue
                row = json.loads(line)
                author = str(row.get("author") or "")
                if author in REQUIRED_AUTHOR_MIN:
                    counts[author] += 1
                    if row.get("extraction_pass") == "manual" and row.get("verification"):
                        verified += 1
        for author, minimum in REQUIRED_AUTHOR_MIN.items():
            self.assertGreaterEqual(
                counts[author],
                minimum,
                msg=f"{author}: got {counts[author]}, need >= {minimum}",
            )
        self.assertGreaterEqual(verified, PACK_MIN_ROWS)


if __name__ == "__main__":
    unittest.main()
