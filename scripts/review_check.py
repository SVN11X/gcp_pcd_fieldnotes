#!/usr/bin/env python3
"""Verify each point of a pasted review against the current deck, git history and exported PDF.

Usage:
    python scripts/review_check.py --deck 03-functions --file revision.txt
    type revision.txt | python scripts/review_check.py --deck 03-functions

For each review item it reports "sigue igual", "ya corregido", "no existe en el mazo" or
"revisar a mano" (when no phrase is quoted), using inspect_deck.py --grep, which_build.py and
pdf_text.py.

Exit codes: 0 completed, 1 missing deck or input file.
"""

from __future__ import annotations

import argparse
import importlib.util
import re
import subprocess
import sys
from pathlib import Path
from typing import Any, Callable

from pptx import Presentation

ROOT = Path(__file__).resolve().parent.parent
SCRIPT_DIR = Path(__file__).resolve().parent
if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))

import build_decks as bd  # noqa: E402
import which_build  # noqa: E402

LIST_MARKER = re.compile(r"^\s*(?:\d+[.)]|[-*])\s+(.*)$")
SLIDE_NUM_PAT = re.compile(
    r"(?:\bl[aá]minas?\s+|\bslides?\s+|#)(\d+(?:\s*(?:,|y|-)\s*\d+)*)",
    re.IGNORECASE,
)
QUOTED_PAT = re.compile(r'"([^"]+)"|“([^”]+)”|«([^»]+)»|`([^`]+)`')
REPLACE_CONN = re.compile(
    r"^\s*(?:,|;)?\s*(?:por|en\s+(?:vez|lugar)\s+de|deber[ií]a\s+decir|debe\s+decir|->|→)\s*$",
    re.IGNORECASE,
)


def _load_template_module(path: Path, name: str) -> Any:
    spec = importlib.util.spec_from_file_location(name, path)
    if spec is None or spec.loader is None:
        raise ImportError(f"Cannot load template module {path}")
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


def _load_template_tools() -> tuple[Any, Any]:
    template = bd.template_dir(True)
    scripts_dir = template / "scripts"
    if str(scripts_dir) not in sys.path:
        sys.path.insert(0, str(scripts_dir))
    inspect_deck = _load_template_module(scripts_dir / "inspect_deck.py", "_template_inspect_deck")
    pdf_text = _load_template_module(scripts_dir / "pdf_text.py", "_template_pdf_text")
    return inspect_deck, pdf_text


def _expand_numbers(raw: str) -> list[int]:
    out: list[int] = []
    for part in re.split(r"\s*(?:,|y)\s*", raw.strip()):
        if not part:
            continue
        if "-" in part:
            a, _, b = part.partition("-")
            if a.strip().isdigit() and b.strip().isdigit():
                lo, hi = int(a.strip()), int(b.strip())
                if lo <= hi and hi - lo <= 50:
                    out.extend(range(lo, hi + 1))
                else:
                    out.extend([lo, hi])
        elif part.strip().isdigit():
            out.append(int(part.strip()))
    return out


def parse_review_items(text: str) -> list[dict[str, Any]]:
    """Split a pasted review into items and extract cited slide numbers and quoted phrases."""
    raw_lines = text.splitlines()
    blocks: list[str] = []
    has_markers = any(LIST_MARKER.match(ln) for ln in raw_lines)
    if has_markers:
        current: list[str] = []
        for ln in raw_lines:
            m = LIST_MARKER.match(ln)
            if m:
                if current:
                    blocks.append(" ".join(current).strip())
                current = [m.group(1).strip()]
            elif ln.strip() and current:
                current.append(ln.strip())
        if current:
            blocks.append(" ".join(current).strip())
    else:
        current = []
        for ln in raw_lines:
            if ln.strip():
                current.append(ln.strip())
            elif current:
                blocks.append(" ".join(current).strip())
                current = []
        if current:
            blocks.append(" ".join(current).strip())

    items: list[dict[str, Any]] = []
    for block in blocks:
        slides: list[int] = []
        for m in SLIDE_NUM_PAT.finditer(block):
            for n in _expand_numbers(m.group(1)):
                if n not in slides:
                    slides.append(n)
        matches = list(QUOTED_PAT.finditer(block))
        phrases: list[str] = []
        expected: list[str] = []
        skip_next = False
        for i, m in enumerate(matches):
            val = next(g for g in m.groups() if g is not None)
            if len(val.strip()) <= 1:
                continue
            if skip_next:
                expected.append(val)
                skip_next = False
                continue
            phrases.append(val)
            if i + 1 < len(matches):
                between = block[m.end() : matches[i + 1].start()]
                if REPLACE_CONN.match(between):
                    skip_next = True
        items.append({"text": block, "slides": slides, "phrases": phrases, "expected": expected})
    return items


def _find_in_deck(
    prs: Presentation,
    phrase: str,
    cited_slides: list[int],
    grep_fn: Callable[[Any, int, str], list[str]],
) -> list[str]:
    pattern = re.escape(phrase)
    ordered = [n for n in cited_slides if 1 <= n <= len(prs.slides)]
    seen = set(ordered)
    ordered.extend(n for n in range(1, len(prs.slides) + 1) if n not in seen)
    hits: list[str] = []
    for n in ordered:
        hits.extend(grep_fn(prs.slides[n - 1], n, pattern))
    return hits


def _find_in_pdf(pdf_pages: list[str] | None, phrase: str, cited_slides: list[int]) -> list[int]:
    if not pdf_pages:
        return []
    ordered = [n for n in cited_slides if 1 <= n <= len(pdf_pages)]
    if not ordered:
        ordered = list(range(1, len(pdf_pages) + 1))
    else:
        seen = set(ordered)
        ordered.extend(n for n in range(1, len(pdf_pages) + 1) if n not in seen)
    return [n for n in ordered if phrase in pdf_pages[n - 1]]


def check_item(
    item: dict[str, Any],
    prs: Presentation,
    repo: Path,
    deck: str,
    pdf_pages: list[str] | None,
    grep_fn: Callable[[Any, int, str], list[str]],
    history_cache: dict[str, list[str]],
) -> dict[str, Any]:
    """Classify one review item against the current deck, git history and optional PDF pages."""
    phrases = item["phrases"]
    cited = item["slides"]
    summary = item["text"][:80] + ("..." if len(item["text"]) > 80 else "")
    if not phrases:
        return {"verdict": "revisar a mano", "summary": summary, "detail": "sin frase citada"}

    statuses: list[str] = []
    details: list[str] = []
    for phrase in phrases:
        hits = _find_in_deck(prs, phrase, cited, grep_fn)
        pdf_hits = _find_in_pdf(pdf_pages, phrase, cited)
        if hits:
            statuses.append("sigue igual")
            slide_list = sorted({int(h.split(" | ", 1)[0]) for h in hits})
            loc = f"lámina {', '.join(map(str, slide_list))}"
            if pdf_hits:
                loc += f" (también en PDF {', '.join(map(str, pdf_hits[:3]))})"
            details.append(f'"{phrase}" en {loc}')
            continue

        if phrase not in history_cache:
            try:
                history_cache[phrase] = which_build.build_matches(repo, deck, [phrase])
            except subprocess.CalledProcessError:
                history_cache[phrase] = []
        old_builds = history_cache[phrase]
        if old_builds:
            statuses.append("ya corregido")
            parts = old_builds[0].split(None, 2)
            when = f"{parts[0]} ({parts[1]})" if len(parts) >= 2 else old_builds[0]
            note = f'"{phrase}" estuvo en {when}'
            for exp in item.get("expected", []):
                if _find_in_deck(prs, exp, cited, grep_fn):
                    note += f', ahora dice "{exp}"'
                    break
            details.append(note)
            continue

        statuses.append("no existe en el mazo")
        if pdf_hits:
            details.append(f'"{phrase}" solo aparece en el texto extraído del PDF (lámina {", ".join(map(str, pdf_hits[:3]))})')
        else:
            details.append(f'"{phrase}" no aparece ni en el mazo ni en commits anteriores')

    if "sigue igual" in statuses:
        verdict = "sigue igual"
    elif "ya corregido" in statuses:
        verdict = "ya corregido"
    else:
        verdict = "no existe en el mazo"

    return {"verdict": verdict, "summary": summary, "detail": "; ".join(details)}


def check_review(
    items: list[dict[str, Any]],
    prs: Presentation,
    repo: Path,
    deck: str,
    pdf_pages: list[str] | None = None,
    grep_fn: Callable[[Any, int, str], list[str]] | None = None,
) -> list[dict[str, Any]]:
    """Evaluate every parsed review item and return results in order."""
    if grep_fn is None:
        inspect_deck, _ = _load_template_tools()
        grep_fn = inspect_deck.grep_slide
    history_cache: dict[str, list[str]] = {}
    return [check_item(item, prs, repo, deck, pdf_pages, grep_fn, history_cache) for item in items]


def main() -> int:
    parser = argparse.ArgumentParser(description="Verifica puntos de una revisión contra el mazo actual, el historial y el PDF.")
    parser.add_argument("--deck", default="03-functions", help="Nombre del mazo en decks/ sin extensión. Por defecto 03-functions.")
    parser.add_argument("--file", type=Path, default=None, help="Archivo de texto con la revisión. Si se omite, lee de stdin.")
    parser.add_argument("--repo", type=Path, default=ROOT, help="Raíz del repositorio. Por defecto el padre de scripts/.")
    parser.add_argument("--pptx", type=Path, default=None, help="Archivo .pptx a revisar. Por defecto <repo>/decks/<deck>.pptx.")
    parser.add_argument("--no-pdf", action="store_true", help="No exporta ni lee el PDF con PowerPoint.")
    args = parser.parse_args()

    for stream in (sys.stdin, sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8")

    if args.file is not None:
        if not args.file.exists():
            print(f"ERROR No existe el archivo {args.file}.", file=sys.stderr)
            return 1
        review_text = args.file.read_text(encoding="utf-8")
    else:
        review_text = sys.stdin.read()

    pptx = args.pptx or (args.repo / "decks" / f"{args.deck}.pptx")
    if not pptx.exists():
        print(f"ERROR No existe el mazo {pptx}.", file=sys.stderr)
        return 1

    items = parse_review_items(review_text)
    if not items:
        print("No se encontraron puntos en la revisión.")
        return 0

    inspect_deck, pdf_text = _load_template_tools()
    pdf_pages: list[str] | None = None
    if not args.no_pdf:
        from pypdf import PdfReader  # noqa: E402

        reader = PdfReader(str(pdf_text.export_pdf(pptx)))
        pdf_pages = [p.extract_text() or "" for p in reader.pages]

    prs = Presentation(str(pptx))
    results = check_review(items, prs, args.repo, args.deck, pdf_pages=pdf_pages, grep_fn=inspect_deck.grep_slide)

    counts = {"sigue igual": 0, "ya corregido": 0, "no existe en el mazo": 0, "revisar a mano": 0}
    for idx, res in enumerate(results, 1):
        counts[res["verdict"]] += 1
        print(f"[{idx}] {res['verdict']} | {res['summary']} | {res['detail']}")

    summary = (
        f"Resumen: {counts['sigue igual']} sigue igual, "
        f"{counts['ya corregido']} ya corregido, "
        f"{counts['no existe en el mazo']} no existe en el mazo"
    )
    if counts["revisar a mano"]:
        summary += f", {counts['revisar a mano']} revisar a mano"
    print(summary)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
