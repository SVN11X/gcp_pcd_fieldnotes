#!/usr/bin/env python3
"""Inspect deck slides, indices, terms and source matches without loading whole chapter JSONs.

Usage:
    python scripts/inspect_deck.py --deck 04-containers --index
    python scripts/inspect_deck.py --deck 04-containers --slide c01-fotolab-problem
    python scripts/inspect_deck.py --deck 04-containers --slide 90
    python scripts/inspect_deck.py --deck 04-containers --grep "Q364"

Exit codes: 0 success, 1 deck, slide or pattern error.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Any

SCRIPTS_DIR = Path(__file__).resolve().parent
if str(SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_DIR))

import build_decks as bd  # noqa: E402


def build_rendered_index(deck_dir: Path, chapter: int | None = None) -> tuple[dict[str, Any], list[dict[str, Any]], dict[int, list[str]]]:
    """Assemble a deck and return (spec, rendered_slides, terms_by_slide_index)."""
    bank, assets = bd.load_bank()
    origins: list[dict[str, str]] = []
    spec, _, _ = bd.assemble(deck_dir, bank, assets, chapter, origins)
    gl = bd.load_renderer()
    slides = bd.numbered_slides(spec, origins, gl)
    _, _, first_idx = bd.place_terms(spec["laminas"], spec["terminos"])
    terms_by_idx: dict[int, list[str]] = {}
    for term, slide_idx in first_idx.items():
        terms_by_idx.setdefault(slide_idx, []).append(term)
    return spec, slides, terms_by_idx


def cmd_index(deck_name: str, slides: list[dict[str, Any]], terms_by_idx: dict[int, list[str]]) -> int:
    """Print one compact line per rendered slide with its glossary terms."""
    for s in slides:
        lam = s["lam"]
        title = bd.re.sub(r"\[\[|\]\]|\{\{|\}\}", "", lam.get("titular") or lam.get("titulo") or lam.get("subtema") or lam["tipo"])
        terms = terms_by_idx.get(s["indice"], []) if s["tipo"] not in ("quiz (answer)", "quiz (options)") else []
        term_str = ", ".join(terms) if terms else "-"
        print(f"#{s['numero']} | {s['archivo']} | {s['id'] or '-'} | {s['tipo']} | {title} | {term_str}")
    return 0


def cmd_slide(deck_name: str, target: str, slides: list[dict[str, Any]], terms_by_idx: dict[int, list[str]]) -> int:
    """Print the single matching slide JSON (including notes) by rendered number or slide id."""
    matches: list[dict[str, Any]] = []
    if target.isdigit():
        num = int(target)
        matches = [s for s in slides if s["numero"] == num]
    else:
        matches = [s for s in slides if s["id"] == target or s["lam"].get("id") == target]
    if not matches:
        print(f"No existe la lámina '{target}' en {deck_name}.", file=sys.stderr)
        return 1
    first = matches[0]
    nums = ",".join(str(m["numero"]) for m in matches)
    terms = terms_by_idx.get(first["indice"], [])
    payload = {k: v for k, v in first["lam"].items() if not k.startswith("_")}
    print(f"# {deck_name} #{nums} | archivo: {first['archivo']} | bloque: {first['bloque'] or '-'} | tipo: {first['tipo']} | glosario: {', '.join(terms) or '-'}")
    print(json.dumps(payload, ensure_ascii=False, indent=2))
    return 0


def _locate_slide_for_line(data: Any, text: str, line_no: int) -> str:
    """Best-effort slide id near line_no inside a deck JSON file."""
    lines = text.splitlines()
    for i in range(min(line_no - 1, len(lines) - 1), -1, -1):
        m = re.search(r'"id"\s*:\s*"([^"]+)"', lines[i])
        if m:
            return m.group(1)
    if isinstance(data, dict) and data.get("laminas"):
        return str(data["laminas"][0].get("id") or data.get("titulo") or "-")
    return "-"


def cmd_grep(deck_dir: Path, pattern: str) -> int:
    """Search regex pattern across content/<deck> JSON files with file:line, slide_id and snippet."""
    try:
        rx = re.compile(pattern, re.IGNORECASE)
    except re.error as err:
        print(f"Patrón regex inválido '{pattern}': {err}", file=sys.stderr)
        return 1
    hits = 0
    for path in sorted(deck_dir.rglob("*.json")):
        text = path.read_text(encoding="utf-8")
        data = json.loads(text)
        rel = (path.relative_to(bd.ROOT) if path.is_relative_to(bd.ROOT) else path.relative_to(deck_dir.parent)).as_posix()
        for line_no, line in enumerate(text.splitlines(), 1):
            if rx.search(line):
                sid = _locate_slide_for_line(data, text, line_no)
                snippet = " ".join(line.strip().split())
                if len(snippet) > 120:
                    snippet = snippet[:117] + "..."
                print(f"{rel}:{line_no} | {sid} | {snippet}")
                hits += 1
    if not hits:
        print(f"Sin coincidencias para '{pattern}' en {deck_dir.name}.", file=sys.stderr)
        return 1
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="Inspección compacta e indexada de un mazo en content/.")
    parser.add_argument("--deck", required=True, help="Nombre del mazo en content/, por ejemplo 04-containers.")
    parser.add_argument("--chapter", type=int, default=None, help="Limitar al capítulo N (con --index o --slide).")
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--index", action="store_true", help="Tabla compacta de 1 línea por lámina.")
    group.add_argument("--slide", help="Imprime solo el JSON fuente y notas de un slide_id o número de lámina.")
    group.add_argument("--grep", help="Busca un patrón regex en los JSON del mazo.")
    args = parser.parse_args()

    deck_dir = bd.CONTENT / args.deck
    if not (deck_dir / "deck.json").exists():
        print(f"No existe el mazo '{args.deck}' en {bd.CONTENT}.", file=sys.stderr)
        return 1
    if args.grep is not None:
        return cmd_grep(deck_dir, args.grep)
    _, slides, terms_by_idx = build_rendered_index(deck_dir, args.chapter)
    if args.index:
        return cmd_index(args.deck, slides, terms_by_idx)
    return cmd_slide(args.deck, args.slide, slides, terms_by_idx)


if __name__ == "__main__":
    raise SystemExit(main())
