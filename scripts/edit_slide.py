#!/usr/bin/env python3
"""Edit a field of a slide by its id without opening the JSON file.

Usage:
    python scripts/edit_slide.py c02-trigger-roles titular "texto nuevo"
    python scripts/edit_slide.py c02-trigger-roles tarjetas.0.detalle "texto nuevo" --deck 03-functions
    python scripts/edit_slide.py c02-trigger-roles pasos.0.comando '["cmd1", "cmd2"]' --json

Finds the slide across content/<deck>/ (chapter files, block files and deck.json) and updates the
target field with UTF-8 encoding and LF line endings. Fails if the id or field does not exist.

Exit codes: 0 updated, 1 slide id, field or value error.
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parent.parent
CONTENT = ROOT / "content"


def deck_folders(content: Path, deck_name: str | None) -> list[Path]:
    """Return deck directories inside content, filtered by deck_name when given."""
    dirs = sorted(p for p in content.iterdir() if p.is_dir() and (p / "deck.json").exists())
    if deck_name:
        return [d for d in dirs if d.name == deck_name]
    return dirs


def iter_slides(data: Any) -> list[dict[str, Any]]:
    """Collect slide and own-quiz dicts from a deck, chapter or block JSON object."""
    if not isinstance(data, dict):
        return []
    found: list[dict[str, Any]] = []
    for key in ("inicio", "final", "laminas", "quiz"):
        for item in data.get(key) or []:
            if isinstance(item, dict):
                found.append(item)
    for block in data.get("bloques") or []:
        if isinstance(block, dict):
            for item in block.get("laminas") or []:
                if isinstance(item, dict):
                    found.append(item)
            for item in block.get("quiz") or []:
                if isinstance(item, dict):
                    found.append(item)
    return found


def find_slide(content: Path, slide_id: str, deck_name: str | None) -> tuple[list[tuple[Path, Path, Any, dict[str, Any]]], str | None]:
    """Locate every slide matching slide_id across matching decks."""
    dirs = deck_folders(content, deck_name)
    if deck_name and not dirs:
        return [], f"No existe el mazo '{deck_name}' en {content}."
    matches: list[tuple[Path, Path, Any, dict[str, Any]]] = []
    for deck_dir in dirs:
        for json_path in sorted(deck_dir.rglob("*.json")):
            data = json.loads(json_path.read_text(encoding="utf-8"))
            for slide in iter_slides(data):
                if slide.get("id") == slide_id:
                    matches.append((deck_dir, json_path, data, slide))
    return matches, None


def update_field(slide: dict[str, Any], field: str, raw_value: str, as_json: bool) -> tuple[bool, str | None]:
    """Update a dotted/indexed field on slide in place, validating keys, indices and type."""
    parts = field.split(".")
    if not all(parts):
        return False, f"Campo inválido: '{field}'."
    cur: Any = slide
    for part in parts[:-1]:
        if isinstance(cur, dict):
            if part not in cur:
                return False, f"El campo '{part}' no existe. Campos disponibles: {', '.join(sorted(cur.keys()))}."
            cur = cur[part]
        elif isinstance(cur, list):
            if not part.isdigit():
                return False, f"Se esperaba un índice numérico en '{part}', no una clave."
            idx = int(part)
            if not 0 <= idx < len(cur):
                return False, f"Índice {idx} fuera de rango (0..{len(cur) - 1})."
            cur = cur[idx]
        else:
            return False, f"No se puede entrar en '{part}' porque el valor padre es {type(cur).__name__}."

    leaf = parts[-1]
    if isinstance(cur, dict):
        if leaf not in cur:
            return False, f"El campo '{leaf}' no existe en '{slide.get('id')}'. Campos disponibles: {', '.join(sorted(cur.keys()))}."
        old_val = cur[leaf]
    elif isinstance(cur, list):
        if not leaf.isdigit():
            return False, f"Se esperaba un índice numérico en '{leaf}', no una clave."
        idx = int(leaf)
        if not 0 <= idx < len(cur):
            return False, f"Índice {idx} fuera de rango (0..{len(cur) - 1})."
        old_val = cur[idx]
    else:
        return False, f"No se puede editar '{leaf}' porque el valor padre es {type(cur).__name__}."

    if as_json:
        try:
            new_val = json.loads(raw_value)
        except json.JSONDecodeError as exc:
            return False, f"JSON inválido para --json: {exc}"
    else:
        if not isinstance(old_val, str):
            return False, (
                f"El campo '{field}' es {type(old_val).__name__}, no texto. "
                "Usa --json o apunta a un subcampo de texto."
            )
        new_val = raw_value

    if isinstance(cur, dict):
        cur[leaf] = new_val
    else:
        cur[int(leaf)] = new_val
    return True, None


def main() -> int:
    parser = argparse.ArgumentParser(description="Edita un campo de una lámina por su id.")
    parser.add_argument("slide_id", help="Identificador de la lámina, por ejemplo c02-trigger-roles.")
    parser.add_argument("field", help="Campo o ruta con puntos, por ejemplo titular o tarjetas.0.detalle.")
    parser.add_argument("value", help="Nuevo valor de texto (o JSON si pasas --json).")
    parser.add_argument("--deck", help="Nombre del mazo en content/, por ejemplo 03-functions.")
    parser.add_argument("--content", type=Path, default=CONTENT, help="Carpeta content/.")
    parser.add_argument("--json", action="store_true", help="Interpreta el valor como JSON.")
    args = parser.parse_args()

    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8")

    matches, err = find_slide(args.content, args.slide_id, args.deck)
    if err:
        print(f"ERROR {err}", file=sys.stderr)
        return 1
    if not matches:
        print(f"ERROR No existe ninguna lámina con id '{args.slide_id}'.", file=sys.stderr)
        return 1
    if len(matches) > 1:
        decks = sorted({d.name for d, _, _, _ in matches})
        print(
            f"ERROR El id '{args.slide_id}' aparece {len(matches)} veces (mazos: {', '.join(decks)}). Usa --deck.",
            file=sys.stderr,
        )
        return 1

    _, json_path, data, slide = matches[0]
    ok, field_err = update_field(slide, args.field, args.value, args.json)
    if not ok:
        print(f"ERROR {field_err}", file=sys.stderr)
        return 1

    json_path.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")
    rel = json_path.relative_to(args.content) if json_path.is_relative_to(args.content) else json_path
    print(f"{rel.as_posix()} | {args.slide_id}.{args.field} actualizado")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
