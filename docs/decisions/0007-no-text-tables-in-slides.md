# 0007. No text tables in slides

- Status: accepted
- Date: 2026-12-08
- Proposed by: Claude Code
- Accepted by: the owner, in the Claude Code session of 2026-12-08 ("también se debe generar algo para evitar las slides aburridas que había antes si las comparas con las nuevas que hice yo")

## Context

The owner said the generated decks had "cuadros de excel que no quiero verlos en mis presentaciones" and redid module 01 chapters 1 and 2 by hand (decision 0005). A comparison of the owner's files with a build of the same chapters from JSON shows what changed: all 5 text tables and all 7 comparison panels made of text rows became drawings, charts or icon cards, a "Concepto clave" bar closes every slide, and about 50 new slides add analogies, real code and console screenshots. `docs/specs/slide-style.md` records the comparison. The `AGENTS.md` quality rules still allowed "tablas directas".

## Decision

- `lint_deck.py` rejects a new `tabla` slide. The 39 tables of the decks that CI lints strictly (01-foundations, 05-cloud-run and 06-gemini) are listed in `TABLE_DEBT` until each is converted. The older decks (00 to 04) are linted with `--warn-only` in CI, so their tables show as errors that do not block.
- `lint_deck.py` warns about a `concepto_visual` without `hallazgo` and a `tarjetas` without `idea_clave`. A warning and not an error, because 24 slides of the strict decks lack it today.
- `docs/specs/slide-style.md` says what to use instead, with the owner's slides as examples. `AGENTS.md` REGLA 3 points to it.

## Alternatives considered

- Only a written guide: nothing stops the next generated table.
- Reject the takeaway gap too: CI would fail until 24 sentences are written.
- Convert every table first: 105 tables across all decks would hold back the rule. They can be converted one by one now that no new one can appear.

## Consequences

A writer, person or AI, has to draw a comparison instead of typing it in rows. Converting a listed table means removing its id from `TABLE_DEBT` in the same change. The same day the owner asked to convert the 39 listed tables. Once they were converted, `TABLE_DEBT` was removed and the rule applies to every table. The owner then asked to convert the 66 tables of decks 00 to 04 too, and since that change CI lints every deck strictly. To undo, delete the `tabla` rule from `lint_deck.py`.
