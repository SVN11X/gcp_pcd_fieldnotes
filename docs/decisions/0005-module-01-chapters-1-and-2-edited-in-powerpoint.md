# 0005. Module 01 chapters 1 and 2 are edited in PowerPoint

- Status: accepted
- Date: 2026-12-07
- Proposed by: Claude Code
- Accepted by: the owner, in the Claude Code session of 2026-12-07 ("haz el plan recomendado")

## Context

The owner improved chapters 1 and 2 of module 01 directly in PowerPoint: about 45 new slides in chapter 1 and 7 in chapter 2, icon diagrams in place of comparison panels made of stacked text rows, and pictures pasted by hand. Commit 0eb5ed7 holds a 940 slide version and the latest 941 slide version was never committed. The JSON in `content/01-foundations/` never had those changes, so the chapter split of decision 0004 rebuilt both chapters from the older JSON and lost the owner's work. Porting more than 50 slides with pasted pictures back to JSON would take 6 to 10 hours and still differ from the owner's slides.

## Decision

`decks/01-foundations/01-01-best-practices.pptx` and `decks/01-foundations/01-02-getting-started.pptx` are the source of their chapters. Each chapter entry in `content/01-foundations/deck.json` with `"editado_en_powerpoint": true` is copied as it is: the build never renders or overwrites that file, fails if it is missing, and marks it "Edited in PowerPoint" in `decks/01-foundations/README.md`. Chapters 3 to 9 keep coming from their JSON.

Both files were cut from the owner's 941 slide deck without changing any of the owner's slides. Only the chapter marks of decision 0004 were added: the generated cover, agenda and closing slide, and the module and chapter footer. Footer slide numbers were set to the real position, since the owner's were stale after inserting slides. 23 "Repasa lámina" references were pointed at the concept slide they explain: 20 in chapter 2, whose numbers belonged to the full deck, and 3 in chapter 1 that pointed at the wrong slide.

## Alternatives considered

- Port the owner's slides back to JSON so every chapter is generated: one source for everything, but 6 to 10 hours and a visible difference from the owner's version.
- Keep a copy of the owner's files in `content/` and let the build copy it to `decks/`: an edit made in `decks/` would be overwritten on the next build, the same loss that started this decision.

## Consequences

The owner edits chapters 1 and 2 in PowerPoint and commits the `.pptx`. `content/01-foundations/01-best-practices.json` and `02-getting-started.json` no longer feed a deck. They stay because the question map and `build_decks.py --check` still read them, and they are older than the slides. `lint_deck.py` skips those two chapters for the comparison panel rule. A citation `{lamina:01-foundations:id}` from another deck into chapter 1 or 2 fails the check, so cite those slides by title. The quiz report reads quiz and concept slide numbers from the files themselves. To undo, remove `editado_en_powerpoint` from both chapters in `deck.json` and build again, which replaces the owner's files with the JSON version.
