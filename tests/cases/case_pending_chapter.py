"""A chapter marked "pendiente" stays in the agenda but is not built, and the built chapters keep their real number."""
import json
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts"))
import build_decks as bd  # noqa: E402


def slide(i):
    return {"tipo": "tarjetas", "titular": f"Idea número {i}", "notas": "Notas.", "tarjetas": [{"titulo": "A", "detalle": "B"}]}


bank, assets = bd.load_bank()

with tempfile.TemporaryDirectory() as tmp:
    deck = Path(tmp) / "99-test"
    deck.mkdir()
    meta = {"titulo_presentacion": "Prueba", "pie_marca": "Prueba", "modo_uso": "aprendizaje_gcp",
            "capitulos": [{"titulo": "Uno", "resumen": "r", "icono": "school", "archivo": "01.json", "pendiente": True},
                          {"titulo": "Dos", "resumen": "r", "icono": "school", "archivo": "02.json"},
                          {"titulo": "Tres", "resumen": "r", "icono": "school", "archivo": "03.json", "pendiente": True}],
            "inicio": [{"tipo": "portada", "titulo": "Prueba", "notas": "n"}, {"tipo": "agenda", "titular": "Agenda", "notas": "n"}],
            "final": [{"tipo": "cierre", "capitulo": 3, "titular": "Fin", "conclusion": "c", "decisiones": [], "notas": "n"}]}
    (deck / "deck.json").write_text(json.dumps(meta), encoding="utf-8")
    (deck / "02.json").write_text(json.dumps({"terminos": [], "laminas": [slide(1), slide(2)]}), encoding="utf-8")
    spec, _, errors = bd.assemble(deck, bank, assets)
    assert not errors, errors
    assert [c["titulo"] for c in spec["capitulos"]] == ["Uno", "Dos", "Tres"], spec["capitulos"]
    assert all("pendiente" not in c and "archivo" not in c for c in spec["capitulos"])
    built = {x["capitulo"] for x in spec["laminas"] if "capitulo" in x}
    assert built == {2}, built
    assert spec["laminas"][-1]["tipo"] == "cierre" and spec["laminas"][-1]["capitulo"] == 2

    for ch in meta["capitulos"]:
        ch["pendiente"] = True
    (deck / "deck.json").write_text(json.dumps(meta), encoding="utf-8")
    spec, _, errors = bd.assemble(deck, bank, assets)
    assert not errors, errors
    assert not {x["capitulo"] for x in spec["laminas"] if x["tipo"] not in ("portada", "agenda", "cierre") and "capitulo" in x}
    assert spec["laminas"][-1]["tipo"] == "cierre" and spec["laminas"][-1]["capitulo"] == 3

print("pending chapter checks OK")
