# decks

The generated study decks, one `.pptx` per module, stored with Git LFS.

- Goes here: the output of `python scripts/build_decks.py`, named like its source folder, for example `01-foundations.pptx`.
- Does not go here: hand-edited slides. Change the JSON in `content/` and build again, or the next build overwrites the edit.
- Naming: `NN-short-name.pptx`, matching `content/NN-short-name/`.
