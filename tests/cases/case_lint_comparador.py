"""Check lint_deck.py rejects a comparador made of stacked text rows unless the chapter was edited by hand."""
import json
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import deck_fixture as fx  # noqa: E402
sys.path.insert(0, str(fx.ROOT / "scripts"))
import build_decks as bd  # noqa: E402
import lint_deck as ld  # noqa: E402

slides = [
    {
        "tipo": "concepto_visual",
        "id": "c01-comparador-pasos",
        "titular": "Comparador con filas",
        "visual": {
            "comparador": {
                "paneles": [
                    {"etiqueta": "A", "pasos": ["x", "y"]},
                    {"etiqueta": "B", "nodos": [{"icono": "person", "texto": "Cliente"}]},
                ]
            }
        },
        "notas": "n",
    }
]

with tempfile.TemporaryDirectory() as tmp:
    deck = fx.write_deck(tmp, slides)
    orig_content = bd.CONTENT
    try:
        bd.CONTENT = Path(tmp)
        bank, assets = bd.load_bank()
        errors, _warnings = ld.lint_deck(deck, bank, assets, check_quiz_split=False)

        hits = [e for e in errors if "comparador panel 1 usa 'pasos'" in e]
        assert len(hits) == 1, errors
        assert any("comparador panel 2 con un solo nodo" in e for e in errors), errors
        (Path(tmp) / "three").mkdir()
        slides[0]["visual"]["comparador"]["paneles"].append({"etiqueta": "C", "nodos": []})
        three, _warnings = ld.lint_deck(fx.write_deck(Path(tmp) / "three", slides), bank, assets, check_quiz_split=False)
        assert any("comparador con 3 paneles" in e for e in three), three

        meta = json.loads((deck / "deck.json").read_text(encoding="utf-8"))
        meta["capitulos"][0]["editado_en_powerpoint"] = True
        (deck / "deck.json").write_text(json.dumps(meta), encoding="utf-8")

        errors, _warnings = ld.lint_deck(deck, bank, assets, check_quiz_split=False)
        assert not any("comparador panel 1 usa 'pasos'" in e for e in errors), errors
    finally:
        bd.CONTENT = orig_content

print("lint comparador checks OK")
