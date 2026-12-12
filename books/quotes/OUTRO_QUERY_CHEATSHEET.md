# Outro / spoken-quote query cheatsheet

Use **before** any web quote hunt. Cite bank ids (`q1234`). Paste **full text** only — no ellipsis mush. Do not recycle a quote already in the current VO unless the user asks.

```bash
python books/search_quotes.py --intent high --theme curiosity --limit 20
python books/search_quotes.py --help
```

## By narration theme

### Genius / curiosity / wasted years

```bash
python books/search_quotes.py --intent high --q "curiosity" --limit 15
python books/search_quotes.py --intent high --theme curiosity --limit 15
python books/search_quotes.py --intent high --q "genius" --limit 15
python books/search_quotes.py --author Einstein --limit 20
python books/search_quotes.py --author Flexner --limit 15
python books/search_quotes.py --author Feynman --limit 15
python books/search_quotes.py --author Whitehead --limit 15
```

### Prison / compulsion / coercion

```bash
python books/search_quotes.py --intent high --theme coercion --limit 20
python books/search_quotes.py --intent high --q "prison" --limit 10
python books/search_quotes.py --intent high --theme childhood --theme coercion --limit 15
```

### Health / stress / sleep / harm

```bash
python books/search_quotes.py --intent high --theme stress --limit 15
python books/search_quotes.py --intent high --q "sleep" --limit 10
python books/search_quotes.py --intent high --theme childhood --q "damage" --limit 15
```

### Wasted time / institutional waste

```bash
python books/search_quotes.py --intent high --theme institutional_waste --limit 20
python books/search_quotes.py --intent high --q "waste" --limit 15
python books/search_quotes.py --intent high --q "years" --author Tolstoy --limit 10
```

### Freedom / childhood / school vs learning

```bash
python books/search_quotes.py --intent high --theme freedom --limit 15
python books/search_quotes.py --intent high --theme childhood --limit 15
python books/search_quotes.py --intent high --theme school_vs_learning --limit 15
python books/search_quotes.py --author Tagore --limit 15
python books/search_quotes.py --author Russell --q "wish to learn" --limit 10
```

---

## Dry-run: `genius_wasted_10min.md` outro (M5)

Script already uses (do not re-offer without user ask): Einstein exam-coercion + holy-curiosity lines; Holt damage/time lines; Gatto “inner genius / calling shrivels” outro; Newton prime-of-age; Galois passion-for-mathematics.

Ten **unused** bank-backed candidates (ids verified in `anti_school_quotes.jsonl`):

1. **q4016** — Albert Einstein, *On Education* (Albany, 1936) — divine curiosity every healthy child possesses, so often weakened early.
2. **q4023** — Albert Einstein, *On Education* (Albany, 1936) — pleasure in shaping work killed by force and exterior pressure.
3. **q4041** — Abraham Flexner, *The Usefulness of Useless Knowledge* (1939) — curiosity must be absolutely unhampered; institutions should cultivate it.
4. **q3710** — Bertrand Russell, *Education and the Good Life* — spontaneous wish to learn should be the driving force in education.
5. **q3667** — Alfred North Whitehead, *The Aims of Education* — secondary-education machinery rigid where it should be yielding, and lax where it should be rigid.
6. **q3580** — Rabindranath Tagore, *My School* — we rob the child of his earth to teach him geography, of language to teach him grammar.
7. **q4074** — Richard Feynman — students had memorized everything, but didn’t know what anything meant.
8. **q2604** — John Taylor Gatto, *Weapons of Mass Instruction* — we suppress genius because we haven’t figured out how to manage a population of educated men and women.
9. **q178** — Peter Gray, *Free to Learn* — children come into the world burning to learn.
10. **q173** — A.S. Neill, *Freedom Not License* — most subjects in school are a pure waste of youth’s valuable time.

Reproduce:

```bash
python books/search_quotes.py --author Einstein --q "divine curiosity" --limit 3
python books/search_quotes.py --author Flexner --q "unhampered" --limit 3
python books/search_quotes.py --author Russell --q "spontaneous wish" --limit 3
python books/search_quotes.py --author Whitehead --q "rigid where" --limit 3
python books/search_quotes.py --author Tagore --q "rob the child" --limit 3
python books/search_quotes.py --author Feynman --q "memorized everything" --limit 3
python books/search_quotes.py --q "suppress genius" --limit 3
python books/search_quotes.py --q "burning to learn" --limit 3
python books/search_quotes.py --q "pure waste of youth" --limit 3
```
