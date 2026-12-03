"""Check that review_check.py classifies pasted review points as sigue igual, ya corregido or no existe en el mazo."""
import os
import subprocess
import sys
import tempfile
from pathlib import Path

from pptx import Presentation
from pptx.util import Inches

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts"))


def make_deck(path: Path, texts: list[str]) -> None:
    prs = Presentation()
    for text in texts:
        slide = prs.slides.add_slide(prs.slide_layouts[6])
        slide.shapes.add_textbox(Inches(1), Inches(1), Inches(4), Inches(1)).text_frame.text = text
    prs.save(str(path))


def git(repo: Path, *args: str) -> str:
    env = {
        **os.environ,
        "GIT_AUTHOR_NAME": "t",
        "GIT_AUTHOR_EMAIL": "t@example.com",
        "GIT_COMMITTER_NAME": "t",
        "GIT_COMMITTER_EMAIL": "t@example.com",
    }
    return subprocess.run(
        ["git", "-C", str(repo), *args],
        capture_output=True,
        text=True,
        encoding="utf-8",
        env=env,
        check=True,
    ).stdout.strip()


REVIEW = """
1. Lámina 1: cambiar "Situación actual" por "Primera generación".
2. Lámina 2: todavía dice "Bug persistente".
3. Lámina 2: dice "eventoS" con S mayúscula.
4. Lámina 1: revisar el contraste visual.
""".strip()

with tempfile.TemporaryDirectory() as tmp:
    repo = Path(tmp)
    git(repo, "init", "-q")
    (repo / "decks").mkdir()
    target = repo / "decks" / "99-test.pptx"
    make_deck(target, ["Situación actual", "Bug persistente"])
    git(repo, "add", ".")
    git(repo, "commit", "-q", "-m", "old build")
    old_commit = git(repo, "rev-parse", "--short", "HEAD")

    make_deck(target, ["Primera generación", "Bug persistente"])
    git(repo, "commit", "-q", "-am", "new build")

    env = {**os.environ, "PYTHONIOENCODING": "utf-8"}
    stdin_run = subprocess.run(
        [sys.executable, str(ROOT / "scripts" / "review_check.py"), "--repo", str(repo), "--deck", "99-test", "--no-pdf"],
        input=REVIEW,
        capture_output=True,
        text=True,
        encoding="utf-8",
        env=env,
    )
    assert stdin_run.returncode == 0, stdin_run.stderr + stdin_run.stdout
    lines = stdin_run.stdout.strip().splitlines()
    assert "[1] ya corregido" in lines[0] and old_commit in lines[0], lines
    assert "[2] sigue igual" in lines[1] and "2" in lines[1], lines
    assert "[3] no existe en el mazo" in lines[2], lines
    assert "[4] revisar a mano" in lines[3], lines
    assert "Resumen: 1 sigue igual, 1 ya corregido, 1 no existe en el mazo, 1 revisar a mano" in lines[-1], lines

    review_file = repo / "review.txt"
    review_file.write_text(REVIEW, encoding="utf-8", newline="\n")
    file_run = subprocess.run(
        [
            sys.executable,
            str(ROOT / "scripts" / "review_check.py"),
            "--repo",
            str(repo),
            "--deck",
            "99-test",
            "--file",
            str(review_file),
            "--no-pdf",
        ],
        capture_output=True,
        text=True,
        encoding="utf-8",
        env=env,
    )
    assert file_run.returncode == 0 and file_run.stdout == stdin_run.stdout, file_run.stdout + file_run.stderr

    # Verify PDF-only match note via check_review
    import review_check as rc  # noqa: E402

    items = rc.parse_review_items(REVIEW)
    results = rc.check_review(
        items,
        Presentation(str(target)),
        repo,
        "99-test",
        pdf_pages=["Primera generación", "dice eventoS en PDF"],
    )
    assert results[2]["verdict"] == "no existe en el mazo", results[2]
    assert "PDF" in results[2]["detail"], results[2]
