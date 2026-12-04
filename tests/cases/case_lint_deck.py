"""Check lint_deck.py catches leaked Q### refs, anatomy mismatch, CLI syntax bugs, Spanish typos and broken refs."""
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import deck_fixture as fx  # noqa: E402
sys.path.insert(0, str(fx.ROOT / "scripts"))
import build_decks as bd  # noqa: E402
import lint_deck as ld  # noqa: E402

bad_slides = [
    fx.card_slide("c01-leak", titular="Balanceador para tu app (Q364)"),
    {
        "tipo": "anatomia_pregunta",
        "id": "c01-bad-anat",
        "titular": "Anatomía rota",
        "fuente": "Estilo examen",
        "enunciado": "Pick A.",
        "pistas": [{"frase": "Pick A", "nota": "Clave."}],
        "opciones": [
            {"letra": "A", "texto": "First option"},
            {"letra": "B", "texto": "Second option"},
        ],
        "respuesta": "B",
        "por_que": "Respuesta A es la correcta.",
        "notas": "n",
    },
    {
        "tipo": "anatomia_pregunta",
        "id": "c01-bad-anat-order",
        "titular": "Orden incorrecto",
        "fuente": "Estilo examen",
        "enunciado": "Pick A.",
        "pistas": [{"frase": "Pick A", "nota": "Clave."}],
        "opciones": [
            {"letra": "B", "texto": "First option"},
            {"letra": "A", "texto": "Second option"},
        ],
        "respuesta": "A",
        "por_que": "Explicación simple.",
        "notas": "n",
    },
    {
        "tipo": "anatomia_pregunta",
        "id": "c01-bad-anat-text",
        "titular": "Texto copiado de otra opción",
        "fuente": "Estilo examen",
        "enunciado": "What should you do?",
        "pistas": [{"frase": "alerts", "nota": "Clave."}],
        "opciones": [
            {"letra": "A", "texto": "Enable Container Analysis and push images to Artifact Registry."},
            {"letra": "B", "texto": "Disable internet access inside Cloud Build."},
        ],
        "respuesta": "B",
        "respuesta_texto": "Enable Container Analysis and push images to Artifact Registry.",
        "por_que": "Porque Enable Container Analysis and push images to Artifact Registry. resuelve el problema.",
        "notas": "n",
    },
    {
        "tipo": "completa_comando",
        "id": "c01-bad-cli",
        "titular": "Comando con error",
        "lineas": ["gcloud run deploy app --source. --region=$REGION"],
        "pista": "Usa --source con espacio.",
        "opciones": [
            {"letra": "A", "texto": "--image"},
            {"letra": "B", "texto": "--source"},
        ],
        "respuesta": "B",
        "por_que": "Porque sube la carpeta.",
        "notas": "n",
    },
    {
        "tipo": "completa_comando",
        "id": "c01-bad-cli-prose",
        "titular": "Comando válido y explicación rota",
        "lineas": ["gcloud run deploy app ____ . --region=$REGION"],
        "pista": "Le entregas la carpeta.",
        "opciones": [
            {"letra": "A", "texto": "--image"},
            {"letra": "B", "texto": "--source"},
        ],
        "respuesta": "B",
        "por_que": "Usa --source. Sube tu carpeta actual.",
        "notas": "n",
    },
    {
        "tipo": "concepto_visual",
        "id": "c01-long-step",
        "titular": "Paso largo en tarjeta",
        "pasos": [
            {"titulo": "Por qué ocurre", "detalle": "Artifact Analysis monitorea imágenes descargadas en 30 días."}
        ],
        "notas": "n",
    },
    fx.card_slide(
        "c01-typos",
        titular="Red y IP con By C",
        tarjetas=[{"titulo": "A", "detalle": "Drevisa el log con {lamina:c01-no-existe}."}],
    ),
]

with tempfile.TemporaryDirectory() as tmp:
    deck = fx.write_deck(tmp, bad_slides)
    orig_content = bd.CONTENT
    try:
        bd.CONTENT = Path(tmp)
        bank, assets = bd.load_bank()
        errors, warnings = ld.lint_deck(deck, bank, assets, check_quiz_split=False)
    finally:
        bd.CONTENT = orig_content

joined = "\n".join(errors)
joined_warn = "\n".join(warnings)
assert "Q364" in joined, joined
assert "Respuesta A" in joined, joined
assert any("c01-bad-anat-order" in e and "fuera de orden" in e for e in errors), joined
assert any("c01-bad-anat-text" in e and "copia el texto de opción 'A'" in e for e in errors), joined
assert any("c01-bad-anat-text" in e and "respuesta_texto no coincide" in e for e in errors), joined
assert "--source." in joined, joined
assert any("c01-bad-cli-prose" in e and "--source." in e for e in errors), joined
assert "y IP" in joined, joined
assert "By C" in joined, joined
assert "Drevisa" in joined, joined
assert "c01-no-existe" in joined, joined
assert any("c01-long-step" in w and "> 55" in w for w in warnings), joined_warn

clean_slides = [
    {
        "tipo": "anatomia_pregunta",
        "id": "c01-clean-anat",
        "titular": "Anatomía válida",
        "fuente": "Estilo examen oficial",
        "enunciado": "What should you do?",
        "pistas": [{"frase": "alerts", "nota": "Pide escaneo."}],
        "opciones": [
            {"letra": "A", "texto": "Write a Cloud Run function to inspect Dockerfiles on each commit."},
            {"letra": "B", "texto": "Enable Container Analysis and push images to Artifact Registry."},
        ],
        "respuesta": "B",
        "por_que": "Container Analysis integrado con Artifact Registry escanea cada imagen subida.",
        "notas": "n",
    },
    {
        "tipo": "completa_comando",
        "id": "c01-clean-cli",
        "titular": "Qué bandera usa gcloud run deploy",
        "lineas": ["gcloud run deploy app ____ . --region=$REGION"],
        "pista": "Le entregas la carpeta.",
        "opciones": [
            {"letra": "A", "texto": "--image"},
            {"letra": "B", "texto": "--source"},
        ],
        "respuesta": "B",
        "por_que": "--source . sube tu código fuente a Cloud Build.",
        "notas": "n",
    },
    {
        "tipo": "concepto_visual",
        "id": "c01-clean-step",
        "titular": "Paso corto válido",
        "pasos": [
            {"titulo": "Por qué ocurre", "detalle": "Artifact Analysis vigila imágenes usadas en 30 días."}
        ],
        "notas": "n",
    },
]

with tempfile.TemporaryDirectory() as tmp:
    deck = fx.write_deck(tmp, clean_slides)
    orig_content = bd.CONTENT
    try:
        bd.CONTENT = Path(tmp)
        bank, assets = bd.load_bank()
        c_errors, c_warnings = ld.lint_deck(deck, bank, assets, check_quiz_split=False)
    finally:
        bd.CONTENT = orig_content

assert not c_errors, c_errors
assert not c_warnings, c_warnings
