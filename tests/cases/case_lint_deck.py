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
        errors, _warnings = ld.lint_deck(deck, bank, assets, check_quiz_split=False)
    finally:
        bd.CONTENT = orig_content

joined = "\n".join(errors)
assert "Q364" in joined, joined
assert "Respuesta A" in joined, joined
assert "--source." in joined, joined
assert "y IP" in joined, joined
assert "By C" in joined, joined
assert "Drevisa" in joined, joined
assert "c01-no-existe" in joined, joined
