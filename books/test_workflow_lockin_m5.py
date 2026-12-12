"""M5: agent quote workflow lock-in + genius_wasted dry-run ids."""

from __future__ import annotations

import json
import re
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
AGENTS_PATH = REPO_ROOT / "AGENTS.md"
CHEATSHEET_PATH = REPO_ROOT / "books" / "quotes" / "OUTRO_QUERY_CHEATSHEET.md"
JSONL_PATH = REPO_ROOT / "books" / "quotes" / "anti_school_quotes.jsonl"
WRITE_VO_SKILL = REPO_ROOT / ".cursor" / "skills" / "write-narration-vo" / "SKILL.md"
GENIUS_SCRIPT = REPO_ROOT / "narrations" / "new" / "genius_wasted_10min.md"

# Dry-run candidates for genius_wasted_10min.md outro (must stay unused vs that VO).
DRY_RUN_IDS: tuple[str, ...] = (
    "q4016",
    "q4023",
    "q4041",
    "q3710",
    "q3667",
    "q3580",
    "q4074",
    "q2604",
    "q178",
    "q173",
)

VO_EXCLUDE_FRAGMENTS: tuple[str, ...] = (
    "coercion had such a deterring effect",
    "holy curiosity of inquiry",
    "alienates us so sharply from inner genius",
    "damages children and ruthlessly suppresses",
    "take much more of children's time",
    "prime of my age for invention",
    "passion for mathematics which dominates",
)


def _load_quotes_by_id() -> dict[str, dict[str, object]]:
    quotes_by_id: dict[str, dict[str, object]] = {}
    with JSONL_PATH.open(encoding="utf-8") as handle:
        for line in handle:
            row = json.loads(line)
            quote_id = row.get("id")
            if isinstance(quote_id, str):
                quotes_by_id[quote_id] = row
    return quotes_by_id


def test_agents_md_requires_local_search_full_text_no_recycle() -> None:
    agents_text = AGENTS_PATH.read_text(encoding="utf-8")
    assert "books/search_quotes.py" in agents_text
    assert "full quote text" in agents_text.lower() or "full text" in agents_text.lower()
    assert "ellipsis" in agents_text.lower()
    assert "recycle" in agents_text.lower()
    assert "OUTRO_QUERY_CHEATSHEET.md" in agents_text


def test_write_vo_skill_points_at_local_search() -> None:
    skill_text = WRITE_VO_SKILL.read_text(encoding="utf-8")
    assert "books/search_quotes.py" in skill_text
    assert "OUTRO_QUERY_CHEATSHEET.md" in skill_text


def test_cheatsheet_has_theme_queries_and_dry_run() -> None:
    cheatsheet = CHEATSHEET_PATH.read_text(encoding="utf-8")
    assert "Genius / curiosity" in cheatsheet
    assert "Prison / compulsion" in cheatsheet
    assert "genius_wasted_10min.md" in cheatsheet
    for quote_id in DRY_RUN_IDS:
        assert quote_id in cheatsheet


def test_dry_run_ids_exist_and_are_not_in_genius_vo() -> None:
    quotes_by_id = _load_quotes_by_id()
    script_text = GENIUS_SCRIPT.read_text(encoding="utf-8").lower()
    assert len(DRY_RUN_IDS) == 10
    for quote_id in DRY_RUN_IDS:
        assert quote_id in quotes_by_id, f"missing {quote_id}"
        quote_text = str(quotes_by_id[quote_id].get("text") or "").strip()
        assert len(quote_text) >= 40, f"{quote_id} too short"
        low = quote_text.lower()
        for fragment in VO_EXCLUDE_FRAGMENTS:
            assert fragment not in low, f"{quote_id} overlaps VO exclude fragment"
        # First 60 chars of candidate should not already appear as a VO blockquote.
        snippet = re.sub(r"\s+", " ", low)[:60]
        assert snippet not in re.sub(r"\s+", " ", script_text), (
            f"{quote_id} text already present in genius_wasted_10min.md"
        )
