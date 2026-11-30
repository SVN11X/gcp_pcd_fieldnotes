# How it works

<!-- An AI tool may draft this file from the real code, never from a guess. It stays a draft until the owner confirms it. Update it in the same change that alters the main flow. Paths in backticks must exist: the check reads them. -->

Status: draft.

## From start to finish

1. A deck starts as a folder in `content/`, for example `content/01-foundations/`, with `content/01-foundations/deck.json` and one JSON file per chapter (format in `docs/specs/deck-sources.md`).
2. `scripts/build_decks.py` reads `deck.json`, adds a section break before each chapter and appends the chapter's slides. It also expands blocks into a map slide plus their slides, adds footer progress, pauses and badges, and checks the prediction rhythm.
3. For each quiz entry it takes the question, options and images from `content/question-bank/preguntas.json` by number, marks the verified answer and adds the explanation, the links to concept slides and the speaker notes.
4. It checks the content: every question exists, appears once, has an explanation and a reference, and an answer that differs from the source has an official link as evidence.
5. It renders the deck with the gcp-pptx-template commit pinned in `templates/gcp-pptx-template.json`, which draws the 12 masters, the click reveals, the transitions and the term footnotes.
6. It lints the `.pptx` with the template's `ux_lint.py` and forbidden character check, saves it in `decks/` and writes `docs/reports/<deck>-quiz.md` with the slide of every question and the answers that differ from the source.

```mermaid
flowchart LR
  A[content/NN-deck/*.json] --> B[scripts/build_decks.py]
  Q[content/question-bank/preguntas.json] --> B
  T[gcp-pptx-template at pinned commit] --> B
  B --> D[decks/NN-deck.pptx]
  B --> R[docs/reports/NN-deck-quiz.md]
```

## Parts

- `content/`: deck sources and `content/question-bank/`, the exported bank kept as it was delivered.
- `scripts/build_decks.py`: assembly, checks, render, lint and report.
- `templates/gcp-pptx-template.json`: the template repository and commit the build expects.
- `decks/`: generated decks in Git LFS.
- `docs/reports/`: generated quiz maps.

## Where to start reading

`docs/specs/deck-sources.md` for the format, then `content/01-foundations/deck.json` and one chapter file, then `assemble()` in `scripts/build_decks.py`.

## Run it and check it

```bash
python scripts/build_decks.py --check
python scripts/build_decks.py
```

The second command prints the errors of each deck and exits with 1 when there are any. With more than 12 errors it prints the count per rule with 3 examples each, and the path of a temporary file with the full list.

The static checks cannot see what the audience sees between clicks. To check the animations of a few slides in the real slideshow, on Windows with PowerPoint:

```bash
python ../gcp-pptx-template/scripts/snap_slideshow.py decks/01-foundations.pptx --slides 8,36 --out <folder>
```

It writes one strip per slide with its state before the first click and after each click.

## Not covered

- The decks of modules 03 to 09 and the cross-module decks are not written yet.
- The OCR text of question images comes from the export and is not verified. It only goes to the speaker notes.
