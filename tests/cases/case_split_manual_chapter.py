"""Check that a chapter marked editado_en_powerpoint is copied as it is, needs no JSON, and still counts its bank questions."""
import json
import os
import subprocess
import sys
import tempfile
from pathlib import Path

from pptx import Presentation

sys.path.insert(0, str(Path(__file__).resolve().parent))
import deck_fixture as fx  # noqa: E402
sys.path.insert(0, str(fx.ROOT / "scripts"))
import build_decks as bd  # noqa: E402


def build(content, decks, *args):
    code = ("import sys; sys.path.insert(0, %r); import build_decks as bd; from pathlib import Path; "
            "bd.CONTENT = Path(%r); bd.DECKS = Path(%r); sys.argv = ['build_decks.py'] + %r; raise SystemExit(bd.main())"
            % (str(fx.ROOT / "scripts"), str(content), str(decks), list(args)))
    env = {**os.environ, "GCP_PPTX_TEMPLATE": str(fx.TEMPLATE), "PYTHONIOENCODING": "utf-8"}
    return subprocess.run([sys.executable, "-c", code], capture_output=True, text=True, encoding="utf-8", env=env)


with tempfile.TemporaryDirectory() as tmp:
    root = Path(tmp)
    deck = root / "content" / "99-test"
    deck.mkdir(parents=True)
    meta = {"titulo_presentacion": "Prueba", "pie_marca": "Prueba", "modo_uso": "aprendizaje_gcp",
            "division_por_capitulo": {"etiqueta": "Ruta | Módulo 99", "pie": "Módulo 99 Pruebas", "curso": "Testing Course"},
            "capitulos": [{"titulo": "Uno", "resumen": "10 min: primero", "icono": "school", "archivo": "01-uno.json"},
                          {"titulo": "Dos", "resumen": "20 min: segundo", "icono": "terminal", "archivo": "02-dos.json"}],
            "inicio": [{"tipo": "portada", "titulo": "Prueba", "notas": "n"}, {"tipo": "agenda", "titular": "Agenda", "notas": "n"}],
            "final": [{"tipo": "cierre", "capitulo": 2, "titular": "Fin", "conclusion": "Listo.", "notas": "n",
                       "decisiones": [{"decision": "Repasar", "responsable": "Este mazo", "semana": "Semana 1"}]}]}
    (deck / "deck.json").write_text(json.dumps(meta), encoding="utf-8")
    (deck / "01-uno.json").write_text(json.dumps({"terminos": [], "laminas": [fx.card_slide("c01-a", titular="Primero", capitulo=1)]}), encoding="utf-8")
    (deck / "02-dos.json").write_text(json.dumps({"terminos": [{"termino": "Segundo", "definicion": "Propia."}],
                                                  "laminas": [fx.card_slide("c02-b", titular="Segundo paso")]}), encoding="utf-8")

    decks = root / "decks"
    first = build(root / "content", decks, "--deck", "99-test", "--no-report")
    assert first.returncode == 0, first.stdout + first.stderr
    source = decks / "99-test" / "99-01-uno.pptx"
    edited = Presentation(str(source))
    edited.slides[0].notes_slide.notes_text_frame.text = "Editado a mano en PowerPoint"
    edited.slides[1].notes_slide.notes_text_frame.text = "QUIZ 1 DE 1. Pregunta 1 del banco de práctica.\nRESPUESTA: A. Ver https://cloud.google.com/docs."
    edited.save(str(source))
    owner_bytes = source.read_bytes()

    meta["capitulos"][0]["editado_en_powerpoint"] = True
    # The chapter's terms move to deck.json and its JSON goes away. A chapter's own definition still wins.
    meta["terminos"] = [{"termino": "Paso", "definicion": "Del módulo."}, {"termino": "Segundo", "definicion": "Del módulo."}]
    (deck / "deck.json").write_text(json.dumps(meta), encoding="utf-8")
    (deck / "01-uno.json").unlink()
    bank, assets = bd.load_bank()
    terms = {t["termino"]: t["definicion"] for t in bd.assemble(deck, bank, assets, 2)[0]["terminos"]}
    assert terms == {"Paso": "Del módulo.", "Segundo": "Propia."}, terms
    bd.DECKS = decks
    quiz, skipped = bd.manual_quiz_index(deck, bank)
    assert skipped == [] and [(q["numero"], q["respuesta"], q["evidencia"]) for q in quiz[1]] == [(1, ["A"], "https://cloud.google.com/docs")], quiz
    again = build(root / "content", decks, "--deck", "99-test", "--no-report")
    assert again.returncode == 0, again.stdout + again.stderr
    assert "editado en PowerPoint, no se regenera" in again.stdout, again.stdout
    assert source.read_bytes() == owner_bytes, "the build overwrote the chapter edited in PowerPoint"
    assert "| 1 | Uno | `99-01-uno.pptx` |" in (decks / "99-test" / "README.md").read_text(encoding="utf-8")
    assert "| Edited in PowerPoint |" in (decks / "99-test" / "README.md").read_text(encoding="utf-8")
    counted = build(root / "content", decks, "--deck", "99-test", "--check")
    assert counted.returncode == 0 and "Banco: 1 de" in counted.stdout, counted.stdout + counted.stderr

    fx.write_deck(root / "content", [fx.card_slide("c01-cites", titular="Cita", notas="Repasa la lámina {lamina:99-test:c01-a}.")], name="98-other")
    cites = build(root / "content", decks, "--deck", "98-other", "--check")
    assert cites.returncode == 1 and "c01-a" in cites.stdout + cites.stderr, cites.stdout + cites.stderr

    out = root / "out"
    elsewhere = build(root / "content", decks, "--deck", "99-test", "--no-report", "--out", str(out))
    assert elsewhere.returncode == 0, elsewhere.stdout + elsewhere.stderr
    assert (out / "99-test" / "99-01-uno.pptx").read_bytes() == owner_bytes

    source.write_text("version https://git-lfs.github.com/spec/v1\noid sha256:0\nsize 1\n", encoding="utf-8")
    pointer = build(root / "content", decks, "--deck", "99-test", "--no-report", "--out", str(root / "ci"))
    assert pointer.returncode == 0 and "puntero de Git LFS" in pointer.stdout, pointer.stdout + pointer.stderr
    assert bd.manual_quiz_index(deck, bank) == ({}, ["99-01-uno.pptx"])

    source.unlink()
    missing = build(root / "content", decks, "--deck", "99-test", "--no-report")
    assert missing.returncode == 1 and "falta" in missing.stdout, missing.stdout + missing.stderr

print("manual chapter checks OK")
