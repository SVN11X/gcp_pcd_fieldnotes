"""Blocks stored in their own files, with their own terms and quiz entries. """
import json
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts"))
import build_decks as bd  # noqa: E402

bank, assets = bd.load_bank()
qs = list(bank.values())[:2]


def entry(q):
    return {"numero": q["number"], "titular": "Una pregunta", "respuesta": sorted(c["letter"] for c in q["choices"] if c["is_correct"]),
            "explicacion": "Explicación.", "referencias": ["c03-a"], "notas": "n"}


with tempfile.TemporaryDirectory() as tmp:
    deck = Path(tmp) / "98-test"
    (deck / "03-parts").mkdir(parents=True)
    meta = {"titulo_presentacion": "Prueba", "pie_marca": "Prueba", "modo_uso": "aprendizaje_gcp",
            "capitulos": [{"titulo": "Tres", "resumen": "r", "icono": "school", "archivo": "03.json"}], "inicio": [], "final": []}
    (deck / "deck.json").write_text(json.dumps(meta), encoding="utf-8")
    b1 = {"titulo": "Primero", "meta": "entender A", "terminos": [{"termino": "API", "definicion": "Interfaz para programas."}],
          "laminas": [{"tipo": "tarjetas", "id": "c03-a", "titular": "La API une servicios", "notas": "n", "tarjetas": [{"titulo": "API", "detalle": "x"}]}],
          "quiz": [entry(qs[0])]}
    b2 = {"titulo": "Segundo", "meta": "entender B", "terminos": [{"termino": "SDK", "definicion": "Kit de desarrollo."}],
          "laminas": [{"tipo": "tarjetas", "titular": "El SDK ayuda", "notas": "n", "tarjetas": [{"titulo": "SDK", "detalle": "y"}]}],
          "quiz": [entry(qs[1])]}
    (deck / "03-parts" / "01-first.json").write_text(json.dumps(b1), encoding="utf-8")
    (deck / "03-parts" / "02-second.json").write_text(json.dumps(b2), encoding="utf-8")
    ch = {"notas_portadilla": "p", "terminos": [], "bloques": ["03-parts/01-first.json", "03-parts/02-second.json"], "quiz": []}
    (deck / "03.json").write_text(json.dumps(ch), encoding="utf-8")
    spec, idx, errors = bd.assemble(deck, bank, assets)
    assert not errors, errors
    kinds = [x["tipo"] for x in spec["laminas"]]
    assert kinds.count("mapa_progreso") == 2 and kinds.count("quiz") == 2, kinds
    assert kinds.index("quiz") > max(i for i, k in enumerate(kinds) if k == "tarjetas"), "the quiz goes after every block"
    assert [q["numero"] for q in idx] == [qs[0]["number"], qs[1]["number"]]
    assert {t["termino"] for t in spec["terminos"]} == {"API", "SDK"}, spec["terminos"]
    assert all(q["archivo"] == "03.json" for q in idx)
    (deck / "03.json").write_text(json.dumps({**ch, "bloques": ["03-parts/missing.json"]}), encoding="utf-8")
    _, _, errors2 = bd.assemble(deck, bank, assets)
    assert any("missing.json" in e for e in errors2), errors2
print("BUILD2 OK")
