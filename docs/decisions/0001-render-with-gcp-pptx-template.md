# 0001. Render the decks with gcp-pptx-template and a quiz slide type

- Status: accepted
- Date: 2026-11-29
- Proposed by: Claude Code
- Accepted by: the owner, in the setup questions of the first session (quiz type added to gcp-pptx-template)

## Context

The owner wants extensive, animated decks that follow gcp-pptx-template, and practice questions at the end of each submodule with the answer, the explanation and the slide where the concept is. The template had no slide for an exam question with click reveals and a link to another slide.

## Decision

Write the decks as JSON in `content/` and render them with the template's `render_deck()`. Add a `quiz` slide type, slide `id`s and `referencias` to the template itself (SVN11X/gcp-pptx-template pull request 2), so other study decks can use it. Pin the template commit in `templates/gcp-pptx-template.json` and check it in the build.

## Alternatives considered

- A local extension that patches the renderer from this repository: no change to the template, but it depends on private functions and would break silently.
- Writing slides by hand in PowerPoint: no checks, and 500 slides would drift in style.

## Consequences

Every deck gets the template's masters, motion, footnotes and lint for free. The build needs a clone of the template at the pinned commit. Moving the lock to `main` after the pull request is merged undoes the dependency on the branch.
