# content

The sources of the decks and the question bank.

- Goes here: one folder per deck, numbered in path order (`00-overview/`, `01-foundations/`). Each folder has `deck.json` (title, chapters, opening and closing slides) and one JSON file per chapter with its slides, terms and quiz entries. `question-bank/` holds the practice question bank exactly as exported.
- Does not go here: figures (`figures/`), references (`bibliography/`), the slide template (`templates/` pins it), generated decks (`decks/`).
- Naming: `NN-short-name/` for decks and `NN-short-name.json` for chapters, in English. The format is in `docs/specs/deck-sources.md`.
- The question bank is never edited or removed. Quiz entries point to its questions by number and add the verified answer and the explanation.
