"""A question anatomy shows its exam stem and options verbatim, so their words never plan a footnote."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts"))
import build_decks as bd  # noqa: E402

anatomy = {"tipo": "anatomia_pregunta", "titular": "Dos frases deciden la respuesta", "fuente": "Práctica propia",
           "enunciado": "A team stores each order in a bucket and must create a QR code for every new file.",
           "pistas": [{"frase": "every new file", "nota": "Algo pasa en el bucket: es un evento."},
                      {"frase": "QR code", "nota": "La entrada lleva un código."}],
           "opciones": [{"letra": "A", "texto": "Use a VM with a cron job."}, {"letra": "B", "texto": "Use an event-driven function."}],
           "respuesta": "B", "por_que": "El disparador despierta la función con cada archivo."}
text = bd.visible_text(anatomy)
assert "bucket and must create" not in text and "cron job" not in text, text
assert "Algo pasa en el bucket" in text and "Práctica propia" in text, text
terms, problems = bd.plan_terms([anatomy], [{"termino": "QR", "definicion": "Código de barras cuadrado."}])
assert not problems and terms == [], terms
quiz = {"tipo": "prediccion", "titular": "Predice", "opciones": [{"texto": "Un código QR", "correcta": True}, {"texto": "Otra cosa"}]}
assert "Un código QR" in bd.visible_text(quiz), "the options of a prediction are Spanish slide text and stay visible"
print("anatomy terms OK")
