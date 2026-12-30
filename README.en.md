[Lee esta página en español](README.md)

# gcp_pcd_fieldnotes

Spanish slide decks to study from zero the Google Cloud exam for developers.

![A question in English, one click marks the right answer and another shows the explanation.](docs/images/quiz.en.svg)

## The idea in one minute

You want to take the Professional Cloud Developer exam and start from zero. The documentation is huge and in English.

This repository, a folder with a history of changes, turns it into slides that explain one idea per click:

1. **📥 Get** the slide decks.
2. **📖 Study** a module in slideshow mode.
3. **❓ Answer** the question in English, as in the exam.
4. **✅ Check** the answer and read the explanation in Spanish.

It also helps people who teach. It is independent material, not affiliated with or endorsed by Google. It is a draft.

## Words you will find

| Word | What it means |
| --- | --- |
| Cloud | Computers of another company that you use over the internet. |
| Developer | A person who writes programs. |
| Module | A part of the course about one topic. |
| Git LFS | An add-on of Git to download large files. |
| Terminal | The window where you give orders with text. |

## Quick start

You need [Git](https://git-scm.com/downloads), [Git LFS](https://git-lfs.com/) and PowerPoint. Type in a terminal:

```bash
git lfs install
git clone https://github.com/SVN11X/gcp_pcd_fieldnotes
```

Open the files of `decks/` with PowerPoint in slideshow mode, so the clicks work. Module 01 comes as one file per chapter.

## One step further: what happens inside

![The content and the questions go into a program that builds the slide decks.](docs/images/build.en.svg)

The content and the questions go into a program that builds the slide decks. To build them again you need [Python](https://www.python.org/downloads/) 3.11 and a copy of [gcp-pptx-template](https://github.com/SVN11X/gcp-pptx-template), the design template, next to this folder, at the version that `templates/gcp-pptx-template.json` names:

```bash
pip install python-pptx lxml pillow fonttools
python scripts/build_decks.py
```

Some chapters are edited by hand in PowerPoint and the program does not overwrite them.

## Go deeper

| If you want to | Read |
| --- | --- |
| See every deck and the earlier detail | [Reference](docs/reference.md) |
| Understand how they are built | [How it works](docs/how-it-works.md) |
| Know the format of the content | [Deck format](docs/specs/deck-sources.md) |

## Contributing

Propose a task with the GitHub form. Changes follow `AGENTS.md` and `.github/pull_request_template.md`.

## License

The original text and the programs use the [CC BY 4.0](LICENSE) license. It does not cover the question bank in `content/question-bank/`, which comes from a third-party practice site, nor the names, logos and documentation of Google Cloud, nor the photos and icons of the template.

<details>
<summary>Repository standard (SVN11X/standards@v1.32.1, profile: docs)</summary>

`AGENTS.md` is generated, so do not edit it by hand. To regenerate it or run the check locally:

```bash
pip install pyyaml
git clone --depth 1 --branch v1.32.1 https://github.com/SVN11X/standards .standards
python .standards/scripts/standard.py agents .
python .standards/scripts/standard.py check .
```

</details>
