"""Check lint_deck.py rejects new text tables unless they are known debt, and warns about slides without a takeaway."""
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import deck_fixture as fx  # noqa: E402
sys.path.insert(0, str(fx.ROOT / "scripts"))
import build_decks as bd  # noqa: E402
import lint_deck as ld  # noqa: E402

TABLE_MSG = "lámina 'tabla' (filas de texto que parecen planilla de Excel)"
FINDING_MSG = "concepto_visual sin 'hallazgo'"
TAKEAWAY_MSG = "tarjetas sin 'idea_clave'"

table = fx.table_slide("c01-table", [["A", "B"]])
no_finding = {
    "tipo": "concepto_visual",
    "id": "c01-no-finding",
    "titular": "Sin cierre",
    "pasos": [{"titulo": "Uno", "detalle": "Paso."}],
    "notas": "n",
}
no_takeaway = {
    "tipo": "tarjetas",
    "id": "c01-no-takeaway",
    "titular": "Sin frase final",
    "tarjetas": [{"titulo": "A", "detalle": "B"}],
    "notas": "n",
}

with tempfile.TemporaryDirectory() as tmp:
    deck = fx.write_deck(tmp, [table, no_finding, no_takeaway])
    orig_content = bd.CONTENT
    orig_debt = ld.TABLE_DEBT
    try:
        bd.CONTENT = Path(tmp)
        bank, assets = bd.load_bank()
        errors, warnings = ld.lint_deck(deck, bank, assets, check_quiz_split=False)

        hits = [e for e in errors if TABLE_MSG in e and "c01-table" in e]
        assert len(hits) == 1, errors
        assert any(FINDING_MSG in w and "c01-no-finding" in w for w in warnings), warnings
        assert any(TAKEAWAY_MSG in w and "c01-no-takeaway" in w for w in warnings), warnings

        ld.TABLE_DEBT = orig_debt | {f"{deck.name}:c01-table"}
        errors, _warnings = ld.lint_deck(deck, bank, assets, check_quiz_split=False)
        assert not any(TABLE_MSG in e and "c01-table" in e for e in errors), errors
        ld.TABLE_DEBT = orig_debt
    finally:
        bd.CONTENT = orig_content
        ld.TABLE_DEBT = orig_debt

with tempfile.TemporaryDirectory() as tmp:
    good = [
        {
            "tipo": "concepto_visual",
            "id": "c01-finding",
            "titular": "Con cierre",
            "pasos": [{"titulo": "Uno", "detalle": "Paso."}],
            "hallazgo": "La idea que cierra la lámina.",
            "notas": "n",
        },
        {
            "tipo": "tarjetas",
            "id": "c01-takeaway",
            "titular": "Con frase final",
            "tarjetas": [{"titulo": "A", "detalle": "B"}],
            "idea_clave": {"texto": "La frase que cierra la lámina."},
            "notas": "n",
        },
    ]
    deck = fx.write_deck(tmp, good)
    orig_content = bd.CONTENT
    try:
        bd.CONTENT = Path(tmp)
        bank, assets = bd.load_bank()
        _errors, warnings = ld.lint_deck(deck, bank, assets, check_quiz_split=False)
        assert not any(FINDING_MSG in w for w in warnings), warnings
        assert not any(TAKEAWAY_MSG in w for w in warnings), warnings
    finally:
        bd.CONTENT = orig_content

print("lint style checks OK")
