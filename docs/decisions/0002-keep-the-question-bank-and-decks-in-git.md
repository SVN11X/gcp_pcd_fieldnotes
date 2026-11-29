# 0002. Keep the question bank in git and the decks in Git LFS

- Status: accepted
- Date: 2026-11-29
- Proposed by: Claude Code
- Accepted by: the owner, in the setup questions of the first session

## Context

The question bank (379 questions exported from a practice site) feeds the quiz slides and, later, a website in this repository. The generated decks are larger than 5 MB with photos. The repository is public.

## Decision

Commit the bank unchanged in `content/question-bank/` and never edit or remove it. Quiz entries point to its questions by number. Commit the generated `.pptx` files in `decks/` with Git LFS. Generated decks are committed, against the usual rule for generated files, so the owner can open them without building.

## Alternatives considered

- Keeping the bank outside git or ignored: protects third-party text in a public repository, but the owner needs it in the repository for the future website.
- Publishing the decks only as release files: lighter, but the owner chose LFS.

## Consequences

The decks and the bank stay together and reproducible. The README states that the license does not cover the bank. Anyone cloning needs `git lfs install`. A build after any content change must commit the new decks.
