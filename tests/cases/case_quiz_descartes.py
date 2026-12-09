"""A quiz entry argues each wrong option in 'descartes', and the build hands each reason to the template as 'motivo'."""
import json
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts"))
import build_decks as bd  # noqa: E402

bank, assets = bd.load_bank()
REASONS = {"A": "Sin permisos el plano de control respondería con un error 401.",
           "C": "El endpoint es público y se alcanza desde internet.",
           "D": "Las reglas de firewall de la VPC no filtran el endpoint del plano de control."}


def build(quiz_entry, predictions=None):
    with tempfile.TemporaryDirectory() as tmp:
        deck = Path(tmp) / "99-test"
        deck.mkdir()
        meta = {"titulo_presentacion": "Prueba", "pie_marca": "Prueba", "modo_uso": "aprendizaje_gcp",
                "capitulos": [{"titulo": "Uno", "resumen": "r", "icono": "school", "archivo": "01.json"}],
                "inicio": [{"tipo": "portada", "titulo": "Prueba", "notas": "n"}],
                "final": [{"tipo": "cierre", "capitulo": 1, "titular": "Fin", "conclusion": "c", "decisiones": [], "notas": "n"}]}
        slides = [{"tipo": "tarjetas", "id": "c01-idea", "titular": "Idea", "notas": "n", "tarjetas": [{"titulo": "A", "detalle": "B"}]}]
        slides += predictions or []
        (deck / "deck.json").write_text(json.dumps(meta), encoding="utf-8")
        (deck / "01.json").write_text(json.dumps({"terminos": [], "laminas": slides, "quiz": [quiz_entry]}), encoding="utf-8")
        spec, _, errors = bd.assemble(deck, bank, assets)
        return spec, errors


base = {"numero": 209, "pasada": 2, "titular": "Pregunta", "respuesta": ["B"], "explicacion": "Las redes autorizadas cortan la conexión.",
        "referencias": ["c01-idea"], "notas": "ESCENARIO: prueba."}

spec, errors = build({**base, "descartes": REASONS})
assert not errors, errors
quiz = next(x for x in spec["laminas"] if x["tipo"] == "quiz")
by_letter = {o["letra"]: o for o in quiz["alternativas"]}
assert all(by_letter[k]["motivo"] == v for k, v in REASONS.items()), by_letter
assert "motivo" not in by_letter["B"], by_letter["B"]

_, errors = build({**base, "descartes": {k: v for k, v in REASONS.items() if k != "C"}})
assert any("descartes" in e and "C" in e for e in errors), errors

_, errors = build({**base, "descartes": {**REASONS, "B": "La correcta no se descarta."}})
assert any("descartes" in e and "B" in e for e in errors), errors

pred = {"tipo": "prediccion", "id": "c01-pred", "titular": "Antes del clic: ¿qué pasa?", "notas": "n", "explicacion": "Por esto.",
        "opciones": [{"texto": "Uno", "correcta": True}, {"texto": "Dos"}, {"texto": "Tres"}]}
spec, errors = build(base, [pred])
assert not errors, errors
warnings = bd.missing_reasons("99-test", spec)
assert warnings and "1 preguntas del quiz" in warnings[0] and "1 predicciones" in warnings[0], warnings

argued = {**pred, "opciones": [{"texto": "Uno", "correcta": True}, {"texto": "Dos", "motivo": "No por esto."}, {"texto": "Tres", "motivo": "Tampoco."}]}
spec, errors = build({**base, "descartes": REASONS}, [argued])
assert not errors, errors
assert bd.missing_reasons("99-test", spec) == [], bd.missing_reasons("99-test", spec)

print("quiz descartes checks OK")
