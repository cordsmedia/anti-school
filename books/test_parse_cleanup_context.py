"""Tests for parsed-text cleanup and surrounding-sentence enrichment."""

from __future__ import annotations

import json
from pathlib import Path

import extract_quotes as eq

BOOKS_DIR = Path(__file__).resolve().parent


def test_clean_extracted_text_joins_wrap_hyphens() -> None:
    raw = "This is a funda-\nmental problem of school-\ning children."
    cleaned = eq.clean_extracted_text(raw)
    assert "funda-\n" not in cleaned
    assert "fundamental" in cleaned
    assert "schooling" in cleaned


def test_clean_extracted_text_joins_midline_hyphen_space() -> None:
    raw = "Regular induc- tions of guilt. Also air- craft and type- writers."
    cleaned = eq.clean_extracted_text(raw)
    assert "inductions" in cleaned
    assert "aircraft" in cleaned
    assert "typewriters" in cleaned
    assert "induc-" not in cleaned


def test_clean_extracted_text_keeps_compound_list_hyphens() -> None:
    raw = "middle- and upper-middle-class kids; knowledge- and skill-intensive work."
    cleaned = eq.clean_extracted_text(raw)
    assert "middle- and" in cleaned
    assert "knowledge- and" in cleaned
    assert "middleand" not in cleaned
    assert "knowledgeand" not in cleaned


def test_clean_extracted_text_drops_soft_hyphen() -> None:
    raw = f"peda{chr(0xAD)}gogy"
    cleaned = eq.clean_extracted_text(raw)
    assert chr(0xAD) not in cleaned
    assert "pedagogy" in cleaned


def test_surrounding_sentences_finds_neighbors() -> None:
    source = (
        "Alpha sentence stays put. "
        "The school destroys curiosity and wonder in children. "
        "Omega sentence follows after."
    )
    quote = "The school destroys curiosity and wonder in children."
    before, after, matched = eq.surrounding_sentences(source, quote)
    assert matched is not None
    assert "destroys curiosity" in matched
    assert before is not None and before.startswith("Alpha")
    assert after is not None and after.startswith("Omega")


def test_surrounding_sentences_case_insensitive() -> None:
    source = (
        "Lead sentence one. "
        "learning is not done to you. Learning is something you choose to do. "
        "Trail sentence two."
    )
    quote = "Learning is not done to you. Learning is something you choose to do."
    before, after, matched = eq.surrounding_sentences(source, quote)
    assert matched is not None
    assert "learning is not done to you" in matched.casefold()
    assert before is not None and "Lead" in before
    assert after is not None and "Trail" in after


def test_surrounding_sentences_handles_wrap_in_source() -> None:
    source = (
        "Lead in sentence here. "
        "Compulsory school-\ning wastes the best years of life. "
        "Trail sentence ends it."
    )
    quote = "Compulsory schooling wastes the best years of life."
    before, after, matched = eq.surrounding_sentences(source, quote)
    assert matched is not None
    assert "schooling wastes" in matched.replace("\n", " ")
    assert before is not None and "Lead in" in before
    assert after is not None and "Trail" in after


def test_realign_quote_to_source_recovers_near_miss() -> None:
    source = (
        "Alpha lead-in sentence. "
        "Obviously, a school that makes active children sit at desks studying mostly "
        "useless subjects is a bad school. "
        "Omega trail sentence."
    )
    paraphrase = (
        "Obviously, a school that makes active children sit at desks studying mostly "
        "useless subjects is a bad school for free kids."
    )
    aligned = eq.realign_quote_to_source(source, paraphrase, min_coverage=0.7)
    assert aligned is not None
    span, coverage = aligned
    assert coverage >= 0.7
    assert "active children sit at desks" in span


def test_enrich_writes_sentence_fields(tmp_path: Path, monkeypatch) -> None:
    jsonl = tmp_path / "quotes.jsonl"
    source_file = tmp_path / "book.txt"
    source_file.write_text(
        "Before the hit. Exact quote body for the test case. After the hit.\n",
        encoding="utf-8",
    )
    row = {
        "id": "qtest",
        "author": "Test Author",
        "source": "Test Source",
        "type": "quote",
        "text": "Exact quote body for the test case.",
        "themes": ["coercion"],
        "tone": "critical",
        "length": "short",
        "narration": "Exact quote body for the test case.",
        "extraction_pass": "strict",
        "confidence": 1.0,
        "intent_fit": "high",
    }
    jsonl.write_text(json.dumps(row) + "\n", encoding="utf-8")

    monkeypatch.setattr(eq, "JSONL_PATH", jsonl)
    monkeypatch.setattr(
        eq,
        "BOOKS",
        {
            "test.txt": {
                "author": "Test Author",
                "source": "Test Source",
                "text_path": str(source_file),
            }
        },
    )
    stats = eq.enrich_surrounding_sentences(repair_quote_text=False)
    assert stats["rows"] == 1
    assert stats["matched"] == 1
    updated = json.loads(jsonl.read_text(encoding="utf-8").splitlines()[0])
    assert updated["sentence_before"] == "Before the hit."
    assert updated["sentence_after"] == "After the hit."
