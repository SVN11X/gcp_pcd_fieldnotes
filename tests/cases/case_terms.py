"""Check that --terms lists each footnote term on the slide where the render prints it, with its definition."""
import json
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import deck_fixture as fx  # noqa: E402

slides = [
    fx.card_slide("c01-plain", titular="Una idea sin términos"),
    fx.card_slide("c01-bus", titular="Qué es el bus de mensajes"),
    fx.card_slide("c01-again", titular="Otra vez el bus de mensajes y la cola"),
]
terms = [
    {"termino": "cola", "definicion": "Lista de trabajos que esperan su turno."},
    {"termino": "bus de mensajes", "definicion": "Canal que reparte avisos entre programas."},
    {"termino": "nunca usado", "definicion": "No aparece en ninguna lámina."},
]

with tempfile.TemporaryDirectory() as tmp:
    deck = fx.write_deck(tmp, slides)
    chapter = json.loads((deck / "01.json").read_text(encoding="utf-8"))
    chapter["terminos"] = terms
    (deck / "01.json").write_text(json.dumps(chapter), encoding="utf-8")
    # cover 1, agenda 2, chapter break 3, block map 4, c01-plain 5, c01-bus 6, c01-again 7
    done = fx.run_build("--deck", "99-test", "--terms", content_dir=tmp)
    assert done.returncode == 0, done.stdout + done.stderr
    assert done.stdout.strip().splitlines() == [
        "99-test #6 | c01-bus | bus de mensajes: Canal que reparte avisos entre programas.",
        "99-test #7 | c01-again | cola: Lista de trabajos que esperan su turno.",
    ], done.stdout
    assert not list(Path(tmp).rglob("*.pptx")), "--terms must not write a pptx"
