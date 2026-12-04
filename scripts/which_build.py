#!/usr/bin/env python3
"""Find the committed deck builds that show every given phrase.

Usage:
    python scripts/which_build.py "frase uno" "frase dos"
    python scripts/which_build.py "frase uno" --deck 03-functions --repo <ruta>

Lists, newest first, the commits that changed decks/<deck>.pptx and whose committed deck shows every
phrase, with the commit, its date, the number of slides and the subject. Reads the pointer files that
Git LFS stores and smudges them to the real deck before reading the slides. --deck defaults to
03-functions and --repo to the repository root, the parent of scripts/.

Exit codes: 0 at least one build matches, 1 none does.
"""

from __future__ import annotations

import argparse
import io
import subprocess
import sys
from pathlib import Path

from pptx import Presentation

ROOT = Path(__file__).resolve().parent.parent
LFS_POINTER = b"version https://git-lfs"


def run_git(repo: Path, *args: str, input_bytes: bytes | None = None) -> bytes:
    return subprocess.run(["git", "-C", str(repo), *args], input=input_bytes, capture_output=True, check=True).stdout


def read_deck(data: bytes) -> tuple[str, int]:
    """Every text frame and every table cell of every slide, joined with newlines, and the slide count."""
    prs = Presentation(io.BytesIO(data))
    out: list[str] = []
    for slide in prs.slides:
        for shape in slide.shapes:
            if shape.has_text_frame:
                out.append(shape.text_frame.text)
            if shape.has_table:
                for row in shape.table.rows:
                    for cell in row.cells:
                        out.append(cell.text_frame.text)
    return "\n".join(out), len(prs.slides)


def build_matches(repo: Path, deck: str, phrases: list[str]) -> list[str]:
    path = f"decks/{deck}.pptx"
    log = run_git(repo, "log", "--format=%h%x09%ad%x09%s", "--date=short", "--", path).decode("utf-8")
    lines: list[str] = []
    for entry in log.splitlines():
        if not entry.strip():
            continue
        commit, date, subject = entry.split("\t", 2)
        data = run_git(repo, "show", f"{commit}:{path}")
        if data.startswith(LFS_POINTER):
            data = run_git(repo, "lfs", "smudge", input_bytes=data)
        text, count = read_deck(data)
        if all(phrase in text for phrase in phrases):
            lines.append(f"{commit} {date} {count} láminas {subject}")
    return lines


def main() -> int:
    parser = argparse.ArgumentParser(description="Busca los commits cuyo mazo commiteado muestra todas las frases dadas.")
    parser.add_argument("phrases", nargs="+", help="Frases que debe mostrar la misma versión del mazo.")
    parser.add_argument("--deck", default="03-functions", help="Nombre del mazo en decks/ sin la extensión. Por defecto 03-functions.")
    parser.add_argument("--repo", type=Path, default=ROOT, help="Raíz del repositorio. Por defecto la carpeta padre de scripts/.")
    args = parser.parse_args()

    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")

    matches = build_matches(args.repo, args.deck, args.phrases)
    if not matches:
        print("Ninguna versión del mazo tiene todas las frases.")
        return 1
    print("\n".join(matches))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
