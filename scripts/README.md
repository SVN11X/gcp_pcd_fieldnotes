# scripts

Build and content check scripts.

- Goes here: `build_decks.py`, which assembles each deck from `content/`, takes the exam text from the question bank, renders the `.pptx` with gcp-pptx-template, lints it and writes `docs/reports/<deck>-quiz.md`.
- Goes here: `qb_query.py`, which streams `content/question-bank/para_ia/preguntas.jsonl` to look up or search exam questions cleanly.
- Goes here: `inspect_deck.py`, which prints a compact slide index, fetches one slide by id or number, or searches patterns inside one deck.
- Goes here: `lint_deck.py`, which runs fast static quality checks on deck JSON sources before rendering PPTX.
- Goes here: `qa_pdf.py`, which exports a built `.pptx` to PDF, verifies no duplicated link text or out-of-range slide buttons, renders PNGs, scans for anomalous solid-black shapes and flags terminal commands broken inside a word.
- Goes here: `which_build.py`, which finds the commits whose committed deck shows every given phrase.
- Goes here: `edit_slide.py`, which updates one field of a slide in `content/` by slide id.
- Goes here: `review_check.py`, which verifies each point of a pasted review against the current deck, git history and the exported PDF.
- Does not go here: deck content (`content/`), generated decks (`decks/`).
- Naming: snake_case Python files with a usage note in the docstring.
