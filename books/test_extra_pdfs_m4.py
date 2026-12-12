#!/usr/bin/env python3
"""M4 acceptance: every on-disk BOOKS source is extract+recall complete; no orphan PDFs."""

from __future__ import annotations

import json
import unittest

from extract_quotes import BOOKS, PDF_DIR, PROGRESS_PATH, book_source_path


class ExtraPdfsM4Tests(unittest.TestCase):
    def test_all_on_disk_pdfs_are_registered_in_books(self) -> None:
        on_disk = {path.name for path in PDF_DIR.glob("*.pdf")}
        registered = {key for key in BOOKS if key.endswith(".pdf")}
        orphans = sorted(on_disk - registered)
        self.assertEqual(
            orphans,
            [],
            msg=f"PDFs in books/pdfs/ missing from BOOKS: {orphans}",
        )

    def test_every_existing_books_source_is_strict_and_recall_complete(self) -> None:
        self.assertTrue(PROGRESS_PATH.exists(), msg="progress.json missing")
        progress = json.loads(PROGRESS_PATH.read_text(encoding="utf-8"))
        extracted = set(progress.get("extracted_books") or [])
        recall_done = set(progress.get("recall_extracted_books") or [])
        book_chunk = progress.get("book_chunk") or {}
        recall_book_chunk = progress.get("recall_book_chunk") or {}

        incomplete_strict: list[str] = []
        incomplete_recall: list[str] = []
        for key in BOOKS:
            source_path = book_source_path(key)
            if not source_path.exists():
                continue
            if key not in extracted or key in book_chunk:
                incomplete_strict.append(key)
            if key not in recall_done or key in recall_book_chunk:
                incomplete_recall.append(key)

        self.assertEqual(
            incomplete_strict,
            [],
            msg=f"strict extract incomplete: {incomplete_strict}",
        )
        self.assertEqual(
            incomplete_recall,
            [],
            msg=f"recall extract incomplete: {incomplete_recall}",
        )


if __name__ == "__main__":
    unittest.main()
