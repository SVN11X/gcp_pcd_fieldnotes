# 0003. Use a learning rhythm that helps attention

- Status: accepted
- Date: 2026-11-30
- Proposed by: Claude Code
- Accepted by: the owner, in the module 02 setup questions

## Context

The learner has attention deficit. The module 01 deck relied on three slide types, which made long chapters monotonous.

## Decision

Module 02 and later decks use blocks with a goal and a map, a pause every 15 minutes of estimated study, a prediction slide at most every 6 slides, a running case and badges for content beyond the course. They also use the new slide types of gcp-pptx-template: `prediccion`, `flujo_eventos`, `arbol_decision`, `codigo_paso`, `pausa` and `mapa_progreso`. The format is in `docs/specs/deck-sources.md`.

## Alternatives considered

- Keeping the module 01 format: predictable, but monotonous.
- Splitting decks into many small files: more files to open and no shared map.

## Consequences

Decks are longer because of the pause and map slides. The build enforces the rhythm. Older decks keep working because blocks and rhythm are optional.
