"""Check that a quiz entry can hold an own exam style question instead of a bank number."""
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import deck_fixture as fx  # noqa: E402

own = {"id": "m03-c5-q1", "titular": "¿Cómo evitas efectos dobles al reintentar?",
       "pregunta": "Your event-driven function retries on failure and sometimes processes the same event twice. What should you do?",
       "alternativas": [{"letra": "A", "texto": "Disable retries."}, {"letra": "B", "texto": "Make the function idempotent by using the event ID."},
                        {"letra": "C", "texto": "Increase the memory."}, {"letra": "D", "texto": "Use a global variable counter."}],
       "respuesta": ["B"], "explicacion": "Usa el id del evento para no repetir el efecto.", "referencias": ["s1"], "notas": "n",
       "evidencia": "https://docs.cloud.google.com/run/docs/tips/functions-best-practices"}
with tempfile.TemporaryDirectory() as tmp:
    fx.write_deck(tmp, [fx.card_slide("s1")], quiz=own)
    ok = fx.run_build("--check", content_dir=tmp)
    assert ok.returncode == 0, ok.stdout + ok.stderr
    assert "Preguntas propias: 1." in ok.stdout, ok.stdout
    key = fx.run_build("--deck", "99-test", "--answers", content_dir=tmp)
    assert "respuesta: B. Make the function idempotent" in key.stdout, key.stdout
with tempfile.TemporaryDirectory() as tmp:
    fx.write_deck(tmp, [fx.card_slide("s1")], quiz={**own, "evidencia": ""})
    bad = fx.run_build("--check", content_dir=tmp)
    assert bad.returncode == 1 and "enlace oficial" in bad.stdout, bad.stdout
