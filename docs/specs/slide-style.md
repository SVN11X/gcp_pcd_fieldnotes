# Slide style

How a slide in this guide should look, taken from what the owner changed by hand in module 01 chapters 1 and 2 (decision 0005). Read it before writing or redesigning a slide. `docs/specs/deck-sources.md` says which fields exist, this file says which to choose.

## Evidence

The owner's files `decks/01-foundations/01-01-best-practices.pptx` and `01-02-getting-started.pptx` were compared with a build of the same chapters from their last JSON (commit ba08820).

| Measure | Generated from JSON | Owner's version |
|---|---|---|
| Slides in chapters 1 and 2 | 153 | 206 |
| Text tables (rows of cells) | 5 | 0 |
| Comparison panels made of stacked text rows | 7 | 0, one of them redone at the owner's request (#16) |
| Slides with a picture or screenshot | 7 | 38 |
| Longest run of slides with no code, picture or question, found from shape names | 9 | 5 |
| Words per slide, average | 121 | 135 |

The owner did not cut text. The owner replaced rows of text with drawings, and added a concrete slide next to almost every abstract one.

## What to avoid

- A text table. It reads as a spreadsheet. `lint_deck.py` rejects every `tabla` slide, and CI lints every deck strictly. No deck holds one.
- A comparison panel made of stacked text rows (`comparador` with `pasos`). `lint_deck.py` rejects it.
- A slide that ends without its takeaway. `lint_deck.py` warns about a `concepto_visual` without `hallazgo` and a `tarjetas` without `idea_clave`.
- Arrows between parallel items. An arrow says "then", so use it only for a real sequence (`secuencia: true`).
- A new term or service on a concept slide with no slide before it that says what it is in everyday words.
- Several abstract slides in a row with nothing to do or see.

## What to use instead

Each pattern names the owner's slide that shows it, by number in the owner's file.

| Instead of | Use | Owner's example |
|---|---|---|
| A table of options with "what happens" and "result" | One card per option, each with a verdict badge (Recomendado, Evitar), a small drawing of the behavior and one icon line with the result | Chapter 1, slide 18 |
| A table of numbers | A chart of the numbers next to the formula that produces them | Chapter 1, slide 49 |
| Two lists of codes or values | Two groups, each with a big chip per value, a one-line meaning and an action at the bottom | Chapter 1, slide 45 |
| Rows that describe an architecture | The architecture itself in miniature: boxes inside a box for a monolith, separate boxes each with its own database for microservices | Chapter 1, slide 24 |
| Rows that describe environments | One column per environment with the real values: the same image tag `app:v1.4`, a different `DB_HOST`, the data size | Chapter 1, slide 21 |
| A caption without an icon | Icon, bold label and a short description on every item | Chapter 1, slide 9 |

In a `tarjetas` slide, the `etiqueta` of a card is drawn as a solid badge in the card `color`, the way chapter 1 slide 18 shows the verdict. Give the verdict its color: green for Recomendado or Elegir, red for Evitar, yellow for a warning. The badge holds one line, so keep the label short. The build fails and names a label that does not fit. Cards grow to fill the slide and `idea_clave` sits right under them as the "Concepto clave" band.

## Slides the owner added

- **Bridge before jargon.** Before a new service or term, one slide with an everyday analogy drawn as a diagram, and a legend of icon cards. Chapter 1, slide 57: a cluster is a building, a node a floor, a Pod an office. Also slide 40, "Un código HTTP te dice si la petición salió bien o quién falló", and chapter 2, slide 16, "Cinco palabras de este bloque".
- **"Así ..." slide after a concept.** Real code or real commands with numbered colored blocks, and numbered cards that explain each block. Chapter 1, slides 12, 22, 37, 50, 54, 61, 68, 72, 84 and 91. Use `codigo_paso` or `terminal_paso`.
- **Console screenshot with numbered markers.** A real, current screenshot of the console with numbered markers that match the explanation cards. Chapter 1, slides 23 and 63. Use `visual.imagen` with markers, and follow REGLA 9 in `AGENTS.md` for the source.
- **Origin story.** A timeline of why the practice exists, with the person who named it. Chapter 1, slide 17.
- **Source line.** A slide with code, a screenshot or a figure names its official source above the footer.

## Questions a beginner asks

On 2026-12-24 the owner studied `01-03-data-storage` aloud with an AI assistant and kept the transcript. Almost every question came from a slide that named a thing without saying what it is or why anyone wants it. The chapter was rewritten from those questions. Check every other deck against this list before calling a chapter clear.

| The learner asked | What the slide lacked | Slide that fixes it |
|---|---|---|
| "What is it? A language, a product, a function?" | The kind of thing, in the first sentence | `c03-transaction-idea`, `c03-cursor-idea`, `c03-hadoop-idea` |
| "What would I use it for?" | Two everyday cases with names, one per option | `c03-regional-global` |
| "I mix it up with that other one" | Both on one slide, with one line that tells them apart | `c03-three-names`, `c03-memorystore-vs-bigtable`, `c03-gcs-retention-vs-lifecycle` |
| "Does it move by itself? Does it expire?" | What stays, what changes and who does it | `c03-bigtable-profile-flow`, `c03-gcs-class-journey` |
| "Where is it stored?" | The place, and whose device or server it is | `c03-firestore-offline`, `c03-spanner-interleave-rows` |
| "Why is the other option wrong?" | The simpler and the heavier choice side by side | `c03-gcs-static-options`, `c03-shared-disk` |
| "I do not understand the code" | One idea per line group, with the variables explained in the notes | `c03-transaction-code`, `c03-csek-read` |
| "What does this English word mean?" | The words of the exam that decide the answer | `c03-exam-english-needs` |

Two rules follow from it:

- A title never implies something false about what it leaves out. "For structured data choose A, B or C" told the learner that BigQuery is not structured.
- An answer from an assistant is a clue about what confuses, never a source. That transcript said Coldline is for yearly reads and that a read replica gives failover. Both are wrong in the official docs.

## Every concept slide

1. A title that states the idea as a sentence.
2. A drawing, chart, code block or screenshot that carries the idea, not a list.
3. Concrete values: a real image tag, a real variable, a real size or price.
4. An icon on every item.
5. "Concepto clave" at the bottom (`hallazgo` or `idea_clave`).
