# tests

Regression tests of `scripts/build_decks.py`.

- Goes here: one script per build feature in `tests/cases/case_<topic>.py`. It builds a small deck in a temporary folder and checks the result with `assert`.
- Does not go here: deck content, generated decks or reports.
- Run them all with `python -m unittest discover -s tests` from the repository root. Each script also runs alone with `python tests/cases/<file>.py`.
