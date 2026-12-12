# Hand-curated quote sources

Rows here are appended to `../quotes/anti_school_quotes.jsonl` with

    python books/extract_quotes.py --import-manual books/manual/<file>.jsonl --segment "Colonial Schooling in Africa"

Import assigns the next free `qN` ids, canonicalizes themes, skips text already in the bank, and regenerates the Markdown copy. These rows use `extraction_pass: "manual"` and carry extra fields:

- `verification`: `verified_verbatim` (matched word for word against the source text in `books/texts/`, a local-only folder that git ignores) or `unverified` (not checked against a primary source).
- `verification_note`: how it was checked, plus caveats (excerpt starts or ends mid-sentence, words quoted by Rodney from someone else, etc.).
- `page`: printed page number in the book, where known.
- `source_url`: where the text came from.

Files:

- `africa_quotes_hand_collected.jsonl`: the quotes from `narrations/new/shorts/quotes_africa.txt` (Chinweizu, Abdou Moumouni, Walter Rodney). The Rodney ones all match the book; the Chinweizu and Moumouni ones are unverified (the Moumouni lines are a ChatGPT translation from French).
- `rodney_how_europe_underdeveloped_africa.jsonl`: quotes extracted by hand from Walter Rodney, *How Europe Underdeveloped Africa* (full text kept locally in `books/texts/`, which is git-ignored because the book is copyrighted), mostly from the chapter section "Education for Underdevelopment" and "Development by Contradiction". The book is marked done in `quotes/progress.json` so an API run won't extract it again.
- M3 scientist / short-essay pack (verified against PD or open reprints; import with `--segment "Curiosity and coercion"` or similar):
  - `einstein_education.jsonl` — Einstein *On Education* (Albany 1936) + *Autobiographical Notes* (Schilpp)
  - `flexner_useless_knowledge.jsonl` — Abraham Flexner, “The Usefulness of Useless Knowledge” (*Harper’s* 1939)
  - `mencken_education.jsonl` — H. L. Mencken, *American Mercury* Apr 1924 (public education aim)
  - `grant_allen_education.jsonl` — Grant Allen, *Post-Prandial Philosophy* (1894), “Eye versus Ear”
  - `feynman_brazil_education.jsonl` — Feynman, *Surely You’re Joking* Brazil / rote chapter (open reprint)
  - `montessori_method_education.jsonl` — Maria Montessori, *The Montessori Method* (Gutenberg)
