# scripts

Build and content check scripts.

- Goes here: `build_decks.py`, which assembles each deck from `content/`, takes the exam text from the question bank, renders the `.pptx` with gcp-pptx-template, lints it and writes `docs/reports/<deck>-quiz.md`.
- Does not go here: deck content (`content/`), generated decks (`decks/`).
- Naming: snake_case Python files with a usage note in the docstring.
