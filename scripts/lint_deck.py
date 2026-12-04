#!/usr/bin/env python3
"""Static content quality linter for slide JSON sources before PPTX compilation.

Usage:
    python scripts/lint_deck.py --deck 04-containers
    python scripts/lint_deck.py                         # checks every deck in content/

Checks:
    1. Internal question-bank refs (Q123) leaked into visible text -> ERROR
    2. Quiz and question-anatomy answer letter consistency       -> ERROR
    3. Quiz split-slide format consistency per chapter          -> WARNING
    4. Broken CLI syntax (e.g. '--source.', missing build ctx)  -> ERROR
    5. Recurring Spanish typos (y IP, By C, Drevisa, double sp) -> ERROR
    6. Safe text character budgets per layout slot              -> WARNING
    7. Cross-references ({lamina:...}, referencias, lámina NN)  -> ERROR / WARNING

Exit codes: 0 no errors (warnings allowed), 1 at least one error.
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path
from typing import Any

SCRIPTS_DIR = Path(__file__).resolve().parent
if str(SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_DIR))

import build_decks as bd  # noqa: E402

LEAKED_Q_RE = re.compile(r"\bQ\d{2,4}\b")
ATTACHED_DOT_CLI_RE = re.compile(r"(?:^|\s)(--[a-z0-9-]+\.)(?=\s|$|[\"'])")
ATTACHED_DOT_PROSE_RE = re.compile(r"(?:^|\s)(--[a-z0-9-]+\.)\s+[a-záéíóúüñ]")
ATTACHED_DOT_PATH_FLAG_RE = re.compile(r"(?:^|\s)(--source\.)(?=\s|$|[\"'),;:])")
EXPLICIT_RESP_RE = re.compile(r"\bRespuesta\s+([A-E])\b", re.IGNORECASE)
Y_BEFORE_I_RE = re.compile(r"\by\s+(I(?:[Pp]\b|[A-Za-zÁÉÍÓÚÜÑáéíóúüñ]{2,})|i[A-Za-zÁÉÍÓÚÜÑáéíóúüñ]*)")
STICKY_PAIR_RE = re.compile(r"\b([A-D])y\s+([A-D])\b")
STICKY_OPT_VERB_RE = re.compile(
    r"\b([A-D])(revisa|recompila|descarga|escanea|copia|crea|usa|corre|apunta|falla|mantiene|prueba|corta|opera|envía|agrega|sube|empeora|procesa|reinicia|ignora|invalida|cambia|mira|ejecuta)\b"
)
VALID_SPANISH_A_WORDS = {"Aprueba", "Acorta", "Amira", "Acrea"}
DOUBLE_SPACE_RE = re.compile(r"\S  +\S")
ROMAN_II_PLUS = {"II", "III", "IV", "IX"}

CODE_TYPES = {"codigo_paso", "caza_error", "terminal_paso", "completa_comando"}


def _clean_label(raw: str) -> str:
    return re.sub(r"\[\[|\]\]|\{\{|\}\}", "", raw or "")


def _non_code_visible_strings(lam: dict[str, Any]) -> list[str]:
    """Return visible strings excluding HIDDEN_KEYS, verbatim exam stems/choices and code snippets."""
    skip = set(bd.HIDDEN_KEYS)
    if lam.get("tipo") == "quiz":
        skip |= {"pregunta", "alternativas"}
    elif lam.get("tipo") == "anatomia_pregunta":
        skip |= {"enunciado", "opciones", "frase"}
    if lam.get("tipo") in CODE_TYPES:
        skip |= {"lineas", "comando", "salida"}

    out: list[str] = []

    def walk(key_name: str, val: Any) -> None:
        if key_name in skip:
            return
        if isinstance(val, str):
            out.append(_clean_label(val))
        elif isinstance(val, list):
            for item in val:
                walk(key_name, item)
        elif isinstance(val, dict):
            for k, v in val.items():
                walk(k, v)

    for k, v in lam.items():
        if k == "arreglo" and isinstance(v, dict):
            for ak, av in v.items():
                if ak != "lineas":
                    walk(ak, av)
            continue
        walk(k, v)
    return out


def _slide_where(deck: str, origin: dict[str, str], lam: dict[str, Any], num: int | None = None) -> str:
    sid = lam.get("id") or "-"
    prefix = f"{deck} #{num}" if num is not None else deck
    return f"{prefix} | {origin.get('archivo', '-')} | {sid}"


def lint_deck(deck_dir: Path, bank: dict[int, dict[str, Any]], assets: dict[str, Any], check_quiz_split: bool = True) -> tuple[list[str], list[str]]:
    """Run static quality checks on one deck directory. Returns (errors, warnings)."""
    origins: list[dict[str, str]] = []
    spec, quiz_index, build_errors = bd.assemble(deck_dir, bank, assets, origins=origins)
    errors: list[str] = list(build_errors)
    warnings: list[str] = []

    gl = None
    slides: list[dict[str, Any]] = []
    if check_quiz_split:
        try:
            gl = bd.load_renderer()
            slides = bd.numbered_slides(spec, origins, gl)
        except SystemExit:
            gl = None

    by_indice: dict[int, int] = {}
    for s in slides:
        by_indice.setdefault(s["indice"], s["numero"])

    all_ids = {lam["id"] for lam in spec["laminas"] if lam.get("id")}
    other_ids_cache: dict[str, set[str] | None] = {}

    def external_ids(target_deck: str) -> set[str] | None:
        if target_deck not in other_ids_cache:
            target_dir = bd.CONTENT / target_deck
            other_ids_cache[target_deck] = bd.deck_slide_ids(target_dir) if (target_dir / "deck.json").exists() else None
        return other_ids_cache[target_deck]

    # Chapter quiz format consistency check
    if gl is not None:
        chapter_parts: dict[str, list[tuple[int, str]]] = {}
        for s in slides:
            if s["tipo"].startswith("quiz"):
                chapter_parts.setdefault(s["archivo"], []).append((s["numero"], s["tipo"]))
        for archivo, items in chapter_parts.items():
            full_nums = [n for n, tp in items if tp == "quiz"]
            split_nums = [n for n, tp in items if tp == "quiz (question)"]
            if full_nums and split_nums:
                warnings.append(
                    f"{deck_dir.name} ({archivo}): mezcla quizzes en 1 lámina ({full_nums}) y en 2-3 láminas ({split_nums}) según extensión del enunciado"
                )

    for idx, (lam, origin) in enumerate(zip(spec["laminas"], origins)):
        where = _slide_where(deck_dir.name, origin, lam, by_indice.get(idx))
        visible = bd.visible_text(lam)
        non_code_parts = _non_code_visible_strings(lam)

        # 1. Internal bank references (Q###) leaked into visible text
        for leak in sorted(set(LEAKED_Q_RE.findall(visible))):
            errors.append(f"{where}: referencia interna filtrada '{leak}' en texto visible (muévela a notas)")

        # 2. Quiz and anatomia_pregunta answer coherence
        tipo = lam.get("tipo")
        if tipo == "anatomia_pregunta":
            opts = lam.get("opciones") or []
            letters = [o.get("letra") for o in opts]
            expected_letters = [chr(65 + i) for i in range(len(opts))]
            ans = lam.get("respuesta")
            if letters != expected_letters:
                errors.append(f"{where}: letras de opciones fuera de orden {letters} (esperado {expected_letters})")
            if ans not in letters:
                errors.append(f"{where}: respuesta '{ans}' no existe entre opciones {letters}")
            if len(letters) != len(set(letters)):
                errors.append(f"{where}: letras duplicadas en opciones de anatomia_pregunta")
            por_que = str(lam.get("por_que") or "")
            m = EXPLICIT_RESP_RE.search(por_que)
            if m and m.group(1).upper() != str(ans).upper():
                errors.append(f"{where}: por_que dice 'Respuesta {m.group(1)}' pero respuesta es '{ans}'")
            chosen_text = next((str(o.get("texto") or "").strip() for o in opts if o.get("letra") == ans), "")
            for o in opts:
                if o.get("letra") == ans:
                    continue
                other_text = str(o.get("texto") or "").strip()
                if len(other_text) >= 12 and other_text in por_que:
                    errors.append(f"{where}: por_que copia el texto de opción '{o.get('letra')}' pero respuesta es '{ans}'")
            if lam.get("respuesta_texto") is not None and str(lam.get("respuesta_texto") or "").strip() != chosen_text:
                errors.append(f"{where}: respuesta_texto no coincide con la opción '{ans}'")
        elif tipo == "quiz":
            alts = lam.get("alternativas") or []
            marked = sorted(c.get("letra") for c in alts if c.get("correcta"))
            if not marked:
                errors.append(f"{where}: ninguna alternativa marcada como correcta")
            m = EXPLICIT_RESP_RE.search(lam.get("explicacion", ""))
            if m and m.group(1).upper() not in {x.upper() for x in marked}:
                errors.append(f"{where}: explicacion dice 'Respuesta {m.group(1)}' pero correctas son {marked}")

        # 4. Broken CLI syntax
        cli_lines: list[str] = []
        if isinstance(lam.get("lineas"), list):
            cli_lines.extend(str(x) for x in lam["lineas"])
        if isinstance(lam.get("pasos"), list):
            for p in lam["pasos"]:
                cmd = p.get("comando") if isinstance(p, dict) else None
                if isinstance(cmd, list):
                    cli_lines.extend(cmd)
                elif isinstance(cmd, str):
                    cli_lines.append(cmd)
        for m in ATTACHED_DOT_CLI_RE.finditer("\n".join(cli_lines)):
            errors.append(f"{where}: falta espacio antes del punto en '{m.group(1)}'")
        seen_prose_dots: set[int] = set()
        for regex in (ATTACHED_DOT_PROSE_RE, ATTACHED_DOT_PATH_FLAG_RE):
            for m in regex.finditer(visible):
                if m.start(1) in seen_prose_dots:
                    continue
                seen_prose_dots.add(m.start(1))
                errors.append(f"{where}: falta espacio antes del punto en '{m.group(1)}'")
        if tipo == "completa_comando":
            cmd_text = " ".join(str(x) for x in lam.get("lineas") or [])
            hint = str(lam.get("pista") or "")
            if "docker build" in cmd_text and ("punto final" in hint.lower() or "build context" in hint.lower()):
                tokens = cmd_text.split()
                if not any(tok in (".", "./") or tok.startswith(("$", "/")) for tok in tokens):
                    errors.append(f"{where}: 'docker build' en completa_comando omite el build context ('.')")

        # 5. Recurring Spanish typos in visible Spanish strings
        for part in non_code_parts:
            for m in Y_BEFORE_I_RE.finditer(part):
                word = m.group(1)
                if word in ROMAN_II_PLUS:
                    continue
                errors.append(f"{where}: posible cacofonía '{m.group(0)}' (usa 'e {word}')")
            for m in STICKY_PAIR_RE.finditer(part):
                errors.append(f"{where}: espacio faltante '{m.group(0)}' (usa '{m.group(1)} y {m.group(2)}')")
            for m in STICKY_OPT_VERB_RE.finditer(part):
                if m.group(0) in VALID_SPANISH_A_WORDS:
                    continue
                errors.append(f"{where}: falta espacio tras opción en '{m.group(0)}' (usa '{m.group(1)} {m.group(2)}')")
            if DOUBLE_SPACE_RE.search(part):
                errors.append(f"{where}: doble espacio en texto visible '{part[:70]}'")

        # 6. Safe text character budget per layout
        if tipo == "concepto_visual":
            for i_step, step in enumerate(lam.get("pasos") or [], 1):
                det = str(step.get("detalle") or "")
                if len(det) > 55:
                    warnings.append(f"{where}: pasos[{i_step - 1}].detalle mide {len(det)} chars (> 55), riesgo de corte")
        elif tipo == "origen":
            nombre = str(lam.get("nombre") or "")
            if len(nombre) > 18:
                warnings.append(f"{where}: origen 'nombre' mide {len(nombre)} chars (> 18), puede envolver en 2 líneas")
        elif tipo == "tarjetas":
            for i_card, card in enumerate(lam.get("tarjetas") or [], 1):
                det = str(card.get("detalle") or "")
                if len(det) > 85:
                    warnings.append(f"{where}: tarjetas[{i_card - 1}].detalle mide {len(det)} chars (> 85)")
        elif tipo == "capas_imagen":
            layers = lam.get("capas_imagen") or []
            max_chars = 26 if len(layers) >= 5 else 58
            for i_layer, layer in enumerate(layers, 1):
                det = str(layer.get("detalle") or "")
                if len(det) > max_chars:
                    warnings.append(f"{where}: capas_imagen[{i_layer - 1}].detalle mide {len(det)} chars (> {max_chars})")

        # 7. Cross-references and manual slide numbers
        for ref_id in lam.get("referencias") or []:
            if ref_id not in all_ids:
                errors.append(f"{where}: referencia '{ref_id}' no existe en {deck_dir.name}")
        for m in bd.SLIDE_REF.finditer(visible + "\n" + str(lam.get("notas") or "")):
            t_deck, t_id = m.group(1), m.group(2)
            if t_deck:
                target_set = external_ids(t_deck)
                if target_set is None:
                    errors.append(f"{where}: mazo inexistente en {{lamina:{t_deck}:{t_id}}}")
                elif t_id not in target_set:
                    errors.append(f"{where}: id '{t_id}' inexistente en mazo '{t_deck}'")
            elif t_id not in all_ids:
                errors.append(f"{where}: id '{t_id}' inexistente en {deck_dir.name}")

    # Terms definition typo check (outside visible slide scan)
    for term in spec.get("terminos") or []:
        defn = str(term.get("definicion") or "")
        for m in Y_BEFORE_I_RE.finditer(defn):
            if m.group(1) not in ROMAN_II_PLUS:
                errors.append(f"{deck_dir.name} | término '{term['termino']}': cacofonía '{m.group(0)}'")
        if DOUBLE_SPACE_RE.search(defn):
            errors.append(f"{deck_dir.name} | término '{term['termino']}': doble espacio en definición")

    # Warnings for hardcoded slide numbers and bare ids
    for w in bd.hardcoded_slide_numbers(deck_dir.name, spec):
        warnings.append(w)

    return errors, warnings


def main() -> int:
    parser = argparse.ArgumentParser(description="Linter estático rápido de calidad de contenido para mazos en content/.")
    parser.add_argument("--deck", help="Mazo a revisar, por ejemplo 04-containers. Por defecto todos.")
    parser.add_argument("--no-quiz-split", action="store_true", help="Omite la comprobación de división de quizzes.")
    args = parser.parse_args()

    bank, assets = bd.load_bank()
    dirs = [d for d in bd.deck_dirs() if not args.deck or d.name == args.deck]
    if args.deck and not dirs:
        print(f"No existe el mazo '{args.deck}' en {bd.CONTENT}.", file=sys.stderr)
        return 1

    total_errors = 0
    total_warnings = 0
    for d in dirs:
        errors, warnings = lint_deck(d, bank, assets, check_quiz_split=not args.no_quiz_split)
        total_errors += len(errors)
        total_warnings += len(warnings)
        for e in errors:
            print(f"ERROR {e}")
        for w in warnings:
            print(f"AVISO {w}")
        print(f"{d.name}: {len(errors)} errores, {len(warnings)} avisos.")
    return 1 if total_errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
