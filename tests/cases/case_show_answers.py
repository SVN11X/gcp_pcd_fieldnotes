"""Check --show, --answers and the repeated photo warning, the token saving tools for reviews."""
import json
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import deck_fixture as fx  # noqa: E402

bank, _ = fx.bd.load_bank()
photo = "assets/photos/collected/unsplash-man-programming-using-laptop.jpg"
pred = {"tipo": "prediccion", "id": "p1", "titular": "¿Qué pasa sin tráfico?", "notas": "Notas largas.",
        "consigna": "Nadie compra.", "opciones": [{"texto": "Ninguna", "correcta": True}, {"texto": "Una"}],
        "explicacion": "Escala a cero."}
visual = {"tipo": "concepto_visual", "titular": "Una foto", "notas": "Notas.", "visual": {"imagen": photo},
          "pasos": [{"titulo": "A", "detalle": "B"}, {"titulo": "C", "detalle": "D"}]}
with tempfile.TemporaryDirectory() as tmp:
    fx.write_deck(tmp, [fx.card_slide("s1"), pred, {**visual, "id": "v1"}, {**visual, "id": "v2"}], quiz=fx.quiz_entry(bank))
    show = fx.run_build("--deck", "99-test", "--show", "6", content_dir=tmp)
    assert show.returncode == 0, show.stderr
    lines = show.stdout.strip().splitlines()
    assert "id: p1" in lines[0], lines
    body = json.loads(lines[1].split(" ", 1)[1])
    assert body["id"] == "p1" and "notas" not in body, body
    assert "notas:" in lines[2] and "omitidas" in lines[2], lines
    key = fx.run_build("--deck", "99-test", "--answers", content_dir=tmp)
    assert key.returncode == 0, key.stderr
    rows = key.stdout.strip().splitlines()
    assert any("prediccion p1 | respuesta: Ninguna | explicación: Escala a cero." in r for r in rows), rows
    assert any(" quiz " in r and "respuesta: " in r for r in rows), rows
    check = fx.run_build("--check", content_dir=tmp)
    assert check.returncode == 0, check.stdout + check.stderr
    assert f"AVISO 99-test: la foto {photo} se repite en v1 y v2" in check.stdout, check.stdout
    assert not list(Path(tmp).rglob("*.pptx")), "--show and --answers must not write a pptx"

with tempfile.TemporaryDirectory() as tmp:
    deck = fx.write_deck(tmp, [fx.card_slide("s1")])
    chapter = json.loads((deck / "01.json").read_text(encoding="utf-8"))
    chapter["terminos"] = [{"termino": "VPC", "definicion": "Red privada"}]
    chapter["bloques"][1]["terminos"] = [{"termino": "vpc", "definicion": "Otra"}]
    (deck / "01.json").write_text(json.dumps(chapter), encoding="utf-8")
    check = fx.run_build("--check", content_dir=tmp)
    assert "AVISO 99-test: el término 'vpc' ya está definido en 01.json" in check.stdout, check.stdout

with tempfile.TemporaryDirectory() as tmp:
    fx.write_deck(tmp, [fx.card_slide("s1", notas="Mira c09-falta.")])
    check = fx.run_build("--check", content_dir=tmp)
    assert "AVISO 99-test: s1 cita la lámina c09-falta, que no existe" in check.stdout, check.stdout
