"""Check that a module with division_por_capitulo is built as one .pptx per chapter that says where it belongs."""
import json
import sys
import tempfile
from pathlib import Path

from pptx import Presentation
from pptx.util import Pt

sys.path.insert(0, str(Path(__file__).resolve().parent))
import deck_fixture as fx  # noqa: E402


def write_split_deck(root, second_slides):
    deck = Path(root) / "99-test"
    deck.mkdir()
    meta = {"titulo_presentacion": "Prueba", "pie_marca": "Prueba | Módulo 99", "modo_uso": "aprendizaje_gcp",
            "division_por_capitulo": {"etiqueta": "Ruta de prueba | Módulo 99 Pruebas", "pie": "Módulo 99 Pruebas", "curso": "Testing Course"},
            "capitulos": [{"titulo": "Uno", "resumen": "10 min: primero", "icono": "school", "archivo": "01-uno.json", "google_skills": "First module"},
                          {"titulo": "Dos", "resumen": "20 min: segundo", "icono": "terminal", "archivo": "02-dos.json"}],
            "inicio": [{"tipo": "portada", "etiqueta": "Ruta de prueba | Módulo 99", "titulo": "Prueba", "notas": "n"},
                       {"tipo": "agenda", "titular": "Agenda", "notas": "n"},
                       fx.card_slide("m99-intro", titular="Solo en el primer capítulo", capitulo=1)],
            "final": [{"tipo": "cierre", "capitulo": 2, "titular": "Fin del módulo", "conclusion": "Listo.", "notas": "n",
                       "decisiones": [{"decision": "Repasar", "responsable": "Este mazo", "semana": "Semana 1"}]}]}
    first = {"terminos": [{"termino": "Zeta", "definicion": "Servicio inventado para la prueba."}],
             "laminas": [fx.card_slide("c01-a", titular="Zeta aparece aquí", capitulo=1)]}
    (deck / "deck.json").write_text(json.dumps(meta), encoding="utf-8")
    (deck / "01-uno.json").write_text(json.dumps(first), encoding="utf-8")
    (deck / "02-dos.json").write_text(json.dumps({"terminos": [], "laminas": second_slides}), encoding="utf-8")


def texts(prs, n):
    return "\n".join(sh.text_frame.text for sh in prs.slides[n - 1].shapes if sh.has_text_frame)


with tempfile.TemporaryDirectory() as tmp:
    write_split_deck(tmp, [fx.card_slide("c02-b", titular="Zeta vuelve en el segundo")])
    fx.write_deck(tmp, [fx.card_slide("c01-cites", titular="Cita", notas="Repasa la lámina {lamina:99-test:c02-b}.")], name="98-other")

    check = fx.run_build("--deck", "99-test", "--check", content_dir=tmp)
    assert check.returncode == 0, check.stdout + check.stderr

    where = fx.run_build("--deck", "99-test", "--where", "1", content_dir=tmp)
    assert where.returncode == 1 and "--chapter" in where.stderr, where.stdout + where.stderr

    out = Path(tmp) / "out"
    built = fx.run_build("--deck", "99-test", "--out", str(out), "--no-report", content_dir=tmp)
    assert built.returncode == 0, built.stdout + built.stderr
    assert sorted(p.name for p in (out / "99-test").iterdir()) == ["99-01-uno.pptx", "99-02-dos.pptx", "README.md"], list(out.rglob("*"))
    assert not (out / "99-test.pptx").exists()
    index = (out / "99-test" / "README.md").read_text(encoding="utf-8")
    assert "| 2 | Dos | `99-02-dos.pptx` | Own review, no Google Skills module |" in index and "Testing Course" in index, index

    one = Presentation(str(out / "99-test" / "99-01-uno.pptx"))
    two = Presentation(str(out / "99-test" / "99-02-dos.pptx"))
    assert "Ruta de prueba | Módulo 99 Pruebas | Capítulo 1 de 2" in texts(one, 1) and "En Google Skills: First module" in texts(one, 1), texts(one, 1)
    assert "Capítulo 2 de 2" in texts(two, 1) and "sin módulo equivalente en Google Skills" in texts(two, 1), texts(two, 1)
    assert "Testing Course" in one.slides[0].notes_slide.notes_text_frame.text
    assert "Módulo 99 Pruebas | Cap. 2 de 2: Dos" in texts(two, 2), texts(two, 2)
    assert "Uno" in texts(two, 2) and "Dos" in texts(two, 2), texts(two, 2)
    framed = [sh for sh in two.slides[1].shapes if sh.shape_type == 1 and sh.line.width == Pt(2.5)]
    assert len(framed) == 1, "the agenda frames only the current chapter"
    assert "Solo en el primer capítulo" in "\n".join(texts(one, n) for n in range(1, len(one.slides) + 1))
    assert "Solo en el primer capítulo" not in "\n".join(texts(two, n) for n in range(1, len(two.slides) + 1))
    assert "99-02-dos.pptx" in texts(one, len(one.slides)) and "capítulo 2 de 2" in texts(one, len(one.slides)).lower()
    assert "Fin del módulo" in texts(two, len(two.slides))
    footnotes = [sh.text_frame.text for s in two.slides for sh in s.shapes if sh.name == "Term footnote"]
    assert any(f.startswith("Zeta:") for f in footnotes), "a term from another chapter gets its footnote in this file"

    other = fx.run_build("--deck", "98-other", "--out", str(out), "--no-report", content_dir=tmp)
    assert other.returncode == 0, other.stdout + other.stderr
    notes = [s.notes_slide.notes_text_frame.text for s in Presentation(str(out / "98-other.pptx")).slides if s.has_notes_slide]
    assert any("Repasa la lámina 4 del archivo 99-02-dos.pptx." in n for n in notes), notes

with tempfile.TemporaryDirectory() as tmp:
    write_split_deck(tmp, [fx.card_slide("c02-b", titular="Mira atrás", notas="Repasa la lámina {lamina:c01-a}.")])
    check = fx.run_build("--deck", "99-test", "--check", content_dir=tmp)
    assert check.returncode == 1 and "c01-a" in check.stdout, check.stdout + check.stderr

print("split module checks OK")
