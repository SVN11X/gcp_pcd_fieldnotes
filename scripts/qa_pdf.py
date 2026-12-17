#!/usr/bin/env python3
"""Automated PDF and visual PNG quality checks for built .pptx study decks.

Usage:
    python scripts/qa_pdf.py --deck 06-gemini --out decks/06-gemini.pdf
    python scripts/qa_pdf.py --pptx decks/06-gemini.pptx --png-dir tmp/png

Checks performed on the exported PDF and rendered slide PNGs:
1. No duplicate button/navigation text runs (including hidden 1.2pt PDF runs) for
   "Ver pregunta", "Ver reto", or "Repasa lámina <N>" on any page.
2. Every "Repasa lámina <N>" reference is within [1, total_pages].
3. Visual scan of rendered PNGs (at 100 DPI via pdftoppm) for anomalous solid-black
   regions (pure near-black RGB <= 12 blocks >= 14x14 px) indicating broken shapes,
   connectors, or SVG/vector rendering failures. Photos of 1.5 in or more per side are
   skipped, because their dark areas are content. Icons stay checked.
4. No command line of a terminal breaks inside a word or a flag, such as `--user`
   shown as `-` and `-user`. A break at a space between words is allowed.
"""

from __future__ import annotations

import argparse
import re
import shutil
import subprocess
import sys
import tempfile
import time
from pathlib import Path
from typing import Any

from PIL import Image
from pptx import Presentation
from pypdf import PdfReader

ROOT = Path(__file__).resolve().parent.parent
DECKS_DIR = ROOT / "decks"

LINK_RE = re.compile(r"(Ver pregunta|Ver reto|Repasa l[aá]mina\s+(\d+))", re.IGNORECASE)
REPASA_RE = re.compile(r"Repasa l[aá]mina\s+(\d+)", re.IGNORECASE)
BAD_HYPHEN_RE = re.compile(r"\bup-?todate\b", re.IGNORECASE)
BAD_PDF_CHARS = ("\ufffd", "\u2011", "\u2010", "\u2012", "\u00ad", "\u25a1", "\u200b")

PS_EXPORT_PDF = r"""
param([string]$Src, [string]$Out)
$ErrorActionPreference = "Stop"
$app = New-Object -ComObject PowerPoint.Application
$pres = $app.Presentations.Open($Src, $true, $false, $false)
try { $pres.SaveAs($Out, 32) }
finally {
    $pres.Close()
    if ($app.Presentations.Count -eq 0) { $app.Quit() }
}
"""


def export_pdf(pptx: Path, out_pdf: Path) -> Path:
    """Export PPTX to PDF using PowerPoint COM (Windows) or LibreOffice."""
    out_pdf.parent.mkdir(parents=True, exist_ok=True)
    if sys.platform == "win32":
        with tempfile.TemporaryDirectory() as tmp:
            ps1 = Path(tmp) / "export_pdf.ps1"
            ps1.write_text(PS_EXPORT_PDF, encoding="utf-8")
            cmd = [
                "powershell", "-NoProfile", "-ExecutionPolicy", "Bypass",
                "-File", str(ps1), "-Src", str(pptx.resolve()), "-Out", str(out_pdf.resolve()),
            ]
            for _ in range(4):
                proc = subprocess.run(cmd, capture_output=True, text=True, check=False)
                if proc.returncode == 0:
                    return out_pdf
                if "0x80010001" not in proc.stderr and "rejected" not in proc.stderr.lower():
                    raise RuntimeError(f"PowerPoint PDF export failed: {proc.stderr.strip()}")
                time.sleep(4)
            raise RuntimeError("PowerPoint remained busy after 4 attempts")
    soffice = shutil.which("soffice") or shutil.which("libreoffice")
    if not soffice:
        raise RuntimeError("Neither PowerPoint COM nor LibreOffice (soffice) is available for PDF export")
    proc = subprocess.run(
        [soffice, "--headless", "--convert-to", "pdf", "--outdir", str(out_pdf.parent), str(pptx.resolve())],
        capture_output=True, text=True, check=False,
    )
    if proc.returncode != 0:
        raise RuntimeError(f"LibreOffice PDF export failed: {proc.stderr.strip()}")
    generated = out_pdf.parent / f"{pptx.stem}.pdf"
    if generated.resolve() != out_pdf.resolve():
        generated.replace(out_pdf)
    return out_pdf


def check_pdf_links(pdf_path: Path) -> list[str]:
    """Check extracted PDF text for duplicate navigation buttons or out-of-range slide links."""
    reader = PdfReader(str(pdf_path))
    total = len(reader.pages)
    errors: list[str] = []
    for pno, page in enumerate(reader.pages, 1):
        ghost_hits: list[str] = []
        run_entries: list[tuple[float, float, str]] = []

        def visitor(text: str, _cm: Any, tm: Any, _fd: Any, font_size: float) -> None:
            stripped = text.strip()
            if not stripped:
                return
            if LINK_RE.search(stripped) and font_size < 4.0:
                ghost_hits.append(f"{stripped} ({font_size:.1f}pt)")
            run_entries.append((round(float(tm[4]), 1), round(float(tm[5]), 1), stripped))

        page.extract_text(visitor_text=visitor)
        if ghost_hits:
            errors.append(f"PDF página {pno}: texto fantasma duplicado en enlace ({', '.join(ghost_hits)})")

        full_text = page.extract_text() or ""
        counts: dict[str, int] = {}
        for line in full_text.splitlines():
            for m in LINK_RE.finditer(line):
                key = " ".join(m.group(1).lower().split())
                counts[key] = counts.get(key, 0) + 1
        for key, cnt in counts.items():
            if cnt > 1:
                errors.append(f"PDF página {pno}: texto de botón '{key}' aparece {cnt} veces")

        for m in REPASA_RE.finditer(full_text):
            target = int(m.group(1))
            if not 1 <= target <= total:
                errors.append(f"PDF página {pno}: 'Repasa lámina {target}' fuera de rango [1, {total}]")
    return errors


def _load_design_module() -> Any | None:
    """Import gcp_design from the pinned template checkout if present."""
    for cand in (ROOT.parent / "gcp-pptx-template" / "scripts", ROOT / ".template" / "scripts"):
        if (cand / "gcp_design.py").exists():
            if str(cand) not in sys.path:
                sys.path.insert(0, str(cand))
            import gcp_design as gd  # noqa: PLC0415

            return gd
    return None


COMMAND_SHAPE_RE = re.compile(r"^Terminal code( step| fix| solution| before)?( \d+)?$")


def _command_lines(slide: Any) -> list[str]:
    """Command lines of the terminals of a slide, one per paragraph, without the prompt."""
    lines: list[str] = []
    for shape in slide.shapes:
        if shape.has_text_frame and COMMAND_SHAPE_RE.match(shape.name):
            for para in shape.text_frame.paragraphs:
                text = " ".join(para.text.split())
                if text:
                    lines.append(text[2:] if text.startswith("$ ") else text)
    return lines


def find_midtoken_breaks(page_text: str, commands: list[str]) -> list[str]:
    """Commands the PDF breaks inside a token: the end of one row glued to the next row, without a space, is in the command."""
    rows = [" ".join(r.split()) for r in page_text.splitlines() if r.strip()]
    rows = [r[2:] if r.startswith("$ ") else r for r in rows]
    found: list[str] = []
    for cmd in commands:
        if any(cmd in r for r in rows):
            continue
        for a, b in zip(rows, rows[1:]):
            a_end = " ".join(a.split(" ")[-2:])
            head = b.split(" ")[0]
            if a_end + head in cmd and f"{a.split(' ')[-1]} {head}" not in cmd:
                found.append(f"{a.split(' ')[-1]}|{head}")
                break
    return found


def check_command_wraps(pdf_path: Path, pptx_path: Path) -> list[str]:
    """Flag terminal commands that the exported PDF breaks inside a word or a flag."""
    reader = PdfReader(str(pdf_path))
    prs = Presentation(str(pptx_path))
    errors: list[str] = []
    for pno, (page, slide) in enumerate(zip(reader.pages, prs.slides), 1):
        commands = _command_lines(slide)
        if not commands:
            continue
        for brk in find_midtoken_breaks(page.extract_text() or "", commands):
            errors.append(f"PDF página {pno}: un comando se corta dentro de una palabra en '{brk}'. Pártelo con \\ en un espacio")
    return errors


def check_pdf_text_integrity(pdf_path: Path, pptx_path: Path) -> list[str]:
    """Verify PDF text has no corrupted Unicode characters, truncated pills, or dropped flow subtitles."""
    reader = PdfReader(str(pdf_path))
    prs = Presentation(str(pptx_path))
    gd = _load_design_module()
    errors: list[str] = []
    for pno, page in enumerate(reader.pages, 1):
        full_text = page.extract_text() or ""
        norm_pdf = " ".join(full_text.split())
        for ch in BAD_PDF_CHARS:
            if ch in full_text:
                errors.append(f"PDF página {pno}: carácter Unicode problemático U+{ord(ch):04X}")
        if BAD_HYPHEN_RE.search(full_text):
            errors.append(f"PDF página {pno}: secuencia tipográfica corrupta ('up-todate')")
        if pno <= len(prs.slides):
            slide = prs.slides[pno - 1]
            flow_cards = [s for s in slide.shapes if s.name.startswith("Flow node ")]
            for shp in slide.shapes:
                if not shp.has_text_frame:
                    continue
                txt = " ".join(shp.text_frame.text.split())
                if not txt:
                    continue
                if txt.startswith("Concepto clave:") and "Concepto clave:" not in norm_pdf:
                    errors.append(f"PDF página {pno}: desapareció el bloque inferior 'Concepto clave:'")
                elif shp.name == "Term footnote":
                    prefix = txt.split(":", 1)[0].strip()
                    if prefix and f"{prefix}:" not in norm_pdf:
                        errors.append(f"PDF página {pno}: desapareció la nota al pie '{prefix}:'")
                elif shp.name.startswith("!!Badge ") and shp.name.endswith(" text"):
                    if txt not in norm_pdf:
                        errors.append(f"PDF página {pno}: insignia '{txt}' no aparece íntegra en el PDF")
                    if gd is not None:
                        run = next((r for p in shp.text_frame.paragraphs for r in p.runs if r.font.size), None)
                        if run is not None:
                            tw = gd.text_width_in(txt, run.font.size.pt, run.font.name) / gd.MEASURE_SAFETY
                            bw = shp.width / 914400
                            if tw > bw + 0.04:
                                errors.append(f"PPTX página {pno}: insignia '{txt}' desborda su caja ({tw:.2f} > {bw:.2f} in)")
                elif shp.name.startswith("Progress title "):
                    if txt not in norm_pdf:
                        errors.append(f"PDF página {pno}: etiqueta stepper '{txt}' desapareció del PDF")
                    sx0, sx1 = shp.left / 914400, (shp.left + shp.width) / 914400
                    if gd is not None and (sx0 < gd.X0 - 0.02 or sx1 > gd.X1 + 0.02):
                        errors.append(f"PPTX página {pno}: etiqueta stepper '{txt}' invade margen lateral")
                elif flow_cards and shp.name == "" and shp.top > min(c.top for c in flow_cards):
                    # Verify flow node subtitle (detalle) sits inside one of the Flow node cards and appears in PDF
                    scx = shp.left + shp.width / 2
                    scy = shp.top + shp.height / 2
                    in_card = any(c.left <= scx <= c.left + c.width and c.top <= scy <= c.top + c.height for c in flow_cards)
                    if in_card and txt not in norm_pdf:
                        errors.append(f"PDF página {pno}: desapareció subtítulo de nodo '{txt}'")
    return errors


def detect_black_block(
    png_path: Path, threshold: int = 4, block: int = 16, skip: list[tuple[int, int, int, int]] | None = None
) -> tuple[int, int] | None:
    """Return (x, y) if an anomalous contiguous pure-black block (>= block x block px) exists.

    Pixels inside a skip box (x0, y0, x1, y1) never count as black: dark areas of a photo are content.
    """
    skip = skip or []
    with Image.open(png_path) as im:
        rgb = im.convert("RGB")
        w, h = rgb.size
        raw = rgb.tobytes()

    # Exact DP maximal pure-black square detector
    dp_prev = [0] * w
    for y in range(h):
        row_offset = y * w * 3
        dp_cur = [0] * w
        for x in range(w):
            i = row_offset + x * 3
            if (
                raw[i] <= threshold and raw[i + 1] <= threshold and raw[i + 2] <= threshold
                and not any(x0 <= x < x1 and y0 <= y < y1 for x0, y0, x1, y1 in skip)
            ):
                if x == 0 or y == 0:
                    s = 1
                else:
                    s = 1 + min(dp_prev[x], dp_cur[x - 1], dp_prev[x - 1])
                dp_cur[x] = s
                if s >= block:
                    return (x - block + 1, y - block + 1)
        dp_prev = dp_cur
    return None


def render_pdf_pngs(pdf_path: Path, png_dir: Path, dpi: int = 100) -> list[Path]:
    """Render all PDF pages to PNG via pdftoppm and return sorted paths."""
    pdftoppm = shutil.which("pdftoppm")
    if not pdftoppm:
        raise RuntimeError("pdftoppm is not installed or not in PATH")
    png_dir.mkdir(parents=True, exist_ok=True)
    for old in png_dir.glob("page-*.png"):
        old.unlink()
    prefix = png_dir / "page"
    proc = subprocess.run(
        [pdftoppm, "-png", "-r", str(dpi), str(pdf_path), str(prefix)],
        capture_output=True, text=True, check=False,
    )
    if proc.returncode != 0:
        raise RuntimeError(f"pdftoppm failed: {proc.stderr.strip()}")
    return sorted(png_dir.glob("page-*.png"))


PHOTO_MIN_SIDE_EMU = 1371600  # 1.5 in: photos are larger, icons are smaller and keep the check


def photo_boxes(pptx_path: Path) -> list[list[tuple[float, float, float, float]]]:
    """Per slide, the boxes of large images as fractions of the slide (x0, y0, x1, y1)."""
    prs = Presentation(str(pptx_path))
    sw, sh = prs.slide_width, prs.slide_height
    slides: list[list[tuple[float, float, float, float]]] = []
    for slide in prs.slides:
        boxes = []
        for shape in slide.shapes:
            if shape.width is None or shape.height is None:
                continue
            if min(shape.width, shape.height) < PHOTO_MIN_SIDE_EMU:
                continue
            if not shape._element.xpath(".//a:blip"):
                continue
            boxes.append((shape.left / sw, shape.top / sh, (shape.left + shape.width) / sw, (shape.top + shape.height) / sh))
        slides.append(boxes)
    return slides


def check_png_black_regions(pngs: list[Path], pptx_path: Path | None = None) -> list[str]:
    """Scan rendered PDF PNGs for solid pure-black regions outside the photos of each slide."""
    errors: list[str] = []
    boxes = photo_boxes(pptx_path) if pptx_path else []
    for n, png in enumerate(pngs):
        skip: list[tuple[int, int, int, int]] = []
        if n < len(boxes):
            with Image.open(png) as im:
                w, h = im.size
            skip = [(int(a * w), int(b * h), int(c * w) + 1, int(d * h) + 1) for a, b, c, d in boxes[n]]
        hit = detect_black_block(png, skip=skip)
        if hit is not None:
            errors.append(f"PNG {png.name}: región negra sólida anómala en pixel {hit}")
    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description="QA automático de exportación PDF y PNGs renderizados.")
    parser.add_argument("--deck", help="Nombre del mazo en decks/, por ejemplo 06-gemini.")
    parser.add_argument("--pptx", type=Path, help="Ruta directa al .pptx si no se usa --deck.")
    parser.add_argument("--out", type=Path, help="Ruta de salida para el PDF exportado.")
    parser.add_argument("--png-dir", type=Path, help="Carpeta para los PNG exportados por pdftoppm.")
    parser.add_argument("--dpi", type=int, default=100, help="Resolución para pdftoppm (por defecto 100).")
    parser.add_argument("--skip-png-scan", action="store_true", help="Omite pdftoppm y escaneo visual PNG.")
    args = parser.parse_args()

    pptx = args.pptx or (DECKS_DIR / f"{args.deck}.pptx" if args.deck else None)
    if pptx is None or not pptx.exists():
        print(f"No se encontró el archivo PPTX: {pptx}", file=sys.stderr)
        return 1

    out_pdf = args.out or (Path(tempfile.gettempdir()) / f"{pptx.stem}-qa.pdf")
    export_pdf(pptx, out_pdf)
    errors = check_pdf_links(out_pdf)
    errors.extend(check_pdf_text_integrity(out_pdf, pptx))
    errors.extend(check_command_wraps(out_pdf, pptx))

    pngs: list[Path] = []
    if not args.skip_png_scan:
        png_dir = args.png_dir or (Path(tempfile.gettempdir()) / f"{pptx.stem}-qa-png")
        pngs = render_pdf_pngs(out_pdf, png_dir, dpi=args.dpi)
        errors.extend(check_png_black_regions(pngs, pptx))

    for err in errors:
        print(f"ERROR {err}")
    print(f"QA PDF {pptx.name}: {len(PdfReader(str(out_pdf)).pages)} páginas, {len(pngs)} PNGs, {len(errors)} errores.")
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
