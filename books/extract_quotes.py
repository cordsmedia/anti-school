#!/usr/bin/env python3
"""
Extract anti-school quotes from PDFs → JSONL, YouTube segment groupings, and Markdown.

Requires: OPENAI_API_KEY (except --parse-only, --migrate-schema, --reclean-parsed,
--add-surrounding). Loaded from, in merge order:
  - <project>/.env then books/.env (later file wins for duplicate keys)
  - variables already set in the shell are never overwritten

Modes:
  - Default: strict extraction pass; use --with-recall to add broad recall pass in one run.
  - --recall-only: broad recall only (separate progress: recall_extracted_books / recall_book_chunk).
  - --migrate-schema: add extraction_pass + confidence to existing JSONL (no API).
  - --score-existing: LLM intent_fit + confidence for rows missing intent_fit.
  - --normalize-themes / --restore-themes: canonical theme labels, reversible (no API).
  - --import-manual FILE [--segment TITLE]: append hand-curated rows from books/manual/ (no API).
  - --reclean-parsed: fix hyphen/soft-hyphen wrap artifacts in books/parsed/; OCR thin scans.
  - --add-surrounding: add sentence_before / sentence_after on each JSONL row from source text.
  - --fix-quotes: realign paraphrased rows to verbatim source spans + surrounding sentences.

Optional: pip install pdfplumber (auto-installed if missing). OCR fallback needs tesseract CLI.
"""

from __future__ import annotations

import argparse
import json
import os
import re
import subprocess
import sys
import textwrap
import time
from pathlib import Path
from shutil import which as shutil_which
from typing import Any

# -----------------------------------------------------------------------------
# Paths
# -----------------------------------------------------------------------------
SCRIPT_DIR = Path(__file__).resolve().parent
PROJECT_ROOT = SCRIPT_DIR.parent
PDF_DIR = SCRIPT_DIR / "pdfs"
PARSED_DIR = SCRIPT_DIR / "parsed"
QUOTES_DIR = SCRIPT_DIR / "quotes"
JSONL_PATH = QUOTES_DIR / "anti_school_quotes.jsonl"
SEGMENTS_PATH = QUOTES_DIR / "youtube_segments.json"
MD_PATH = QUOTES_DIR / "anti_school_quotes.md"
PROGRESS_PATH = QUOTES_DIR / "progress.json"
THEME_MAP_PATH = QUOTES_DIR / "theme_mapping.json"
TEXTS_DIR = SCRIPT_DIR / "texts"


def _parse_env_file(path: Path) -> dict[str, str]:
    """Parse KEY=VALUE lines (optional quotes, # comments, export prefix)."""
    if not path.is_file():
        return {}
    out: dict[str, str] = {}
    try:
        raw = path.read_text(encoding="utf-8")
    except OSError:
        return {}
    for line in raw.splitlines():
        s = line.strip()
        if not s or s.startswith("#"):
            continue
        if s.startswith("export "):
            s = s[7:].strip()
        if "=" not in s:
            continue
        key, _, val = s.partition("=")
        key = key.strip()
        val = val.strip()
        if not key:
            continue
        if len(val) >= 2 and val[0] == val[-1] and val[0] in "\"'":
            val = val[1:-1]
        out[key] = val
    return out


def load_env_from_dotenv() -> None:
    """Apply .env files without overriding existing OS environment variables."""
    root_vars = _parse_env_file(PROJECT_ROOT / ".env")
    books_vars = _parse_env_file(SCRIPT_DIR / ".env")
    merged = {**root_vars, **books_vars}
    for key, value in merged.items():
        if key not in os.environ:
            os.environ[key] = value


# DESCHOOLING_ivan_illich.pdf is a duplicate of Illich_Ivan_Deschooling_Society.pdf — use Illich file only.
BOOKS: dict[str, dict[str, str]] = {
    "stop-stealing-dreams6print.pdf": {
        "author": "Seth Godin",
        "source": "Stop Stealing Dreams",
    },
    "how-children-fail-john-holt.pdf": {
        "author": "John Holt",
        "source": "How Children Fail",
    },
    "school-is-bad-for-children-by-j-holt_engl1301.pdf": {
        "author": "John Holt",
        "source": "School Is Bad for Children",
    },
    "TeachYourOwnHolt.pdf": {
        "author": "John Holt",
        "source": "Teach Your Own",
    },
    "insteadofeducation.pdf": {
        "author": "John Holt",
        "source": "Instead of Education",
    },
    "A LIFE WORTH LIVING - JOHN HOLT.pdf": {
        "author": "John Holt",
        "source": "A Life Worth Living",
    },
    "Illich_Ivan_Deschooling_Society.pdf": {
        "author": "Ivan Illich",
        "source": "Deschooling Society",
    },
    "2015.138838.Summerhill-A-Radical-Approach-To-Education_text.pdf": {
        "author": "A.S. Neill",
        "source": "Summerhill",
    },
    "a_s_neill--freedom--not-license_1.pdf": {
        "author": "A.S. Neill",
        "source": "Freedom Not License",
    },
    "peter-gray-free-to-learn.pdf": {
        "author": "Peter Gray",
        "source": "Free to Learn",
    },
    "Paulo Freire, Myra Bergman Ramos, Donaldo Macedo - Pedagogy of the Oppressed, 30th Anniversary Edition (2000, Bloomsbury Academic).pdf": {
        "author": "Paulo Freire",
        "source": "Pedagogy of the Oppressed",
    },
    "John Taylor Gatto - The Underground History of American Education Book.pdf": {
        "author": "John Taylor Gatto",
        "source": "The Underground History of American Education",
    },
    "John Taylor Gatto-Dumbing Us Down_ The Hidden Curriculum of Compulsory Schooling (2002).pdf": {
        "author": "John Taylor Gatto",
        "source": "Dumbing Us Down",
    },
    "EDUCATION-Weapons-of-Mass-Instruction.pdf": {
        "author": "John Taylor Gatto",
        "source": "Weapons of Mass Instruction",
    },
    "against-schools-the-tyranny-of-compulsory-schooling-reading-version.pdf": {
        "author": "John Taylor Gatto",
        "source": "Against School",
    },
    "savage-inequalities-jonathan-kozol.pdf": {
        "author": "Jonathan Kozol",
        "source": "Savage Inequalities",
    },
    "Everet_Reimer_school_is_dead.pdf": {
        "author": "Everett Reimer",
        "source": "School Is Dead",
    },
    "George Dennison  The Lives of Children.pdf": {
        "author": "George Dennison",
        "source": "The Lives of Children",
    },
    "Herbert Kohl  36 Children.pdf": {
        "author": "Herbert Kohl",
        "source": "36 Children",
    },
    "Paul Goodman  Compulsory Mis-Education.pdf": {
        "author": "Paul Goodman",
        "source": "Compulsory Mis-Education",
    },
    # Plain-text source (no PDF): "text_path" is read directly instead of books/pdfs/ + pdfplumber.
    # The file lives in books/texts/, which is git-ignored (copyrighted text, local copy only); if it is missing the run warns and skips it.
    # Quotes from this book were extracted by hand (see books/manual/), so progress.json marks it done.
    "How-Europe-Underdeveloped-Africa-by-Recorded-Books-Inc.Rodney-Walter-z-lib.org_.txt": {
        "author": "Walter Rodney",
        "source": "How Europe Underdeveloped Africa",
        "text_path": str(
            TEXTS_DIR
            / "How-Europe-Underdeveloped-Africa-by-Recorded-Books-Inc.Rodney-Walter-z-lib.org_.txt"
        ),
    },
    # Public-domain / open-text pack (M2): Project Gutenberg / Wikisource / IA PD scans under books/texts/.
    "russell_education_and_the_good_life.txt": {
        "author": "Bertrand Russell",
        "source": "Education and the Good Life",
        "text_path": str(TEXTS_DIR / "russell_education_and_the_good_life.txt"),
    },
    "whitehead_organisation_of_thought.txt": {
        "author": "Alfred North Whitehead",
        "source": "The Organisation of Thought (incl. The Aims of Education)",
        "text_path": str(TEXTS_DIR / "whitehead_organisation_of_thought.txt"),
    },
    "tolstoy_popular_education.txt": {
        "author": "Leo Tolstoy",
        "source": "On Popular Education (Wiener)",
        "text_path": str(TEXTS_DIR / "tolstoy_popular_education.txt"),
    },
    "tagore_education_essays.txt": {
        "author": "Rabindranath Tagore",
        "source": "My School; The Parrot's Training",
        "text_path": str(TEXTS_DIR / "tagore_education_essays.txt"),
    },
    "rousseau_emile_books_i_ii.txt": {
        "author": "Jean-Jacques Rousseau",
        "source": "Emile (Books I–II)",
        "text_path": str(TEXTS_DIR / "rousseau_emile_books_i_ii.txt"),
    },
}

CHUNK_WORDS = 4000
MODEL = "gpt-4o-mini"
RECALL_MAX_PER_CHUNK_DEFAULT = 10


def ensure_pdfplumber() -> None:
    try:
        import pdfplumber  # noqa: F401
    except ImportError:
        print("Installing pdfplumber…", file=sys.stderr)
        # No --user: Conda/v-env Python often omits user site-packages from sys.path,
        # which makes "Successfully installed" but import still fail.
        subprocess.check_call(
            [sys.executable, "-m", "pip", "install", "pdfplumber"],
            stdout=sys.stderr,
        )


def ensure_openai() -> None:
    try:
        import openai  # noqa: F401
    except ImportError:
        print("Installing openai…", file=sys.stderr)
        subprocess.check_call(
            [sys.executable, "-m", "pip", "install", "openai"],
            stdout=sys.stderr,
        )


MIN_PARSED_CHARS = 100

# Do not glue compound/list hyphens like "middle- and upper" or "knowledge- and skill".
_MIDLINE_HYPHEN_KEEP_RIGHT = frozenset(
    {
        "and",
        "or",
        "the",
        "a",
        "an",
        "to",
        "of",
        "in",
        "on",
        "for",
        "with",
        "as",
        "by",
        "at",
        "from",
        "into",
        "than",
        "but",
        "nor",
    }
)


def _join_midline_wrap_hyphen(match: re.Match[str]) -> str:
    left = match.group(1)
    right_word = match.group(2)
    if right_word.casefold() in _MIDLINE_HYPHEN_KEEP_RIGHT:
        return match.group(0)
    return f"{left}{right_word}"


def _split_glued_token(token: str) -> str:
    """Split overlong glued tokens (e.g. functionofthechild) via wordninja when available."""
    if len(token) < 18 or not token.isalpha():
        return token
    try:
        import wordninja
    except ImportError:
        return token
    parts = wordninja.split(token.casefold())
    if len(parts) <= 1:
        return token
    # Preserve simple capitalization: first letter of original if it was titled.
    if token[:1].isupper() and token[1:].islower():
        return " ".join(parts).capitalize()
    if token.isupper():
        return " ".join(parts).upper()
    return " ".join(parts)


def clean_extracted_text(text: str) -> str:
    """
    Fix common pdfplumber / OCR line-break artifacts in extracted book text.

    - Drop soft hyphens
    - Rejoin words split across lines with a trailing hyphen (PDF wrap)
    - Rejoin accidental mid-line hyphen+space breaks (e.g. "induc- tions")
    - Split remaining overlong glued words when wordninja is installed
    - Normalize newline runs
    """
    cleaned = text.replace("\u00ad", "")
    cleaned = cleaned.replace("\r\n", "\n").replace("\r", "\n")
    # Soft line-wrap hyphenation: "funda-\nmental" → "fundamental"
    cleaned = re.sub(r"([A-Za-z])-\n\s*([A-Za-z])", r"\1\2", cleaned)
    # Same break already flattened to spaces: "induc- tions" → "inductions"
    # Keep real compounds: "middle- and upper", "knowledge- and skill"
    cleaned = re.sub(
        r"([A-Za-z])-\s+([A-Za-z]+)",
        _join_midline_wrap_hyphen,
        cleaned,
    )
    cleaned = re.sub(
        r"[A-Za-z]{18,}",
        lambda match: _split_glued_token(match.group(0)),
        cleaned,
    )
    cleaned = re.sub(r"\n{3,}", "\n\n", cleaned)
    return cleaned.strip() + ("\n" if cleaned.strip() else "")


def ocr_pdf_with_tesseract(pdf_path: Path, *, dpi: int = 200) -> str:
    """Rasterize PDF pages and OCR with the system tesseract CLI (image-only PDFs)."""
    import tempfile

    import fitz

    if not shutil_which("tesseract"):
        raise RuntimeError(
            "tesseract CLI not found on PATH; install tesseract to OCR image-only PDFs"
        )

    document = fitz.open(pdf_path)
    page_texts: list[str] = []
    try:
        for page_index in range(document.page_count):
            page = document[page_index]
            pixmap = page.get_pixmap(dpi=dpi)
            with tempfile.NamedTemporaryFile(suffix=".png", delete=True) as tmp_png:
                pixmap.save(tmp_png.name)
                result = subprocess.run(
                    ["tesseract", tmp_png.name, "stdout", "-l", "eng", "--psm", "3"],
                    capture_output=True,
                    check=False,
                )
            if result.returncode != 0:
                err = (result.stderr or b"").decode("utf-8", errors="replace")[:400]
                raise RuntimeError(
                    f"tesseract failed on {pdf_path.name} page {page_index + 1}: {err}"
                )
            page_texts.append(result.stdout.decode("utf-8", errors="replace"))
    finally:
        document.close()
    return clean_extracted_text("\n\n".join(page_texts))


def extract_pdf_text(pdf_path: Path, out_txt: Path) -> str:
    import pdfplumber

    parts: list[str] = []
    with pdfplumber.open(pdf_path) as pdf:
        for page in pdf.pages:
            # Tight x_tolerance keeps inter-word spaces (default often glues words
            # on dense scans like Summerhill).
            page_text = (
                page.extract_text(x_tolerance=1, y_tolerance=3) or ""
            )
            parts.append(page_text)
    text = clean_extracted_text("\n\n".join(parts))
    if len(text.strip()) < MIN_PARSED_CHARS:
        print(
            f"  pdfplumber empty/thin for {pdf_path.name}; trying tesseract OCR…",
            file=sys.stderr,
        )
        text = ocr_pdf_with_tesseract(pdf_path)
    out_txt.parent.mkdir(parents=True, exist_ok=True)
    out_txt.write_text(text, encoding="utf-8")
    return text


def book_source_path(name: str) -> Path:
    """Where a BOOKS entry's source lives: its text_path if set, else books/pdfs/<name>."""
    tp = BOOKS.get(name, {}).get("text_path")
    return Path(tp) if tp else PDF_DIR / name


def load_or_parse_book(pdf_name: str) -> str:
    tp = BOOKS.get(pdf_name, {}).get("text_path")
    if tp:
        return clean_extracted_text(Path(tp).read_text(encoding="utf-8"))
    stem = Path(pdf_name).stem
    txt_path = PARSED_DIR / f"{stem}.txt"
    if txt_path.exists():
        existing = txt_path.read_text(encoding="utf-8")
        if len(existing.strip()) >= MIN_PARSED_CHARS:
            return clean_extracted_text(existing)
        print(
            f"Parsed file too thin ({len(existing.strip())} chars): {txt_path.name}; re-extracting",
            file=sys.stderr,
        )
    pdf_path = PDF_DIR / pdf_name
    if not pdf_path.exists():
        raise FileNotFoundError(f"Missing PDF: {pdf_path}")
    print(f"Parsing PDF → {txt_path.name}", file=sys.stderr)
    return extract_pdf_text(pdf_path, txt_path)


def reclean_parsed_texts(*, force_reparse_from_pdf: bool = True) -> dict[str, Any]:
    """
    Rewrite books/parsed/*.txt with hyphen/soft-hyphen cleanup.

    When the PDF exists, re-extract from it (so prior bad cleans cannot stick).
    Image-only / thin PDFs fall back to tesseract OCR inside extract_pdf_text.
    """
    ensure_pdfplumber()
    PARSED_DIR.mkdir(parents=True, exist_ok=True)
    stats: dict[str, Any] = {
        "cleaned": 0,
        "reparsed": 0,
        "eol_hyphens_removed": 0,
        "errors": [],
    }
    # Prefer BOOKS order, then any leftover parsed stems.
    stems_done: set[str] = set()
    targets: list[tuple[str, Path | None]] = []
    for book_key, meta in BOOKS.items():
        if meta.get("text_path"):
            continue
        stem = Path(book_key).stem
        stems_done.add(stem)
        pdf_path = PDF_DIR / book_key
        targets.append((stem, pdf_path if pdf_path.exists() else None))
    for leftover in sorted(PARSED_DIR.glob("*.txt")):
        if leftover.stem in stems_done:
            continue
        pdf_guess = PDF_DIR / f"{leftover.stem}.pdf"
        targets.append(
            (leftover.stem, pdf_guess if pdf_guess.exists() else None)
        )

    for stem, pdf_path in targets:
        out_path = PARSED_DIR / f"{stem}.txt"
        try:
            raw = out_path.read_text(encoding="utf-8") if out_path.exists() else ""
            before_breaks = len(re.findall(r"[A-Za-z]-\n\s*[A-Za-z]", raw))
            before_soft = raw.count("\u00ad")
            if force_reparse_from_pdf and pdf_path is not None:
                print(f"Re-parse from PDF: {stem}", file=sys.stderr)
                extract_pdf_text(pdf_path, out_path)
                stats["reparsed"] += 1
            else:
                cleaned = clean_extracted_text(raw)
                out_path.write_text(cleaned, encoding="utf-8")
                stats["cleaned"] += 1
            stats["eol_hyphens_removed"] += before_breaks + before_soft
            after = out_path.read_text(encoding="utf-8")
            after_breaks = len(re.findall(r"[A-Za-z]-\n\s*[A-Za-z]", after))
            print(
                f"Cleaned {stem}: wrap hyphens {before_breaks}→{after_breaks}, "
                f"soft hyphens removed≈{before_soft}, chars={len(after)}",
                file=sys.stderr,
            )
        except Exception as exc:
            message = f"{stem}: {exc}"
            stats["errors"].append(message)
            print(f"ERROR cleaning {message}", file=sys.stderr)
    return stats


_SENTENCE_SPLIT_RE = re.compile(r"(?<=[.!?])\s+(?=[\"'“‘A-Z0-9])")


def split_into_sentences(text: str) -> list[str]:
    """Split prose into rough sentence units for before/after context."""
    collapsed = re.sub(r"\s+", " ", text).strip()
    if not collapsed:
        return []
    parts = _SENTENCE_SPLIT_RE.split(collapsed)
    return [part.strip() for part in parts if part.strip()]


_PUNCT_UNIFY = str.maketrans(
    {
        "\u2018": "'",
        "\u2019": "'",
        "\u201c": '"',
        "\u201d": '"',
        "\u2013": "-",
        "\u2014": "-",
        "\u00a0": " ",
    }
)


def _unify_punctuation(text: str) -> str:
    return text.translate(_PUNCT_UNIFY)


def _normalize_for_match(text: str) -> str:
    cleaned = _unify_punctuation(clean_extracted_text(text))
    return re.sub(r"\s+", " ", cleaned).strip()


def _flatten_with_origin_map(text: str) -> tuple[str, list[int]]:
    """Collapse whitespace to single spaces; map each flat index → original index."""
    flat_chars: list[str] = []
    origin: list[int] = []
    previous_was_space = False
    for index, char in enumerate(text):
        if char.isspace():
            if flat_chars and not previous_was_space:
                flat_chars.append(" ")
                origin.append(index)
                previous_was_space = True
            continue
        previous_was_space = False
        flat_chars.append(char)
        origin.append(index)
    # Trim leading/trailing space that collapse may leave.
    flat = "".join(flat_chars)
    start_trim = 0
    end_trim = len(flat)
    while start_trim < end_trim and flat[start_trim].isspace():
        start_trim += 1
    while end_trim > start_trim and flat[end_trim - 1].isspace():
        end_trim -= 1
    return flat[start_trim:end_trim], origin[start_trim:end_trim]


def find_quote_span(
    source_text: str, quote_text: str
) -> tuple[int, int, str] | None:
    """
    Locate quote_text inside source_text (already cleaned preferred).

    Matching is case-insensitive, punctuation-unified, and whitespace-flexible.
    Returns (start, end, matched_source_span) in cleaned source_text, or None.
    """
    if not source_text or not quote_text:
        return None
    needle = _normalize_for_match(quote_text)
    if len(needle) < 20:
        return None

    cleaned_source = clean_extracted_text(source_text)
    unified_source = _unify_punctuation(cleaned_source)
    flat, origin = _flatten_with_origin_map(unified_source)
    if not flat or not origin:
        return None

    start_flat = flat.casefold().find(needle.casefold())
    match_len = len(needle)
    if start_flat < 0:
        probe = needle.casefold()[:120]
        start_flat = flat.casefold().find(probe)
        if start_flat < 0:
            return None
        match_len = min(len(needle), len(flat) - start_flat)

    end_flat = start_flat + match_len
    if end_flat > len(origin):
        return None
    start_orig = origin[start_flat]
    # end is exclusive: last matched char's origin + 1
    end_orig = origin[end_flat - 1] + 1
    matched = cleaned_source[start_orig:end_orig]
    if not matched.strip():
        return None
    return start_orig, end_orig, matched


def surrounding_sentences(
    source_text: str, quote_text: str
) -> tuple[str | None, str | None, str | None]:
    """
    Return (sentence_before, sentence_after, repaired_quote_span).

    repaired_quote_span is the verbatim span from cleaned source when found
    (fixes leftover wrap hyphens in the quote row).
    """
    cleaned_source = clean_extracted_text(source_text)
    span = find_quote_span(cleaned_source, quote_text)
    if span is None:
        return None, None, None
    start, end, matched = span
    before_blob = cleaned_source[:start]
    after_blob = cleaned_source[end:]
    before_sentences = split_into_sentences(before_blob)
    after_sentences = split_into_sentences(after_blob)
    sentence_before = before_sentences[-1] if before_sentences else None
    sentence_after = after_sentences[0] if after_sentences else None
    return sentence_before, sentence_after, matched


def build_source_corpus() -> dict[tuple[str, str], str]:
    """Map (author, source) → full cleaned book text for context lookup."""
    corpus: dict[tuple[str, str], str] = {}
    for book_key, meta in BOOKS.items():
        author = meta["author"]
        source = meta["source"]
        key = (author, source)
        try:
            if meta.get("text_path"):
                path = Path(meta["text_path"])
                if not path.exists():
                    continue
                corpus[key] = clean_extracted_text(path.read_text(encoding="utf-8"))
            else:
                stem = Path(book_key).stem
                parsed_path = PARSED_DIR / f"{stem}.txt"
                if parsed_path.exists() and len(parsed_path.read_text(encoding="utf-8").strip()) >= MIN_PARSED_CHARS:
                    corpus[key] = clean_extracted_text(
                        parsed_path.read_text(encoding="utf-8")
                    )
                elif book_source_path(book_key).exists():
                    corpus[key] = load_or_parse_book(book_key)
        except Exception as exc:
            print(f"WARNING: skip corpus {author!r}/{source!r}: {exc}", file=sys.stderr)
    return corpus


def _ellipsis_stripped(text: str) -> str:
    stripped = re.sub(r"\.{3}|…", " ", text)
    return re.sub(r"\s+", " ", stripped).strip()


def realign_quote_to_source(
    source_text: str,
    quote_text: str,
    *,
    min_coverage: float = 0.72,
) -> tuple[str, float] | None:
    """
    Find the best verbatim span in source for a (possibly paraphrased) quote.

    Returns (verbatim_span, coverage) or None if below min_coverage.
    """
    from difflib import SequenceMatcher

    cleaned_source = clean_extracted_text(source_text)
    exact = find_quote_span(cleaned_source, quote_text)
    if exact is not None:
        return exact[2], 1.0

    needle = _ellipsis_stripped(_normalize_for_match(quote_text))
    if len(needle) < 20:
        return None
    exact_stripped = find_quote_span(cleaned_source, needle)
    if exact_stripped is not None:
        return exact_stripped[2], 1.0

    unified = _unify_punctuation(cleaned_source)
    flat, origin = _flatten_with_origin_map(unified)
    if not flat or not origin:
        return None

    words = needle.split()
    seed = -1
    for size in (10, 8, 6, 5, 4):
        if len(words) < size:
            continue
        for offset in range(0, min(8, len(words) - size + 1)):
            probe = " ".join(words[offset : offset + size])
            if len(probe) < 16:
                continue
            index = flat.casefold().find(probe.casefold())
            if index >= 0:
                seed = index
                break
        if seed >= 0:
            break
    if seed < 0:
        return None

    needle_len = len(needle)
    best_score = 0.0
    best_flat_start = -1
    best_flat_end = -1
    for scale in (0.9, 1.0, 1.15, 1.35, 1.6):
        window = int(needle_len * scale) + 40
        for start_shift in (0, -20, -40, 20, needle_len // 6):
            window_start = max(0, seed + start_shift - 10)
            window_end = min(len(flat), window_start + window)
            candidate = flat[window_start:window_end]
            if len(candidate) < 20:
                continue
            matcher = SequenceMatcher(
                None,
                needle.casefold(),
                candidate.casefold(),
                autojunk=False,
            )
            blocks = [block for block in matcher.get_matching_blocks() if block.size >= 6]
            if not blocks:
                continue
            cover_start = min(block.b for block in blocks)
            cover_end = max(block.b + block.size for block in blocks)
            covered = sum(block.size for block in blocks)
            coverage = covered / max(len(needle), 1)
            ratio = matcher.ratio()
            score = max(coverage, ratio * 0.92)
            if score > best_score:
                best_score = score
                best_flat_start = window_start + cover_start
                best_flat_end = window_start + cover_end

    if best_score < min_coverage or best_flat_start < 0:
        return None
    if best_flat_end > len(origin):
        return None
    start_orig = origin[best_flat_start]
    end_orig = origin[best_flat_end - 1] + 1
    span = cleaned_source[start_orig:end_orig].strip()
    if len(span) < 20:
        return None
    return span, best_score


def expand_span_to_sentences(source_text: str, span_text: str) -> str:
    """If span is a fragment, expand to full sentence(s) containing it when short."""
    cleaned = clean_extracted_text(source_text)
    located = find_quote_span(cleaned, span_text)
    if located is None:
        return span_text
    start, end, matched = located
    # Already sentence-like.
    if matched[:1].isupper() and matched.rstrip().endswith((".", "!", "?")):
        return matched.strip()
    before = cleaned[:start]
    after = cleaned[end:]
    # Walk back to previous sentence end.
    sentence_start = start
    for index in range(len(before) - 1, -1, -1):
        if before[index] in ".!?" and index + 1 < len(before) and before[index + 1].isspace():
            sentence_start = index + 1
            break
        if index == 0:
            sentence_start = 0
    sentence_end = end
    for index, char in enumerate(after):
        if char in ".!?" :
            sentence_end = end + index + 1
            break
    expanded = cleaned[sentence_start:sentence_end].strip()
    # Don't explode into huge multi-paragraph dumps.
    if len(expanded) > max(400, len(matched) * 3):
        return matched.strip()
    return expanded or matched.strip()


def enrich_surrounding_sentences(
    *,
    repair_quote_text: bool = True,
    realign_paraphrases: bool = False,
    min_realign_coverage: float = 0.72,
) -> dict[str, int]:
    """
    Add sentence_before / sentence_after to every JSONL row when the quote
    can be located in its source book text.

    When realign_paraphrases is True, replace near-miss quote text with the
    verbatim source span (keeps quotes honest to the book).
    """
    if not JSONL_PATH.exists():
        print(f"No quotes file: {JSONL_PATH}", file=sys.stderr)
        return {"rows": 0, "matched": 0, "repaired": 0, "realigned": 0}
    corpus = build_source_corpus()
    rows: list[dict[str, Any]] = []
    matched = 0
    repaired = 0
    realigned = 0
    for line in JSONL_PATH.read_text(encoding="utf-8").splitlines():
        stripped = line.strip()
        if not stripped:
            continue
        try:
            row = json.loads(stripped)
        except json.JSONDecodeError:
            continue
        if not isinstance(row, dict):
            continue
        author = str(row.get("author") or "")
        source = str(row.get("source") or "")
        quote_text = str(row.get("text") or "")
        original_quote_text = quote_text
        book_text = corpus.get((author, source))
        sentence_before: str | None = None
        sentence_after: str | None = None
        if repair_quote_text and re.search(r"[A-Za-z]-\s+[a-z]", quote_text):
            repaired_text = clean_extracted_text(quote_text).rstrip("\n")
            if repaired_text != quote_text:
                row["text"] = repaired_text
                quote_text = repaired_text
                repaired += 1
        if book_text:
            sentence_before, sentence_after, matched_span = surrounding_sentences(
                book_text, quote_text
            )
            if matched_span is None and realign_paraphrases:
                aligned = realign_quote_to_source(
                    book_text,
                    quote_text,
                    min_coverage=min_realign_coverage,
                )
                if aligned is not None:
                    new_text, _coverage = aligned
                    new_text = expand_span_to_sentences(book_text, new_text)
                    if new_text and new_text != quote_text:
                        row["text"] = new_text
                        quote_text = new_text
                        realigned += 1
                        # If narration was a copy of the old quote, keep them in sync.
                        if (row.get("narration") or "").strip() == original_quote_text.strip():
                            row["narration"] = new_text
                    sentence_before, sentence_after, matched_span = surrounding_sentences(
                        book_text, quote_text
                    )
            if matched_span is not None:
                matched += 1
                # Prefer verbatim source casing/spacing when exact-located.
                if (
                    repair_quote_text
                    and matched_span.strip()
                    and _normalize_for_match(matched_span)
                    == _normalize_for_match(quote_text)
                    and matched_span.strip() != quote_text.strip()
                ):
                    row["text"] = matched_span.strip()
                    repaired += 1
        row["sentence_before"] = sentence_before
        row["sentence_after"] = sentence_after
        rows.append(row)

    tmp = JSONL_PATH.with_suffix(".jsonl.tmp")
    tmp.write_text(
        "\n".join(json.dumps(row, ensure_ascii=False) for row in rows)
        + ("\n" if rows else ""),
        encoding="utf-8",
    )
    tmp.replace(JSONL_PATH)
    print(
        f"Surrounding sentences: {matched}/{len(rows)} matched; "
        f"{repaired} wrap/spacing repairs; {realigned} realigned to source → {JSONL_PATH}",
        file=sys.stderr,
    )
    return {
        "rows": len(rows),
        "matched": matched,
        "repaired": repaired,
        "realigned": realigned,
    }


def chunk_by_words(text: str, max_words: int) -> list[str]:
    words = text.split()
    chunks: list[str] = []
    i = 0
    while i < len(words):
        chunk = words[i : i + max_words]
        chunks.append(" ".join(chunk))
        i += max_words
    return chunks if chunks else [""]


def load_progress() -> dict[str, Any]:
    if not PROGRESS_PATH.exists():
        return {
            "extracted_books": [],
            "book_chunk": {},
            "recall_extracted_books": [],
            "recall_book_chunk": {},
        }
    data = json.loads(PROGRESS_PATH.read_text(encoding="utf-8"))
    data.setdefault("extracted_books", [])
    data.setdefault("book_chunk", {})
    data.setdefault("recall_extracted_books", [])
    data.setdefault("recall_book_chunk", {})
    return data


def save_progress(data: dict[str, Any]) -> None:
    QUOTES_DIR.mkdir(parents=True, exist_ok=True)
    PROGRESS_PATH.write_text(json.dumps(data, indent=2), encoding="utf-8")


def get_openai_client():
    ensure_openai()
    from openai import OpenAI

    key = os.environ.get("OPENAI_API_KEY", "").strip()
    if not key:
        print(
            "ERROR: Set OPENAI_API_KEY (e.g. in .env at project root or in books/.env).",
            file=sys.stderr,
        )
        sys.exit(1)
    return OpenAI()


def call_chat_json(client, system: str, user: str, max_tokens: int = 8192) -> Any:
    """Return parsed JSON object from model (json_object mode)."""
    resp = client.chat.completions.create(
        model=MODEL,
        messages=[
            {"role": "system", "content": system},
            {"role": "user", "content": user},
        ],
        response_format={"type": "json_object"},
        temperature=0.2,
        max_tokens=max_tokens,
    )
    content = resp.choices[0].message.content or "{}"
    return json.loads(content)


def call_chat_json_extraction(
    client,
    system: str,
    user: str,
    *,
    max_tokens: int = 8192,
    max_attempts: int = 5,
) -> dict[str, Any]:
    """
    Like call_chat_json, but retries on truncated/malformed JSON (common with long quotes).
    """
    last_err: Exception | None = None
    tokens = max_tokens
    for attempt in range(max_attempts):
        try:
            resp = client.chat.completions.create(
                model=MODEL,
                messages=[
                    {"role": "system", "content": system},
                    {"role": "user", "content": user},
                ],
                response_format={"type": "json_object"},
                temperature=0.2,
                max_tokens=tokens,
            )
            choice = resp.choices[0]
            content = choice.message.content or "{}"
            if getattr(choice, "finish_reason", None) == "length":
                raise ValueError("response truncated (finish_reason=length)")
            out = json.loads(content)
            if not isinstance(out, dict):
                raise ValueError("expected JSON object")
            return out
        except (json.JSONDecodeError, ValueError, TypeError) as e:
            last_err = e
            tokens = min(tokens + 4096, 16384)
            time.sleep(1.5 * (attempt + 1))
    assert last_err is not None
    raise last_err


# Strict pass: high-precision clips for anti-school narration (see INTENT_AND_VALUES.md — no pro-school softening).
EXTRACTION_SYSTEM = """You are a careful literary extractor for spoken YouTube narration about critiques of compulsory schooling.

Non-negotiable:
- Extract ONLY verbatim sentences or short passages from the SOURCE TEXT. Do not invent, summarize as if it were a quote, or paraphrase the "text" field.
- Remove footnote markers, page numbers, and citation clutter from "text" when present in the source.
- Return strictly valid JSON. In "text" and "narration", escape any " as \\" and use \\n for line breaks. If the chunk is huge, return fewer quotes rather than risk truncation.
- Reject passages that praise compulsory schooling as necessary, or that add "balanced" caveats meant to rehabilitate school — this project uses only critique-aligned material.

Themes to prefer (still anti-school / institutional critique): schooling vs learning; coercion vs freedom; control, surveillance, compliance; testing, grades, authority; curiosity and creativity crushed; childhood and time stolen; inequality, class, race and school; work-like or carceral structure; sleep, stress, health; superficial test-prep "learning".

Output fields per quote:
- "type": "quote" (1–2 sentences) or "passage" (2–5 sentences, high impact).
- "length": "short" or "medium".
- "tone": exactly one of: provocative, reflective, critical.
- "themes": 1–4 short snake_case labels.
- "narration": voiceover version — same meaning, smoother rhythm; rephrase ONLY here, not in "text".
- Skip boring filler, dense jargon, or lines that need heavy context unless they sharply serve the themes above.
- If nothing qualifies, return {"quotes": []}.

Output JSON only: {"quotes": [ { "type", "text", "themes", "tone", "length", "narration" }, ... ]}"""


# Broad recall: more candidates per chunk, scored; still must be usable for anti-school VO — not generic book summary.
EXTRACTION_RECALL_SYSTEM = """You are extracting EXTRA candidate lines for anti-school YouTube narration (broad recall pass).

Non-negotiable:
- Verbatim "text" only from SOURCE TEXT — no invention or paraphrase in "text".
- Valid JSON only; escape quotes in strings as \\" and newlines as \\n.
- Reject: praise for compulsory schooling, "school is necessary," both-sides apologia, or language that softens the critique of forced schooling.
- Include passages that could support themes such as: childhood, inequality, work, class, race, health, stress, sleep, surveillance, compliance, freedom, self_education, institutional_waste, test_culture, boredom, fear, labeling — ONLY when they can serve anti-school narration.

This pass allows slightly weaker "standalone" lines if you mark lower "confidence".

Per quote you MUST output:
- "type", "text", "themes", "tone", "length", "narration" (same meaning as strict pass; themes are snake_case labels).
- "confidence": number from 0.0 to 1.0 (how strong for VO + intent fit).
- "recall_rationale": one short phrase (why it might work).

The user message states MAX_QUOTES_FOR_THIS_CHUNK — return at most that many quotes; prefer diversity over redundancy. If nothing qualifies, return {"quotes": []}.

Output JSON only: {"quotes": [ { "type", "text", "themes", "tone", "length", "narration", "confidence", "recall_rationale" }, ... ]}"""


SEGMENTS_SYSTEM_BATCH = """You group quote records into themed segments for a YouTube narration video.

This is ONE BATCH of quotes (more batches exist elsewhere). Use ONLY the ids present in this batch.

Rules:
- Propose 3–8 segments with clear titles, e.g. "School vs Learning", "Control and Obedience", "Death of Curiosity", "Freedom and Self-Education".
- Each segment: include as many relevant quotes from THIS batch as fit (typically 3–15 per segment). A quote may appear in only one segment.
- Order quote_ids within each segment for spoken flow.
- Output JSON only: {"segments": [ {"title": "...", "quote_ids": ["..."] }, ... ]}"""


def merge_segment_maps(
    maps: list[dict[str, list[str]]],
) -> list[dict[str, Any]]:
    """Merge segments by normalized title; preserve first-seen title casing."""
    canonical: dict[str, tuple[str, list[str]]] = {}
    for m in maps:
        for title, ids in m.items():
            key = title.strip().lower()
            if key not in canonical:
                canonical[key] = (title.strip(), [])
            seen = set(canonical[key][1])
            for qid in ids:
                if qid not in seen:
                    canonical[key][1].append(qid)
                    seen.add(qid)
    return [{"title": t, "quote_ids": ids} for t, ids in canonical.values()]


def quote_fingerprint(text: str) -> str:
    """Normalize quote text for deduplication (recall vs existing JSONL)."""
    t = (text or "").lower()
    t = re.sub(r"\s+", " ", t).strip()
    t = re.sub(r"[^\w\s]", "", t)
    return t


def build_fingerprint_set(quotes: list[dict[str, Any]]) -> set[str]:
    out: set[str] = set()
    for q in quotes:
        fp = quote_fingerprint(str(q.get("text", "")))
        if fp:
            out.add(fp)
    return out


# -----------------------------------------------------------------------------
# Theme normalization
# -----------------------------------------------------------------------------
# Every theme label is first put in canonical form (lowercase snake_case: spaces, hyphens and
# apostrophes become "_"), then synonyms are merged via THEME_ALIASES (canonical form → kept label).
# The kept label is the variant the bank already used most. --normalize-themes records each changed
# row's original labels in quotes/theme_mapping.json, and --restore-themes puts them back.
THEME_ALIASES: dict[str, str] = {
    "testing": "test_culture",
    "control": "institutional_control",
    "dropout": "dropout_rates",
    "dropout_rate": "dropout_rates",
    "self_worth": "self_esteem",
    "dependence": "dependency",
    "teachers_role": "teacher_role",
    "education_funding": "funding",
    "playfulness": "play",
    "schooling": "school",
    "compulsory_schooling": "forced_schooling",
    "class_position": "class",
}


def canonical_theme(label: str) -> str:
    t = str(label).strip().lower()
    t = re.sub(r"[’']", "", t)
    t = re.sub(r"[\s\-/]+", "_", t)
    t = re.sub(r"_+", "_", t).strip("_")
    return THEME_ALIASES.get(t, t)


def canonicalize_themes(themes: list[Any]) -> list[str]:
    out: list[str] = []
    for x in themes:
        if not x:
            continue
        c = canonical_theme(str(x))
        if c and c not in out:
            out.append(c)
    return out


def _write_jsonl(rows: list[dict[str, Any]]) -> None:
    tmp = JSONL_PATH.with_suffix(".jsonl.tmp")
    tmp.write_text(
        "".join(json.dumps(r, ensure_ascii=False) + "\n" for r in rows),
        encoding="utf-8",
    )
    tmp.replace(JSONL_PATH)


def _load_theme_map() -> dict[str, Any]:
    if THEME_MAP_PATH.exists():
        return json.loads(THEME_MAP_PATH.read_text(encoding="utf-8"))
    return {}


def normalize_themes_jsonl() -> None:
    """Rewrite JSONL themes to canonical labels; record originals so the change is reversible."""
    rows = load_all_quotes()
    tmap = _load_theme_map()
    originals: dict[str, list[str]] = tmap.get("original_themes", {})
    label_map: dict[str, str] = tmap.get("label_map", {})
    changed = 0
    for r in rows:
        old = list(r.get("themes") or [])
        new = canonicalize_themes(old)
        for x in old:
            c = canonical_theme(str(x))
            if str(x) != c:
                label_map[str(x)] = c
        if new != old:
            # keep the earliest recorded original if normalization is run more than once
            originals.setdefault(str(r.get("id")), old)
            r["themes"] = new
            changed += 1
    tmap = {
        "about": (
            "Theme normalization for anti_school_quotes.jsonl. label_map: original label → "
            "canonical label. original_themes: quote id → themes before normalization "
            "(restore with: python books/extract_quotes.py --restore-themes)."
        ),
        "rules": "lowercase snake_case; then THEME_ALIASES in extract_quotes.py",
        "aliases": THEME_ALIASES,
        "label_map": dict(sorted(label_map.items())),
        "original_themes": originals,
    }
    THEME_MAP_PATH.write_text(json.dumps(tmap, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    _write_jsonl(rows)
    print(
        f"Normalized themes on {changed} rows; mapping in {THEME_MAP_PATH}",
        file=sys.stderr,
    )


def restore_themes_jsonl() -> None:
    """Undo --normalize-themes using original_themes from theme_mapping.json."""
    tmap = _load_theme_map()
    originals = tmap.get("original_themes", {})
    if not originals:
        print("Nothing to restore (no original_themes recorded).", file=sys.stderr)
        return
    rows = load_all_quotes()
    n = 0
    for r in rows:
        qid = str(r.get("id"))
        if qid in originals:
            r["themes"] = originals[qid]
            n += 1
    _write_jsonl(rows)
    tmap["original_themes"] = {}
    THEME_MAP_PATH.write_text(json.dumps(tmap, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"Restored original themes on {n} rows", file=sys.stderr)


def import_manual_jsonl(path: Path, segment_title: str | None = None) -> None:
    """
    Append hand-curated quote records (books/manual/*.jsonl) to the bank. Rows get the next
    free qN ids, canonical themes, and are skipped if their text is already in the bank.
    Optional segment_title appends the new ids to that segment in youtube_segments.json.
    """
    rows = load_all_quotes()
    fp_seen = build_fingerprint_set(rows)
    next_id = 0
    for r in rows:
        qid = str(r.get("id", ""))
        if qid.startswith("q") and qid[1:].isdigit():
            next_id = max(next_id, int(qid[1:]) + 1)
    added: list[str] = []
    skipped = 0
    for line in path.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line:
            continue
        raw = json.loads(line)
        if quote_fingerprint(raw.get("text", "")) in fp_seen:
            skipped += 1
            continue
        entry = normalize_entry(
            raw,
            raw["author"],
            raw["source"],
            f"q{next_id}",
            extraction_pass=raw.get("extraction_pass", "manual"),
        )
        if not entry:
            skipped += 1
            continue
        for k in ("verification", "verification_note", "source_url", "page", "intent_fit"):
            if raw.get(k) is not None:
                entry[k] = raw[k]
        rows.append(entry)
        fp_seen.add(quote_fingerprint(entry["text"]))
        added.append(entry["id"])
        next_id += 1
    _write_jsonl(rows)
    if segment_title and added:
        segs = json.loads(SEGMENTS_PATH.read_text(encoding="utf-8")) if SEGMENTS_PATH.exists() else []
        target = next((s for s in segs if s.get("title") == segment_title), None)
        if target is None:
            target = {"title": segment_title, "quote_ids": []}
            segs.append(target)
        target["quote_ids"].extend(i for i in added if i not in target["quote_ids"])
        SEGMENTS_PATH.write_text(json.dumps(segs, indent=2, ensure_ascii=False), encoding="utf-8")
    print(
        f"Imported {len(added)} rows from {path.name} ({skipped} skipped)"
        + (f": {added[0]}..{added[-1]}" if added else ""),
        file=sys.stderr,
    )


def migrate_schema_jsonl() -> None:
    """Add extraction_pass + confidence to existing rows; no API calls."""
    if not JSONL_PATH.exists():
        print(f"No file to migrate: {JSONL_PATH}", file=sys.stderr)
        return
    out_lines: list[str] = []
    n = 0
    for line in JSONL_PATH.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line:
            continue
        try:
            obj = json.loads(line)
        except json.JSONDecodeError:
            continue
        if "extraction_pass" not in obj:
            obj["extraction_pass"] = "legacy"
        if "confidence" not in obj:
            obj["confidence"] = 1.0
        out_lines.append(json.dumps(obj, ensure_ascii=False))
        n += 1
    tmp = JSONL_PATH.with_suffix(".jsonl.tmp")
    tmp.write_text("\n".join(out_lines) + ("\n" if out_lines else ""), encoding="utf-8")
    tmp.replace(JSONL_PATH)
    print(f"Migrated {n} rows → extraction_pass + confidence in {JSONL_PATH}", file=sys.stderr)


def resolve_book_key(match: str) -> str:
    """Resolve user substring to a key in BOOKS."""
    m = match.strip()
    if m in BOOKS:
        return m
    low = m.lower()
    hits = [k for k in BOOKS if low in k.lower()]
    if len(hits) == 1:
        return hits[0]
    if not hits:
        raise SystemExit(
            f"Unknown book {match!r}. Use a substring of the PDF filename from books/pdfs/."
        )
    raise SystemExit(f"Ambiguous book {match!r}. Matches:\n  " + "\n  ".join(hits))


def reextract_reset_progress(book_key: str, from_chunk_1based: int | None) -> None:
    """
    Drop book from completed list and resume extraction at a 1-based chunk number
    (same numbering as log lines 'Chunk 13'). Default 1 = whole book (may duplicate JSONL rows).
    """
    progress = load_progress()
    done = set(progress.get("extracted_books", []))
    done.discard(book_key)
    progress["extracted_books"] = sorted(done)
    bc = {k: int(v) for k, v in progress.get("book_chunk", {}).items()}
    start_1 = from_chunk_1based if from_chunk_1based is not None else 1
    bc[book_key] = max(0, start_1 - 1)
    progress["book_chunk"] = bc
    save_progress(progress)
    print(
        f"Re-extract scheduled: {book_key} starting at chunk {start_1} (of text chunks).",
        file=sys.stderr,
    )
    if start_1 == 1:
        print(
            "WARNING: Re-running from chunk 1 appends new quotes; remove old lines for this "
            "source from anti_school_quotes.jsonl first if you want to avoid duplicates.",
            file=sys.stderr,
        )


def reextract_recall_reset_progress(book_key: str, from_chunk_1based: int | None) -> None:
    """Drop book from recall completion and set recall resume chunk (1-based chunk index)."""
    progress = load_progress()
    done = set(progress.get("recall_extracted_books", []))
    done.discard(book_key)
    progress["recall_extracted_books"] = sorted(done)
    bc = {k: int(v) for k, v in progress.get("recall_book_chunk", {}).items()}
    start_1 = from_chunk_1based if from_chunk_1based is not None else 1
    bc[book_key] = max(0, start_1 - 1)
    progress["recall_book_chunk"] = bc
    save_progress(progress)
    print(
        f"Recall re-extract scheduled: {book_key} starting at chunk {start_1}.",
        file=sys.stderr,
    )


def normalize_entry(
    raw: dict[str, Any],
    author: str,
    source: str,
    quote_id: str,
    *,
    extraction_pass: str = "strict",
) -> dict[str, Any] | None:
    text = (raw.get("text") or "").strip()
    if len(text) < 20:
        return None
    narration = (raw.get("narration") or "").strip() or text
    t = raw.get("type")
    if t not in ("quote", "passage"):
        t = "quote" if len(text) < 350 else "passage"
    tone = raw.get("tone") or "critical"
    if tone not in ("provocative", "reflective", "critical"):
        tone = "critical"
    length = raw.get("length") or ("short" if t == "quote" else "medium")
    if length not in ("short", "medium"):
        length = "short" if t == "quote" else "medium"
    themes = raw.get("themes")
    if not isinstance(themes, list):
        themes = []
    themes = canonicalize_themes(themes)[:6]

    conf: float | None = None
    raw_conf = raw.get("confidence")
    if isinstance(raw_conf, (int, float)):
        conf = max(0.0, min(1.0, float(raw_conf)))
    if extraction_pass == "strict":
        conf = 1.0
    elif extraction_pass == "manual" and conf is None:
        conf = 1.0
    elif extraction_pass == "recall" and conf is None:
        conf = 0.5

    entry: dict[str, Any] = {
        "id": quote_id,
        "author": author,
        "source": source,
        "type": t,
        "text": text,
        "themes": themes,
        "tone": tone,
        "length": length,
        "narration": narration,
        "extraction_pass": extraction_pass,
        "confidence": conf,
    }
    if extraction_pass == "recall":
        rationale = (raw.get("recall_rationale") or raw.get("rationale") or "").strip()
        if rationale:
            entry["recall_rationale"] = rationale
    return entry


def run_extraction_phase(
    client,
    *,
    only_pdf: str | None = None,
    chunk_end_1based: int | None = None,
) -> None:
    progress = load_progress()
    done: set[str] = set(progress.get("extracted_books", []))
    book_chunk: dict[str, int] = {
        k: int(v) for k, v in progress.get("book_chunk", {}).items()
    }
    QUOTES_DIR.mkdir(parents=True, exist_ok=True)
    PARSED_DIR.mkdir(parents=True, exist_ok=True)

    # Next global id from existing jsonl
    next_id = 0
    if JSONL_PATH.exists():
        for line in JSONL_PATH.read_text(encoding="utf-8").splitlines():
            line = line.strip()
            if not line:
                continue
            try:
                obj = json.loads(line)
                qid = str(obj.get("id", ""))
                if qid.startswith("q") and qid[1:].isdigit():
                    next_id = max(next_id, int(qid[1:]) + 1)
            except json.JSONDecodeError:
                continue

    mode = "a" if JSONL_PATH.exists() else "w"
    with JSONL_PATH.open(mode, encoding="utf-8") as out_f:
        for pdf_name, meta in BOOKS.items():
            if only_pdf is not None and pdf_name != only_pdf:
                continue
            if pdf_name in done:
                print(f"Skip (done): {pdf_name}", file=sys.stderr)
                continue
            author = meta["author"]
            source = meta["source"]
            try:
                full_text = load_or_parse_book(pdf_name)
            except Exception as e:
                print(f"ERROR parsing {pdf_name}: {e}", file=sys.stderr)
                continue
            chunks = chunk_by_words(full_text, CHUNK_WORDS)
            start_ci = book_chunk.get(pdf_name, 0)
            print(
                f"Extracting {pdf_name} ({len(chunks)} chunks, resume @ {start_ci}, "
                f"{len(full_text)} chars)",
                file=sys.stderr,
            )
            broken_out = False
            bounded_early_exit = False
            for ci, chunk in enumerate(chunks):
                if ci < start_ci:
                    continue
                if chunk_end_1based is not None and (ci + 1) > chunk_end_1based:
                    bounded_early_exit = True
                    break
                if not chunk.strip():
                    book_chunk[pdf_name] = ci + 1
                    progress["book_chunk"] = book_chunk
                    save_progress(progress)
                    continue
                user = textwrap.dedent(
                    f"""
                    AUTHOR: {author}
                    SOURCE: {source}
                    PDF_FILE: {pdf_name}

                    SOURCE TEXT (chunk {ci + 1}/{len(chunks)}):
                    ---
                    {chunk[:120000]}
                    ---
                    """
                )
                try:
                    data = call_chat_json_extraction(
                        client,
                        EXTRACTION_SYSTEM,
                        user,
                        max_tokens=8192,
                    )
                except Exception as e:
                    print(
                        f"  Chunk {ci + 1}/{len(chunks)} failed after retries: {e}",
                        file=sys.stderr,
                    )
                    book_chunk[pdf_name] = ci
                    progress["book_chunk"] = book_chunk
                    save_progress(progress)
                    broken_out = True
                    break
                quotes = data.get("quotes")
                if not isinstance(quotes, list):
                    quotes = []
                for raw in quotes:
                    if not isinstance(raw, dict):
                        continue
                    qid = f"q{next_id}"
                    next_id += 1
                    entry = normalize_entry(
                        raw, author, source, qid, extraction_pass="strict"
                    )
                    if entry:
                        out_f.write(json.dumps(entry, ensure_ascii=False) + "\n")
                        out_f.flush()
                book_chunk[pdf_name] = ci + 1
                progress["book_chunk"] = book_chunk
                save_progress(progress)
                time.sleep(0.15)

            if not broken_out and not bounded_early_exit:
                done.add(pdf_name)
                book_chunk.pop(pdf_name, None)
            progress["extracted_books"] = sorted(done)
            progress["book_chunk"] = book_chunk
            save_progress(progress)

    print(f"Wrote {JSONL_PATH}", file=sys.stderr)


def run_recall_phase(
    client,
    *,
    only_pdf: str | None = None,
    chunk_end_1based: int | None = None,
    recall_max_per_chunk: int = RECALL_MAX_PER_CHUNK_DEFAULT,
) -> None:
    """Second pass: broad recall, append-only, deduped by quote_fingerprint."""
    progress = load_progress()
    done: set[str] = set(progress.get("recall_extracted_books", []))
    book_chunk: dict[str, int] = {
        k: int(v) for k, v in progress.get("recall_book_chunk", {}).items()
    }
    QUOTES_DIR.mkdir(parents=True, exist_ok=True)
    PARSED_DIR.mkdir(parents=True, exist_ok=True)

    existing_quotes = load_all_quotes()
    fp_seen = build_fingerprint_set(existing_quotes)

    next_id = 0
    if JSONL_PATH.exists():
        for line in JSONL_PATH.read_text(encoding="utf-8").splitlines():
            line = line.strip()
            if not line:
                continue
            try:
                obj = json.loads(line)
                qid = str(obj.get("id", ""))
                if qid.startswith("q") and qid[1:].isdigit():
                    next_id = max(next_id, int(qid[1:]) + 1)
            except json.JSONDecodeError:
                continue

    mode = "a" if JSONL_PATH.exists() else "w"
    with JSONL_PATH.open(mode, encoding="utf-8") as out_f:
        for pdf_name, meta in BOOKS.items():
            if only_pdf is not None and pdf_name != only_pdf:
                continue
            if pdf_name in done:
                print(f"Skip recall (done): {pdf_name}", file=sys.stderr)
                continue
            author = meta["author"]
            source = meta["source"]
            try:
                full_text = load_or_parse_book(pdf_name)
            except Exception as e:
                print(f"ERROR parsing {pdf_name}: {e}", file=sys.stderr)
                continue
            chunks = chunk_by_words(full_text, CHUNK_WORDS)
            start_ci = book_chunk.get(pdf_name, 0)
            print(
                f"Recall {pdf_name} ({len(chunks)} chunks, resume @ {start_ci}, "
                f"max {recall_max_per_chunk}/chunk)",
                file=sys.stderr,
            )
            broken_out = False
            bounded_early_exit = False
            for ci, chunk in enumerate(chunks):
                if ci < start_ci:
                    continue
                if chunk_end_1based is not None and (ci + 1) > chunk_end_1based:
                    bounded_early_exit = True
                    break
                if not chunk.strip():
                    book_chunk[pdf_name] = ci + 1
                    progress["recall_book_chunk"] = book_chunk
                    save_progress(progress)
                    continue
                user = textwrap.dedent(
                    f"""
                    AUTHOR: {author}
                    SOURCE: {source}
                    PDF_FILE: {pdf_name}
                    MAX_QUOTES_FOR_THIS_CHUNK: {recall_max_per_chunk}

                    SOURCE TEXT (chunk {ci + 1}/{len(chunks)}):
                    ---
                    {chunk[:120000]}
                    ---
                    """
                )
                try:
                    data = call_chat_json_extraction(
                        client,
                        EXTRACTION_RECALL_SYSTEM,
                        user,
                        max_tokens=16384,
                    )
                except Exception as e:
                    print(
                        f"  Recall chunk {ci + 1}/{len(chunks)} failed after retries: {e}",
                        file=sys.stderr,
                    )
                    book_chunk[pdf_name] = ci
                    progress["recall_book_chunk"] = book_chunk
                    save_progress(progress)
                    broken_out = True
                    break
                quotes = data.get("quotes")
                if not isinstance(quotes, list):
                    quotes = []
                for raw in quotes:
                    if not isinstance(raw, dict):
                        continue
                    entry_try = normalize_entry(
                        raw, author, source, "_", extraction_pass="recall"
                    )
                    if not entry_try:
                        continue
                    fp = quote_fingerprint(entry_try["text"])
                    if not fp or fp in fp_seen:
                        continue
                    fp_seen.add(fp)
                    qid = f"q{next_id}"
                    next_id += 1
                    entry_try["id"] = qid
                    out_f.write(json.dumps(entry_try, ensure_ascii=False) + "\n")
                    out_f.flush()
                book_chunk[pdf_name] = ci + 1
                progress["recall_book_chunk"] = book_chunk
                save_progress(progress)
                time.sleep(0.15)

            if not broken_out and not bounded_early_exit:
                done.add(pdf_name)
                book_chunk.pop(pdf_name, None)
            progress["recall_extracted_books"] = sorted(done)
            progress["recall_book_chunk"] = book_chunk
            save_progress(progress)

    print(f"Recall pass appended to {JSONL_PATH}", file=sys.stderr)


SCORE_EXISTING_SYSTEM = """You score existing quote lines for an anti-school narration project (see values: critique compulsory schooling; no rehabilitating school as necessary).

Input: JSON array of { "id", "text" }.

For each id, output confidence 0.0–1.0 (narration fit + alignment with anti-school use) and intent_fit: one of "high", "medium", "low".

Output JSON only: {"scores": [ {"id", "confidence", "intent_fit"}, ... ]}"""


def run_score_existing_phase(client) -> None:
    """Add confidence + intent_fit to rows missing intent_fit; does not change text/narration."""
    quotes = load_all_quotes()
    if not quotes:
        print("No quotes to score.", file=sys.stderr)
        return
    to_score = [q for q in quotes if "intent_fit" not in q]
    if not to_score:
        print("All quotes already have intent_fit.", file=sys.stderr)
        return

    by_id: dict[str, dict[str, Any]] = {}
    for q in quotes:
        i = q.get("id")
        if i is not None:
            by_id[str(i)] = q

    batch_size = 35
    for start in range(0, len(to_score), batch_size):
        batch = to_score[start : start + batch_size]
        payload = json.dumps(
            [{"id": str(q.get("id", "")), "text": (q.get("text") or "")[:1200]} for q in batch],
            ensure_ascii=False,
        )
        try:
            data = call_chat_json(
                client,
                SCORE_EXISTING_SYSTEM,
                "QUOTES:\n" + payload,
                max_tokens=4096,
            )
        except Exception as e:
            print(f"Score batch API error: {e}", file=sys.stderr)
            continue
        scores = data.get("scores")
        if not isinstance(scores, list):
            continue
        for row in scores:
            if not isinstance(row, dict):
                continue
            qid = str(row.get("id", ""))
            if qid not in by_id:
                continue
            c = row.get("confidence")
            if isinstance(c, (int, float)):
                by_id[qid]["confidence"] = max(0.0, min(1.0, float(c)))
            fit = row.get("intent_fit")
            if fit in ("high", "medium", "low"):
                by_id[qid]["intent_fit"] = fit
        time.sleep(0.2)

    tmp = JSONL_PATH.with_suffix(".jsonl.tmp")
    tmp.write_text(
        "\n".join(json.dumps(q, ensure_ascii=False) for q in quotes) + "\n",
        encoding="utf-8",
    )
    tmp.replace(JSONL_PATH)
    print(f"Updated intent_fit/confidence for scored rows in {JSONL_PATH}", file=sys.stderr)


def load_all_quotes() -> list[dict[str, Any]]:
    if not JSONL_PATH.exists():
        return []
    rows: list[dict[str, Any]] = []
    for line in JSONL_PATH.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line:
            continue
        try:
            rows.append(json.loads(line))
        except json.JSONDecodeError:
            continue
    return rows


def run_segments_phase(client) -> None:
    quotes = load_all_quotes()
    if not quotes:
        print("No quotes in JSONL; skip youtube_segments.json", file=sys.stderr)
        SEGMENTS_PATH.write_text("[]", encoding="utf-8")
        return

    def compact_row(q: dict[str, Any], max_text: int = 400) -> dict[str, str]:
        return {
            "id": str(q.get("id", "")),
            "author": q.get("author", ""),
            "source": q.get("source", ""),
            "text": (q.get("text", "") or "")[:max_text],
        }

    batch_size = 90
    per_batch_maps: list[dict[str, list[str]]] = []

    for start in range(0, len(quotes), batch_size):
        batch = [compact_row(q) for q in quotes[start : start + batch_size]]
        payload = json.dumps(batch, ensure_ascii=False)
        user = f"BATCH {start // batch_size + 1} (size {len(batch)})\nQUOTES_JSON:\n{payload}"
        try:
            data = call_chat_json(
                client,
                SEGMENTS_SYSTEM_BATCH,
                user,
                max_tokens=8192,
            )
        except Exception as e:
            print(f"Segment batch API error: {e}", file=sys.stderr)
            continue
        segs = data.get("segments")
        if not isinstance(segs, list):
            continue
        m: dict[str, list[str]] = {}
        for seg in segs:
            if not isinstance(seg, dict):
                continue
            title = str(seg.get("title", "")).strip() or "Uncategorized"
            qids = seg.get("quote_ids")
            if not isinstance(qids, list):
                continue
            clean_ids = [str(x) for x in qids if x]
            m[title] = clean_ids
        if m:
            per_batch_maps.append(m)
        time.sleep(0.2)

    merged = merge_segment_maps(per_batch_maps)
    QUOTES_DIR.mkdir(parents=True, exist_ok=True)
    SEGMENTS_PATH.write_text(
        json.dumps(merged, indent=2, ensure_ascii=False),
        encoding="utf-8",
    )
    print(f"Wrote {SEGMENTS_PATH}", file=sys.stderr)


def run_markdown_phase() -> None:
    quotes = load_all_quotes()
    QUOTES_DIR.mkdir(parents=True, exist_ok=True)
    lines: list[str] = ["# Anti-school quotes (extracted)", ""]

    def sort_key(q: dict[str, Any]) -> tuple[str, str]:
        return (q.get("author", ""), q.get("source", ""))

    quotes.sort(key=sort_key)
    current: tuple[str, str] | None = None
    for q in quotes:
        k = sort_key(q)
        if k != current:
            current = k
            author, source = k
            lines.append(f"## {author} — *{source}*")
            lines.append("")
        meta_bits = [
            str(q.get("type", "")),
            str(q.get("tone", "")),
            str(q.get("length", "")),
        ]
        if q.get("extraction_pass"):
            meta_bits.append(f"pass={q.get('extraction_pass')}")
        if q.get("confidence") is not None:
            meta_bits.append(f"conf={q.get('confidence')}")
        if q.get("intent_fit"):
            meta_bits.append(f"intent={q.get('intent_fit')}")
        lines.append(f"**[{' | '.join(meta_bits)}]**")
        lines.append("")
        lines.append(f"> {q.get('text', '')}")
        lines.append("")
        lines.append(f"*Narration:* {q.get('narration', '')}")
        lines.append("")
        if q.get("themes"):
            lines.append(f"*Themes:* {', '.join(q['themes'])}")
            lines.append("")
        if q.get("recall_rationale"):
            lines.append(f"*Recall note:* {q.get('recall_rationale')}")
            lines.append("")
        if q.get("verification"):
            note = f" — {q['verification_note']}" if q.get("verification_note") else ""
            lines.append(f"*Verification:* {q['verification']}{note}")
            lines.append("")
        if q.get("page"):
            lines.append(f"*Page:* {q['page']}")
            lines.append("")
        if q.get("source_url"):
            lines.append(f"*Source URL:* {q['source_url']}")
            lines.append("")
        if q.get("sentence_before"):
            lines.append(f"*Before:* {q['sentence_before']}")
            lines.append("")
        if q.get("sentence_after"):
            lines.append(f"*After:* {q['sentence_after']}")
            lines.append("")
        lines.append("---")
        lines.append("")
    MD_PATH.write_text("\n".join(lines), encoding="utf-8")
    print(f"Wrote {MD_PATH}", file=sys.stderr)


def run_parse_only() -> None:
    """Extract text from all known PDFs into books/parsed/ (no OpenAI)."""
    ensure_pdfplumber()
    PARSED_DIR.mkdir(parents=True, exist_ok=True)
    missing = [n for n in BOOKS if not book_source_path(n).exists()]
    if missing:
        print("WARNING: Missing PDFs (skipped):", file=sys.stderr)
        for m in missing:
            print(f"  {m}", file=sys.stderr)
    for pdf_name in BOOKS:
        if not book_source_path(pdf_name).exists() or BOOKS[pdf_name].get("text_path"):
            continue
        try:
            load_or_parse_book(pdf_name)
            print(f"Parsed OK: {pdf_name}", file=sys.stderr)
        except Exception as e:
            print(f"ERROR: {pdf_name}: {e}", file=sys.stderr)


def main() -> None:
    load_env_from_dotenv()

    ap = argparse.ArgumentParser(description="Anti-school quote extraction pipeline")
    ap.add_argument(
        "--parse-only",
        action="store_true",
        help="Only run pdfplumber → books/parsed/*.txt (no OpenAI)",
    )
    ap.add_argument(
        "--migrate-schema",
        action="store_true",
        help="Add extraction_pass + confidence to existing JSONL rows (no API); then exit",
    )
    ap.add_argument(
        "--recall-only",
        action="store_true",
        help="Run only the broad recall pass (+ segments + md), not strict extraction",
    )
    ap.add_argument(
        "--with-recall",
        action="store_true",
        help="After strict extraction, also run broad recall pass",
    )
    ap.add_argument(
        "--recall-max-per-chunk",
        type=int,
        default=RECALL_MAX_PER_CHUNK_DEFAULT,
        metavar="N",
        help=f"Max recall quotes per text chunk (default {RECALL_MAX_PER_CHUNK_DEFAULT})",
    )
    ap.add_argument(
        "--score-existing",
        action="store_true",
        help="LLM-score quotes missing intent_fit; updates JSONL only (+ segments + md)",
    )
    ap.add_argument(
        "--reextract-book",
        metavar="MATCH",
        help=(
            "Substring of a PDF filename in BOOKS to run again (updates progress.json). "
            "Pair with --from-chunk to resume only failed chunks."
        ),
    )
    ap.add_argument(
        "--for-recall",
        action="store_true",
        help="With --reextract-book, reset recall progress instead of strict extraction progress",
    )
    ap.add_argument(
        "--from-chunk",
        type=int,
        default=None,
        metavar="N",
        help="1-based chunk index to resume (same as 'Chunk N' in logs). Default 1 with --reextract-book.",
    )
    ap.add_argument(
        "--to-chunk",
        type=int,
        default=None,
        metavar="N",
        help=(
            "1-based last chunk to process (inclusive). Requires --reextract-book. "
            "Example: --from-chunk 13 --to-chunk 13 fills only that chunk."
        ),
    )
    ap.add_argument(
        "--normalize-themes",
        action="store_true",
        help="Canonicalize theme labels in JSONL (no API); writes quotes/theme_mapping.json, regenerates md",
    )
    ap.add_argument(
        "--restore-themes",
        action="store_true",
        help="Undo --normalize-themes from quotes/theme_mapping.json (no API); regenerates md",
    )
    ap.add_argument(
        "--import-manual",
        metavar="JSONL",
        help="Append hand-curated quote rows (e.g. books/manual/*.jsonl) with new ids (no API); regenerates md",
    )
    ap.add_argument(
        "--segment",
        metavar="TITLE",
        help="With --import-manual: add the imported ids to this youtube_segments.json segment",
    )
    ap.add_argument(
        "--reclean-parsed",
        action="store_true",
        help="Fix wrap-hyphen/soft-hyphen artifacts in books/parsed/; OCR near-empty scans (no API)",
    )
    ap.add_argument(
        "--add-surrounding",
        action="store_true",
        help=(
            "Add sentence_before / sentence_after to each JSONL row from local source text "
            "(no API); regenerates markdown"
        ),
    )
    ap.add_argument(
        "--fix-quotes",
        action="store_true",
        help=(
            "Realign near-miss / paraphrased quote text to verbatim spans in local source "
            "books, then refresh sentence_before / sentence_after (no API)"
        ),
    )
    args = ap.parse_args()

    if args.normalize_themes or args.restore_themes or args.import_manual:
        if args.normalize_themes:
            normalize_themes_jsonl()
        if args.restore_themes:
            restore_themes_jsonl()
        if args.import_manual:
            import_manual_jsonl(Path(args.import_manual), args.segment)
        run_markdown_phase()
        return

    if args.migrate_schema:
        QUOTES_DIR.mkdir(parents=True, exist_ok=True)
        migrate_schema_jsonl()
        return

    if args.reclean_parsed or args.add_surrounding or args.fix_quotes:
        if args.reclean_parsed:
            stats = reclean_parsed_texts()
            print(
                f"Reclean done: cleaned={stats['cleaned']} reparsed={stats['reparsed']} "
                f"errors={len(stats['errors'])}",
                file=sys.stderr,
            )
        if args.fix_quotes:
            enrich_surrounding_sentences(realign_paraphrases=True)
            run_markdown_phase()
        elif args.add_surrounding:
            enrich_surrounding_sentences()
            run_markdown_phase()
        return

    if args.parse_only and args.reextract_book:
        print("Cannot combine --parse-only and --reextract-book.", file=sys.stderr)
        sys.exit(2)
    if args.parse_only and args.recall_only:
        print("Cannot combine --parse-only and --recall-only.", file=sys.stderr)
        sys.exit(2)
    if args.recall_only and args.with_recall:
        print("Use either --recall-only or --with-recall, not both.", file=sys.stderr)
        sys.exit(2)
    if args.for_recall and not args.reextract_book:
        print("--for-recall requires --reextract-book.", file=sys.stderr)
        sys.exit(2)
    if args.score_existing and (
        args.recall_only or args.with_recall or args.reextract_book
    ):
        print(
            "Use --score-existing alone (it regenerates segments + md).",
            file=sys.stderr,
        )
        sys.exit(2)

    if args.parse_only:
        run_parse_only()
        return

    only_pdf: str | None = None
    chunk_end_1based: int | None = None
    if args.to_chunk is not None and not args.reextract_book:
        print("--to-chunk requires --reextract-book.", file=sys.stderr)
        sys.exit(2)
    if args.reextract_book:
        key = resolve_book_key(args.reextract_book)
        if args.for_recall:
            reextract_recall_reset_progress(key, args.from_chunk)
        else:
            reextract_reset_progress(key, args.from_chunk)
        only_pdf = key
    if args.to_chunk is not None:
        chunk_end_1based = args.to_chunk

    ensure_pdfplumber()
    client = get_openai_client()
    QUOTES_DIR.mkdir(parents=True, exist_ok=True)

    if args.score_existing:
        run_score_existing_phase(client)
        run_segments_phase(client)
        run_markdown_phase()
        return

    missing = [n for n in BOOKS if not book_source_path(n).exists()]
    if missing:
        print("WARNING: Missing PDFs (skipped):", file=sys.stderr)
        for m in missing:
            print(f"  {m}", file=sys.stderr)

    if args.recall_only:
        run_recall_phase(
            client,
            only_pdf=only_pdf,
            chunk_end_1based=chunk_end_1based,
            recall_max_per_chunk=max(1, args.recall_max_per_chunk),
        )
    else:
        run_extraction_phase(
            client,
            only_pdf=only_pdf,
            chunk_end_1based=chunk_end_1based,
        )
        if args.with_recall:
            run_recall_phase(
                client,
                only_pdf=only_pdf,
                chunk_end_1based=chunk_end_1based,
                recall_max_per_chunk=max(1, args.recall_max_per_chunk),
            )

    run_segments_phase(client)
    run_markdown_phase()


if __name__ == "__main__":
    main()
