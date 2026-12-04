"""Check that which_build.py finds the commits whose committed deck shows every given phrase."""
import os
import subprocess
import sys
import tempfile
from pathlib import Path

from pptx import Presentation
from pptx.util import Inches

ROOT = Path(__file__).resolve().parents[2]


def deck(path, texts):
    prs = Presentation()
    for text in texts:
        slide = prs.slides.add_slide(prs.slide_layouts[6])
        slide.shapes.add_textbox(Inches(1), Inches(1), Inches(4), Inches(1)).text_frame.text = text
    prs.save(str(path))


def git(repo, *args):
    env = {**os.environ, "GIT_AUTHOR_NAME": "t", "GIT_AUTHOR_EMAIL": "t@example.com", "GIT_COMMITTER_NAME": "t", "GIT_COMMITTER_EMAIL": "t@example.com"}
    return subprocess.run(["git", "-C", str(repo), *args], capture_output=True, text=True, encoding="utf-8", env=env, check=True).stdout.strip()


with tempfile.TemporaryDirectory() as tmp:
    repo = Path(tmp)
    git(repo, "init", "-q")
    (repo / "decks").mkdir()
    target = repo / "decks" / "99-test.pptx"
    deck(target, ["Situación actual", "Mapa viejo"])
    git(repo, "add", ".")
    git(repo, "commit", "-q", "-m", "old build")
    old = git(repo, "rev-parse", "--short", "HEAD")
    deck(target, ["Primera generación", "Mapa nuevo", "Tercera lámina"])
    git(repo, "commit", "-q", "-am", "new build")
    new = git(repo, "rev-parse", "--short", "HEAD")

    def run(*args):
        env = {**os.environ, "PYTHONIOENCODING": "utf-8"}
        return subprocess.run([sys.executable, str(ROOT / "scripts" / "which_build.py"), "--repo", str(repo), "--deck", "99-test", *args],
                              capture_output=True, text=True, encoding="utf-8", env=env)

    found = run("Situación actual", "Mapa viejo")
    assert found.returncode == 0, found.stderr
    lines = found.stdout.strip().splitlines()
    assert len(lines) == 1 and lines[0].startswith(old) and "2 láminas" in lines[0] and "old build" in lines[0], lines

    newer = run("Mapa nuevo")
    assert newer.stdout.strip().splitlines()[0].startswith(new) and "3 láminas" in newer.stdout, newer.stdout

    missing = run("Situación actual", "Mapa nuevo")
    assert missing.returncode == 1 and "ninguna" in missing.stdout.lower(), missing.stdout
