# Choosing fonts

```
verified: 2026-11-27 (licenses change: re-check each font's license file before publishing)
sources: fonts.google.com · fontshare.com (ITF Free Font License) · velvetyne.fr · collletttivo.it ·
         theleagueofmoveabletype.com · pangrampangram.com (licensing page)
```

## Voice → classification [C, Bringhurst, *The Elements of Typographic Style*; Lupton, *Thinking with Type*]

| Classification | Says | Good for |
|---|---|---|
| Old-style serif | literary, trusted, human | essays, history, storytelling |
| Transitional / Didone (high contrast) | editorial, fashion, elegance | luxury, culture, magazine titles |
| Slab serif | sturdy, frank, mechanical | tech-with-character, Western, industrial |
| Grotesk / neo-grotesk | neutral, industrial, matter-of-fact | Swiss, news, data, brands |
| Geometric sans | modern, optimistic, can feel cold | tech, architecture, product |
| Humanist sans | warm, readable, friendly | education, health, captions |
| Condensed display | urgent, loud, newspaper | headlines, thumbnails, sports |
| Wide / extended | confident, techno, luxury-tech | titles, short words |
| Monospace | technical, raw, honest | code, data labels, brutalist |
| Script / hand | personal, intimate | signatures, one word, never paragraphs |

## Pairing rules that hold [C]

- **Contrast the structure**: serif with sans, or condensed with wide. Two similar sans faces look like a mistake.
- **Match the x-height and overall proportion** so the pair sits together on a line.
- **Superfamilies are safe**: families with matching sans, serif and mono cuts, like IBM Plex.
- **One family plus a mono for labels and numbers** is a strong, simple system for explainers.

## The overused list [C, 2025–26 practitioner consensus]

| Font | Why it reads default | Reach instead for |
|---|---|---|
| Inter, Roboto, Arial, system UI | The interface of everything | Geist, Hanken Grotesk, Schibsted Grotesk, Switzer, General Sans |
| Montserrat, Poppins | Every template and startup deck | Archivo, Familjen Grotesk, Satoshi, Onest |
| Bebas Neue | Every thumbnail | Anton, League Gothic, Big Shoulders Display, Oswald (used with care) |
| Space Grotesk | The AI-design default | Bricolage Grotesque, Space Mono for labels, Martian Mono |
| Playfair Display | The default "elegant serif" | Instrument Serif, Gloock, DM Serif Display, Fraunces |
| Cartoon caption fonts with a heavy stroke | The 2022–24 viral caption look | A heavy humanist sans or a condensed grotesk, with a clean box highlight |

## Open-license families by mood

License key: **OFL** = SIL Open Font License, free for commercial use including video. **ITF** = Fontshare's ITF Free Font License, free for commercial use, no reselling of the fonts. Verify every license before shipping.

**Editorial and literary serif**
- Instrument Serif (OFL): condensed display serif, fashion and editorial titles.
- Fraunces (OFL): a soft "wonky" serif with optical size and softness axes, warm headlines.
- Newsreader (OFL): optical sizes, news feel, for titles and text.
- DM Serif Display / Text (OFL): high-contrast headlines.
- Gloock (OFL): high-contrast display.
- Young Serif (OFL): chunky, vintage.
- EB Garamond, Literata (OFL): classic book reading.
- Zodiak, Gambetta, Sentient (ITF): characterful serifs.

**Characterful grotesk**
- Bricolage Grotesque (OFL): optical size and width axes, quirky display.
- Archivo (OFL): width axis from condensed to expanded, a strong caption face.
- Schibsted Grotesk, Familjen Grotesk, Hanken Grotesk, Onest (OFL).
- Geist (OFL): clean, less worn than Inter.
- General Sans, Satoshi, Cabinet Grotesk, Switzer (ITF).

**Loud display**
- Anton, Oswald, Big Shoulders Display, League Gothic (OFL): condensed impact.
- Unbounded (OFL): wide, rounded, techno.
- Syne (OFL): art and culture, from normal to extra-wide.
- Clash Display (ITF): sharp, fashion.
- Dela Gothic One, Bowlby One, Rubik Mono One (OFL): blocky and retro.

**Mono**
- Space Mono (OFL): retro-tech.
- JetBrains Mono, IBM Plex Mono, DM Mono, Fragment Mono (OFL).
- Martian Mono (OFL): width axis.

**Superfamily**
- IBM Plex Sans / Serif / Mono / Condensed (OFL): credible, corporate, complete.

**Rounded and friendly**
- Nunito, Fredoka, Baloo 2 (OFL): kids and playful schools, instead of cartoon caption fonts.

**Experimental foundries** (mostly OFL, check each)
- Velvetyne (velvetyne.fr): fonts with strong personality.
- Collletttivo (collletttivo.it).
- The League of Moveable Type (League Spartan, League Gothic, Ostrich Sans).

**Personal-use-only traps.** Pangram Pangram fonts are free to try but need a paid license for commercial work. Many "free" fonts on aggregator sites are personal-use only. Paid foundries (Klim, Grilli Type, Commercial Type and others) are excellent when there's budget.

## Picks by school (starting points)

| School | Display | Text / caption | Labels |
|---|---|---|---|
| Editorial explainer | Instrument Serif or Fraunces | Archivo or Schibsted Grotesk | IBM Plex Mono |
| Swiss kinetic grid | Switzer or Hanken Grotesk, bold, tight | same family | — |
| Cinematic documentary | Newsreader or EB Garamond, small | same | small caps, +10% tracking |
| Luxury minimal | Gloock or DM Serif Display | General Sans, light | wide-tracked caps |
| Playful cartoon | Fredoka or Bricolage Grotesque | Nunito | — |
| Maximalist pop | Unbounded, Rubik Mono One, Syne | Archivo heavy | stickers, mixed |
| Brutalist | a mono at huge size | the same mono | — |
| Collage / zine | cut-out mixed display | one stable grotesk | typewriter mono |

## Variable fonts in motion

- Animate weight or width on the beat for living type.
- Animate inside a fixed box, or use width-compensated settings, so neighboring words don't reflow and jitter [C].
- Optical-size (opsz) axes make small sizes sturdier and display sizes finer. Set opsz to the rendered size.
