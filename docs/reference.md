# Reference

The detail of the earlier README of gcp_pcd_fieldnotes, kept word for word. The short pages are [README.md](../README.md), in Spanish, and [README.en.md](../README.en.md), in English. Paths written as code start at the root of the repository.

Spanish study decks for the Google Cloud Professional Cloud Developer exam, one per module of the learning path (module 01 comes as one file per chapter), with exam-style questions placed where each concept is taught. Independent study material, not affiliated with or endorsed by Google.

## For whom

People preparing the Professional Cloud Developer exam who start from zero, and teachers who want slides that explain one idea per click and end each topic with practice questions.

## Use it

Open the decks in `decks/` with PowerPoint (slideshow mode, so the click reveals and transitions play). They are stored with Git LFS: run `git lfs install` once before cloning.

To build them again you need Python 3.11 and a clone of [gcp-pptx-template](https://github.com/SVN11X/gcp-pptx-template) next to this folder at the commit in `templates/gcp-pptx-template.json`:

```bash
pip install python-pptx lxml pillow fonttools
python scripts/build_decks.py
```

`python scripts/build_decks.py --check` runs the content checks without the template. Set `GCP_PPTX_TEMPLATE` when the template lives elsewhere.

## Decks

| Deck | Source | Status |
|---|---|---|
| Overview of the certification and the path | `content/00-overview/` | 51 slides, five chapters |
| Module 01: Developing Applications with Google Cloud, Foundations | `content/01-foundations/` | 1279 slides in nine chapter files in `decks/01-foundations/` (chapters 1 and 2 edited in PowerPoint), 241 questions |
| Module 02: Application Development, Orchestration and Events | `content/02-orchestration/` | 320 slides, four chapters, 12 questions |
| Module 03: Developing Serverless Applications with Cloud Run Functions | `content/03-functions/` | 613 slides, six chapters, 27 questions |
| Module 04: Developing Containerized Applications on Google Cloud | `content/04-containers/` | 221 slides, three chapters, 18 questions |
| Module 05: Developing Applications with Cloud Run on Google Cloud, Fundamentals | `content/05-cloud-run/` | 240 slides, four chapters, 22 questions |
| Module 06: Integrate Applications with Gemini on Google Cloud | `content/06-gemini/` | 182 slides, four chapters, 20 practice questions |
| Module 07: Deploy Kubernetes Applications on Google Cloud | `content/07-kubernetes/` | 620 slides, six chapters, 52 questions |
| Module 08: Develop Serverless Applications on Cloud Run | `content/08-serverless/` | 257 slides, six chapters, 25 questions |
| Module 09: Develop and Secure APIs with Apigee X | `content/09-apis/` | 376 slides, seven chapters, 31 questions |
| HipLocal case study, across modules | `content/10-hiplocal/` | 207 slides, six chapters, 25 questions |

Each quiz slide shows the question in English, as in the exam. Click 1 marks the right answer, click 2 shows the Spanish explanation and a button to the slide that teaches the concept. When the source of the question marked another answer, the slide says so, and each `docs/reports/<deck>-quiz.md` report lists every case for review with the slide of each question.

## How it works

`docs/how-it-works.md` explains the main flow from start to finish, each part with its path, where to start reading and how to check that it works.

## Status

Draft. Overview and modules 01 to 06 are ready, the remaining modules follow in path order.

## Layout

- `content/`: deck sources, one folder per module with one JSON file per chapter, and the question bank in `content/question-bank/`.
- `decks/`: the generated `.pptx` decks (Git LFS). Module 01 is split by chapter in `decks/01-foundations/`, with a README that lists the files in order.
- `scripts/`: the build and content checks.
- `figures/`: original figures with their sources.
- `bibliography/`: official references.
- `templates/`: the pinned gcp-pptx-template commit.
- `docs/`: goals, how it works, glossary, assumptions, decisions, specs and generated quiz reports.

## Contributing

Tasks use the Task issue form. Pull requests follow `.github/pull_request_template.md`. Rules for people and AI tools are in `AGENTS.md`.

## Standard

This repository follows `SVN11X/standards@v1` with the `docs` profile. `AGENTS.md` is generated, so do not edit it by hand. To regenerate it or run the check locally:

```bash
pip install pyyaml
git clone --depth 1 --branch v1.32.1 https://github.com/SVN11X/standards .standards
python .standards/scripts/standard.py agents .
python .standards/scripts/standard.py check .
```

## License

The original text of the decks and the scripts are under CC BY 4.0 (see `LICENSE`). The license does not cover the question bank in `content/question-bank/`, which comes from a third-party practice site and was supplied by the owner, nor Google Cloud names, logos and documentation, which belong to Google LLC, nor the photos and icons of gcp-pptx-template, which keep their own licenses and credits.
