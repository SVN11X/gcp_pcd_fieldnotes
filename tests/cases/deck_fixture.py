"""Shared helpers of the case scripts: a small deck written to a temporary folder and run through the build script."""
import json
import os
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts"))
import build_decks as bd  # noqa: E402

TEMPLATE = Path(os.environ.get("GCP_PPTX_TEMPLATE") or ROOT.parent / "gcp-pptx-template")
if not (TEMPLATE / "scripts" / "gcp_layouts.py").exists():
    TEMPLATE = Path("C:/my_drive/Portafolio/gcp-pptx-template")


def card_slide(slide_id, titular="Idea", **extra):
    return {"tipo": "tarjetas", "id": slide_id, "titular": titular, "notas": "Notas.",
            "tarjetas": [{"titulo": "A", "detalle": "B"}], **extra}


def table_slide(slide_id, rows):
    return {"tipo": "tabla", "id": slide_id, "titular": "Tabla", "notas": "Notas.",
            "columnas": ["Opción", "Nivel"], "filas": rows}


def quiz_entry(bank):
    """The bank question with the longest text, so the render needs an answer slide."""
    q = max(bank.values(), key=lambda x: len(x["question_text"]) + sum(len(c["text"]) for c in x["choices"]))
    return {"numero": q["number"], "titular": "Una pregunta", "respuesta": sorted(c["letter"] for c in q["choices"] if c["is_correct"]),
            "explicacion": "Explicación.", "referencias": ["s1"], "notas": "n"}


def write_deck(root, slides, quiz=None, deck_extra=None, name="99-test"):
    """One chapter with two blocks, the first holding the slides and the second only its map slide. Returns the deck folder."""
    deck = Path(root) / name
    deck.mkdir()
    meta = {"titulo_presentacion": "Prueba", "pie_marca": "Prueba", "modo_uso": "aprendizaje_gcp",
            "capitulos": [{"titulo": "Uno", "resumen": "r", "icono": "school", "archivo": "01.json"}],
            "inicio": [{"tipo": "portada", "titulo": "Prueba", "notas": "n"}, {"tipo": "agenda", "titular": "Agenda", "notas": "n"}],
            "final": [], **(deck_extra or {})}
    chapter = {"terminos": [], "bloques": [{"titulo": "Primero", "meta": "entender A", "laminas": slides}, {"titulo": "Segundo", "meta": "entender B", "laminas": []}]}
    if quiz:
        chapter["quiz"] = [quiz]
    (deck / "deck.json").write_text(json.dumps(meta), encoding="utf-8")
    (deck / "01.json").write_text(json.dumps(chapter), encoding="utf-8")
    return deck


def run_build(*args, content_dir=None):
    """Run build_decks.main with CONTENT pointing at a temporary folder. Returns the finished process."""
    code = ("import sys; sys.path.insert(0, %r); import build_decks as bd; from pathlib import Path; "
            "bd.CONTENT = Path(%r); sys.argv = ['build_decks.py'] + %r; raise SystemExit(bd.main())"
            % (str(ROOT / "scripts"), str(content_dir), list(args)))
    env = {**os.environ, "GCP_PPTX_TEMPLATE": str(TEMPLATE), "PYTHONIOENCODING": "utf-8"}
    return subprocess.run([sys.executable, "-c", code], capture_output=True, text=True, encoding="utf-8", env=env)
