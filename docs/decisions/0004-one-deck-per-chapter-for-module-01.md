# 0004. One deck per chapter for module 01

- Status: accepted
- Date: 2026-12-07
- Proposed by: Claude Code
- Accepted by: the owner, in the Claude Code session of 2026-12-07 (split module 01 only, delete the full deck, Claude picks the wording)

## Context

`decks/01-foundations.pptx` had 889 slides and 14 MB. It was too long to study in one sitting or to share. The rule until now was one `.pptx` per module. A chapter shared on its own must still say that it belongs to module 01 of the path. Google Skills names the parts of a course "modules", while this repository calls a course a module and its parts chapters (`docs/glossary.md`). The course has 8 content modules plus an introduction, and chapter 9 of the guide is an own review, so "chapter N" is not "Google Skills module N".

## Decision

Module 01 is published as nine files in `decks/01-foundations/`, named `01-NN-<chapter>.pptx`, built from the same `content/01-foundations/` sources. `division_por_capitulo` in `deck.json` turns this on, and each chapter carries the exact title of its Google Skills module in `google_skills`. Each file keeps the real chapter number and gets:

- a cover with "Ruta Professional Cloud Developer | Módulo 01 Fundamentos | Capítulo N de 9", the chapter title and "En Google Skills: <module title>",
- an agenda with all nine chapters and the current one framed,
- the footer "Módulo 01 Fundamentos | Cap. N de 9: <title>" on every slide,
- a closing slide that names the next chapter and its file (the last chapter keeps the module's closing slide),
- a footnote for every term on its first mention in that file, also when another chapter defines it.

The build writes `decks/01-foundations/README.md` with the files in order. The template lint rule R1 rejects "capítulo N de M" and an agenda longer than the section breaks. The build drops only those two R1 errors on the generated cover, agenda and closing of a chapter file, because the numbers come from the chapter order in `deck.json`. Modules 02 to 06 keep one file each.

## Alternatives considered

- Keep the full deck and add the chapter files: no change for current links, but 14 MB more in Git LFS and two copies to keep in step. The owner chose to delete it.
- Number by Google Skills module: wrong for chapter 9 and depends on whether the introduction counts. The exact module title is shorter to verify.
- A `mapa_progreso` slide as the module map: the template allows at most 8 items and the module has 9 chapters.

## Consequences

Each chapter opens fast and can be shared alone. Slide numbers in `docs/reports/01-foundations-quiz.md` now name their chapter file. `build_decks.py --where`, `--show` and `--terms` need `--chapter N` for module 01. A citation `{lamina:01-foundations:id}` from another deck prints "N del archivo 01-NN-<chapter>.pptx". To undo, remove `division_por_capitulo` from `content/01-foundations/deck.json`, build again and delete `decks/01-foundations/`.
