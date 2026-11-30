# Deck sources

How a deck is written in `content/` and what `scripts/build_decks.py` does with it. Read this before writing or changing a chapter.

## Files

```
content/01-foundations/
  deck.json                 title, chapters, opening and closing slides
  01-best-practices.json    chapter 1: slides, terms and quiz
  ...
  09-module-review.json     questions that need several chapters
```

`deck.json` keys: `titulo_presentacion`, `pie_marca`, `modo_uso` (`aprendizaje_gcp`), `tesis_central`, `transiciones`, `capitulos` (each with `titulo`, `resumen`, `icono` and `archivo`), `inicio` (slides before chapter 1) and `final` (the closing slide). Its slides follow the gcp-pptx-template schema (`ai/esquema-presentacion.json` in the template).

A chapter file:

```json
{
  "notas_portadilla": "Speaker notes for the chapter's section break.",
  "terminos": [{"termino": "IAM", "definicion": "Roles que definen quién hace qué en cada recurso."}],
  "laminas": [
    {"tipo": "concepto_visual", "id": "c04-iam-roles", "subtema": "Roles", "titular": "...", "notas": "..."}
  ],
  "quiz": [
    {
      "numero": 145,
      "titular": "¿Cómo das acceso a varios equipos sin repetir permisos?",
      "respuesta": ["C"],
      "explicacion": "Spanish explanation, 40 to 90 words.",
      "referencias": ["c04-iam-roles"],
      "notas": "What to say before revealing the answer.",
      "evidencia": "https://cloud.google.com/iam/docs/..."
    }
  ]
}
```

The build adds `capitulo` to every slide, the section break before the chapter, and one quiz slide per entry after the chapter's slides, with the pill `Quiz k de N`.

## Slides

- Use the learning types of gcp-pptx-template: `concepto_visual` (photo or `gcloud` terminal with 2 to 4 steps revealed per click), `tarjetas`, `tabla`, `arquitectura`, `capas`, `matriz_capas`, `pilares`, `antes_despues`, `hoja_de_ruta`, `kpi_heroe` and `repaso`.
- Every slide has `notas` with a full teaching script: ESCENARIO (what to say, an analogy for a beginner, what appears on each click) and DICCIONARIO (exam details, limits, commands and the official documentation URL).
- One idea per slide. Title of 14 words at most that states a conclusion, with 1 to 3 key words marked `[[like this]]`. Body of 65 words at most.
- Give an `id` to every slide a quiz can point to, `cNN-short-name` in English kebab-case, for example `c03-gcs-signed-urls`.
- Spanish, active voice, no exclamation marks. Never use `;`, `—`, `•`, `·`, `~`, single quotes or the word "cómputo" on a slide. Keep official product names in English.
- Acronyms and English concepts go in `terminos` with a short Spanish definition. The template prints each one as a footnote the first time it appears, at most 3 new terms per slide. A term that never appears on a slide is dropped by the build.
- Photos must be registered in gcp-pptx-template (`assets/photos/manifest.json`). Their credits go to the notes and `CREDITS.md` automatically.
- Original text only. Explain the course in your own words. Do not paste transcripts.

## Quiz entries

- `numero` is the question number in `content/question-bank/preguntas.json`. The build copies the question, the options and the images from the bank, in English, exactly as they are.
- `respuesta` is the answer you verified. When it differs from the bank, `evidencia` must link the official documentation that proves it, and the slide shows "La fuente marcaba X" in amber. The report in `docs/reports/` lists every such case for the owner.
- `explicacion` says what the scenario asks, why the right option meets it and why each other option fails. 40 to 90 words, Spanish, `[[accent]]` allowed.
- `referencias` lists 1 or 2 slide ids where the concept is explained. The slide shows "Repasa lámina N" buttons to them.
- `titular` is a Spanish question of one line (about 60 characters) that summarizes the scenario.
- Each bank question appears in one place only. The build fails on duplicates.

## Build and check

```bash
python scripts/build_decks.py --check                           # content only
python scripts/build_decks.py --deck 01-foundations --chapter 3 --out <folder>   # one chapter, fast
python scripts/build_decks.py                                   # every deck into decks/ and reports
```

A chapter is done when its build reports 0 errors. The lint applies the template rules: footnotes, acronyms, density, contrast, links, forbidden characters, click timing (no quiz answer before its click, no automatic step waiting for a click) and one-line text (footnotes in at most two lines, no word wider than its box). The verbatim exam text is outside those rules.
