#!/usr/bin/env python3
"""Stream and filter the PCD question bank without loading large JSON files into context.

Usage:
    python scripts/qb_query.py --ids Q15,Q348
    python scripts/qb_query.py --search "Cloud Run" --limit 5
    python scripts/qb_query.py --ids 158 --format verbatim

Reads content/question-bank/para_ia/preguntas.jsonl line by line.
Exit codes: 0 at least one match printed, 1 no matches or input error.
"""

from __future__ import annotations

import argparse
import html
import json
import re
import sys
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parent.parent
DEFAULT_BANK = ROOT / "content" / "question-bank" / "para_ia" / "preguntas.jsonl"
TAG_RE = re.compile(r"<[^>]+>")


def parse_ids(raw: str | None) -> set[int]:
    """Parse comma-separated question numbers such as 'Q15,348' into ints."""
    if not raw:
        return set()
    ids: set[int] = set()
    for token in raw.split(","):
        cleaned = token.strip().upper().lstrip("Q")
        if not cleaned:
            continue
        if not cleaned.isdigit():
            raise ValueError(f"ID de pregunta inválido: '{token.strip()}'.")
        ids.add(int(cleaned))
    return ids


def clean_text(raw: str, raw_html: str = "") -> str:
    """Return clean single-line text, falling back to stripped HTML when empty."""
    base = raw.strip() if raw and raw.strip() else html.unescape(TAG_RE.sub(" ", raw_html or ""))
    return " ".join(base.split())


def to_compact(record: dict[str, Any]) -> dict[str, Any]:
    """Project a full JSONL question record into a compact dictionary."""
    q = record.get("question") or {}
    stem = clean_text(q.get("text", ""), q.get("html", ""))
    choices = [
        {"letter": c.get("letter", ""), "text": clean_text(c.get("text", ""), c.get("html", ""))}
        for c in record.get("choices") or []
    ]
    ans = record.get("answer") or {}
    expl = record.get("explanation") or {}
    return {
        "number": int(record["number"]),
        "answer": list(ans.get("choices") or []),
        "question": stem,
        "choices": choices,
        "attribution": ans.get("attribution", ""),
        "explanation": clean_text(expl.get("text", ""), expl.get("html", "")),
    }


def matches_record(record: dict[str, Any], target_ids: set[int], needle: str | None) -> bool:
    """Return True when record satisfies both --ids and --search filters when supplied."""
    if target_ids and int(record.get("number", -1)) not in target_ids:
        return False
    if needle:
        q = record.get("question") or {}
        haystack = [q.get("text", ""), *(c.get("text", "") for c in record.get("choices") or [])]
        if needle not in "\n".join(haystack).lower():
            return False
    return True


def stream_matches(bank_path: Path, target_ids: set[int], search: str | None, limit: int | None) -> list[dict[str, Any]]:
    """Stream bank_path line by line and return matching compact records up to limit."""
    needle = search.lower() if search else None
    results: list[dict[str, Any]] = []
    seen_ids: set[int] = set()
    with bank_path.open("r", encoding="utf-8") as fh:
        for line in fh:
            line = line.strip()
            if not line:
                continue
            record = json.loads(line)
            if not matches_record(record, target_ids, needle):
                continue
            compact = to_compact(record)
            results.append(compact)
            seen_ids.add(compact["number"])
            if limit is not None and len(results) >= limit:
                break
            if target_ids and not needle and len(seen_ids) >= len(target_ids):
                break
    return results


def format_compact(item: dict[str, Any]) -> str:
    """Format one compact question block (~6 lines, minimal tokens)."""
    ans = ",".join(item["answer"]) or "-"
    lines = [f"Q{item['number']} [bank: {ans}] {item['question']}"]
    for c in item["choices"]:
        lines.append(f"  {c['letter']}. {c['text']}")
    return "\n".join(lines)


def format_verbatim(item: dict[str, Any]) -> str:
    """Format one question with full explanation and attribution."""
    lines = [format_compact(item), f"  Source: {item['attribution'] or '-'}"]
    if item["explanation"]:
        lines.append(f"  Bank explanation: {item['explanation']}")
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description="Consulta compacta en streaming del banco de preguntas PCD.")
    parser.add_argument("--ids", help="Lista de números de pregunta separados por coma, ej. Q15,Q348.")
    parser.add_argument("--search", help="Texto a buscar (case-insensitive) en enunciado y opciones.")
    parser.add_argument("--format", choices=("compact", "verbatim", "json"), default="compact", help="Formato de salida.")
    parser.add_argument("--limit", type=int, default=None, help="Máximo de resultados a mostrar.")
    parser.add_argument("--bank", type=Path, default=DEFAULT_BANK, help="Ruta alternativa a preguntas.jsonl.")
    args = parser.parse_args()

    if not args.ids and not args.search:
        print("Indica --ids o --search para filtrar el banco.", file=sys.stderr)
        return 1
    if args.limit is not None and args.limit <= 0:
        print("--limit debe ser mayor que 0.", file=sys.stderr)
        return 1
    if not args.bank.exists():
        print(f"No existe el archivo del banco: {args.bank}", file=sys.stderr)
        return 1
    try:
        target_ids = parse_ids(args.ids)
    except ValueError as err:
        print(err, file=sys.stderr)
        return 1

    results = stream_matches(args.bank, target_ids, args.search, args.limit)
    if not results:
        print("Sin coincidencias en el banco.", file=sys.stderr)
        return 1
    if args.format == "json":
        payload = [{k: v for k, v in r.items() if k in ("number", "answer", "question", "choices")} for r in results]
        print(json.dumps(payload, ensure_ascii=False, indent=2))
    elif args.format == "verbatim":
        print("\n\n".join(format_verbatim(item) for item in results))
    else:
        print("\n\n".join(format_compact(item) for item in results))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
