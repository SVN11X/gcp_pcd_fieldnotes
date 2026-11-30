"""Check that --check rejects difficulty words alone in a tabla cell, card or option and accepts semaforo cells."""
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import deck_fixture as fx  # noqa: E402


def check(slides):
    with tempfile.TemporaryDirectory() as tmp:
        fx.write_deck(tmp, slides)
        return fx.run_build("--deck", "99-test", "--check", content_dir=tmp)


bad_table = fx.table_slide("t-bad", [["Prueba unitaria", "fácil"], ["Prueba de integración", "ALTA"]])
bad_card = fx.card_slide("c-bad", tarjetas=[{"titulo": "Media", "detalle": "x"}])
bad_option = {"tipo": "prediccion", "id": "p-bad", "titular": "Pregunta", "notas": "n", "explicacion": "e",
              "opciones": [{"texto": "Difícil", "correcta": True}, {"texto": "Otra opción"}]}
failing = check([bad_table, bad_card, bad_option])
assert failing.returncode == 1, failing.stdout
out = failing.stdout
assert "99-test/01.json" in out and "'t-bad'" in out and "fila 1, columna 2" in out and "dice solo 'fácil'" in out, out
assert "fila 2, columna 2" in out and "dice solo 'ALTA'" in out, out
assert "'c-bad'" in out and "tarjeta 1, campo 'titulo'" in out, out
assert "'p-bad'" in out and "opción 1" in out, out
assert out.count("semaforo") >= 4 and "texto" in out, out

good_table = fx.table_slide("t-good", [["Prueba unitaria", {"semaforo": "verde", "texto": "Fácil"}],
                                        ["Prueba de integración", "Difícil de montar porque pide todo el despliegue"],
                                        ["Nivel", "Alta disponibilidad"]])
passing = check([good_table])
assert passing.returncode == 0 and "Contenido OK" in passing.stdout, passing.stdout + passing.stderr
