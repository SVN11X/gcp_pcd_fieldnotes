#!/usr/bin/env python3
"""Repository-local extensions to the pinned gcp-pptx-template renderer.

Adds:
1. Local repository image loading and in-memory .webp -> PNG conversion with
   bibliography/image-sources.json credit tracking inside Deck.photo().
2. High-contrast badges and borders on r_responsibility() (fixing CI/CD layer
   distinction in PDF exports without violating ux_lint R17).
3. Native PowerPoint diagram renderers inside r_concept() full-width mode:
   - visual.estados       (state machine with labeled transitions)
   - visual.barras_tiempo (backoff + jitter timeline bars)
   - visual.comparador    (two-column flow/block comparison with examples)
   - visual.estructuras   (hash table O(1), linked list O(n), 2D array)
   - visual.cluster       (control plane, arrow and 1 to 3 nodes with Pod chips)
   - visual.ui_mockup     (graceful degradation browser UI mockup)
   - visual.http_codes    (retryable vs non-retryable HTTP status matrix)
"""

from __future__ import annotations

import io
import json
from pathlib import Path
from typing import Any

from PIL import Image
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE, MSO_SHAPE_TYPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.oxml.ns import qn
from pptx.util import Inches, Pt


def _load_image_bib(repo_root: Path) -> dict[str, dict[str, Any]]:
    bib_path = repo_root / "bibliography" / "image-sources.json"
    if not bib_path.exists():
        return {}
    try:
        data = json.loads(bib_path.read_text(encoding="utf-8"))
        return data if isinstance(data, dict) else {}
    except Exception:
        return {}


def _image_stream_and_size(path: Path) -> tuple[Any, tuple[int, int]]:
    """Return (file path or PNG BytesIO, (w, h)), converting .webp/alpha cleanly."""
    with Image.open(path) as im:
        size = im.size
        needs_convert = path.suffix.lower() == ".webp" or im.mode in ("RGBA", "LA", "PA") or "transparency" in im.info
        if not needs_convert:
            return str(path), size
        if im.mode in ("RGBA", "LA", "PA") or "transparency" in im.info:
            rgba = im.convert("RGBA")
            bg = Image.new("RGB", rgba.size, (255, 255, 255))
            bg.paste(rgba, mask=rgba.split()[3])
            out_im = bg
        else:
            out_im = im.convert("RGB")
        buf = io.BytesIO()
        out_im.save(buf, format="PNG")
        buf.seek(0)
        return buf, size


def _badge_fill_fg(d: Any, col: str) -> tuple[RGBColor, RGBColor]:
    if col == "yellow":
        return RGBColor(0x9A, 0x50, 0x00), RGBColor(0xFF, 0xFF, 0xFF)
    if col == "blue":
        return d.C["text_blue"], RGBColor(0xFF, 0xFF, 0xFF)
    if col == "green":
        return d.C["text_green"], RGBColor(0xFF, 0xFF, 0xFF)
    if col == "red":
        return d.C["text_red"], RGBColor(0xFF, 0xFF, 0xFF)
    return d.C["bg_cover"], RGBColor(0xFF, 0xFF, 0xFF)


def _draw_states(gl: Any, d: Any, deck: Any, slide: Any, x: float, y: float, w: float, h: float, spec: dict[str, Any]) -> list[Any]:
    """Full-width state machine diagram (e.g. Circuit Breaker: Cerrado -> Abierto -> Semiabierto)."""
    states = spec.get("nodos") or spec.get("estados") or []
    transitions = spec.get("transiciones") or []
    out = [d.rect(slide, x, y, w, h, fill=d.C["bg_architecture"], line=d.C["border"], line_pt=1.0, radius=0.16, label="Visual states panel")]
    if not states:
        return out
    n = len(states)
    gap = 0.90
    has_ret = bool(spec.get("retorno"))
    card_h = h - (0.98 if has_ret else 0.40)
    card_w = (w - 0.44 - gap * (n - 1)) / n
    cy = y + 0.20
    centers: list[tuple[float, float]] = []
    for idx, st in enumerate(states):
        col = gl.color_name(st.get("color"), gl.CHAPTER_COLORS[idx % 4])
        cx = x + 0.22 + idx * (card_w + gap)
        centers.append((cx + card_w / 2, cy + card_h))
        fill_bg = d.tint(d.C[col], 0.92)
        out.append(d.rect(slide, cx, cy, card_w, card_h, fill=fill_bg, line=d.C[col], line_pt=1.5, radius=0.12, label=f"Visual state card {idx + 1}"))
        bf, bfg = _badge_fill_fg(d, col)
        badge_txt = str(st.get("estado") or st.get("titulo") or f"Estado {idx + 1}")
        pw = min(card_w - 0.80, d.pill_width(badge_txt, 11.0, pad=0.14))
        out += deck.symbol(slide, st.get("icono", "circle"), cx + 0.16, cy + 0.16, 0.38, col)
        out.append(d.pill(slide, cx + 0.62, cy + 0.19, badge_txt, bf, bfg, w=pw, h=0.32, size=11.0, label_name=f"Visual state badge {idx + 1}"))
        detail = str(st.get("detalle") or "")
        ex = str(st.get("ejemplo") or "")
        det_h = (card_h - 1.38) if ex else (card_h - 0.78)
        out.append(d.text(slide, cx + 0.18, cy + 0.64, card_w - 0.36, det_h, detail, 13.0, d.C["text_primary"], "medium", anchor=MSO_ANCHOR.MIDDLE, label=f"Visual state det {idx + 1}"))
        if ex:
            out.append(d.rect(slide, cx + 0.16, cy + card_h - 0.64, card_w - 0.32, 0.48, fill=d.C["bg_content"], line=d.C[col], line_pt=0.75, radius=0.08, label=f"Visual state exbox {idx + 1}"))
            out.append(d.text(slide, cx + 0.24, cy + card_h - 0.64, card_w - 0.48, 0.48, ex, 12.0, d.C["text_secondary"], "regular", anchor=MSO_ANCHOR.MIDDLE, label=f"Visual state ex {idx + 1}"))
        if idx < n - 1:
            ax1 = cx + card_w + 0.08
            ax2 = cx + card_w + gap - 0.08
            ay = cy + card_h * 0.48
            out.append(d.line(slide, ax1, ay, ax2, ay, d.C["text_blue"], 2.25, arrow=True, label=f"Visual conn {idx + 1}"))
            if idx < len(transitions) and transitions[idx]:
                out.append(d.text(slide, cx + card_w + 0.04, ay - 0.58, gap - 0.08, 0.50, str(transitions[idx]), 10.0, d.C["text_primary"], "semibold", PP_ALIGN.CENTER, MSO_ANCHOR.BOTTOM, label=f"Visual trans {idx + 1}"))
    if has_ret:
        ry = cy + card_h + 0.12
        ret_txt = str(spec["retorno"])
        out.append(d.rect(slide, x + 0.22, ry, w - 0.44, 0.46, fill=d.C["bg_content"], line=d.C["border"], line_pt=1.0, radius=0.10, label="Visual state return box"))
        out.append(d.text(slide, x + 0.36, ry, w - 0.72, 0.46, ret_txt, 12.0, d.C["text_primary"], "medium", PP_ALIGN.CENTER, MSO_ANCHOR.MIDDLE, label="Visual state return"))
    return out


def _draw_barras_tiempo(gl: Any, d: Any, deck: Any, slide: Any, x: float, y: float, w: float, h: float, spec: dict[str, Any]) -> list[Any]:
    """Full-width horizontal timeline bars for Backoff + Jitter."""
    clientes = spec.get("clientes") or []
    escala = spec.get("escala") or ["0 s", "1 s", "2 s", "4 s", "Tope 32 s"]
    out = [d.rect(slide, x, y, w, h, fill=d.C["bg_architecture"], line=d.C["border"], line_pt=1.0, radius=0.16, label="Visual timeline panel")]
    bx, bw = x + 0.22, w - 0.44
    # Header bar
    nota_top = str(spec.get("titulo") or "Espera exponencial + variación aleatoria (jitter) para no chocar en el mismo segundo")
    out.append(d.rect(slide, bx, y + 0.16, bw, 0.42, fill=d.C["bg_content"], line=d.C["border"], line_pt=0.75, radius=0.10, label="Visual timeline head"))
    out.append(d.text(slide, bx + 0.16, y + 0.16, bw - 0.32, 0.42, nota_top, 12.0, d.C["text_primary"], "semibold", anchor=MSO_ANCHOR.MIDDLE, label="Visual timeline headtxt"))
    # Lanes
    lbl_w = 1.90
    track_x = bx + lbl_w + 0.16
    track_w = bw - lbl_w - 0.32
    lane_y0 = y + 0.72
    lane_area_h = h - 1.24
    n = max(1, len(clientes))
    lane_gap = 0.14
    lane_h = (lane_area_h - lane_gap * (n - 1)) / n
    for idx, cl in enumerate(clientes):
        col = gl.color_name(cl.get("color"), gl.CHAPTER_COLORS[idx % 4])
        ly = lane_y0 + idx * (lane_h + lane_gap)
        out.append(d.rect(slide, bx, ly, bw, lane_h, fill=d.C["bg_content"], line=d.C["border"], line_pt=0.75, radius=0.10, label=f"Visual lane {idx + 1}"))
        out.append(d.text(slide, bx + 0.14, ly + 0.04, lbl_w - 0.14, lane_h - 0.08, str(cl.get("nombre", f"Cliente {idx + 1}")), 12.0, d.C["text_primary"], "semibold", anchor=MSO_ANCHOR.MIDDLE, label=f"Visual lane lbl {idx + 1}"))
        bf, bfg = _badge_fill_fg(d, col)
        bars = []
        for bi, bar in enumerate(cl.get("barras") or []):
            start = max(0.0, min(0.95, float(bar.get("inicio", 0.0))))
            span = max(0.06, min(1.0 - start, float(bar.get("ancho", 0.15))))
            bars.append((bi, start, start + span, str(bar.get("texto", ""))))
        # Pack overlapping horizontal bars onto stacked vertical tracks inside the lane
        tracks: list[list[tuple[int, float, float, str]]] = []
        track_ends: list[float] = []
        for item in bars:
            placed = False
            for ti, end_pos in enumerate(track_ends):
                if item[1] >= end_pos + 0.01:
                    tracks[ti].append(item)
                    track_ends[ti] = item[2]
                    placed = True
                    break
            if not placed:
                tracks.append([item])
                track_ends.append(item[2])
        nt = max(1, len(tracks))
        tgap = 0.06
        bh = min(0.36, (lane_h - 0.12 - tgap * (nt - 1)) / nt)
        total_bars_h = nt * bh + tgap * (nt - 1)
        y_start = ly + (lane_h - total_bars_h) / 2
        for ti, tr in enumerate(tracks):
            ry = y_start + ti * (bh + tgap)
            for bi, start, end, btxt in tr:
                rx = track_x + start * track_w
                rw = (end - start) * track_w
                out.append(d.pill(slide, rx, ry, btxt, bf, bfg, w=rw, h=bh, size=10.0, label_name=f"Visual bar {idx + 1}.{bi + 1}"))
    # Scale axis at bottom
    ay = y + h - 0.42
    out.append(d.line(slide, track_x, ay, track_x + track_w, ay, d.C["text_secondary"], 1.25, arrow=True, label="Visual time axis"))
    for si, lab in enumerate(escala):
        frac = si / max(1, len(escala) - 1)
        sx = track_x + frac * (track_w - 0.85)
        out.append(d.text(slide, sx, ay + 0.02, 0.90, 0.28, str(lab), 10.5, d.C["text_secondary"], "mono", PP_ALIGN.CENTER, label=f"Visual scale {si + 1}"))
    return out


def _draw_comparador(gl: Any, d: Any, deck: Any, slide: Any, x: float, y: float, w: float, h: float, spec: dict[str, Any]) -> list[Any]:
    """Full-width 2-panel side-by-side structured comparison with steps and concrete examples."""
    panels = spec.get("paneles") or []
    out = [d.rect(slide, x, y, w, h, fill=d.C["bg_architecture"], line=d.C["border"], line_pt=1.0, radius=0.16, label="Visual compare panel")]
    if len(panels) < 2:
        return out
    gap = 0.48
    cw = (w - 0.44 - gap) / 2
    ch = h - 0.40
    cy = y + 0.20
    for idx, pan in enumerate(panels[:2]):
        col = gl.color_name(pan.get("color"), "blue" if idx == 0 else "green")
        cx = x + 0.22 + idx * (cw + gap)
        out.append(d.rect(slide, cx, cy, cw, ch, fill=d.C["bg_content"], line=d.C[col], line_pt=1.5, radius=0.12, label=f"Visual cmp card {idx + 1}"))
        bf, bfg = _badge_fill_fg(d, col)
        tag = str(pan.get("etiqueta") or pan.get("titulo") or "")
        out += deck.symbol(slide, pan.get("icono", "compare_arrows"), cx + 0.18, cy + 0.16, 0.36, col)
        pw = min(cw - 0.82, d.pill_width(tag, 10.5, pad=0.14))
        out.append(d.pill(slide, cx + 0.62, cy + 0.19, tag, bf, bfg, w=pw, h=0.30, size=10.5, label_name=f"Visual cmp pill {idx + 1}"))
        steps = pan.get("pasos") or []
        nodes = (pan.get("nodos") or [])[:4]
        ex = str(pan.get("ejemplo") or "")
        body_y = cy + 0.60
        body_h = ch - (1.28 if ex else 0.72)
        if len(nodes) >= 2:
            n_nd = len(nodes)
            slot = (cw - 0.36) / n_nd
            cap_h = 0.50
            isize = min(0.78, max(0.56, body_h - cap_h - 0.30))
            flow_h = isize + 0.08 + cap_h
            iy = body_y + max(0.0, (body_h - flow_h) / 2)
            ncx = [cx + 0.18 + slot * (ni + 0.5) for ni in range(n_nd)]
            for ni, nd in enumerate(nodes):
                out += deck.symbol(slide, nd.get("icono", "circle"), ncx[ni] - isize / 2, iy, isize, col, label=f"Visual cmp node chip {idx + 1}.{ni + 1}")
                out.append(d.text(slide, ncx[ni] - slot / 2 + 0.04, iy + isize + 0.08, slot - 0.08, cap_h, str(nd.get("texto", "")), 12.0, d.C["text_primary"], "medium", PP_ALIGN.CENTER, MSO_ANCHOR.TOP, label=f"Visual cmp node text {idx + 1}.{ni + 1}"))
                # Arrows only for a real sequence. Parallel traits joined by arrows would read as steps.
                if pan.get("secuencia") and ni < n_nd - 1:
                    ax1 = ncx[ni] + isize / 2 + 0.08
                    ax2 = ncx[ni + 1] - isize / 2 - 0.08
                    out.append(d.line(slide, ax1, iy + isize / 2, ax2, iy + isize / 2, d.C[col], 2.0, arrow=True, label=f"Visual cmp node arrow {idx + 1}.{ni + 1}"))
        elif steps:
            n_st = len(steps)
            sgap = 0.10
            sh = (body_h - sgap * (n_st - 1)) / n_st
            for si, st in enumerate(steps):
                sy = body_y + si * (sh + sgap)
                out.append(d.rect(slide, cx + 0.18, sy, cw - 0.36, sh, fill=d.tint(d.C[col], 0.92), line=d.C[col], line_pt=0.75, radius=0.08, label=f"Visual cmp step {idx + 1}.{si + 1}"))
                out.append(d.text(slide, cx + 0.28, sy + 0.02, cw - 0.56, sh - 0.04, str(st), 12.0, d.C["text_primary"], "medium", anchor=MSO_ANCHOR.MIDDLE, label=f"Visual cmp stxt {idx + 1}.{si + 1}"))
        if ex:
            out.append(d.rect(slide, cx + 0.18, cy + ch - 0.58, cw - 0.36, 0.44, fill=d.C["bg_architecture"], line=d.C["border"], line_pt=0.75, radius=0.08, label=f"Visual cmp exbox {idx + 1}"))
            out.append(d.text(slide, cx + 0.26, cy + ch - 0.58, cw - 0.52, 0.44, ex, 12.0, d.C["text_secondary"], "regular", anchor=MSO_ANCHOR.MIDDLE, label=f"Visual cmp ex {idx + 1}"))
    mid_x = x + w / 2
    mid_y = cy + ch / 2
    conn = str(spec.get("conector", "vs.")).strip()
    if conn == "arrow":
        out.append(d.line(slide, x + 0.22 + cw + 0.06, mid_y, x + 0.22 + cw + gap - 0.06, mid_y, d.C["text_blue"], 2.25, arrow=True, label="Visual cmp arrow"))
    else:
        out.append(d.rect(slide, mid_x - 0.22, mid_y - 0.22, 0.44, 0.44, fill=d.C["bg_cover"], shape_type=MSO_SHAPE.OVAL, label="Visual cmp vs"))
        out.append(d.text(slide, mid_x - 0.22, mid_y - 0.22, 0.44, 0.44, conn, 11.0, d.C["text_inverse"], "semibold", PP_ALIGN.CENTER, MSO_ANCHOR.MIDDLE, wrap=False, label="Visual cmp vstxt"))
    return out


def _draw_estructuras(gl: Any, d: Any, deck: Any, slide: Any, x: float, y: float, w: float, h: float, spec: dict[str, Any]) -> list[Any]:
    """Full-width 3-column data structure visual: Hash table O(1) vs Linked list O(n) vs 2D array."""
    cols = spec.get("columnas") or []
    out = [d.rect(slide, x, y, w, h, fill=d.C["bg_architecture"], line=d.C["border"], line_pt=1.0, radius=0.16, label="Visual struct panel")]
    if not cols:
        return out
    n = len(cols)
    gap = 0.26
    cw = (w - 0.44 - gap * (n - 1)) / n
    ch = h - 0.40
    cy = y + 0.20
    for idx, c in enumerate(cols):
        col = gl.color_name(c.get("color"), gl.CHAPTER_COLORS[idx % 4])
        cx = x + 0.22 + idx * (cw + gap)
        out.append(d.rect(slide, cx, cy, cw, ch, fill=d.C["bg_content"], line=d.C[col], line_pt=1.5, radius=0.12, label=f"Visual struct card {idx + 1}"))
        bf, bfg = _badge_fill_fg(d, col)
        badge = str(c.get("complejidad") or c.get("etiqueta") or "")
        ind = 0.0
        if c.get("icono"):
            out += deck.symbol(slide, c["icono"], cx + 0.16, cy + 0.12, 0.36, col, chip=False, label=f"Visual struct icon {idx + 1}")
            ind = 0.44
        out.append(d.text(slide, cx + 0.16 + ind, cy + 0.14, cw - 1.30 - ind, 0.34, str(c.get("titulo", "")), 14.0, d.C["text_primary"], "semibold", anchor=MSO_ANCHOR.MIDDLE, label=f"Visual struct title {idx + 1}"))
        if badge:
            pw = min(1.10, d.pill_width(badge, 10.5, pad=0.10))
            out.append(d.pill(slide, cx + cw - 0.16 - pw, cy + 0.16, badge, bf, bfg, w=pw, h=0.28, size=10.5, label_name=f"Visual struct pill {idx + 1}"))
        items = c.get("celdas") or []
        iy0 = cy + 0.60
        ih = (ch - 1.38 - 0.10 * max(0, len(items) - 1)) / max(1, len(items))
        for ii, it in enumerate(items):
            iy = iy0 + ii * (ih + 0.10)
            out.append(d.rect(slide, cx + 0.18, iy, cw - 0.36, ih, fill=d.tint(d.C[col], 0.90), line=d.C[col], line_pt=0.75, radius=0.08, label=f"Visual struct cell {idx + 1}.{ii + 1}"))
            out.append(d.text(slide, cx + 0.26, iy, cw - 0.52, ih, str(it), 11.5, d.C["text_primary"], "mono", PP_ALIGN.CENTER, MSO_ANCHOR.MIDDLE, label=f"Visual struct ctxt {idx + 1}.{ii + 1}"))
        nota = str(c.get("nota") or "")
        if nota:
            out.append(d.text(slide, cx + 0.18, cy + ch - 0.64, cw - 0.36, 0.52, nota, 12.0, d.C["text_secondary"], "regular", anchor=MSO_ANCHOR.MIDDLE, label=f"Visual struct note {idx + 1}"))
    return out


def _note_badge_h(d: Any, text: str, w: float) -> float:
    return max(0.46, len(d.wrap_lines(text, 12.0, w - 0.78, d.FONT["medium"])) * d.line_height_in(12.0) + 0.20)


def _note_badge(gl: Any, d: Any, deck: Any, slide: Any, x: float, y: float, w: float, text: str, icon: str, col: str, label: str) -> list[Any]:
    h = _note_badge_h(d, text, w)
    out = [d.rect(slide, x, y, w, h, fill=d.tint(d.C[col], 0.90), line=d.C[col], line_pt=1.0, radius=0.12, label=f"{label} badge")]
    out += deck.symbol(slide, icon, x + 0.14, y + (h - 0.30) / 2, 0.30, col, chip=False, label=f"{label} icon")
    out.append(d.text(slide, x + 0.54, y, w - 0.66, h, text, 12.0, d.C["text_primary"], "medium", anchor=MSO_ANCHOR.MIDDLE, label=f"{label} text"))
    return out


def _draw_cluster(gl: Any, d: Any, deck: Any, slide: Any, x: float, y: float, w: float, h: float, spec: dict[str, Any]) -> list[Any]:
    """Full-width cluster diagram: a labeled frame with the control plane on the left and 1 to 3 nodes with Pod chips on the right.
    Reveal order: control plane, arrow, nodes, notes. The shapes are animated here, so the function returns nothing to animate."""
    plane = spec.get("plano_control") or {}
    comps = plane.get("componentes") or []
    nodes = spec.get("nodos") or []
    if not 2 <= len(comps) <= 4:
        raise ValueError("visual.cluster: 'plano_control.componentes' lleva de 2 a 4 componentes")
    if not 1 <= len(nodes) <= 3:
        raise ValueError("visual.cluster: 'nodos' lleva de 1 a 3 nodos")
    for nd in nodes:
        if not 1 <= len(nd.get("pods") or []) <= 3:
            raise ValueError(f"visual.cluster: el nodo '{nd.get('nombre', '')}' lleva de 1 a 3 pods")

    frame = [d.rect(slide, x, y, w, h, fill=d.C["bg_architecture"], line=d.C["border"], line_pt=1.0, radius=0.16, label="Visual cluster frame")]
    frame += deck.symbol(slide, spec.get("icono", "cloud"), x + 0.22, y + 0.12, 0.30, "blue", chip=False, label="Visual cluster icon")
    frame.append(d.text(slide, x + 0.60, y + 0.10, w - 0.82, 0.34, str(spec.get("nombre", "Clúster")), 13.0, d.C["text_primary"], "semibold", anchor=MSO_ANCHOR.MIDDLE, wrap=False, label="Visual cluster name"))

    top = y + 0.54
    body_h = y + h - 0.16 - top
    pw = 4.9
    px = x + 0.22
    conn = str(spec.get("conector", "")).strip()
    gap = max(1.30, d.text_width_in(conn, 12.0, d.FONT["medium"]) + 0.30) if conn else 1.30
    nx = px + pw + gap
    nw = x + w - 0.22 - nx
    if nw < 3.6:
        raise ValueError("visual.cluster: el texto de 'conector' es demasiado largo, acórtalo")

    # Control plane panel
    plane_note = str(plane.get("nota", "")).strip()
    nh_plane = _note_badge_h(d, plane_note, pw - 0.40) if plane_note else 0.0
    rows = -(-len(comps) // 2)
    cell_w = (pw - 0.40 - 0.12) / 2
    for c in comps:
        if len(d.wrap_lines(str(c.get("texto", "")), 12.0, cell_w - 0.62, d.FONT["medium"])) > 2:
            raise ValueError(f"visual.cluster: el componente '{c.get('texto', '')}' pasa de 2 líneas, acórtalo")
    grid_top = top + 0.58
    grid_room = top + body_h - 0.16 - (nh_plane + 0.12 if plane_note else 0.0) - grid_top
    cell_h = min(0.95, (grid_room - 0.12 * (rows - 1)) / rows)
    if cell_h < 0.56:
        raise ValueError("visual.cluster: no hay alto para los componentes del plano de control, usa menos o quita el concepto clave")
    cp = [d.rect(slide, px, top, pw, body_h, fill=d.C["bg_content"], line=d.C["blue"], line_pt=1.5, radius=0.12, label="Visual cluster plane")]
    cp += deck.symbol(slide, plane.get("icono", "hub"), px + 0.20, top + 0.14, 0.34, "blue", chip=False, label="Visual cluster plane icon")
    cp.append(d.text(slide, px + 0.64, top + 0.12, pw - 0.84, 0.38, str(plane.get("etiqueta", "Plano de control")), 14.0, d.C["text_primary"], "semibold", anchor=MSO_ANCHOR.MIDDLE, wrap=False, label="Visual cluster plane title"))
    for i, c in enumerate(comps):
        cx = px + 0.20 + (i % 2) * (cell_w + 0.12)
        cy = grid_top + (i // 2) * (cell_h + 0.12)
        cp.append(d.rect(slide, cx, cy, cell_w, cell_h, fill=d.tint(d.C["blue"], 0.92), line=d.C["blue"], line_pt=0.75, radius=0.10, label=f"Visual cluster component {i + 1}"))
        cp += deck.symbol(slide, c.get("icono", "circle"), cx + 0.12, cy + (cell_h - 0.32) / 2, 0.32, "blue", chip=False, label=f"Visual cluster component icon {i + 1}")
        cp.append(d.text(slide, cx + 0.54, cy, cell_w - 0.62, cell_h, str(c.get("texto", "")), 12.0, d.C["text_primary"], "medium", anchor=MSO_ANCHOR.MIDDLE, label=f"Visual cluster component text {i + 1}"))
    notes: list[Any] = []
    if plane_note:
        notes += _note_badge(gl, d, deck, slide, px + 0.20, top + body_h - 0.16 - nh_plane, pw - 0.40, plane_note, plane.get("nota_icono", "info"), "blue", "Visual cluster plane note")

    # Arrow with its label
    mid = top + body_h / 2
    arrow = [d.line(slide, px + pw + 0.06, mid, nx - 0.06, mid, d.C["blue"], 2.5, arrow=True, label="Visual cluster arrow")]
    if conn:
        arrow.append(d.text(slide, px + pw, mid - 0.36, gap, 0.30, conn, 12.0, d.C["text_primary"], "medium", PP_ALIGN.CENTER, MSO_ANCHOR.BOTTOM, wrap=False, label="Visual cluster arrow text"))

    # Nodes with Pod chips
    node_note = str(spec.get("nota_nodos", "")).strip()
    nh_note = _note_badge_h(d, node_note, nw) if node_note else 0.0
    stack_room = body_h - (nh_note + 0.14 if node_note else 0.0)
    node_h = min(1.25, (stack_room - 0.12 * (len(nodes) - 1)) / len(nodes))
    if node_h < 0.56:
        raise ValueError("visual.cluster: no hay alto para los nodos, usa menos nodos o quita el concepto clave")
    stack_h = node_h * len(nodes) + 0.12 * (len(nodes) - 1)
    ny0 = top + max(0.0, (stack_room - stack_h) / 2)
    nd_shapes: list[Any] = []
    for i, nd in enumerate(nodes):
        ny = ny0 + i * (node_h + 0.12)
        name = str(nd.get("nombre", ""))
        pods = nd["pods"]
        chip_w = [d.pill_width(str(p.get("nombre", "")), 12.0, pad=0.16) for p in pods]
        name_w = d.text_width_in(name, 13.0, d.FONT["semibold"]) + 0.52
        row_w = name_w + 0.12 + sum(chip_w) + 0.10 * (len(pods) - 1)
        inline = row_w <= nw - 0.36
        if not inline and (node_h < 0.98 or max(sum(chip_w) + 0.10 * (len(pods) - 1), name_w) > nw - 0.36):
            raise ValueError(f"visual.cluster: el nodo '{name}' no cabe con sus pods, acorta los nombres")
        nd_shapes.append(d.rect(slide, nx, ny, nw, node_h, fill=d.C["bg_content"], line=d.C["green"], line_pt=1.5, radius=0.12, label=f"Visual cluster node {i + 1}"))
        head_y = ny + (node_h - 0.36) / 2 if inline else ny + 0.12
        nd_shapes += deck.symbol(slide, nd.get("icono", "dns"), nx + 0.16, head_y + 0.03, 0.30, "green", chip=False, label=f"Visual cluster node icon {i + 1}")
        nd_shapes.append(d.text(slide, nx + 0.52, head_y, name_w - 0.52, 0.36, name, 13.0, d.C["text_primary"], "semibold", anchor=MSO_ANCHOR.MIDDLE, wrap=False, label=f"Visual cluster node name {i + 1}"))
        cx = nx + 0.16 + name_w + 0.12 if inline else nx + 0.16
        cy = ny + (node_h - 0.34) / 2 if inline else head_y + 0.36 + 0.10
        for j, (p, pw_c) in enumerate(zip(pods, chip_w)):
            pc = gl.color_name(p.get("color"), "blue")
            bf, bfg = _badge_fill_fg(d, pc)
            nd_shapes.append(d.pill(slide, cx, cy, str(p.get("nombre", "")), bf, bfg, w=pw_c, h=0.34, size=12.0, label_name=f"Visual cluster pod {i + 1}.{j + 1}"))
            cx += pw_c + 0.10
    if node_note:
        notes += _note_badge(gl, d, deck, slide, nx, top + body_h - nh_note, nw, node_note, spec.get("nota_nodos_icono", "lightbulb"), "green", "Visual cluster nodes note")

    deck.anim(slide, [*frame, *cp], "dissolve")
    deck.anim(slide, arrow, "wipe_right", follow=True)
    deck.anim(slide, nd_shapes, "fade")
    deck.anim(slide, notes, "fade", follow=True)
    return []


def _draw_ui_mockup(gl: Any, d: Any, deck: Any, slide: Any, x: float, y: float, w: float, h: float, spec: dict[str, Any]) -> list[Any]:
    """Full-width browser UI mockup illustrating graceful degradation when one widget fails."""
    out = [d.rect(slide, x, y, w, h, fill=d.C["bg_architecture"], line=d.C["border"], line_pt=1.0, radius=0.16, label="Visual ui outer")]
    bx, by, bw, bh = x + 0.24, y + 0.18, w - 0.48, h - 0.36
    out.append(d.rect(slide, bx, by, bw, bh, fill=d.C["bg_content"], line=d.C["border"], line_pt=1.25, radius=0.12, label="Visual ui window"))
    out.append(d.rect(slide, bx, by, bw, 0.46, fill=d.C["bg_cover"], radius=0.12, label="Visual ui topbar"))
    out.append(d.text(slide, bx + 0.20, by, bw - 0.40, 0.46, str(spec.get("ventana", "Tienda Web - Vista en vivo")), 12.5, d.C["text_inverse"], "semibold", anchor=MSO_ANCHOR.MIDDLE, label="Visual ui bartitle"))
    left_w = bw * 0.58
    right_x = bx + left_w + 0.24
    right_w = bw - left_w - 0.44
    py = by + 0.62
    ph = bh - 0.80
    ok_blk = spec.get("principal") or {}
    bad_blk = spec.get("degradado") or {}
    out.append(d.rect(slide, bx + 0.20, py, left_w, ph, fill=d.tint(d.C["green"], 0.91), line=d.C["green"], line_pt=1.5, radius=0.12, label="Visual ui ok card"))
    bf_ok, bfg_ok = _badge_fill_fg(d, "green")
    out.append(d.pill(slide, bx + 0.36, py + 0.16, str(ok_blk.get("etiqueta", "Activo")), bf_ok, bfg_ok, h=0.28, size=10.5, label_name="Visual ui ok pill"))
    out.append(d.text(slide, bx + 0.36, py + 0.54, left_w - 0.32, 0.34, str(ok_blk.get("titulo", "")), 14.0, d.C["text_primary"], "semibold", label="Visual ui ok title"))
    out.append(d.text(slide, bx + 0.36, py + 0.94, left_w - 0.32, ph - 1.10, str(ok_blk.get("detalle", "")), 12.5, d.C["text_secondary"], "regular", label="Visual ui ok det"))

    out.append(d.rect(slide, right_x, py, right_w, ph, fill=d.tint(d.C["red"], 0.94), line=d.C["red"], line_pt=1.25, radius=0.12, label="Visual ui bad card"))
    bf_bad, bfg_bad = _badge_fill_fg(d, "red")
    out.append(d.pill(slide, right_x + 0.18, py + 0.16, str(bad_blk.get("etiqueta", "Oculto por fallo")), bf_bad, bfg_bad, h=0.28, size=10.5, label_name="Visual ui bad pill"))
    out.append(d.text(slide, right_x + 0.18, py + 0.54, right_w - 0.36, 0.34, str(bad_blk.get("titulo", "")), 14.0, d.C["text_primary"], "semibold", label="Visual ui bad title"))
    out.append(d.text(slide, right_x + 0.18, py + 0.94, right_w - 0.36, ph - 1.10, str(bad_blk.get("detalle", "")), 12.5, d.C["text_secondary"], "regular", label="Visual ui bad det"))
    return out


def _draw_http_codes(gl: Any, d: Any, deck: Any, slide: Any, x: float, y: float, w: float, h: float, spec: dict[str, Any]) -> list[Any]:
    """Full-width visual cheat sheet distinguishing retryable vs non-retryable HTTP status codes."""
    groups = spec.get("grupos") or []
    out = [d.rect(slide, x, y, w, h, fill=d.C["bg_architecture"], line=d.C["border"], line_pt=1.0, radius=0.16, label="Visual http panel")]
    if len(groups) < 2:
        return out
    gap = 0.36
    cw = (w - 0.44 - gap) / 2
    ch = h - 0.40
    cy = y + 0.20
    for idx, grp in enumerate(groups[:2]):
        col = gl.color_name(grp.get("color"), "green" if idx == 0 else "red")
        cx = x + 0.22 + idx * (cw + gap)
        out.append(d.rect(slide, cx, cy, cw, ch, fill=d.C["bg_content"], line=d.C[col], line_pt=1.5, radius=0.12, label=f"Visual http col {idx + 1}"))
        bf, bfg = _badge_fill_fg(d, col)
        badge = str(grp.get("etiqueta", ""))
        pw = min(cw - 0.36, d.pill_width(badge, 11.0, pad=0.14))
        out.append(d.pill(slide, cx + 0.18, cy + 0.16, badge, bf, bfg, w=pw, h=0.30, size=11.0, label_name=f"Visual http pill {idx + 1}"))
        rows = grp.get("codigos") or []
        ry0 = cy + 0.58
        rh = (ch - 0.74 - 0.10 * max(0, len(rows) - 1)) / max(1, len(rows))
        for ri, row in enumerate(rows):
            ry = ry0 + ri * (rh + 0.10)
            out.append(d.rect(slide, cx + 0.18, ry, cw - 0.36, rh, fill=d.tint(d.C[col], 0.92), line=d.C[col], line_pt=0.75, radius=0.08, label=f"Visual http row {idx + 1}.{ri + 1}"))
            code_txt = str(row.get("codigo", ""))
            cpw = min(1.30, d.pill_width(code_txt, 11.0, pad=0.10))
            out.append(d.pill(slide, cx + 0.28, ry + (rh - 0.30) / 2, code_txt, bf, bfg, w=cpw, h=0.30, size=11.0, label_name=f"Visual http code {idx + 1}.{ri + 1}"))
            out.append(d.text(slide, cx + 0.38 + cpw, ry + 0.02, cw - cpw - 0.64, rh - 0.04, str(row.get("uso", "")), 12.0, d.C["text_primary"], "regular", anchor=MSO_ANCHOR.MIDDLE, label=f"Visual http desc {idx + 1}.{ri + 1}"))
    return out


def apply_extensions(gl: Any, repo_root: Path) -> None:
    """Patch Deck.photo, r_responsibility, r_concept, validate_spec and the agenda renderer in gcp_layouts idempotently."""
    if getattr(gl, "_gcp_pcd_extensions_applied", False):
        return
    d = gl.d
    bib = _load_image_bib(repo_root)

    # 1. Extended Deck.photo supporting repo-relative paths, .webp conversion, and bibliography credits
    orig_photo = gl.Deck.photo

    def extended_photo(self: Any, slide: Any, rel_path: str, x: float, y: float, w: float, h: float, fit: str = "cubrir") -> list[Any]:
        rel_norm = str(rel_path).replace("\\", "/")
        repo_candidate = repo_root / rel_norm
        tpl_candidate = gl.ROOT / rel_norm
        if not repo_candidate.exists() and tpl_candidate.exists() and not rel_norm.lower().endswith(".webp"):
            return orig_photo(self, slide, rel_path, x, y, w, h, fit)
        path = repo_candidate if repo_candidate.exists() else tpl_candidate
        bib_meta = bib.get(rel_norm, {})
        if bib_meta.get("kind") in ("diagram", "cheatsheet") and fit == "cubrir":
            fit = "contener"
        img_source, (iw, ih) = _image_stream_and_size(path)
        extra: list[Any] = []
        if fit == "contener":
            extra = [d.rect(slide, x, y, w, h, fill=d.C["bg_content"], line=d.C["border"], line_pt=1.0, radius=0.16, label="Photo card")]
            inner_w, inner_h = w - 0.24, h - 0.24
            scale = min(inner_w / iw, inner_h / ih)
            pw, ph = iw * scale, ih * scale
            pic = slide.shapes.add_picture(img_source, Inches(x + (w - pw) / 2), Inches(y + (h - ph) / 2), Inches(pw), Inches(ph))
        else:
            pic = slide.shapes.add_picture(img_source, Inches(x), Inches(y), Inches(w), Inches(h))
            box_ratio, img_ratio = w / h, iw / ih
            if img_ratio > box_ratio:
                cut = (1 - box_ratio / img_ratio) / 2
                pic.crop_left = pic.crop_right = cut
            else:
                cut = (1 - img_ratio / box_ratio) / 2
                pic.crop_top = pic.crop_bottom = cut
        pic.auto_shape_type = MSO_SHAPE.ROUNDED_RECTANGLE
        geom = pic._element.spPr.find(qn("a:prstGeom"))
        av = geom.find(qn("a:avLst"))
        if av is None:
            av = gl.etree.SubElement(geom, qn("a:avLst"))
        gl.etree.SubElement(av, qn("a:gd"), name="adj", fmla="val 5000")
        d.name(pic, f"Photo|{rel_norm}")
        meta = self.photo_meta.get(rel_norm) or bib_meta
        if bib_meta:
            credit = f"Imagen: {bib_meta.get('title') or rel_norm}, {bib_meta.get('source_page', '')}"
        else:
            author = str(meta.get("author", "Autor sin registrar"))
            if "," in author and len(author) > 40:
                author = author.split(",")[0].strip() + " y otros"
            credit = f"Foto: {author}, {meta.get('license', 'licencia en manifest.json')}, {meta.get('source_url', 'ver assets/photos/manifest.json')}"
        self.photo_notes.setdefault(id(slide), []).append(credit)
        self.photos_used.append(rel_norm)
        return extra + [pic]

    gl.Deck.photo = extended_photo

    # 2. High-contrast r_responsibility with explicit Persona / Pipeline badges
    def extended_responsibility(deck: Any, slide: Any, lam: dict[str, Any], n: int) -> None:
        cols = lam["columnas"]
        gap = 0.30
        col_w = (d.CONTENT_W - gap * (len(cols) - 1)) / len(cols)
        n_layers = max(len(c["capas_usuario"]) + len(c["capas_proveedor"]) for c in cols)
        lgap = 0.06
        lh = (2.86 - lgap * (n_layers - 1)) / n_layers
        pill_h = min(0.26, lh - 0.12)
        user_fill = d.tint(d.C["yellow"], 0.85)
        user_border = RGBColor(0xB0, 0x60, 0x00)
        pipe_fill = d.tint(d.C["blue"], 0.88)
        pipe_border = d.C["text_blue"]
        u_badge_bg, u_badge_fg = RGBColor(0x9A, 0x50, 0x00), RGBColor(0xFF, 0xFF, 0xFF)
        p_badge_bg, p_badge_fg = d.C["text_blue"], RGBColor(0xFF, 0xFF, 0xFF)
        u_tag = str(lam.get("etiqueta_usuario") or "Tú")
        p_tag = str(lam.get("etiqueta_proveedor") or "Google")
        u_pw = min(1.05, d.pill_width(u_tag, 10.0, pad=0.10))
        p_pw = min(1.05, d.pill_width(p_tag, 10.0, pad=0.10))
        for i, c in enumerate(cols):
            x = d.X0 + i * (col_w + gap)
            group = [d.text(slide, x, d.Y_BODY, col_w, 0.32, c["titulo"], 15, d.C["text_primary"], "semibold", PP_ALIGN.CENTER)]
            group.append(d.text(slide, x, d.Y_BODY + 0.32, col_w, 0.28, c.get("subtitulo", ""), 12, d.C["text_secondary"], "regular", PP_ALIGN.CENTER))
            y = d.Y_BODY + 0.64
            for lname in c["capas_usuario"]:
                b = d.rect(slide, x, y, col_w, lh, fill=user_fill, line=user_border, line_pt=1.5, radius=0.08)
                pill_b = d.pill(slide, x + 0.12, y + (lh - pill_h) / 2, u_tag, u_badge_bg, u_badge_fg, w=u_pw, h=pill_h, size=10.0)
                txt_b = d.text(slide, x + 0.22 + u_pw, y + 0.02, col_w - u_pw - 0.32, lh - 0.04, lname, 12.0, d.C["text_primary"], "medium", anchor=MSO_ANCHOR.MIDDLE)
                group += [b, pill_b, txt_b]
                y += lh + lgap
            for lname in c["capas_proveedor"]:
                b = d.rect(slide, x, y, col_w, lh, fill=pipe_fill, line=pipe_border, line_pt=1.5, radius=0.08)
                pill_b = d.pill(slide, x + 0.12, y + (lh - pill_h) / 2, p_tag, p_badge_bg, p_badge_fg, w=p_pw, h=pill_h, size=10.0)
                txt_b = d.text(slide, x + 0.22 + p_pw, y + 0.02, col_w - p_pw - 0.32, lh - 0.04, lname, 12.0, d.C["text_primary"], "medium", anchor=MSO_ANCHOR.MIDDLE)
                group += [b, pill_b, txt_b]
                y += lh + lgap
            deck.anim(slide, group, "wipe_up")
        ly = 5.92
        d.rect(slide, d.X0, ly, 4.10, 0.34, fill=user_fill, line=user_border, line_pt=1.5, radius=0.08)
        d.pill(slide, d.X0 + 0.10, ly + 0.04, u_tag, u_badge_bg, u_badge_fg, w=u_pw, h=0.26, size=10.0)
        d.text(slide, d.X0 + 0.20 + u_pw, ly, 3.80 - u_pw, 0.34, lam.get("leyenda_usuario", "Administrado por tu equipo"), 12.0, d.C["text_primary"], "medium", anchor=MSO_ANCHOR.MIDDLE)

        px = d.X0 + 4.35
        d.rect(slide, px, ly, 4.10, 0.34, fill=pipe_fill, line=pipe_border, line_pt=1.5, radius=0.08)
        d.pill(slide, px + 0.10, ly + 0.04, p_tag, p_badge_bg, p_badge_fg, w=p_pw, h=0.26, size=10.0)
        d.text(slide, px + 0.20 + p_pw, ly, 3.80 - p_pw, 0.34, lam.get("leyenda_proveedor", "Administrado por Google Cloud"), 12.0, d.C["text_primary"], "medium", anchor=MSO_ANCHOR.MIDDLE)

    gl.r_responsibility = extended_responsibility

    # 3. Native PowerPoint diagram hooks inside r_concept()
    orig_concept = gl.r_concept
    custom_drawers = {
        "estados": _draw_states,
        "barras_tiempo": _draw_barras_tiempo,
        "comparador": _draw_comparador,
        "estructuras": _draw_estructuras,
        "cluster": _draw_cluster,
        "ui_mockup": _draw_ui_mockup,
        "http_codes": _draw_http_codes,
    }

    def extended_concept(deck: Any, slide: Any, lam: dict[str, Any], n: int) -> None:
        vis = lam.get("visual") or {}
        steps = lam.get("pasos") or []
        custom_key = next((k for k in custom_drawers if vis.get(k)), None)
        if custom_key is None or steps:
            return orig_concept(deck, slide, lam, n)
        key = lam.get("hallazgo")
        vh = 3.5 if key else 4.15
        vx, vy = d.X0, d.Y_BODY
        first = custom_drawers[custom_key](gl, d, deck, slide, vx, vy, d.CONTENT_W, vh, vis[custom_key])
        if first:
            deck.anim(slide, first, "dissolve")
        if key:
            deck.anim(slide, gl.band(slide, vy + vh + 0.14, 0.54, f"Concepto clave: {key}", 14, "green", "lightbulb"), "fade")

    gl.r_concept = extended_concept

    # 4. Extend validate_spec to recognize repo-local images (.webp) and custom wide visuals
    orig_validate_spec = gl.validate_spec

    def extended_validate_spec(spec: dict[str, Any], catalog: dict[str, Any]) -> None:
        patched: list[tuple[dict[str, Any], dict[str, Any]]] = []
        for lam in spec.get("laminas") or []:
            vis = lam.get("visual")
            if not isinstance(vis, dict):
                continue
            saved: dict[str, Any] = {}
            img_rel = vis.get("imagen")
            if isinstance(img_rel, str) and (repo_root / img_rel).exists() and not (gl.ROOT / img_rel).exists():
                saved["imagen"] = vis.pop("imagen")
            has_custom = any(vis.get(k) is not None for k in custom_drawers)
            if (has_custom or "imagen" in saved) and not (lam.get("pasos") or []) and not vis.get("flujo"):
                saved["_dummy_flujo"] = True
                vis["flujo"] = []
            if saved:
                patched.append((vis, saved))
        try:
            orig_validate_spec(spec, catalog)
        finally:
            for vis, saved in patched:
                if saved.pop("_dummy_flujo", False):
                    vis.pop("flujo", None)
                vis.update(saved)

    gl.validate_spec = extended_validate_spec

    # 5. Agenda of a chapter deck: frame the chapter this file holds, so the reader sees where it sits in the module
    orig_agenda = gl.RENDERERS["M04_Agenda_Pills"]

    def agenda_with_current(deck: Any, slide: Any, lam: dict[str, Any], n: int) -> None:
        orig_agenda(deck, slide, lam, n)
        actual = lam.get("actual")
        title = next((s for s in slide.shapes if s.name == f"Agenda item {actual}"), None) if actual else None
        if title is None:
            return
        row = next((s for s in slide.shapes if s.shape_type == MSO_SHAPE_TYPE.AUTO_SHAPE and s.width > Inches(2)
                    and s.left < title.left < s.left + s.width and abs(s.top - title.top) < Inches(0.1)), None)
        if row is not None:
            row.line.color.rgb = d.C[deck.chapter_color(actual)]
            row.line.width = Pt(2.5)

    gl.RENDERERS["M04_Agenda_Pills"] = agenda_with_current
    gl._gcp_pcd_extensions_applied = True
