# How it works

<!-- An AI tool may draft this file from the real code, never from a guess. It stays a draft until the owner confirms it. Update it in the same change that alters the main flow. Paths in backticks must exist: the check reads them. -->

Status: draft.

## From start to finish

1. A deck starts as a folder in `content/`, for example `content/01-foundations/`, with `content/01-foundations/deck.json` and one JSON file per chapter (format in `docs/specs/deck-sources.md`).
2. `scripts/build_decks.py` reads `deck.json`, adds a section break before each chapter and appends the chapter's slides. It also expands blocks into a map slide plus their slides, adds footer progress, pauses and badges, and checks the prediction rhythm.
3. For each quiz entry it takes the question, options and images from `content/question-bank/preguntas.json` by number, marks the verified answer and adds the explanation, the links to concept slides and the speaker notes.
4. It checks the content: every question exists, appears once, has an explanation and a reference, an answer that differs from the source has an official link as evidence, and no slide shows a bare slide id.
5. It replaces each `{lamina:id}` and cross-deck `{lamina:deck:id}` in the slide text and notes with that slide's number, then renders the deck with the gcp-pptx-template commit pinned in `templates/gcp-pptx-template.json`, which draws the 12 masters, the click reveals, the transitions and the term footnotes.
6. It lints the `.pptx` with the template's `ux_lint.py` and forbidden character check, saves it in `decks/` and writes `docs/reports/<deck>-quiz.md` with the slide of every question and the answers that differ from the source.
7. A module with `division_por_capitulo` in its `deck.json` (today `content/01-foundations/deck.json`) goes through steps 2 to 6 once per chapter. Each chapter file in `decks/01-foundations/` gets a cover, an agenda with its chapter framed, a footer and a closing slide that name the module and the chapter, plus a footnote for every term it uses. The build also writes `decks/01-foundations/README.md` with the files in order (decision 0004). A chapter with `editado_en_powerpoint` in `deck.json`, today chapters 1 and 2 of module 01, skips steps 2 to 6: its `.pptx` in `decks/01-foundations/` is the source, edited in PowerPoint, and it has no JSON. The build checks that the file exists and reads its bank questions from the speaker notes for the bank count and the quiz report (decisions 0005 and 0006).

```mermaid
flowchart LR
  A[content/NN-deck/*.json] --> B[scripts/build_decks.py]
  Q[content/question-bank/preguntas.json] --> B
  T[gcp-pptx-template at pinned commit] --> B
  B --> D[decks/NN-deck.pptx]
  B --> S[decks/01-foundations/01-NN-chapter.pptx]
  B --> R[docs/reports/NN-deck-quiz.md]
```

## Parts

- `content/`: deck sources and `content/question-bank/`, the exported bank kept as it was delivered.
- `scripts/build_decks.py`: assembly, checks, render, lint and report.
- `scripts/renderer_extensions.py`: repository-side PowerPoint renderer extensions applied over the pinned template (local `.webp` in-memory PNG conversion, image credits from `bibliography/image-sources.json`, high-contrast responsibility pills, native diagram layouts, and the framed current chapter in a chapter file's agenda).
- `scripts/fetch_visual.py`: autonomous PEP 723 visual search (`ddgs` and Wikimedia Commons), contact-sheet candidate preview and `.webp` export under `figures/` (invoked with `uv run`).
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

The first command checks the content without rendering. It also prints a warning (AVISO) when one photo appears on two slides of a deck, when a term is defined in two files, when an id is missing, or when text or notes write a slide number like "lámina 75" by hand instead of `{lamina:id}` or `{lamina:deck:id}`. The second command prints the errors of each deck and exits with 1 when there are any. With more than 12 errors it prints the count per rule with 3 examples each, and the path of a temporary file with the full list.

Additional review and editing tools save tokens when someone reports slide numbers or edits slides. They accept any template commit. For a deck with one folder in `content/`, `--deck` picks it.

```bash
python scripts/build_decks.py --deck 02-orchestration --where 17,150
python scripts/build_decks.py --deck 03-functions --show 12,34
python scripts/build_decks.py --deck 03-functions --answers
python scripts/build_decks.py --deck 02-orchestration --probe
python scripts/build_decks.py --deck 02-orchestration --only c01-esb-hub,c01-challenge-testing --out <folder>/partial.pptx
python scripts/build_decks.py --deck 02-orchestration --only c01-esb-hub --out <folder>/partial.pptx --png
python scripts/build_decks.py --deck 03-functions --changed
python scripts/build_decks.py --deck 03-functions --wraps
python scripts/edit_slide.py c02-trigger-roles titular "texto nuevo"
python scripts/review_check.py --deck 03-functions --file revision.txt
python scripts/qb_query.py --ids Q15,Q348
python scripts/inspect_deck.py --deck 04-containers --index
python scripts/lint_deck.py --deck 04-containers
python scripts/qa_pdf.py --deck 06-gemini
```

- `scripts/qb_query.py` streams `content/question-bank/para_ia/preguntas.jsonl` line by line to inspect questions by id or keyword without loading large bank files.
- `scripts/inspect_deck.py` prints a compact deck index (`--index`), fetches a single slide JSON with speaker notes (`--slide`), or searches patterns inside a deck (`--grep`).
- `scripts/lint_deck.py` (also `build_decks.py --lint`) runs fast static checks before PPTX rendering: leaked `Q###` references, quiz letter coherence, broken CLI flags, Spanish typos, character budgets, item-count coherence, repeated card labels, non-empty architecture zones, and cross-reference integrity.
- `scripts/qa_pdf.py` exports a built `.pptx` to PDF, verifies single non-duplicated link button text and valid `Repasa lámina <N>` ranges, renders PNG pages to scan for solid pure-black rendering defects, and flags any terminal command the PDF breaks inside a word or a flag.
- `--where` prints, for each number, the chapter, block, source file, slide id, type and headline. It numbers slides as the render does, with quiz answer slides counted, and writes nothing.
- `--chapter N` builds only chapter N. For module 01 it writes that chapter's file, and `--where`, `--show` and `--terms` need it so the numbers match that file.
- `--terms` prints one line per footnote term, in slide order: the slide where its note appears, the slide id and the definition. It writes nothing.
- `scripts/which_build.py` lists the commits whose committed deck shows every given phrase, to know which build a review read before changing anything.
- `scripts/review_check.py` reads a pasted review and marks each point as still present, already fixed in an older commit, or absent from the deck, using `scripts/which_build.py`, the template's `inspect_deck.py --grep` and `pdf_text.py`.
- `scripts/edit_slide.py` updates one field (or dotted path like `tarjetas.0.detalle`) on a slide by its id without opening the JSON file.
- `--show` prints the same line as `--where` and then the source fields of each slide as one JSON line, without the speaker notes, so one slide can be fixed without reading its whole block file.
- `--answers` prints one line per prediction, question anatomy and quiz: the answer shown and the start of its explanation, to check that they match letter by letter.
- `--probe` renders each slide alone and lists every layout error at once with the slide number and id. The normal build stops at the first error. A full module takes a few minutes.
- `--only` with `--out <file.pptx>` renders the cover, the agenda, a chapter break and just those slide ids, then runs the same design lint as the full build. It skips the R1 agenda and context pill errors, which every partial file has.
- `--changed` renders only slides whose source changed since `HEAD` (or `--since <ref>`) and exports all of them onto one contact sheet (`sheet-1.png`), skipping PNG export with `--no-png`.
- `--wraps` compares authored command lines against the PDF exported by PowerPoint (`pdf_text.py`) and lists only the commands that wrap onto two or more lines.
- `--png` after `--only` exports the slides to PNG with the `preview_deck.py` script of the template, in a folder `<name>-png` next to the output. It needs PowerPoint on Windows and is skipped with a message when the tool is missing.

The static checks cannot see what the audience sees between clicks. To check the animations of a few slides in the real slideshow, on Windows with PowerPoint:

```bash
python ../gcp-pptx-template/scripts/snap_slideshow.py decks/01-foundations/01-01-best-practices.pptx --slides 8,36 --out <folder>
```

It writes one strip per slide with its state before the first click and after each click.

## Not covered

- The decks of modules 07 to 09 and the cross-module decks are not written yet.
- The OCR text of question images comes from the export and is not verified. It only goes to the speaker notes.
