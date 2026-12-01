"""Check the block, badge, pause and cadence features of build_decks.assemble. """
import json
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts"))
import build_decks as bd  # noqa: E402


def slide(i, tipo="tarjetas", **extra):
    return {"tipo": tipo, "titular": f"Idea número {i}", "notas": "Notas.", "tarjetas": [{"titulo": "A", "detalle": "B"}], **extra}


def pred(i):
    return {"tipo": "prediccion", "titular": f"Pregunta {i}", "notas": "Notas.", "opciones": [{"texto": "Sí", "correcta": True}, {"texto": "No"}], "explicacion": "Porque sí."}


bank, assets = bd.load_bank()
some = next(iter(bank.values()))
letter = sorted(c["letter"] for c in some["choices"] if c["is_correct"])

with tempfile.TemporaryDirectory() as tmp:
    deck = Path(tmp) / "99-test"
    deck.mkdir()
    meta = {"titulo_presentacion": "Prueba", "pie_marca": "Prueba", "modo_uso": "aprendizaje_gcp",
            "caso": {"nombre": "Comanda", "icono": "restaurant"},
            "ritmo": {"pausa_cada_minutos": 15, "minutos_pausa": 3, "prediccion_cada": 6},
            "capitulos": [{"titulo": "Uno", "resumen": "r", "icono": "school", "archivo": "01.json"},
                          {"titulo": "Dos", "resumen": "r", "icono": "school", "archivo": "02.json"}],
            "inicio": [{"tipo": "portada", "titulo": "Prueba", "notas": "n"}, {"tipo": "agenda", "titular": "Agenda", "notas": "n"}],
            "final": [{"tipo": "cierre", "capitulo": 2, "titular": "Fin", "conclusion": "c", "decisiones": [], "notas": "n"}]}
    (deck / "deck.json").write_text(json.dumps(meta), encoding="utf-8")
    b1 = [slide(1, mas_alla=True, caso=True), slide(2), pred(3), slide(4), slide(5), slide(6), slide(7)]
    b2 = [slide(8, "concepto_visual"), slide(9, "concepto_visual"), pred(10), slide(11), slide(12, caso=True)]
    b3 = [slide(13), pred(14), slide(15)]
    ch1 = {"terminos": [], "bloques": [{"titulo": "Primero", "icono": "flag", "meta": "entender A", "laminas": b1},
                                       {"titulo": "Segundo", "meta": "entender B", "laminas": b2},
                                       {"titulo": "Tercero", "meta": "entender C", "laminas": b3}],
           "quiz": [{"numero": some["number"], "titular": "Una pregunta", "respuesta": letter, "explicacion": "Explicación.",
                     "referencias": [], "notas": "n"}]}
    ch2 = {"terminos": [], "laminas": [slide(20 + i) for i in range(9)]}
    (deck / "01.json").write_text(json.dumps(ch1), encoding="utf-8")
    (deck / "02.json").write_text(json.dumps(ch2), encoding="utf-8")
    spec, quiz_index, errors = bd.assemble(deck, bank, assets)
    lam = spec["laminas"]
    kinds = [x["tipo"] for x in lam]
    maps = [x for x in lam if x["tipo"] == "mapa_progreso"]
    assert len(maps) == 3, kinds
    assert maps[1]["actual"] == 2 and maps[1]["titular"] == "Bloque 2 de 3: Segundo" and len(maps[1]["bloques"]) == 3
    assert maps[0]["bloques"][0]["icono"] == "flag" and "icono" not in maps[0]["bloques"][1]
    first = lam[kinds.index("mapa_progreso") + 1]
    assert first["progreso"] == {"actual": 1, "total": 3} and first["subtema"] == "Primero"
    assert [b["texto"] for b in first["insignias"]] == ["Más allá del curso", "Caso Comanda"], first.get("insignias")
    assert "mas_alla" not in first and "caso" not in first
    pauses = [i for i, x in enumerate(lam) if x["tipo"] == "pausa"]
    assert pauses, kinds
    for i in pauses:
        nxt = lam[i + 1]["tipo"]
        assert nxt in ("mapa_progreso", "quiz"), f"una pausa va antes de un bloque o del quiz, no antes de {nxt}"
        assert lam[i]["acciones"] and lam[i]["minutos"] == 3 and lam[i]["al_volver"]
    assert all(x.get("capitulo") for x in lam if x["tipo"] not in ("portada", "agenda"))
    cadence = [e for e in errors if "prediccion" in e]
    assert len(cadence) == 1 and "02.json" in cadence[0], errors
    hidden = bd.visible_text({"tipo": "flujo_eventos", "disposicion": "estrella", "eventos": [{"desde": "gcs", "hasta": "run", "evento": "creado"}]})
    assert "gcs" not in hidden and "estrella" not in hidden and "creado" in hidden
    meta.pop("caso")
    (deck / "deck.json").write_text(json.dumps(meta), encoding="utf-8")
    _, _, errors2 = bd.assemble(deck, bank, assets)
    assert any("caso" in e for e in errors2), errors2
    meta.pop("ritmo")
    (deck / "deck.json").write_text(json.dumps({**meta, "caso": {"nombre": "Comanda"}}), encoding="utf-8")
    spec3, _, errors3 = bd.assemble(deck, bank, assets)
    assert not any(x["tipo"] == "pausa" for x in spec3["laminas"]) and not any("prediccion" in e for e in errors3)
    spec4, _, _ = bd.assemble(deck, bank, assets, only_chapter=1)
    assert sum(1 for x in spec4["laminas"] if x["tipo"] == "mapa_progreso") == 3
print("BUILD OK")
