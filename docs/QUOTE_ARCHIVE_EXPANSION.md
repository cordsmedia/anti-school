# Milestone: Massively expand the anti-school quote archive

## Why this exists

Ending a narration by “finding a good quote” kept failing in chat: the same handful of lines got recycled, ellipses mangled passages, and web search invented thin options.

That was the wrong workflow. The repo already has a large local quote bank and an extraction pipeline. Agents were not searching it, and whole author classes (Einstein, Tolstoy, Russell, Mencken, Whitehead, Tagore, etc.) are missing from the bank.

This milestone makes the archive **searchable**, **broader**, and **the default place** agents look before any web quote hunt.

## Current state (baseline)

| Item | Location / status |
|------|-------------------|
| Extract pipeline | `books/extract_quotes.py` |
| Quote bank | `books/quotes/anti_school_quotes.jsonl` (~3,578 rows) |
| Human-readable dump | `books/quotes/anti_school_quotes.md` |
| Segments | `books/quotes/youtube_segments.json` |
| Manual import path | `books/manual/*.jsonl` + `--import-manual` |
| PDF sources | `books/pdfs/` (registered in `BOOKS` dict) |
| Plain-text sources | `books/texts/` (e.g. Rodney) |
| Search CLI | `books/search_quotes.py` |
| `intent_fit` scoring | **Done** — all 3,578 rows scored (`high` 1922 / `medium` 1087 / `low` 569) |
| Author skew | Holt ~911, Gatto ~907; Neill / Gray / Kozol heavy |
| Scientist / philosopher / public-domain essayists | **Nearly empty** (0 Einstein, Tolstoy, Russell, Mencken, Whitehead, Tagore, Montessori, Rousseau, Flexner, …) |

### What already works

- Strict + recall LLM extraction from PDFs/text
- Dedup by fingerprint on recall / manual import
- Theme canonicalize / restore
- Progress resume per book/chunk
- Manual verified rows with `verification`, `source_url`, `page`

### What is broken for narration work

1. No query tool → agents web-search and recycle.
2. Bank is mostly deschooling critics → weak for outros that need scientists / philosophers on curiosity, wasted years, coercion.
3. Unscored recall flood → hard to pick high-signal lines.

---

## Goal

**Testable end state**

1. Agents can find outro/script quotes from the local bank in seconds (CLI + documented workflow).
2. Bank covers **deschoolers + scientists + philosophers + public-domain essayists** relevant to project narrations.
3. High-signal pool is filterable (`intent_fit=high` or equivalent).
4. New sources can be added without inventing a new process each time.
5. Target volume: **~5,000–6,500+** total rows (roughly **+1,500–3,000** net new), with quality gates — not dump-and-forget.

---

## Hard rules (do not violate)

1. **Verbatim only** in `text`. Never invent or paraphrase as a quote.
2. **Local search before web.** If the bank has nothing, add a source or a manual verified row — do not fake a line from memory.
3. **No soft pro-school rehabilitation** in extracted material (same as `extract_quotes.py` system prompts / `INTENT_AND_VALUES.md`).
4. **Copyright:** keep full copyrighted book text in git-ignored `books/texts/` / local PDFs; commit quote extracts + metadata only as the project already does.
5. **Misattributions stay out** (e.g. Twain “schooling interfere with education” → Grant Allen; fake compressed Einstein “curiosity survives formal education”).

---

## Milestones

### M0 — Make the bank usable (priority 1)

> **Status:** ✅ Done. `books/search_quotes.py` ships filters + full-text/`--json`/`--limit`; AGENTS.md points agents to local search first.

**Done when**

- [x] `books/search_quotes.py` exists and can filter by:
  - keyword / phrase in `text`
  - author, source
  - theme(s)
  - tone, length, type
  - `extraction_pass`, `confidence`, `intent_fit` (when present)
- [x] Prints **full quote text** (no ellipses), plus `id`, author, source, themes.
- [x] Optional: `--json` for agent piping; `--limit N`.
- [x] Short usage section in this doc (or `--help` is enough).
- [x] Agent instructions updated: **search local JSONL before web quote hunting** (`AGENTS.md` and/or VO skill / clarity rule — one clear pointer, not a duplicate novel).

**Success check**

```bash
python books/search_quotes.py --author Holt --theme fear --limit 5
python books/search_quotes.py --q "curiosity" --limit 10
```

---

### M1 — Score and clean what we already have

> **Status:** ✅ Done. All 3,578 rows have `intent_fit`; default outro query documented in AGENTS.md; segments + markdown regenerated.

**Done when**

- [x] Run `python books/extract_quotes.py --score-existing` (needs `OPENAI_API_KEY`).
- [x] Most rows have `intent_fit` in `{high, medium, low}`.
- [x] Document the default outro query: e.g. `intent_fit=high` + themes like `coercion`, `freedom`, `childhood`, `curiosity`, `institutional_waste`, `school_vs_learning`.
- [x] Optional: regenerate segments + markdown after scoring (pipeline already does this on `--score-existing`).

**Success check**

```bash
python books/search_quotes.py --intent high --limit 20
# Count of intent_fit=missing is near zero
```

---

### M2 — Public-domain / open-text pack (volume + new voices)

> **Status:** ✅ Done. Five PD `text_path` sources registered + strict/recall extracted; search counts Russell 152 / Rousseau 162 / Tolstoy 56 / Tagore 33 / Whitehead 31.

Register sources under `BOOKS` with `text_path` pointing at `books/texts/` (Rodney pattern). Prefer Project Gutenberg / Wikisource / clearly public essays.

**Acquisition queue (add files, then extract)**

| Priority | Author | Work | Notes |
|----------|--------|------|-------|
| P0 ✅ | Bertrand Russell | *Education and the Good Life* (Gutenberg #70302) | *Why Men Fight* deferred — coverage met via *Education and the Good Life* |
| P0 ✅ | Alfred North Whitehead | “The Aims of Education” via *The Organisation of Thought* (Gutenberg #77011) | Inert ideas; ages of intellectual development |
| P0 ✅ | Leo Tolstoy | *On Popular Education* (Wiener / Gutenberg #38025 excerpt) | Education essays only (not full vol. XII dump) |
| P1 ✅ | Jean-Jacques Rousseau | *Émile* Books I–II (Gutenberg #5427 selected) | Forced lessons; childhood — full novel deferred |
| P1 ✅ | Rabindranath Tagore | “My School”; “The Parrot’s Training” | Wikisource + IA PD scan combined |
| P2 ⏸ | Other PD critics / essayists as found | — | Deferred: four+ P0/P1 sources already satisfy volume gate |

**Done when**

- [x] At least **4** new text sources registered in `BOOKS` and present under `books/texts/`.
- [x] Strict extract (+ recall) run for each.
- [x] New authors appear in `search_quotes.py --author …` with non-trivial counts.
- [x] Wishlist rows above checked off or explicitly deferred with reason.

**Commands (pattern)**

```bash
# After registering text_path in BOOKS:
python books/extract_quotes.py --reextract-book <match> --with-recall
```

---

### M3 — Verified short-essay / scientist pack (high signal, not volume)

> **Status:** ✅ Done. Six manual JSONL packs (135 verified rows) imported; Einstein / Mencken / Flexner / Grant Allen (+ Feynman / Montessori) searchable; `books/test_scientist_pack_m3.py` locks floors.

For works that are short, paywalled, or awkward as full-book extract: hand-curated JSONL with verification metadata.

**Acquisition queue**

| Priority | Author | Work / locus | Ingest |
|----------|--------|--------------|--------|
| P0 ✅ | Albert Einstein | *Autobiographical Notes* (Schilpp); “On Education” (Albany 1936) | `books/manual/einstein_education.jsonl` |
| P0 ✅ | Abraham Flexner | “The Usefulness of Useless Knowledge” (*Harper’s* 1939) | `books/manual/flexner_useless_knowledge.jsonl` |
| P0 ✅ | H. L. Mencken | *American Mercury* Apr 1924 (public education aim) | `books/manual/mencken_education.jsonl` |
| P0 ✅ | Grant Allen | *Post-Prandial Philosophy* (1894) schooling/education line | `books/manual/grant_allen_education.jsonl` |
| P1 ✅ | Richard Feynman | *Surely You’re Joking* — Brazil / rote learning chapter | `books/manual/feynman_brazil_education.jsonl` |
| P1 ✅ | Maria Montessori | *The Montessori Method* — spontaneous action / liberty | `books/manual/montessori_method_education.jsonl` |

**Done when**

- [x] Manual JSONL files exist under `books/manual/` with fields: `author`, `source`, `text`, `themes`, plus `verification`, `source_url` and/or `page` where possible.
- [x] Imported via `--import-manual` (optional `--segment "…"`).
- [x] At least **80–150** high-signal verified rows across this pack.
- [x] Einstein / Mencken / Flexner / Grant Allen searchable in the bank.

**Commands**

```bash
python books/extract_quotes.py --import-manual books/manual/einstein_education.jsonl --segment "Curiosity and coercion"
python books/extract_quotes.py --import-manual books/manual/mencken_education.jsonl
# …then regenerate md is automatic for import path
```

---

### M4 — More deschooling PDFs (optional volume)

> **Status:** ✅ Done. No new PDFs beyond BOOKS; finished incomplete gap extract/recall (Gray / Freire / Dennison); Freire strict chunk 7 skipped after 2 JSON failures (policy note in `progress.json`); `books/test_extra_pdfs_m4.py` locks completion.

Only if files are legally obtained and placed in `books/pdfs/`.

- [x] Add any new titles to `BOOKS` in `extract_quotes.py`. *(none — every `books/pdfs/*.pdf` already registered)*
- [x] `--parse-only` then extract + `--with-recall`.
- [x] Prefer gaps (e.g. anthologies, Reimer already in, Illich already in) over more Holt/Gatto duplicates unless a specific unread title is needed.

**Done when**

- [x] Each new PDF is in `progress.json` as extracted (and recall if requested). *(no new titles; all existing BOOKS sources, including resumed Gray/Freire/Dennison, are strict+recall complete)*
- [x] Author/source counts updated; duplicates controlled via fingerprint / policy note if re-extracting from chunk 1. *(Gray 228 / Freire 111 / Dennison 230; Freire chunk-7 skip noted in `progress.json` `policy_notes`; recall dedup unchanged)*

---

### M5 — Agent + narration workflow lock-in

> **Status:** ✅ Done. AGENTS.md + write-narration-vo require local search / full text / no recycle; `OUTRO_QUERY_CHEATSHEET.md` + 10 unused `genius_wasted_10min.md` candidates; `test_workflow_lockin_m5.py`.

**Done when**

- [x] `AGENTS.md` (and VO stack if needed) says: for spoken quotes, run `books/search_quotes.py` first; full text only; no ellipsis mush; no recycling a quote already in the current VO without user ask.
- [x] Optional helper: `books/quotes/OUTRO_QUERY_CHEATSHEET.md` **or** a short section at the bottom of this file listing example queries per narration theme (genius/curiosity, prison, health, wasted time, etc.).
- [x] One dry-run on a live script (`genius_wasted_10min.md` outro): produce 10 bank-backed candidates the user has not already rejected as repeats.

**Success check**

- Outro quote options for a new narration come from the bank in one turn, with ids cited (`q1234`), not from ad-hoc web memory.

---

## Target metrics

| Metric | Baseline | Target |
|--------|----------|--------|
| Total JSONL rows | ~3,578 | ~5,000–6,500+ |
| Authors with 0 scientist/philosopher coverage | Einstein etc. = 0 | ≥6 new named authors with ≥10 rows each (or verified manual pack equivalent) |
| Rows with `intent_fit` | 0 | ≥95% of bank |
| Search CLI | none | shipping + used in agent workflow |
| Misattributed famous lines in bank | unknown | audited; fakes removed or relabeled |

Exact row counts are secondary to **coverage + searchability + intent scoring**.

---

## Suggested build order

1. **M0** search CLI + agent pointer  
2. **M1** score existing bank  
3. **M3** Einstein / Mencken / Flexner / Grant Allen manual pack (fast win for outros)  
4. **M2** Gutenberg/public-domain bulk extract  
5. **M5** workflow lock-in + dry-run on current narration  
6. **M4** extra PDFs as available  

---

## Example outro queries (after M0 + M1)

```bash
# Genius / curiosity / wasted years
python books/search_quotes.py --intent high --q "curiosity" --limit 15
python books/search_quotes.py --intent high --theme childhood --theme coercion --limit 15
python books/search_quotes.py --author Einstein --limit 20
python books/search_quotes.py --author Tolstoy --q "years" --limit 10

# Prison / compulsion
python books/search_quotes.py --intent high --theme coercion --limit 20
python books/search_quotes.py --q "prison" --limit 10
```

---

## Out of scope (for now)

- Replacing narration VO writing skills with a quote bot
- Auto-inserting quotes into scripts without user choice
- Committing full copyrighted PDFs/texts to git
- Building a web UI

---

## Reference: existing commands

```bash
# Parse PDFs only
python books/extract_quotes.py --parse-only

# Strict extract (all incomplete books)
python books/extract_quotes.py

# Strict + recall
python books/extract_quotes.py --with-recall

# One book again
python books/extract_quotes.py --reextract-book Illich --with-recall

# Score fit
python books/extract_quotes.py --score-existing

# Manual import
python books/extract_quotes.py --import-manual books/manual/SOME.jsonl --segment "Title"

# Theme normalize / restore
python books/extract_quotes.py --normalize-themes
python books/extract_quotes.py --restore-themes
```

---

## Status

| Milestone | Status |
|-----------|--------|
| M0 Search CLI + agent pointer | ✅ Done |
| M1 Score existing | ✅ Done |
| M2 Public-domain pack | ✅ Done |
| M3 Verified scientist/essay pack | ✅ Done |
| M4 Extra PDFs | ✅ Done |
| M5 Workflow lock-in + dry-run | ✅ Done |

Last updated: 2026-12-12
