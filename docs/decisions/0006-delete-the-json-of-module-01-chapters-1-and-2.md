# 0006. Delete the JSON of module 01 chapters 1 and 2

- Status: accepted
- Date: 2026-12-08
- Proposed by: Claude Code
- Accepted by: the owner, in the Claude Code session of 2026-12-08 ("borra los JSON viejos de los capítulos 1 y 2", then "si" to the plan)

## Context

Decision 0005 made `decks/01-foundations/01-01-best-practices.pptx` and `01-02-getting-started.pptx` the source of chapters 1 and 2. Their JSON, `content/01-foundations/01-best-practices.json` and `02-getting-started.json`, stayed because three things still read them: chapters 3 to 9 took 40 glossary definitions from them, the bank count and the duplicate check took their 28 placed questions from them, and the quiz report took the answers of those questions from them. The JSON was older than the slides, so it could mislead anyone who edited it.

## Decision

Both JSON files are deleted. A chapter with `editado_en_powerpoint` needs no JSON file, `archivo` in `deck.json` only names its `.pptx`.

- The 40 definitions that chapters 3 to 9 use moved, unchanged, to `terminos` in `content/01-foundations/deck.json`. In a module split by chapter, a chapter uses a `deck.json` term when it mentions it and does not define it itself, before the terms of other chapters, the same order as before.
- `build_decks.py` reads the bank questions of a chapter edited in PowerPoint from its speaker notes (`QUIZ N DE M. Pregunta X del banco`, `RESPUESTA:` and the evidence link). The bank count, the duplicate check and `docs/reports/01-foundations-quiz.md` use them.

Chapters 3 to 9 render with the same text, footnotes and notes as before, the bank count stays at 297 of 379, and the quiz report does not change.

## Alternatives considered

- Keep the JSON, as decision 0005 did: nothing to change, but two files that look like the source and are not.
- List the 28 bank numbers in `deck.json`: the count and the duplicate check would work in CI too, but the list could drift from the slides, and the owner edits the slides.

## Consequences

A CI checkout without Git LFS holds only pointers, so there `build_decks.py --check` leaves the questions of chapters 1 and 2 out of the bank count and prints a notice. A question placed in another deck that is already in chapter 1 or 2 is caught by a local check, not by CI. To move a question into or out of chapters 1 and 2, edit the slides and their notes in PowerPoint. To undo, restore both files from git history (`git show ba08820:content/01-foundations/01-best-practices.json`) and remove the 40 terms from `deck.json`.
