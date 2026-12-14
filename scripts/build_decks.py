#!/usr/bin/env python3
"""Build the study decks from content/ with the gcp-pptx-template renderer.

Usage:
    python scripts/build_decks.py                      # every deck into decks/, then lint
    python scripts/build_decks.py --deck 01-foundations --chapter 3 --out <folder>
    python scripts/build_decks.py --check              # content checks only, no template needed

A module whose deck.json has division_por_capitulo is written as one .pptx per chapter in decks/<deck>/
(01-foundations gives decks/01-foundations/01-01-best-practices.pptx and so on), each with its own cover,
agenda with the current chapter framed, footer and closing slide. --chapter N then builds that chapter's file.

A deck is a folder content/NN-name/ with deck.json and one JSON file per chapter. Quiz entries in a
chapter take the question and options verbatim from content/question-bank/preguntas.json by number,
so the bank stays the single source of the exam text. See docs/specs/deck-sources.md.

Exit codes: 0 success, 1 content, render or lint errors, 2 the template is missing or at another commit.
"""

from __future__ import annotations

import argparse
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parent.parent
CONTENT = ROOT / "content"
DECKS = ROOT / "decks"
BANK_DIR = CONTENT / "question-bank"
LOCK = ROOT / "templates" / "gcp-pptx-template.json"
REPORTS = ROOT / "docs" / "reports"
IMAGE_TOKEN = re.compile(r"\[Imagen[^\]]*\]")
SENTENCE_END = (".", "?", "!", ":", ")", ";")
BULLET_START = re.compile(r"^(?:[✑•\-*]|\d+[.)]|[A-Z][.)]\s)")


def load_json(path: Path) -> Any:
    return json.loads(path.read_text(encoding="utf-8"))


def load_bank() -> tuple[dict[int, dict[str, Any]], dict[str, Any]]:
    bank = load_json(BANK_DIR / "preguntas.json")
    return {q["number"]: q for q in bank["questions"]}, bank["assets"]


def deck_dirs() -> list[Path]:
    return sorted(p for p in CONTENT.iterdir() if p.is_dir() and (p / "deck.json").exists())


# ---------------------------------------------------------------------------
# Exam text from the bank
# ---------------------------------------------------------------------------

def join_wrapped_lines(text: str) -> list[str]:
    """Paragraphs of the source text. A long line cut in the middle of a sentence joins the next line."""
    out: list[str] = []
    for line in (raw.strip() for raw in text.replace("\r", "").split("\n")):
        if not line:
            continue
        prev = out[-1] if out else ""
        if prev and len(prev) > 60 and not prev.endswith(SENTENCE_END) and not BULLET_START.match(line):
            out[-1] = f"{prev} {line}"
        else:
            out.append(line)
    return out


def image_paths(question: dict[str, Any], assets: dict[str, Any], field: str) -> list[str]:
    return [str((BANK_DIR / assets[r["asset_id"]]["local_path"]).resolve()) for r in question["image_refs"] if r["field"] == field]


def stem_segments(question: dict[str, Any], assets: dict[str, Any]) -> list[Any]:
    """Question text with each image kept where the source placed it."""
    images = image_paths(question, assets, "question_text")
    pieces = IMAGE_TOKEN.split(question["question_text"])
    segments: list[Any] = []
    for i, piece in enumerate(pieces):
        paras = join_wrapped_lines(piece)
        if paras:
            segments.append("\n".join(paras))
        if i < len(pieces) - 1 and i < len(images):
            segments.append({"imagen": images[i]})
    segments += [{"imagen": p} for p in images[len(pieces) - 1:]]
    return segments


def ocr_notes(question: dict[str, Any], assets: dict[str, Any]) -> str:
    texts = [assets[r["asset_id"]].get("ocr_text", "").strip() for r in question["image_refs"]]
    texts = [t for t in texts if t]
    if not texts:
        return ""
    return "\nTEXTO DE LAS IMÁGENES (OCR automático sin verificar, revisa la imagen): " + " || ".join(" ".join(t.split()) for t in texts)


OWN_ID = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)+$")


def own_question(entry: dict[str, Any]) -> dict[str, Any]:
    """An own exam style question written in the quiz entry, shaped like a bank question. Its answer is the verified one."""
    right = set(entry.get("respuesta", []))
    return {"number": entry["id"], "id": entry["id"], "question_text": entry.get("pregunta", ""), "image_refs": [], "own": True,
            "choices": [{"letter": a.get("letra"), "text": a.get("texto", ""), "is_correct": a.get("letra") in right} for a in entry.get("alternativas", [])]}


def quiz_slide(entry: dict[str, Any], question: dict[str, Any], assets: dict[str, Any], k: int, total: int, chapter: int) -> dict[str, Any]:
    source = sorted(c["letter"] for c in question["choices"] if c["is_correct"])
    verified = sorted(entry["respuesta"])
    options = []
    for i, c in enumerate(question["choices"]):
        opt = {"letra": c["letter"], "texto": "\n".join(join_wrapped_lines(IMAGE_TOKEN.sub("", c["text"])))}
        imgs = image_paths(question, assets, f"choices[{i}].text")
        if imgs:
            opt["imagen"] = imgs[0]
        if c["letter"] in verified:
            opt["correcta"] = True
        elif entry.get("descartes", {}).get(c["letter"]):
            opt["motivo"] = entry["descartes"][c["letter"]]
        options.append(opt)
    subtema = entry.get("subtema") or f"Quiz {k} de {total}"
    if entry.get("pasada") == 2 and "Pasada" not in subtema:
        subtema = f"Pasada 2 | {subtema}"
    lam: dict[str, Any] = {
        "tipo": "quiz",
        "capitulo": chapter,
        "subtema": subtema,
        "titular": entry["titular"],
        "pregunta": stem_segments(question, assets),
        "alternativas": options,
        "explicacion": entry["explicacion"],
        "referencias": entry.get("referencias", []),
    }
    if verified != source:
        lam["respuesta_fuente"] = source
    for key in ("claves", "resumen"):
        if entry.get(key):
            lam[key] = entry[key]
    plain = re.sub(r"\[\[(.+?)\]\]|\{\{(.+?)\}\}", lambda m: m.group(1) or m.group(2), entry["explicacion"])
    origin = (f"Pregunta propia {question['id']}, escrita como en el examen y verificada con la documentación oficial."
              if question.get("own") else f"Pregunta {question['number']} del banco de práctica (id {question['id']}), enunciado en inglés como en el examen.")
    notes = [
        f"QUIZ {k} DE {total}. {origin}",
        f"ESCENARIO: {entry['notas']}",
        f"RESPUESTA: {', '.join(verified)}. {plain}",
    ]
    if verified != source:
        notes.append(f"REVISIÓN: la fuente marcaba {', '.join(source)}. Evidencia: {entry['evidencia']}")
    notes.append("DINÁMICA: las alternativas entran solas, clic 1 marca la correcta, clic 2 muestra la explicación y el botón a la lámina del concepto.")
    lam["notas"] = "\n".join(notes) + ocr_notes(question, assets)
    return lam


# ---------------------------------------------------------------------------
# Deck assembly
# ---------------------------------------------------------------------------

def check_own_entry(entry: dict[str, Any], where: str, errors: list[str]) -> None:
    """An own question has an id instead of a bank number, its English stem and options, and an official link."""
    if "numero" in entry:
        errors.append(f"{where}: una pregunta propia lleva 'id' y no 'numero'")
    if not OWN_ID.match(str(entry.get("id", ""))):
        errors.append(f"{where}: el 'id' de una pregunta propia es kebab-case, por ejemplo m03-c5-q1")
    letters = [a.get("letra") for a in entry.get("alternativas", [])]
    if not str(entry.get("pregunta", "")).strip() or not 2 <= len(letters) <= 6 or len(set(letters)) != len(letters) or not all(str(a.get("texto", "")).strip() for a in entry.get("alternativas", [])):
        errors.append(f"{where}: escribe 'pregunta' y de 2 a 6 'alternativas' con 'letra' única y 'texto'")
    if not str(entry.get("evidencia", "")).startswith("https://"):
        errors.append(f"{where}: una pregunta propia necesita 'evidencia' con un enlace oficial")


def check_descartes(entry: dict[str, Any], letters: set[str], where: str, errors: list[str]) -> None:
    """'descartes' argues every wrong option, one reason per letter, and never the right one."""
    if "descartes" not in entry:
        return
    reasons = entry["descartes"]
    wrong = letters - set(entry.get("respuesta", []))
    if not isinstance(reasons, dict):
        errors.append(f"{where}: 'descartes' es un objeto con una razón por letra incorrecta")
        return
    missing = sorted(k for k in wrong if not str(reasons.get(k, "")).strip())
    extra = sorted(set(reasons) - wrong)
    if missing:
        errors.append(f"{where}: faltan 'descartes' para {missing}, argumenta por qué cada alternativa incorrecta falla")
    if extra:
        errors.append(f"{where}: 'descartes' trae {extra}, que no son alternativas incorrectas")


def check_entry(entry: dict[str, Any], question: dict[str, Any] | None, where: str, errors: list[str]) -> None:
    if question is None:
        errors.append(f"{where}: la pregunta {entry.get('numero')} no existe en el banco")
        return
    letters = {c["letter"] for c in question["choices"]}
    for key in ("titular", "respuesta", "explicacion", "notas"):
        if not entry.get(key):
            errors.append(f"{where}: falta '{key}'")
    if set(entry.get("respuesta", [])) - letters:
        errors.append(f"{where}: la respuesta {entry.get('respuesta')} no está entre {sorted(letters)}")
    check_descartes(entry, letters, where, errors)
    source = sorted(c["letter"] for c in question["choices"] if c["is_correct"])
    if sorted(entry.get("respuesta", [])) != source and not str(entry.get("evidencia", "")).startswith("https://"):
        errors.append(f"{where}: la respuesta difiere de la fuente ({source}), agrega 'evidencia' con un enlace oficial")
    if not entry.get("referencias"):
        errors.append(f"{where}: agrega al menos una 'referencias' a la lámina que explica el concepto")


SLIDE_MINUTES = {"concepto_visual": 1.5, "codigo_paso": 2.0, "flujo_eventos": 1.5, "arbol_decision": 1.5, "tabla": 1.5,
                 "quiz": 1.5, "prediccion": 1.0, "mapa_progreso": 0.5, "portadilla_capitulo": 0.3, "pausa": 0.0,
                 "caza_error": 2.0, "terminal_paso": 2.0, "linea_instancias": 1.5, "anatomia_pregunta": 2.0,
                 "completa_comando": 2.0, "matriz_permisos": 2.0, "ordena_pasos": 1.5, "mito_realidad": 1.5,
                 "capas_imagen": 1.5, "pipeline_cicd": 1.5, "duelo_plataformas": 1.5,
                 "ciclo_contenedor": 1.5, "cascada_iam": 1.5, "divisor_trafico": 1.5,
                 "laboratorio_prompt": 1.5, "selector_modelo": 1.5, "anatomia_agente": 1.5}
PAUSE_TITLES = ["Pausa corta: el cerebro guarda lo que acabas de ver", "Pausa: levántate antes de seguir",
                "Pausa activa para volver con la mente fresca"]
PAUSE_ACTIONS = [
    [{"texto": "Párate y estira la espalda", "icono": "self_improvement"}, {"texto": "Toma un vaso de agua", "icono": "water_drop"},
     {"texto": "Mira lejos durante 20 segundos", "icono": "visibility"}],
    [{"texto": "Camina un minuto", "icono": "directions_walk"}, {"texto": "Di en voz alta la última idea", "icono": "psychology"},
     {"texto": "Respira lento tres veces", "icono": "self_improvement"}],
    [{"texto": "Prepara un café o un té", "icono": "local_cafe"}, {"texto": "Anota una duda en un papel", "icono": "edit_note"},
     {"texto": "Vuelve cuando suene la alarma", "icono": "alarm"}]]


def badges(lam: dict[str, Any], caso: dict[str, Any] | None, where: str, errors: list[str]) -> dict[str, Any]:
    """Move mas_alla, pasada and caso flags to visible badges (at most 2 badges per slide)."""
    slide = dict(lam)
    pasada = slide.pop("pasada", None)
    mas_alla = slide.pop("mas_alla", False)
    has_caso = slide.pop("caso", False)
    insignias: list[dict[str, Any]] = []
    if slide.get("tipo") != "quiz":
        if mas_alla and pasada is not None:
            insignias.append({"texto": "Pasada 2: Más allá", "icono": "explore", "color": "amarillo"})
        elif mas_alla:
            insignias.append({"texto": "Más allá del curso", "icono": "explore", "color": "amarillo"})
        elif pasada == 1:
            insignias.append({"texto": "Pasada 1", "icono": "school", "color": "verde"})
        elif pasada == 2:
            insignias.append({"texto": "Pasada 2: Examen", "icono": "quiz", "color": "amarillo"})
        if has_caso:
            if caso:
                insignias.append({"texto": f"Caso {caso['nombre']}", "icono": caso.get("icono", "storefront"), "color": "azul"})
            else:
                errors.append(f"{where}: la lámina pide 'caso' pero deck.json no define 'caso'")
    if insignias:
        slide["insignias"] = insignias + list(slide.get("insignias", []))
    return slide


DIFFICULTY_WORDS = {"fácil", "media", "medio", "difícil", "baja", "bajo", "alta", "alto"}


def semaforo_errors(lam: dict[str, Any], source: str) -> list[str]:
    """A tabla cell, card text or option that is only a difficulty or intensity word needs a semaforo cell."""
    found: list[tuple[str, Any]] = []
    for r, row in enumerate(lam.get("filas") or [], 1):
        if isinstance(row, list):
            found += [(f"celda de tabla fila {r}, columna {c}", cell) for c, cell in enumerate(row, 1)]
    for c, card in enumerate(lam.get("tarjetas") or [], 1):
        if isinstance(card, dict):
            found += [(f"tarjeta {c}, campo '{k}'", v) for k, v in card.items() if k in ("titulo", "detalle", "texto")]
    for o, option in enumerate(lam.get("opciones") or [], 1):
        found.append((f"opción {o}", option.get("texto") if isinstance(option, dict) else option))
    form = '{"semaforo": "verde|amarillo|rojo", "texto": "..."}'
    return [f"{source} lámina '{lam.get('id') or lam.get('titular', '-')}': {element} dice solo '{text}', usa una celda semáforo {form}"
            for element, text in found if isinstance(text, str) and text.strip().lower().rstrip(".") in DIFFICULTY_WORDS]


CONTEXTO_SKIP = ("portada", "agenda", "pausa", "mapa_progreso", "origen")


def contexto_errors(deck: str, laminas: list[dict[str, Any]], contexto: list[dict[str, str]]) -> list[str]:
    """A concept named in deck.json contexto must not appear before the slide whose id is its historia.

    The deck's opening slides (before the first section break) only preview the module, block maps list every block
    title, and an origin story may name what came after it, so none of them count as a use of the concept.
    """
    errors: list[str] = []
    first_section = next((i for i, lam in enumerate(laminas) if lam["tipo"] == "portadilla_capitulo"), 0)
    for item in contexto:
        concepto, historia = item["concepto"], item["historia"]
        origin = next((i for i, lam in enumerate(laminas) if lam.get("id") == historia), None)
        if origin is None:
            errors.append(f"{deck}/deck.json contexto: la historia '{historia}' del concepto '{concepto}' no existe en el mazo")
            continue
        for lam in laminas[first_section:origin]:
            if lam["tipo"] not in CONTEXTO_SKIP and mentions(concepto, visible_text(lam)):
                errors.append(f"{deck}: la lámina '{lam.get('id') or lam.get('titular') or lam['tipo']}' menciona '{concepto}' antes de la lámina '{historia}' que lo introduce")
    return errors


def cadence_errors(deck: str, archivo: str, slides: list[dict[str, Any]], k: int) -> list[str]:
    """Report a run of k + 2 slides from the chapter without a prediccion, once per run."""
    errors: list[str] = []
    run = 0
    for lam in slides:
        if lam.get("tipo") == "prediccion":
            run = 0
            continue
        run += 1
        if run == k + 2:
            errors.append(f"{deck}/{archivo}: {run} láminas seguidas sin 'prediccion' antes de '{lam.get('titular')}' (máximo {k + 1})")
    return errors


def is_split(deck_dir: Path) -> bool:
    """A module with division_por_capitulo in deck.json is published as one .pptx per chapter."""
    return bool(load_json(deck_dir / "deck.json").get("division_por_capitulo"))


def chapter_deck_name(deck: str, archivo: str) -> str:
    """Output name of one chapter of a split module: 01-foundations and 03-data-storage.json give 01-foundations/01-03-data-storage."""
    return f"{deck}/{deck.split('-', 1)[0]}-{Path(archivo).stem}"


def chapter_terms(deck_dir: Path, archivo: str) -> list[dict[str, Any]]:
    data = load_json(deck_dir / archivo)
    out = list(data.get("terminos", []))
    for item in data.get("bloques", []):
        if isinstance(item, str) and not (deck_dir / item).exists():
            continue
        out += (load_json(deck_dir / item) if isinstance(item, str) else item).get("terminos", [])
    return out


def chapter_opening(deck: str, meta: dict[str, Any], i: int) -> list[dict[str, Any]]:
    """Cover and agenda of chapter i of a split module. Chapter 1 also keeps the module's other opening slides."""
    split = meta["division_por_capitulo"]
    chapters = meta["capitulos"]
    n, ch = len(chapters), chapters[i - 1]
    skills = ch.get("google_skills")
    folder = f"decks/{deck}/"
    out: list[dict[str, Any]] = []
    for lam in meta.get("inicio", []):
        if lam["tipo"] == "portada":
            out.append({
                **lam,
                "etiqueta": f"{split['etiqueta']} | Capítulo {i} de {n}",
                "titulo": ch["titulo"],
                "subtitulo": f"En Google Skills: {skills}" if skills else "Repaso propio de esta guía, sin módulo equivalente en Google Skills",
                "notas": f"PORTADA: este archivo es el capítulo {i} de {n} del {split['pie']}, que sigue el curso {split['curso']} de Google Skills. "
                         + (f"En Google Skills este capítulo corresponde al módulo {skills}. " if skills else "Este capítulo es un repaso propio de la guía y no tiene módulo equivalente en Google Skills. ")
                         + f"Los {n} capítulos están en la carpeta {folder}, numerados en orden.",
            })
        elif lam["tipo"] == "agenda":
            out.append({
                **lam,
                "titular": f"Estás en el capítulo {i} de {n}: {ch['titulo']}",
                "actual": i,
                "notas": f"AGENDA: el recorrido completo del {split['pie']}. El capítulo enmarcado es este archivo. Cada capítulo es un archivo de {folder} con su número en el nombre, por ejemplo {chapter_deck_name(deck, ch['archivo']).split('/')[-1]}.pptx.",
            })
        elif i == 1:
            out.append(lam)
    return out


def chapter_closing(deck: str, meta: dict[str, Any], i: int) -> list[dict[str, Any]]:
    """Last slide of chapter i of a split module: the module's closing for the last chapter, otherwise where the module goes on."""
    chapters = meta["capitulos"]
    n = len(chapters)
    if i == n:
        return meta.get("final", [])
    split = meta["division_por_capitulo"]
    ch, nxt = chapters[i - 1], chapters[i]
    nxt_file = f"{chapter_deck_name(deck, nxt['archivo']).split('/')[-1]}.pptx"
    minutes = re.match(r"\d+ min", nxt.get("resumen", ""))
    return [{
        "tipo": "cierre",
        "capitulo": i,
        "subtema": "Próximo capítulo",
        "titular": f"Sigue con el capítulo {i + 1} de {n}: {nxt['titulo']}",
        "conclusion": f"Terminaste el capítulo {i}, {ch['titulo']}. El {split['pie']} sigue en el archivo del capítulo {i + 1}, en esta misma carpeta.",
        "etiqueta_responsable": "Dónde",
        "decisiones": [
            {"decision": f"Rehacer el quiz del capítulo {i} y anotar errores", "responsable": "Este archivo", "semana": "Hoy"},
            {"decision": f"Abrir el capítulo {i + 1}: {nxt['titulo']}", "responsable": nxt_file, "semana": minutes.group(0) if minutes else "Siguiente"},
        ],
        "notas": f"CIERRE DEL CAPÍTULO {i}. Antes de seguir, rehaz las preguntas del quiz que fallaste y anota por qué. El {split['pie']} continúa con el capítulo {i + 1}, {nxt['titulo']}, en el archivo {nxt_file} de la misma carpeta.",
    }]


def assemble(deck_dir: Path, bank: dict[int, dict[str, Any]], assets: dict[str, Any], only_chapter: int | None = None,
             origins: list[dict[str, str]] | None = None) -> tuple[dict[str, Any], list[dict[str, Any]], list[str]]:
    """Return the template spec, the quiz index and the content errors of one deck.

    When origins is given, it receives one entry per slide of the spec with its source file and block title.
    """
    meta = load_json(deck_dir / "deck.json")
    errors: list[str] = []
    chapters = meta["capitulos"]
    # A chapter marked "pendiente" is listed in the agenda but not built yet, so the others keep their real number.
    pending = not only_chapter and any(ch.get("pendiente") for ch in chapters)
    selected = [only_chapter] if only_chapter else [i for i in range(1, len(chapters) + 1) if not chapters[i - 1].get("pendiente")]
    split = meta.get("division_por_capitulo") if only_chapter else None
    spec = {k: v for k, v in meta.items() if k not in ("capitulos", "inicio", "final", "terminos", "contexto", "division_por_capitulo")}
    shown = range(1, len(chapters) + 1) if split or pending else selected
    spec["capitulos"] = [{k: v for k, v in chapters[i - 1].items() if k not in ("archivo", "google_skills", "pendiente")} for i in shown]
    if split:
        spec["pie_marca"] = f"{split['pie']} | Cap. {only_chapter} de {len(chapters)}: {chapters[only_chapter - 1]['titulo']}"
    terms: dict[str, dict[str, Any]] = {} if split else {t["termino"]: t for t in meta.get("terminos", [])}
    caso = meta.get("caso")
    ritmo = meta.get("ritmo") or {}
    pausa_cada = ritmo.get("pausa_cada_minutos")
    minutos_pausa = ritmo.get("minutos_pausa", 0)
    prediccion_cada = ritmo.get("prediccion_cada")
    laminas: list[dict[str, Any]] = []
    quiz_index: list[dict[str, Any]] = []
    estudio = 0.0
    pausas = 0
    origin = {"archivo": f"{deck_dir.name}/deck.json", "bloque": "", "capitulo": ""}

    def push(lam: dict[str, Any]) -> None:
        nonlocal estudio
        laminas.append(lam)
        errors.extend(semaforo_errors(lam, origin["archivo"]))
        if origins is not None:
            origins.append(dict(origin))
        estudio += SLIDE_MINUTES.get(lam["tipo"], 1.0)

    def pausa(new_number: int, al_volver: str) -> None:
        nonlocal estudio, pausas
        i = pausas
        push({
            "tipo": "pausa",
            "capitulo": new_number,
            "subtema": "Pausa",
            "titular": PAUSE_TITLES[i % 3],
            "minutos": minutos_pausa,
            "acciones": PAUSE_ACTIONS[i % 3],
            "al_volver": al_volver,
            "notas": f"PAUSA de {minutos_pausa} minutos. Llevas cerca de {round(estudio)} minutos de estudio. Haz las acciones y vuelve con {al_volver}.",
        })
        pausas += 1
        estudio = 0.0

    for lam in chapter_opening(deck_dir.name, meta, only_chapter) if split else meta.get("inicio", []):
        push(badges(lam, caso, f"{deck_dir.name}/deck.json", errors))
    for k, i in enumerate(selected, 1):
        new_number = i if split or pending else k
        chapter = chapters[i - 1]
        if chapter.get("editado_en_powerpoint"):
            # Its .pptx is the source and no JSON is left to read (decision 0006).
            continue
        data = load_json(deck_dir / chapter["archivo"])
        archivo = chapter["archivo"]
        source = f"{deck_dir.name}/{archivo}"
        origin.update(archivo=source, bloque="", capitulo=chapter["titulo"])
        push({"tipo": "portadilla_capitulo", "capitulo": new_number, "notas": data.get("notas_portadilla") or f"PORTADILLA: {chapter['titulo']}. {chapter.get('resumen', '')}"})
        chapter_slides: list[dict[str, Any]] = []
        block_terms: list[dict[str, Any]] = []
        block_quiz: list[dict[str, Any]] = []
        if "bloques" in data:
            bloques: list[dict[str, Any]] = []
            block_files: list[str] = []
            for item in data["bloques"]:
                if isinstance(item, str):
                    path = deck_dir / item
                    if not path.exists():
                        errors.append(f"{deck_dir.name}/{archivo}: no existe el bloque {item}")
                        continue
                    block = load_json(path)
                else:
                    block = item
                bloques.append(block)
                block_files.append(item if isinstance(item, str) else "")
                block_terms += block.get("terminos", [])
                block_quiz += block.get("quiz", [])
            total = len(bloques)
            for b, block in enumerate(bloques, 1):
                titulo = block["titulo"]
                origin.update(archivo=f"{deck_dir.name}/{block_files[b - 1]}" if block_files[b - 1] else source, bloque=titulo)
                if b > 1 and pausa_cada and estudio >= pausa_cada:
                    pausa(new_number, f"bloque {b}, {titulo}")
                push({
                    "tipo": "mapa_progreso",
                    "capitulo": new_number,
                    "subtema": titulo,
                    "titular": f"Bloque {b} de {total}: {titulo}",
                    "bloques": [{"titulo": x["titulo"], **({"icono": x["icono"]} if x.get("icono") else {})} for x in bloques],
                    "actual": b,
                    "meta": block["meta"],
                    "progreso": {"actual": b, "total": total},
                    "notas": block.get("notas") or f"MAPA: bloque {b} de {total}, {titulo}. Meta: {block['meta']}.",
                })
                for lam in block.get("laminas", []):
                    slide = {**lam, "capitulo": new_number, "progreso": {"actual": b, "total": total}}
                    if "pasada" in block and "pasada" not in slide:
                        slide["pasada"] = block["pasada"]
                    if not slide.get("subtema"):
                        slide["subtema"] = titulo
                    slide = badges(slide, caso, source, errors)
                    chapter_slides.append(slide)
                    push(slide)
        else:
            for lam in data.get("laminas", []):
                slide = badges({**lam, "capitulo": new_number}, caso, source, errors)
                chapter_slides.append(slide)
                push(slide)
        origin.update(archivo=source, bloque="quiz")
        entries = [*data.get("quiz", []), *block_quiz]
        if entries and pausa_cada and estudio >= pausa_cada:
            pausa(new_number, "el quiz del capítulo")
        for k, entry in enumerate(entries, 1):
            where = f"{deck_dir.name}/{chapter['archivo']} quiz {k} (pregunta {entry.get('numero', entry.get('id'))})"
            before = len(errors)
            if "pregunta" in entry:
                check_own_entry(entry, where, errors)
                question = own_question(entry) if len(errors) == before else None
            else:
                question = bank.get(entry.get("numero"))
            if len(errors) > before:
                continue
            check_entry(entry, question, where, errors)
            if len(errors) > before:
                continue
            push(badges(quiz_slide(entry, question, assets, k, len(entries), new_number), caso, source, errors))
            quiz_index.append({"numero": question["number"], "capitulo": i, "archivo": chapter["archivo"], "respuesta": sorted(entry["respuesta"]), "fuente": sorted(c["letter"] for c in question["choices"] if c["is_correct"]), "evidencia": entry.get("evidencia", ""), "referencias": entry.get("referencias", [])})
        if prediccion_cada:
            errors += cadence_errors(deck_dir.name, archivo, chapter_slides, prediccion_cada)
        for t in [*data.get("terminos", []), *block_terms]:
            terms.setdefault(t["termino"], t)
    if split:
        # A chapter file is read on its own, so a term defined in deck.json or in another chapter gets its footnote here too.
        # The chapter's own definition wins. deck.json holds the terms of chapters that have no JSON, so it comes before them.
        # The English quiz stem, options and key phrases are left out because the template never footnotes them.
        taught = "\n".join(visible_text({k: v for k, v in lam.items() if k not in ("pregunta", "alternativas", "claves")})
                           for lam in laminas if lam["tipo"] not in ("portada", "cierre"))
        shared = [*meta.get("terminos", []), *(t for ch in chapters if not ch.get("editado_en_powerpoint")
                                                 for t in chapter_terms(deck_dir, ch["archivo"]))]
        for t in shared:
            if t["termino"] not in terms and mentions(t["termino"], taught):
                terms[t["termino"]] = t
    origin.update(archivo=f"{deck_dir.name}/deck.json", bloque="", capitulo="")
    last = only_chapter if split else (selected[-1] if selected else len(chapters)) if pending else len(selected)
    for lam in chapter_closing(deck_dir.name, meta, only_chapter) if split else meta.get("final", []):
        slide = {**lam, "capitulo": last} if "capitulo" in lam else dict(lam)
        push(badges(slide, caso, f"{deck_dir.name}/deck.json", errors))
    if not only_chapter:
        errors += contexto_errors(deck_dir.name, laminas, meta.get("contexto", []))
    if only_chapter:
        known = {lam["id"] for lam in laminas if lam.get("id")}
        for lam in laminas:
            if lam.get("referencias"):
                outside = [r for r in lam["referencias"] if r not in known]
                if split and outside:
                    errors.append(f"{deck_dir.name}/{chapters[only_chapter - 1]['archivo']}: {lam.get('id') or lam.get('titular', lam['tipo'])[:40]} remite a {', '.join(outside)}, que queda en otro archivo del módulo")
                lam["referencias"] = [r for r in lam["referencias"] if r in known] or []
                if lam["tipo"] == "quiz" and not lam["referencias"]:
                    lam.pop("referencias")
    spec["laminas"] = laminas
    errors += slide_ref_errors(deck_dir.name, laminas, not only_chapter or bool(split))
    spec["terminos"], notes = plan_terms(laminas, list(terms.values()))
    errors += notes
    return spec, quiz_index, errors


# ---------------------------------------------------------------------------
# Terms across chapters
# ---------------------------------------------------------------------------

HIDDEN_KEYS = {"notas", "notas_respuesta", "id", "referencias", "evidencia", "icono", "icon_type", "icon_id", "imagen", "color", "color_hex", "tipo", "variante", "delta_color", "capitulo", "anexo", "codigo",
               "desde", "hasta", "disposicion", "mas_alla", "pasada", "caso", "progreso", "correcta", "actual", "total", "minutos", "glossary_exclude", "variante_intencional", "etiqueta_usuario", "etiqueta_proveedor"}

URL_RE = re.compile(r"(?:https?://|\$[A-Za-z0-9_]+/)\S+")
PATH_RE = re.compile(r"(?<![A-Za-z0-9_:])/[A-Za-z0-9._/-]+")
CLOUD_RUN_CONTEXT_RE = re.compile(r"\b(?:Cloud\s+Run|gcloud\s+run|docker\s+run)\b|run\.app", re.IGNORECASE)
NON_K8S_SERVICE_RE = re.compile(
    r"\b(?:Cloud\s+Run\s+services?|gcloud\s+(?:run\s+)?services|managed\s+services|self-service)\b",
    re.IGNORECASE,
)


def visible_text(lam: dict[str, Any]) -> str:
    """The text a slide shows, close to what the template draws. The verbatim exam text of a quiz or a question anatomy is left out."""
    exam = {"quiz": {"pregunta", "alternativas"}, "anatomia_pregunta": {"enunciado", "opciones", "frase"}}
    skip = HIDDEN_KEYS | exam.get(lam["tipo"], set())
    out: list[str] = []

    def walk(value: Any) -> None:
        if isinstance(value, str):
            out.append(value)
        elif isinstance(value, list):
            for item in value:
                walk(item)
        elif isinstance(value, dict):
            for key, item in value.items():
                if key not in skip:
                    walk(item)

    walk({k: v for k, v in lam.items() if k not in skip})
    return re.sub(r"\[\[|\]\]|\{\{|\}\}", "", "\n".join(out))


def term_variants(name: str) -> list[str]:
    return [v.strip() for v in re.split(r"\s+/\s+", name) if v.strip()]


def mask_for_term(variant: str, text: str) -> str:
    """Strip URLs, paths and misleading multi-word phrases before checking a glossary term."""
    cleaned = URL_RE.sub(" ", text)
    cleaned = PATH_RE.sub(" ", cleaned)
    if variant.upper() == "RUN":
        cleaned = CLOUD_RUN_CONTEXT_RE.sub(" ", cleaned)
    if variant.lower() == "service":
        cleaned = NON_K8S_SERVICE_RE.sub(" ", cleaned)
    return cleaned


def mentions(name: str, text: str, excluded: list[str] | tuple[str, ...] | set[str] | None = None) -> bool:
    variants = term_variants(name)
    if excluded:
        excl = {str(e).strip().lower() for e in excluded if str(e).strip()}
        if name.strip().lower() in excl or any(v.lower() in excl for v in variants):
            return False
    for v in variants:
        cleaned = mask_for_term(v, text)
        flags = 0 if (v.isupper() and len(v) >= 2) else re.IGNORECASE
        if re.search(rf"(?<![\w]){re.escape(v)}(?![\w])", cleaned, flags):
            return True
    return False


def is_acronym_term(name: str) -> bool:
    for tok in re.findall(r"[A-Za-z0-9&]+", name):
        upper = sum(1 for ch in tok if ch.isupper())
        if 2 <= len(tok) <= 6 and upper >= 2 and upper / len(tok) >= 0.6:
            return True
    return False


def plan_terms(laminas: list[dict[str, Any]], terms: list[dict[str, Any]]) -> tuple[list[dict[str, Any]], list[str]]:
    """Merge the chapters' terms and keep the template's rule of at most 3 new footnotes per slide.

    Chapters define terms on their own, so the same term can arrive twice ("Canary" and "canary") and a term
    from a later chapter can first appear on an earlier slide that already introduces 3 terms. The first
    definition of a term wins. When a slide would introduce more than 3, acronyms keep their footnote (the
    lint requires it) and the extra plain-word terms are dropped from the deck. Too many acronyms on one
    slide is reported as an error to fix by hand.
    """
    kept, problems, _ = place_terms(laminas, terms)
    return kept, problems


def place_terms(laminas: list[dict[str, Any]], terms: list[dict[str, Any]]) -> tuple[list[dict[str, Any]], list[str], dict[str, int]]:
    """Keep at most 3 new footnotes per slide and return the index of the slide where each kept term starts."""
    kept: list[dict[str, Any]] = []
    seen: set[str] = set()
    for t in terms:
        variants = {v.lower() for v in term_variants(t["termino"])}
        if variants & seen:
            continue
        seen |= variants
        kept.append(t)
    order = [t["termino"] for t in kept]
    allowed_caps: dict[str, set[int]] = {
        t["termino"]: set(t["capitulos"]) for t in kept if t.get("capitulos")
    }
    defined: list[str] = []
    dropped: set[str] = set()
    problems: list[str] = []
    first: dict[str, int] = {}
    for i, lam in enumerate(laminas, 1):
        if lam["tipo"] in ("portada", "cierre"):
            continue
        text = visible_text(lam)
        excluded = lam.get("glossary_exclude") or []
        chap = lam.get("capitulo")
        new = [
            n for n in order
            if n not in defined and n not in dropped
            and (n not in allowed_caps or chap in allowed_caps[n])
            and mentions(n, text, excluded=excluded)
        ]
        if len(new) > 3:
            acronyms = [n for n in new if is_acronym_term(n)]
            words = [n for n in new if n not in acronyms]
            if len(acronyms) > 3:
                problems.append(f"lámina {i} ({lam.get('titular') or lam['tipo']}) estrena {len(acronyms)} siglas: {acronyms}. Máximo 3, reparte o explica alguna antes")
            new = (acronyms + words)[:3] if len(acronyms) <= 3 else acronyms[:3]
            dropped.update(n for n in words if n not in new)
        defined.extend(new)
        first.update((n, i - 1) for n in new)
    used = set(defined)
    return [t for t in kept if t["termino"] in used], problems, first


# ---------------------------------------------------------------------------
# Template, render and reports
# ---------------------------------------------------------------------------

def template_dir(allow_other_commit: bool) -> Path:
    lock = load_json(LOCK)
    path = Path(os.environ.get("GCP_PPTX_TEMPLATE") or ROOT.parent / "gcp-pptx-template")
    if not (path / "scripts" / "gcp_layouts.py").exists():
        print(f"No encuentro gcp-pptx-template en {path}. Clónalo ahí o define GCP_PPTX_TEMPLATE.", file=sys.stderr)
        raise SystemExit(2)
    head = subprocess.run(["git", "-C", str(path), "rev-parse", "HEAD"], capture_output=True, text=True).stdout.strip()
    if head != lock["commit"] and not allow_other_commit:
        print(f"gcp-pptx-template está en {head[:12]} y el lock pide {lock['commit'][:12]}. Usa git checkout {lock['commit'][:12]} o --any-template-commit.", file=sys.stderr)
        raise SystemExit(2)
    return path


def _import_template_renderer(allow_other_commit: bool = True) -> tuple[Path, Any]:
    template = template_dir(allow_other_commit)
    scripts_dir = str(template / "scripts")
    if scripts_dir not in sys.path:
        sys.path.insert(0, scripts_dir)
    import gcp_layouts as gl  # noqa: E402
    import renderer_extensions  # noqa: E402

    renderer_extensions.apply_extensions(gl, ROOT)
    return template, gl


def load_renderer() -> Any:
    """Import gcp_layouts from the template. Locating and probing slides accepts any template commit."""
    _, gl = _import_template_renderer(True)
    return gl


def numbered_slides(spec: dict[str, Any], origins: list[dict[str, str]], gl: Any) -> list[dict[str, Any]]:
    """One entry per rendered slide, numbered as the render numbers them. Quizzes, predictions and order slides split."""
    out: list[dict[str, Any]] = []
    number = 0
    for index, (lam, origin) in enumerate(zip(spec["laminas"], origins)):
        for part in gl.expand_quiz([lam]):
            number += 1
            part_name = (
                part.get("_quiz", {}).get("part")
                or part.get("_pred", {}).get("part")
                or part.get("_order", {}).get("part")
                or ""
            )
            kind = lam["tipo"] if part_name in ("", "full", "question", "challenge") else f"{lam['tipo']} ({part_name})"
            out.append({"numero": number, "indice": index, "lam": lam, "tipo": kind, "_part": part_name, "id": lam.get("id", ""), **origin})
    return out


def print_where(deck: str, numbers: list[int], slides: list[dict[str, Any]]) -> int:
    status = 0
    for n in numbers:
        if not 1 <= n <= len(slides):
            print(f"ERROR {deck}: la lámina {n} no existe, el mazo tiene {len(slides)}", file=sys.stderr)
            status = 1
            continue
        s = slides[n - 1]
        print(f"{deck} #{n} | capítulo: {s['capitulo'] or '-'} | bloque: {s['bloque'] or '-'} | archivo: {s['archivo']} | "
              f"id: {s['id'] or '-'} | tipo: {s['tipo']} | titular: {s['lam'].get('titular', '-')}")
    return status


def print_show(deck: str, numbers: list[int], slides: list[dict[str, Any]]) -> int:
    """Where each slide comes from plus its source fields, without the speaker notes, to edit one slide without
    reading its whole block file."""
    status = print_where(deck, numbers, slides)
    for n in numbers:
        if 1 <= n <= len(slides):
            lam = slides[n - 1]["lam"]
            body = {k: v for k, v in lam.items() if k != "notas" and not k.startswith("_")}
            print(f"#{n} {json.dumps(body, ensure_ascii=False)}")
            if lam.get("notas"):
                print(f"#{n} notas: {len(lam['notas'])} caracteres, omitidas")
    return status


def print_terms(deck: str, spec: dict[str, Any], slides: list[dict[str, Any]]) -> int:
    """One line per footnote term, in slide order, with the slide where its note appears and its definition."""
    _, _, first = place_terms(spec["laminas"], spec["terminos"])
    by_index: dict[int, dict[str, Any]] = {}
    for s in slides:
        by_index.setdefault(s["indice"], s)
    rows = [(by_index[first[t["termino"]]], t) for t in spec["terminos"] if t["termino"] in first]
    for s, t in sorted(rows, key=lambda row: row[0]["numero"]):
        print(f"{deck} #{s['numero']} | {s['id'] or '-'} | {t['termino']}: {t['definicion']}")
    return 0


def answer_key(slides: list[dict[str, Any]]) -> list[str]:
    """One line per prediction, question anatomy and quiz: the answer shown and the start of its explanation,
    so a reviewer can check that each answer matches its explanation letter by letter."""
    lines = []
    for s in slides:
        lam, kind = s["lam"], s["tipo"]
        if kind == "prediccion":
            right = [o["texto"] for o in lam.get("opciones", []) if o.get("correcta")]
            why = lam.get("explicacion", "")
        elif kind == "anatomia_pregunta":
            right = [f"{o['letra']}. {o['texto']}" for o in lam["opciones"] if o["letra"] == lam["respuesta"]]
            why = lam.get("por_que", "")
        elif kind in ("quiz", "quiz (question)"):
            right = [f"{o['letra']}. {o.get('texto', '')}" for o in lam.get("alternativas", []) if o.get("correcta")]
            why = lam.get("explicacion", "")
        else:
            continue
        lines.append(f"#{s['numero']} {kind} {s['id'] or lam.get('titular', '')[:40]} | respuesta: {' / '.join(right)} | explicación: {why[:140]}")
    return lines


def missing_reasons(deck: str, spec: dict[str, Any]) -> list[str]:
    """Count quiz and prediction slides whose wrong options carry no 'motivo'. Printed as a warning, because decks
    written before the owner asked for these reasons still lack them."""
    def unargued(options: list[dict[str, Any]]) -> bool:
        return any(not o.get("correcta") and not str(o.get("motivo", "")).strip() for o in options)

    quiz = sum(1 for lam in spec["laminas"] if lam["tipo"] == "quiz" and unargued(lam.get("alternativas", [])))
    pred = sum(1 for lam in spec["laminas"] if lam["tipo"] == "prediccion" and unargued(lam.get("opciones", [])))
    if not quiz and not pred:
        return []
    return [f"{deck}: {quiz} preguntas del quiz y {pred} predicciones sin 'descartes' o 'motivo' que argumenten cada alternativa incorrecta"]


def repeated_images(deck: str, spec: dict[str, Any]) -> list[str]:
    """A photo used on two slides of one deck looks like a copy and teaches nothing new. Printed as a warning,
    because decks built before this check still repeat some photos."""
    seen: dict[str, str] = {}
    errors = []

    def images(o: Any) -> list[str]:
        if isinstance(o, dict):
            return [v for k, v in o.items() if k == "imagen" and isinstance(v, str)] + [i for k, v in o.items() if k != "imagen" for i in images(v)]
        if isinstance(o, list):
            return [i for v in o for i in images(v)]
        return []

    for lam in spec["laminas"]:
        if lam["tipo"] == "quiz":
            continue
        where = lam.get("id") or lam.get("titular", lam["tipo"])[:40]
        for img in dict.fromkeys(images(lam)):
            if img in seen:
                errors.append(f"{deck}: la foto {img} se repite en {seen[img]} y {where}, usa otra foto o un esquema")
            else:
                seen[img] = where
    return errors


def repeated_terms(deck_dir: Path) -> list[str]:
    """A term defined in two files: the build keeps the first and drops the other, which parallel writers do not see."""
    owner: dict[str, str] = {}
    out = []
    for f in sorted(deck_dir.rglob("*.json")):
        data = load_json(f)
        if not isinstance(data, dict):
            continue
        inline = [b for b in data.get("bloques", []) if isinstance(b, dict)]
        for t in [*data.get("terminos", []), *(t for b in inline for t in b.get("terminos", []))]:
            key, where = t["termino"].lower(), str(f.relative_to(deck_dir))
            if key in owner:
                out.append(f"{deck_dir.name}: el término '{t['termino']}' ya está definido en {owner[key]}, quítalo de {where}")
            else:
                owner[key] = where
    return out


SLIDE_ID_MENTION = re.compile(r"\bc\d{2}-[a-z0-9]+(?:-[a-z0-9]+)*\b")
SLIDE_REF = re.compile(r"\{lamina:(?:([a-z0-9-]+):)?(c\d{2}-[a-z0-9]+(?:-[a-z0-9]+)*)\}")
MANUAL_SLIDE_NUM = re.compile(r"\bl[aá]minas?\s+\d+\b", re.IGNORECASE)


def deck_slide_ids(deck_dir: Path) -> set[str]:
    """Return every slide id declared in deck_dir (deck.json, chapters and block files)."""
    meta = load_json(deck_dir / "deck.json")
    ids = {lam["id"] for key in ("inicio", "final") for lam in meta.get(key, []) if lam.get("id")}
    for ch in meta.get("capitulos", []):
        ch_path = deck_dir / ch["archivo"]
        # Another deck cannot get a slide number from a chapter edited in PowerPoint, so its ids do not count.
        if not ch_path.exists() or ch.get("editado_en_powerpoint"):
            continue
        data = load_json(ch_path)
        for lam in data.get("laminas", []):
            if lam.get("id"):
                ids.add(lam["id"])
        for item in data.get("bloques", []):
            block = load_json(deck_dir / item) if isinstance(item, str) and (deck_dir / item).exists() else item
            if isinstance(block, dict):
                for lam in block.get("laminas", []):
                    if lam.get("id"):
                        ids.add(lam["id"])
    return ids


def slide_ref_errors(deck: str, laminas: list[dict[str, Any]], whole_deck: bool) -> list[str]:
    """A slide id in visible text prints as a slug; {lamina:id} and {lamina:deck:id} must point to existing slides."""
    ids = {lam["id"] for lam in laminas if lam.get("id")}
    other_ids: dict[str, set[str] | None] = {}
    out: list[str] = []

    def get_other_ids(target_deck: str) -> set[str] | None:
        if target_deck not in other_ids:
            target_dir = CONTENT / target_deck
            other_ids[target_deck] = deck_slide_ids(target_dir) if (target_dir / "deck.json").exists() else None
        return other_ids[target_deck]

    for lam in laminas:
        text = visible_text(lam)
        where = lam.get("id") or lam.get("titular", lam["tipo"])[:40]
        for name in sorted(set(SLIDE_ID_MENTION.findall(SLIDE_REF.sub("", text)))):
            out.append(f"{deck}: {where} muestra el id {name}, escríbelo como {{lamina:{name}}} para que salga el número de lámina")
        raw = json.dumps({k: v for k, v in lam.items() if k not in ("id", "referencias")}, ensure_ascii=False)
        seen_refs: set[tuple[str, str]] = set()
        for m in SLIDE_REF.finditer(raw):
            target_deck, target_id = m.group(1) or "", m.group(2)
            if (target_deck, target_id) in seen_refs:
                continue
            seen_refs.add((target_deck, target_id))
            if target_deck:
                target_set = get_other_ids(target_deck)
                if target_set is None:
                    out.append(f"{deck}: {where} cita {{lamina:{target_deck}:{target_id}}}, pero no existe el mazo '{target_deck}'")
                elif target_id not in target_set:
                    out.append(f"{deck}: {where} cita {{lamina:{target_deck}:{target_id}}}, pero no existe en {target_deck}")
            elif whole_deck and target_id not in ids:
                out.append(f"{deck}: {where} cita {{lamina:{target_id}}}, pero no hay lámina con ese id")
    return out


def resolve_slide_refs(
    spec: dict[str, Any],
    gl: Any,
    bank: dict[int, dict[str, Any]] | None = None,
    assets: dict[str, Any] | None = None,
) -> dict[str, Any]:
    """Replace each {lamina:id} or {lamina:deck:id} with its rendered slide number, or ? when absent.

    A slide of a split module is cited as its number in its chapter file, followed by that file's name.
    """
    def slide_numbers(target_spec: dict[str, Any]) -> dict[str, int]:
        out: dict[str, int] = {}
        count = 0
        for lam in target_spec["laminas"]:
            if lam.get("id"):
                out.setdefault(lam["id"], count + 1)
            count += len(gl.expand_quiz([lam]))
        return out

    numbers = slide_numbers(spec)
    other_cache: dict[str, dict[str, int | str]] = {}
    loaded_bank: tuple[dict[int, dict[str, Any]], dict[str, Any]] | None = (bank, assets) if bank is not None and assets is not None else None

    def other_numbers(deck_name: str) -> dict[str, int | str]:
        nonlocal loaded_bank
        if deck_name not in other_cache:
            target_dir = CONTENT / deck_name
            if not (target_dir / "deck.json").exists():
                other_cache[deck_name] = {}
            else:
                if loaded_bank is None:
                    loaded_bank = load_bank()
                target_meta = load_json(target_dir / "deck.json")
                if target_meta.get("division_por_capitulo"):
                    found: dict[str, int | str] = {}
                    for i, ch in enumerate(target_meta["capitulos"], 1):
                        if ch.get("editado_en_powerpoint"):
                            continue
                        target_spec, _, _ = assemble(target_dir, loaded_bank[0], loaded_bank[1], i)
                        file = chapter_deck_name(deck_name, ch["archivo"]).split("/")[-1]
                        for slide_id, number in slide_numbers(target_spec).items():
                            found.setdefault(slide_id, f"{number} del archivo {file}.pptx")
                    other_cache[deck_name] = found
                else:
                    target_spec, _, _ = assemble(target_dir, loaded_bank[0], loaded_bank[1])
                    other_cache[deck_name] = slide_numbers(target_spec)
        return other_cache[deck_name]

    def replace(m: re.Match[str]) -> str:
        target_deck, target_id = m.group(1), m.group(2)
        mapping = other_numbers(target_deck) if target_deck else numbers
        return str(mapping.get(target_id, "?"))

    def fix(value: Any) -> Any:
        if isinstance(value, str):
            return SLIDE_REF.sub(replace, value)
        if isinstance(value, list):
            return [fix(v) for v in value]
        if isinstance(value, dict):
            return {k: fix(v) for k, v in value.items()}
        return value

    return {**spec, "laminas": fix(spec["laminas"])}


def dangling_ids(deck: str, spec: dict[str, Any]) -> list[str]:
    """A slide id named in another slide's text or notes that no slide has, for example after a writer removed it."""
    ids = {lam["id"] for lam in spec["laminas"] if lam.get("id")}
    out = []
    for lam in spec["laminas"]:
        text = json.dumps({k: v for k, v in lam.items() if k != "id"}, ensure_ascii=False)
        text = SLIDE_REF.sub(lambda m: "" if m.group(1) else m.group(0), text)
        for name in sorted(set(SLIDE_ID_MENTION.findall(text)) - ids):
            out.append(f"{deck}: {lam.get('id') or lam.get('titular', lam['tipo'])[:40]} cita la lámina {name}, que no existe")
    return out


def hardcoded_slide_numbers(deck: str, spec: dict[str, Any]) -> list[str]:
    """Warn when slide text or notes write a slide number by hand instead of using {lamina:id}."""
    skip = {"id", "referencias", "evidencia", "imagen", "archivo"}
    out: list[str] = []

    def walk_strings(value: Any) -> list[str]:
        if isinstance(value, str):
            return [value]
        if isinstance(value, list):
            return [s for item in value for s in walk_strings(item)]
        if isinstance(value, dict):
            return [s for k, item in value.items() if k not in skip for s in walk_strings(item)]
        return []

    for lam in spec["laminas"]:
        where = lam.get("id") or lam.get("titular", lam["tipo"])[:40]
        seen: list[str] = []
        for s in walk_strings(lam):
            for hit in MANUAL_SLIDE_NUM.findall(s):
                if hit not in seen:
                    seen.append(hit)
        for hit in seen:
            out.append(f"{deck}: {where} escribe '{hit}' a mano, usa {{lamina:id}} o {{lamina:mazo:id}}")
    return out


PROBE_SKIP = ("portada", "agenda", "portadilla_capitulo", "cierre")


def probe_slides(spec: dict[str, Any], slides: list[dict[str, Any]], gl: Any) -> list[str]:
    """Render each slide alone after the cover, agenda and a chapter break. Return one line per slide that fails."""
    base = {k: v for k, v in spec.items() if k not in ("laminas", "terminos")}
    cover = [lam for lam in spec["laminas"] if lam["tipo"] in ("portada", "agenda")]
    first = {}
    for s in slides:
        first.setdefault(s["indice"], s)
    problems: list[str] = []
    for index, lam in enumerate(spec["laminas"]):
        if lam["tipo"] in PROBE_SKIP:
            continue
        one = {k: v for k, v in lam.items() if k != "referencias"}
        brk = {"tipo": "portadilla_capitulo", "capitulo": lam.get("capitulo", 1), "notas": "x"}
        try:
            gl.render_deck({**base, "terminos": [], "laminas": [*cover, brk, one]})
        except Exception as e:  # noqa: BLE001
            s = first[index]
            problems.append(f"lámina {s['numero']} | id: {s['id'] or '-'} | tipo: {lam['tipo']} | {' '.join(str(e).split())[:200]}")
    return problems


def partial_spec(spec: dict[str, Any], ids: list[str]) -> tuple[dict[str, Any] | None, list[str]]:
    """A small spec with the cover, the agenda, one chapter break and the slides with the given ids."""
    if not ids:
        return None, ["--only no trae ningún id de lámina"]
    by_id = {lam["id"]: lam for lam in spec["laminas"] if lam.get("id")}
    unknown = [i for i in ids if i not in by_id]
    if unknown:
        return None, [f"no existe la lámina con id '{i}' en el mazo" for i in unknown]
    chosen = [by_id[i] for i in ids]
    known = set(ids)
    slides = []
    for lam in chosen:
        refs = [r for r in lam.get("referencias", []) if r in known]
        slides.append({**{k: v for k, v in lam.items() if k != "referencias"}, **({"referencias": refs} if refs else {})})
    cover = [lam for lam in spec["laminas"] if lam["tipo"] in ("portada", "agenda")]
    brk = {"tipo": "portadilla_capitulo", "capitulo": chosen[0].get("capitulo", 1), "notas": "Vista parcial."}
    terms, _ = plan_terms([*cover, brk, *slides], spec["terminos"])
    return {**{k: v for k, v in spec.items() if k not in ("laminas", "terminos")}, "terminos": terms, "laminas": [*cover, brk, *slides]}, []


def deck_slides_by_id(deck_dir: Path) -> list[tuple[str, dict[str, Any]]]:
    """Return (id, slide_dict) pairs in deck order across deck.json, chapters and block files."""
    meta = load_json(deck_dir / "deck.json")
    out: list[tuple[str, dict[str, Any]]] = []
    for lam in meta.get("inicio", []):
        if lam.get("id"):
            out.append((lam["id"], lam))
    for ch in meta.get("capitulos", []):
        ch_path = deck_dir / ch["archivo"]
        # Another deck cannot get a slide number from a chapter edited in PowerPoint, so its ids do not count.
        if not ch_path.exists() or ch.get("editado_en_powerpoint"):
            continue
        data = load_json(ch_path)
        for lam in data.get("laminas", []):
            if lam.get("id"):
                out.append((lam["id"], lam))
        for item in data.get("bloques", []):
            block = load_json(deck_dir / item) if isinstance(item, str) and (deck_dir / item).exists() else item
            if isinstance(block, dict):
                for lam in block.get("laminas", []):
                    if lam.get("id"):
                        out.append((lam["id"], lam))
    for lam in meta.get("final", []):
        if lam.get("id"):
            out.append((lam["id"], lam))
    return out


def changed_slide_ids(repo: Path, deck_dir: Path, since: str = "HEAD") -> list[str]:
    """Return slide ids in deck_dir whose source differs from the git revision `since`."""
    rel = deck_dir.resolve().relative_to(repo.resolve()).as_posix()
    listed = subprocess.run(
        ["git", "-C", str(repo), "ls-tree", "-r", "--name-only", since, "--", rel],
        capture_output=True,
        text=True,
        encoding="utf-8",
        check=True,
    )
    old_slides: dict[str, dict[str, Any]] = {}
    with tempfile.TemporaryDirectory() as tmp:
        tmp_deck = Path(tmp) / deck_dir.name
        tmp_deck.mkdir(parents=True)
        for git_path in listed.stdout.splitlines():
            if not git_path.endswith(".json"):
                continue
            show = subprocess.run(
                ["git", "-C", str(repo), "show", f"{since}:{git_path}"],
                capture_output=True,
                check=True,
            )
            sub_rel = Path(git_path).relative_to(rel)
            target = tmp_deck / sub_rel
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(show.stdout)
        if (tmp_deck / "deck.json").exists():
            old_slides = dict(deck_slides_by_id(tmp_deck))
    return [sid for sid, lam in deck_slides_by_id(deck_dir) if old_slides.get(sid) != lam]


def export_png(
    template: Path,
    pptx: Path,
    slides: list[int] | None = None,
    per_sheet: int | None = None,
    cols: int | None = None,
) -> Path | None:
    """Export the slides of a pptx to PNG with the template's preview tool. None when the tool is missing."""
    tool = template / "scripts" / "preview_deck.py"
    if not tool.exists():
        print(f"--png omitido: no existe {tool}", file=sys.stderr)
        return None
    out = pptx.with_name(f"{pptx.stem}-png")
    cmd = [sys.executable, str(tool), str(pptx), "--out", str(out)]
    if slides:
        cmd += ["--slides", ",".join(str(n) for n in slides)]
    if per_sheet is not None:
        cmd += ["--per-sheet", str(per_sheet)]
    if cols is not None:
        cmd += ["--cols", str(cols)]
    done = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8")
    if done.returncode != 0:
        print(f"--png falló: {(done.stderr or done.stdout).strip()[-300:]}", file=sys.stderr)
        return None
    return out


def source_command_lines(lam: dict[str, Any]) -> list[str]:
    """Return every command line authored in a terminal_paso, completa_comando or concepto_visual slide."""
    out: list[str] = []
    kind = lam.get("tipo")
    if kind == "terminal_paso":
        for step in lam.get("pasos") or []:
            cmd = step.get("comando", [])
            out.extend(cmd.splitlines() if isinstance(cmd, str) else list(cmd))
    elif kind == "completa_comando":
        resp = lam.get("respuesta")
        right = resp[0] if isinstance(resp, list) and resp else resp
        ans = ""
        for opt in lam.get("opciones") or []:
            if isinstance(opt, dict) and opt.get("letra") == right:
                ans = str(opt.get("texto", ""))
                break
        for ln in lam.get("lineas") or []:
            out.append(ln.replace("____", ans) if "____" in ln else ln)
    elif kind == "concepto_visual" and isinstance(lam.get("visual"), dict):
        term = lam["visual"].get("terminal")
        if isinstance(term, str):
            out.extend(term.splitlines())
        elif isinstance(term, list):
            out.extend(term)
    return [ln.strip() for ln in out if isinstance(ln, str) and ln.strip()]


def find_wrapped_commands(slides: list[dict[str, Any]], pdf_pages: list[str]) -> list[dict[str, Any]]:
    """Compare authored command lines against extracted PDF lines and return only commands split across lines."""
    def strip_prompt(text: str) -> str:
        s = text.strip()
        return s[2:].strip() if s.startswith("$ ") else s

    def norm_ws(text: str) -> str:
        return re.sub(r"\s+", " ", text).strip()

    def matches(target: str, lines: list[str]) -> bool:
        if len(lines) == 1:
            return target in norm_ws(strip_prompt(lines[0]))
        candidates = [lines[0].strip()]
        for nxt in lines[1:]:
            part = nxt.strip()
            candidates = [f"{c}{sep}{part}" for c in candidates for sep in ("", " ")]
        return any(target in norm_ws(strip_prompt(c)) for c in candidates)

    wraps: list[dict[str, Any]] = []
    for s in slides:
        if not 1 <= s["numero"] <= len(pdf_pages):
            continue
        cmd_lines = source_command_lines(s["lam"])
        if not cmd_lines:
            continue
        raw_lines = [ln for ln in pdf_pages[s["numero"] - 1].splitlines() if ln.strip()]
        single_norm = [norm_ws(strip_prompt(ln)) for ln in raw_lines]
        for src in cmd_lines:
            target = norm_ws(strip_prompt(src))
            if not target or any(target in pn for pn in single_norm):
                continue
            found: list[str] | None = None
            for k in (2, 3, 4):
                for i in range(len(raw_lines) - k + 1):
                    chunk = raw_lines[i : i + k]
                    if matches(target, chunk) and not matches(target, chunk[1:]) and not matches(target, chunk[:-1]):
                        found = [c.strip() for c in chunk]
                        break
                if found:
                    break
            if found:
                wraps.append({
                    "numero": s["numero"],
                    "id": s["id"],
                    "archivo": s["archivo"],
                    "fuente": src,
                    "pdf": found,
                })
    return wraps


def quiz_slides(prs: Any) -> dict[int, list[int]]:
    found: dict[int, list[int]] = {}
    for idx, slide in enumerate(prs.slides, 1):
        notes = slide.notes_slide.notes_text_frame.text if slide.has_notes_slide else ""
        m = re.match(r"QUIZ \d+ DE \d+\. Pregunta (?:(\d+) del banco|propia ([a-z0-9-]+),)", notes)
        if m:
            found.setdefault(int(m.group(1)) if m.group(1) else m.group(2), []).append(idx)
    return found


def manual_quiz_index(deck_dir: Path, bank: dict[int, dict[str, Any]]) -> tuple[dict[int, list[dict[str, Any]]], list[str]]:
    """Bank questions of the chapters edited in PowerPoint, read from the speaker notes of their .pptx.

    Returns the quiz index of each such chapter and the chapters left out because only a Git LFS pointer is checked out.
    """
    from pptx import Presentation

    meta = load_json(deck_dir / "deck.json")
    found: dict[int, list[dict[str, Any]]] = {}
    skipped: list[str] = []
    for i, ch in enumerate(meta["capitulos"], 1):
        if not ch.get("editado_en_powerpoint"):
            continue
        path = DECKS / f"{chapter_deck_name(deck_dir.name, ch['archivo'])}.pptx"
        if not path.exists() or path.read_bytes()[:40].startswith(b"version https://git-lfs"):
            skipped.append(path.name)
            continue
        entries: dict[int, dict[str, Any]] = {}
        for slide in Presentation(str(path)).slides:
            notes = slide.notes_slide.notes_text_frame.text if slide.has_notes_slide and slide.notes_slide.notes_text_frame is not None else ""
            m = re.match(r"QUIZ \d+ DE \d+\. Pregunta (\d+) del banco", notes)
            if not m or int(m.group(1)) in entries:
                continue
            answer = re.search(r"RESPUESTA: ([A-F](?:, [A-F])*)", notes)
            evidence = re.search(r"https?://\S+", notes)
            number = int(m.group(1))
            entries[number] = {"numero": number, "capitulo": i, "archivo": ch["archivo"],
                               "respuesta": sorted(answer.group(1).split(", ")) if answer else [],
                               "fuente": sorted(c["letter"] for c in bank[number]["choices"] if c["is_correct"]),
                               "evidencia": evidence.group(0).rstrip(".,)") if evidence else "", "referencias": []}
        found[i] = list(entries.values())
    return found, skipped


def link_targets(prs: Any, slide_no: int) -> list[int]:
    slide = prs.slides[slide_no - 1]
    # The visible text, not the shape name, holds the number: an owner who edits a chapter in PowerPoint fixes only the text.
    return [int(m.group(1)) for shp in slide.shapes if shp.name.startswith("Link visual Repasa lámina") and shp.has_text_frame
            for m in [re.search(r"(\d+)", shp.text_frame.text)] if m]


def write_report(deck: str, title: str, parts: list[tuple[str, Any, list[dict[str, Any]]]], chapters: list[dict[str, Any]]) -> Path:
    """Write the quiz map of a deck. parts holds (file name, presentation, quiz index) per .pptx, several for a split module."""
    split = len(parts) > 1
    quiz_index = [q for _, _, index in parts for q in index]
    rows = []
    fixes = []
    for file, prs, index in parts:
        where = quiz_slides(prs)
        at = f"{file} " if split else ""
        for q in index:
            slides = where.get(q["numero"], [])
            refs = list(dict.fromkeys(n for s in slides for n in link_targets(prs, s)))
            ch = chapters[q["capitulo"] - 1]["titulo"]
            mark = "corregida" if q["respuesta"] != q["fuente"] else ""
            rows.append(f"| {q['numero']} | {ch} | {at}{'-'.join(map(str, slides))} | {', '.join(q['respuesta'])} | {', '.join(q['fuente'])} | {', '.join(map(str, refs))} | {mark} |")
            if mark:
                fixes.append(f"- Pregunta {q['numero']} ({at}lámina {'-'.join(map(str, slides))}): la fuente marcaba {', '.join(q['fuente'])}, la lámina muestra {', '.join(q['respuesta'])}. Concepto en lámina {', '.join(map(str, refs))}. Evidencia: {q['evidencia']}")
    REPORTS.mkdir(parents=True, exist_ok=True)
    out = REPORTS / f"{deck}-quiz.md"
    text = [
        f"# Quiz map: {title}",
        "",
        "Generated by `python scripts/build_decks.py`. Do not edit by hand.",
        "",
        f"{sum(isinstance(q['numero'], int) for q in quiz_index)} questions from the bank and {sum(isinstance(q['numero'], str) for q in quiz_index)} own exam style questions. {len(fixes)} answers differ from the source and need the owner's review.",
        "",
        "## Answers that differ from the source",
        "",
        *(fixes or ["None."]),
        "",
        "## Every question",
        "",
        ("Slide numbers are 1-based positions in the chapter .pptx named before them." if split else "Slide numbers are 1-based positions in the .pptx.") + " Concept is the slide the explanation links to.",
        "",
        "| Bank # or own id | Chapter | Quiz slide | Answer shown | Source answer | Concept slide | Note |",
        "|---|---|---|---|---|---|---|",
        *rows,
        "",
    ]
    out.write_text("\n".join(text), encoding="utf-8", newline="\n")
    return out


def write_split_index(out_dir: Path, deck: str, meta: dict[str, Any]) -> Path:
    """Write the README.md of a split module's folder: the chapter files in order and their Google Skills module."""
    split = meta["division_por_capitulo"]
    rows = []
    for i, ch in enumerate(meta["capitulos"], 1):
        file = f"{chapter_deck_name(deck, ch['archivo']).split('/')[-1]}.pptx"
        made = "Edited in PowerPoint" if ch.get("editado_en_powerpoint") else "Generated"
        rows.append(f"| {i} | {ch['titulo']} | `{file}` | {ch.get('google_skills') or 'Own review, no Google Skills module'} | {ch.get('resumen', '')} | {made} |")
    out = out_dir / deck / "README.md"
    out.parent.mkdir(parents=True, exist_ok=True)
    text = [
        f"# {deck}",
        "",
        f"Module {deck.split('-', 1)[0]} of the study guide ({split['pie']}), one `.pptx` per chapter. It follows the Google Skills course {split['curso']}.",
        "Open the files in order. Each cover, agenda and footer names the module and the chapter, and the last slide points to the next file.",
        "",
        "Generated by `python scripts/build_decks.py`. Do not edit this README by hand.",
        "A chapter marked Edited in PowerPoint is the source itself: edit that `.pptx` in PowerPoint and commit it. The build never overwrites it.",
        "A Generated chapter comes from its JSON file in `content/` and is overwritten by each build.",
        "",
        "| Chapter | Title | File | Google Skills module | Time and topic | Made |",
        "|---|---|---|---|---|---|",
        *rows,
        "",
    ]
    out.write_text("\n".join(text), encoding="utf-8", newline="\n")
    return out


R2_EARLY_RE = re.compile(r"^\[R2\] lámina (\d+): '([^']+)' aparece por primera vez en la lámina (\d+): su nota debe ir allí$")


def render_with_context_glossary(gl: Any, spec: dict[str, Any]) -> Any:
    """Render spec using context-aware glossary matching and slide-level glossary_exclude without altering the template."""
    orig_fn = getattr(gl, "first_mention_footnotes", None)
    orig_svt = getattr(gl, "slide_visible_text", None)
    orig_tit = getattr(gl, "term_in_text", None)
    if orig_fn is None or orig_svt is None or orig_tit is None:
        return gl.render_deck(spec)
    state: dict[str, Any] = {"exclude": [], "chapter": None}
    by_slide_id: dict[int, tuple[list[str], Any]] = {}
    term_chapters: dict[str, set[int]] = {
        t["termino"]: set(t["capitulos"]) for t in spec.get("terminos", []) if t.get("capitulos")
    }

    def wrapped_footnotes(deck: Any) -> Any:
        by_slide_id.clear()
        for lam, slide in getattr(deck, "slides", []):
            by_slide_id[slide.slide_id] = (list(lam.get("glossary_exclude") or []), lam.get("capitulo"))
        return orig_fn(deck)

    def wrapped_svt(slide: Any, footnotes: bool = True) -> str:
        excl, chap = by_slide_id.get(slide.slide_id, ([], None))
        state["exclude"] = excl
        state["chapter"] = chap
        return orig_svt(slide, footnotes=footnotes)

    def wrapped_tit(term: str, text: str) -> bool:
        allowed = term_chapters.get(term)
        if allowed is not None and state["chapter"] not in allowed:
            return False
        return mentions(term, text, excluded=state["exclude"])

    gl.first_mention_footnotes = wrapped_footnotes
    gl.slide_visible_text = wrapped_svt
    gl.term_in_text = wrapped_tit
    try:
        return gl.render_deck(spec)
    finally:
        gl.first_mention_footnotes = orig_fn
        gl.slide_visible_text = orig_svt
        gl.term_in_text = orig_tit


def _filter_false_r2_errors(raw_errors: list[str], prs: Any, ux_lint: Any, gl: Any | None, spec: dict[str, Any] | None) -> list[str]:
    """Drop R2 false-positive 'first seen' errors caused by URLs, paths, Cloud Run -> RUN, chapter scopes, or glossary_exclude."""
    slide_infos = [ux_lint.SlideInfo(idx, s) for idx, s in enumerate(prs.slides, 1)]
    excludes: list[tuple[list[str], Any]] = []
    term_chapters: dict[str, set[int]] = {}
    if spec is not None:
        term_chapters = {t["termino"]: set(t["capitulos"]) for t in spec.get("terminos", []) if t.get("capitulos")}
    if spec is not None and gl is not None and hasattr(gl, "expand_quiz"):
        for lam in spec.get("laminas", []):
            for _ in gl.expand_quiz([lam]):
                excludes.append((list(lam.get("glossary_exclude") or []), lam.get("capitulo")))
    kept: list[str] = []
    for err in raw_errors:
        m = R2_EARLY_RE.match(err)
        if not m:
            kept.append(err)
            continue
        placed_idx, term = int(m.group(1)), m.group(2)
        allowed = term_chapters.get(term)
        first_real = next(
            (
                j.idx
                for j in slide_infos
                if j.kind != "cover"
                and j.layout != "M12_Decision_Closure"
                and (allowed is None or (j.idx - 1 < len(excludes) and excludes[j.idx - 1][1] in allowed))
                and mentions(term, j.content_text(), excluded=excludes[j.idx - 1][0] if j.idx - 1 < len(excludes) else None)
            ),
            None,
        )
        if first_real == placed_idx:
            continue
        kept.append(err)
    return kept


def _filter_split_r1_errors(raw_errors: list[str], prs: Any, spec: dict[str, Any] | None) -> list[str]:
    """Drop the R1 errors that a chapter file of a split module raises on purpose.

    Its agenda lists every chapter of the module while the file holds one section break, and its generated cover,
    agenda and closing name the chapter as 'capítulo N de M'. Those numbers come from the chapter order in
    deck.json, so they cannot drift from the files. Every other R1 error is kept.
    """
    if not spec:
        return raw_errors
    sections = [lam["capitulo"] for lam in spec["laminas"] if lam["tipo"] == "portadilla_capitulo"]
    if len(sections) != 1 or len(spec["capitulos"]) == 1:
        return raw_errors
    current = spec["capitulos"][sections[0] - 1]["titulo"]
    generated = {1, 2, len(prs.slides)}
    out = []
    for e in raw_errors:
        if e.startswith("[R1]") and e.endswith(f"no coincide con los separadores ['{current}']"):
            continue
        m = re.match(r"\[R1\] lámina (\d+): numeración cruzada de capítulos:", e)
        if m and int(m.group(1)) in generated:
            continue
        out.append(e)
    return out


def lint(template: Path, pptx: Path, spec: dict[str, Any] | None = None, gl: Any | None = None) -> list[str]:
    sys.path.insert(0, str(template / "scripts"))
    import ux_lint  # noqa: E402
    import validate_repo  # noqa: E402
    from pptx import Presentation

    prs = Presentation(str(pptx))
    filtered = _filter_split_r1_errors(_filter_false_r2_errors(ux_lint.lint_presentation(prs, pptx.name).errors, prs, ux_lint, gl, spec), prs, spec)
    errors = [f"linter UX {e}" for e in filtered]
    validate_repo.check_forbidden_slide_chars(prs, pptx, errors)
    validate_repo.check_metatext(prs, pptx, errors)
    return errors


def lint_partial(template: Path, pptx: Path, spec: dict[str, Any], gl: Any) -> list[str]:
    """Lint a file made with --only. It keeps the whole agenda but only the chapter break of the first chosen slide,
    so R1 reports the agenda and the context pills against breaks the file never had. Those errors are dropped."""
    return [e for e in lint(template, pptx, spec=spec, gl=gl)
            if not (e.startswith("linter UX [R1]") and ("no coincide con los separadores" in e or "píldora de contexto" in e))]


PRINT_ALL = 12


def print_problems(problems: list[str], name: str) -> None:
    """Print every problem when there are few. With many, print the count per rule with 3 examples each and save
    the full list to a temporary file, so a broken template does not flood the terminal."""
    if len(problems) <= PRINT_ALL:
        for p in problems:
            print(f"  ERROR {p}")
        return
    by_rule: dict[str, list[str]] = {}
    for p in problems:
        m = re.search(r"\[([RW]\d+)\]", p)
        by_rule.setdefault(m.group(1) if m else "otros", []).append(p)
    full = Path(tempfile.gettempdir()) / f"{name}-lint.txt"
    full.parent.mkdir(parents=True, exist_ok=True)
    full.write_text("\n".join(problems) + "\n", encoding="utf-8", newline="\n")
    for rule, items in sorted(by_rule.items()):
        print(f"  {rule}: {len(items)} errores, por ejemplo:")
        for p in items[:3]:
            print(f"    ERROR {p}")
    print(f"  lista completa: {full}")


def check_bank_usage(all_index: list[dict[str, Any]], bank: dict[int, dict[str, Any]]) -> list[str]:
    seen: dict[int, int] = {}
    errors = []
    for q in all_index:
        seen[q["numero"]] = seen.get(q["numero"], 0) + 1
    for n, count in seen.items():
        if count > 1:
            errors.append(f"la pregunta {n} aparece {count} veces: cada pregunta va en un solo lugar")
    own = sum(1 for n in seen if isinstance(n, str))
    print(f"Banco: {len(seen) - own} de {len(bank)} preguntas ubicadas en mazos." + (f" Preguntas propias: {own}." if own else ""))
    return errors


def safe_console() -> None:
    """Escape characters the console code page lacks (cp1252 on Windows has no arrow), so printing a problem never stops the build."""
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(errors="backslashreplace")


def main() -> int:
    safe_console()
    parser = argparse.ArgumentParser(description="Genera los mazos .pptx de estudio desde content/.")
    parser.add_argument("--deck", help="Carpeta de content/ a generar, por ejemplo 01-foundations. Por defecto todas.")
    parser.add_argument("--chapter", type=int, help="Genera solo este capítulo (para revisar un capítulo rápido).")
    parser.add_argument("--out", type=Path, default=None, help="Carpeta de salida. Con --only es el archivo .pptx de salida.")
    parser.add_argument("--check", action="store_true", help="Solo revisa el contenido, sin renderizar.")
    parser.add_argument("--lint", action="store_true", help="Corre el linter estático rápido (lint_deck.py), sin renderizar.")
    parser.add_argument("--no-report", action="store_true", help="No escribe docs/reports/.")
    parser.add_argument("--where", help="Localiza láminas por número, por ejemplo 17,42: mazo, capítulo, bloque, archivo, id, tipo y titular. No renderiza.")
    parser.add_argument("--show", help="Como --where, y además imprime los campos fuente de cada lámina sin las notas. No renderiza.")
    parser.add_argument("--answers", action="store_true", help="Lista la respuesta y el inicio de la explicación de cada predicción, anatomía y quiz del mazo. No renderiza.")
    parser.add_argument("--probe", action="store_true", help="Renderiza cada lámina sola y lista todos los errores de maquetación a la vez. No escribe .pptx.")
    parser.add_argument("--terms", action="store_true", help="Lista cada término con la lámina donde sale su nota al pie y su definición. No renderiza.")
    parser.add_argument("--only", help="Renderiza solo estas láminas por id, por ejemplo c01-a,c01-b, con la portada, la agenda y una portadilla. Requiere --deck y --out.")
    parser.add_argument("--changed", action="store_true", help="Renderiza y exporta en una hoja de miniaturas solo las láminas cuya fuente cambió. Requiere --deck.")
    parser.add_argument("--since", default="HEAD", help="Referencia de git para comparar con --changed. Por defecto HEAD.")
    parser.add_argument("--png", action="store_true", help="Con --only, exporta las láminas a PNG con preview_deck.py de la plantilla.")
    parser.add_argument("--no-png", action="store_true", help="Con --changed, omite la exportación a PNG.")
    parser.add_argument("--wraps", action="store_true", help="Lista solo las líneas de comando que se parten en dos en el PDF exportado. Requiere --deck.")
    parser.add_argument("--pptx", type=Path, default=None, help="Archivo .pptx para --wraps. Por defecto decks/<mazo>.pptx.")
    parser.add_argument("--any-template-commit", action="store_true", help="Acepta otro commit de gcp-pptx-template.")
    args = parser.parse_args()
    if args.only and (not args.deck or not args.out):
        print("--only necesita --deck y --out <archivo.pptx>.", file=sys.stderr)
        return 1
    if args.changed and not args.deck:
        print("--changed necesita --deck.", file=sys.stderr)
        return 1
    if args.png and not args.only:
        print("--png solo se usa con --only.", file=sys.stderr)
        return 1
    raw_out = args.out
    args.out = args.out or DECKS

    bank, assets = load_bank()
    dirs = [d for d in deck_dirs() if not args.deck or d.name == args.deck]
    if not dirs and not args.deck:
        print("Todavía no hay mazos en content/.")
        return 0
    if not dirs:
        print(f"No hay mazo '{args.deck}' en content/.", file=sys.stderr)
        return 1
    if (args.where or args.show or args.answers or args.probe or args.terms or args.changed or args.wraps) and len(dirs) > 1:
        print("Indica el mazo con --deck: los números de lámina son de un solo mazo.", file=sys.stderr)
        return 1
    if args.lint:
        import lint_deck as ld  # noqa: E402

        total_errors = 0
        for d in dirs:
            errs, warns = ld.lint_deck(d, bank, assets)
            total_errors += len(errs)
            for e in errs:
                print(f"ERROR {e}")
            for w in warns:
                print(f"AVISO {w}")
            print(f"{d.name}: {len(errs)} errores, {len(warns)} avisos.")
        return 1 if total_errors else 0
    if (args.where or args.show or args.terms) and is_split(dirs[0]) and not args.chapter:
        print(f"{dirs[0].name} sale en un archivo por capítulo: agrega --chapter N para numerar las láminas como ese archivo.", file=sys.stderr)
        return 1
    if args.where or args.show:
        raw = args.where or args.show
        try:
            numbers = [int(x) for x in raw.split(",") if x.strip()]
        except ValueError:
            print(f"--where y --show esperan números separados por comas, recibí '{raw}'.", file=sys.stderr)
            return 1
        origins: list[dict[str, str]] = []
        spec, _, _ = assemble(dirs[0], bank, assets, args.chapter, origins)
        slides = numbered_slides(spec, origins, load_renderer())
        return print_show(dirs[0].name, numbers, slides) if args.show else print_where(dirs[0].name, numbers, slides)
    if args.answers:
        origins = []
        spec, _, _ = assemble(dirs[0], bank, assets, args.chapter, origins)
        for line in answer_key(numbered_slides(spec, origins, load_renderer())):
            print(line)
        return 0
    if args.terms:
        origins = []
        spec, _, _ = assemble(dirs[0], bank, assets, args.chapter, origins)
        return print_terms(dirs[0].name, spec, numbered_slides(spec, origins, load_renderer()))
    if args.wraps:
        pptx = args.pptx or (ROOT / "decks" / f"{dirs[0].name}.pptx")
        if not pptx.exists():
            print(f"No existe {pptx}. Genera el mazo o indica --pptx.", file=sys.stderr)
            return 1
        origins = []
        spec, _, _ = assemble(dirs[0], bank, assets, args.chapter, origins)
        template, gl = _import_template_renderer(True)
        import pdf_text  # noqa: E402
        from pypdf import PdfReader  # noqa: E402

        slides = numbered_slides(spec, origins, gl)
        reader = PdfReader(str(pdf_text.export_pdf(pptx)))
        if len(reader.pages) != len(slides):
            print(
                f"ERROR {pptx.name} tiene {len(reader.pages)} páginas y content/{dirs[0].name} tiene {len(slides)} láminas. Regenera el mazo.",
                file=sys.stderr,
            )
            return 1
        wraps = find_wrapped_commands(slides, [p.extract_text() or "" for p in reader.pages])
        for w in wraps:
            print(f"#{w['numero']} {w['id'] or '-'} ({w['archivo']}) | fuente: {w['fuente']} | pdf: {' // '.join(w['pdf'])}")
        if wraps:
            print(f"{len(wraps)} líneas de comando partidas en {len({w['numero'] for w in wraps})} láminas.")
        else:
            print("Ningún comando se parte en dos.")
        return 1 if wraps else 0
    if args.only:
        spec, _, errors = assemble(dirs[0], bank, assets, args.chapter)
        template, gl = _import_template_renderer(True)

        part, missing = partial_spec(resolve_slide_refs(spec, gl, bank, assets), [i.strip() for i in args.only.split(",") if i.strip()])
        for e in [*errors, *missing]:
            print(f"ERROR {e}")
        if part is None:
            return 1
        args.out.parent.mkdir(parents=True, exist_ok=True)
        prs = render_with_context_glossary(gl, part)
        prs.save(str(args.out))
        print(f"{args.out}: {len(prs.slides)} láminas")
        problems = lint_partial(template, args.out, part, gl)
        print(f"{args.out.name}: {len(problems)} errores de diseño")
        print_problems(problems, args.out.stem)
        if args.png:
            png = export_png(template, args.out)
            if png:
                print(f"PNG: {png}")
        return 1 if errors or problems else 0
    if args.changed:
        changed = changed_slide_ids(ROOT, dirs[0], args.since)
        if not changed:
            print(f"Sin láminas cambiadas en {dirs[0].name} respecto a {args.since}. Usa --since HEAD~1 si ya hiciste commit.")
            return 0
        spec, _, errors = assemble(dirs[0], bank, assets, args.chapter)
        template, gl = _import_template_renderer(True)

        part, missing = partial_spec(resolve_slide_refs(spec, gl, bank, assets), changed)
        for e in [*errors, *missing]:
            print(f"ERROR {e}")
        if part is None:
            return 1
        if raw_out is None:
            out_pptx = Path(tempfile.gettempdir()) / f"{dirs[0].name}-changed.pptx"
        elif raw_out.suffix.lower() == ".pptx":
            out_pptx = raw_out
        else:
            out_pptx = raw_out / f"{dirs[0].name}-changed.pptx"
        out_pptx.parent.mkdir(parents=True, exist_ok=True)
        prs = render_with_context_glossary(gl, part)
        prs.save(str(out_pptx))
        cover_count = sum(1 for lam in spec["laminas"] if lam["tipo"] in ("portada", "agenda"))
        start = cover_count + 2
        slide_nums = list(range(start, len(prs.slides) + 1))
        print(f"Cambiadas ({len(changed)}): {', '.join(changed)}")
        print(f"{out_pptx}: {len(prs.slides)} láminas")
        if not args.no_png:
            png = export_png(template, out_pptx, slides=slide_nums, per_sheet=max(1, len(slide_nums)), cols=min(4, max(1, len(slide_nums))))
            if png:
                sheet = png / "sheet-1.png"
                print(f"Hoja: {sheet if sheet.exists() else png}")
        return 1 if errors else 0
    if args.probe:
        origins = []
        spec, _, errors = assemble(dirs[0], bank, assets, args.chapter, origins)
        for e in errors:
            print(f"ERROR {e}")
        gl = load_renderer()
        problems = probe_slides(spec, numbered_slides(spec, origins, gl), gl)
        for p in problems:
            print(f"ERROR {dirs[0].name} {p}")
        print(f"{len(problems)} láminas con error de maquetación de {len(spec['laminas'])}.")
        return 1 if problems or errors else 0
    built = [(d, *assemble(d, bank, assets, args.chapter)) for d in dirs]
    errors = [e for _, _, _, errs in built for e in errs]
    manual: dict[str, dict[int, list[dict[str, Any]]]] = {}
    for d in dirs:
        if is_split(d) and not args.chapter:
            for i, ch in enumerate(load_json(d / "deck.json")["capitulos"], 1):
                if not ch.get("editado_en_powerpoint"):
                    errors += [e for e in assemble(d, bank, assets, i)[2] if e not in errors]
        manual[d.name], skipped = manual_quiz_index(d, bank)
        for name in skipped:
            print(f"AVISO {d.name}/{name}: puntero de Git LFS o archivo ausente, sus preguntas del banco no entran en la cuenta")
    for d, spec, _, _ in built:
        for w in [*repeated_images(d.name, spec), *missing_reasons(d.name, spec), *repeated_terms(d),*([] if args.chapter else dangling_ids(d.name, spec)), *hardcoded_slide_numbers(d.name, spec)]:
            print(f"AVISO {w}")
    if not args.chapter:
        errors += check_bank_usage([q for _, _, idx, _ in built for q in idx] + [q for by_ch in manual.values() for idx in by_ch.values() for q in idx], bank)
    if errors or args.check:
        for e in errors:
            print(f"ERROR {e}")
        print("Contenido OK." if not errors else f"{len(errors)} errores de contenido.")
        return 1 if errors else 0

    template, gl = _import_template_renderer(args.any_template_commit)

    def render_one(name: str, spec: dict[str, Any], quiz_index: list[dict[str, Any]]) -> tuple[Any, int]:
        out = args.out / f"{name}.pptx"
        out.parent.mkdir(parents=True, exist_ok=True)
        resolved_spec = resolve_slide_refs(spec, gl, bank, assets)
        prs = render_with_context_glossary(gl, resolved_spec)
        prs.save(str(out))
        problems = lint(template, out, spec=resolved_spec, gl=gl)
        print(f"{out.relative_to(ROOT) if out.is_relative_to(ROOT) else out}: {len(prs.slides)} láminas, {len(quiz_index)} preguntas, {len(problems)} errores")
        print_problems(problems, name)
        return prs, len(problems)

    failed = 0
    for deck_dir, spec, quiz_index, _ in built:
        chapters = load_json(deck_dir / "deck.json")["capitulos"]
        if is_split(deck_dir):
            parts = []
            for i in [args.chapter] if args.chapter else range(1, len(chapters) + 1):
                name = chapter_deck_name(deck_dir.name, chapters[i - 1]["archivo"])
                if chapters[i - 1].get("editado_en_powerpoint"):
                    from pptx import Presentation

                    source, out = DECKS / f"{name}.pptx", args.out / f"{name}.pptx"
                    if not source.exists():
                        print(f"{source}: falta. El capítulo {i} se edita en PowerPoint y el build no lo genera.")
                        failed += 1
                        continue
                    if source.read_bytes()[:40].startswith(b"version https://git-lfs"):
                        # A checkout without Git LFS, as in CI, holds only the pointer. The file is the owner's, so there is nothing to build.
                        print(f"{source.relative_to(ROOT) if source.is_relative_to(ROOT) else source}: puntero de Git LFS sin descargar, editado en PowerPoint, no se regenera")
                        continue
                    if source.resolve() != out.resolve():
                        out.parent.mkdir(parents=True, exist_ok=True)
                        shutil.copyfile(source, out)
                    prs = Presentation(str(out))
                    print(f"{out.relative_to(ROOT) if out.is_relative_to(ROOT) else out}: {len(prs.slides)} láminas, editado en PowerPoint, no se regenera")
                    parts.append((f"{name.split('/')[-1]}.pptx", prs, manual[deck_dir.name].get(i, [])))
                    continue
                ch_spec, ch_index, _ = assemble(deck_dir, bank, assets, i)
                prs, count = render_one(name, ch_spec, ch_index)
                parts.append((f"{name.split('/')[-1]}.pptx", prs, ch_index))
                failed += count
            if not args.chapter:
                index = write_split_index(args.out, deck_dir.name, load_json(deck_dir / "deck.json"))
                print(f"  índice: {index.relative_to(ROOT) if index.is_relative_to(ROOT) else index}")
        else:
            name = deck_dir.name if not args.chapter else f"{deck_dir.name}-cap{args.chapter:02d}"
            prs, count = render_one(name, spec, quiz_index)
            parts = [(f"{name}.pptx", prs, quiz_index)]
            failed += count
        if not args.chapter and not args.no_report and quiz_index:
            report = write_report(deck_dir.name, spec["titulo_presentacion"], parts, chapters)
            print(f"  informe: {report.relative_to(ROOT)}")
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
