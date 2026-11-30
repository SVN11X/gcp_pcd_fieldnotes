"""Check that --check enforces the deck.json contexto order: no mention of a concept before its historia slide."""
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import deck_fixture as fx  # noqa: E402


def check(slides, contexto=None):
    extra = {"contexto": contexto} if contexto is not None else None
    with tempfile.TemporaryDirectory() as tmp:
        fx.write_deck(tmp, slides, deck_extra=extra)
        return fx.run_build("--deck", "99-test", "--check", content_dir=tmp)


early = fx.card_slide("early", titular="Un paso previo habla del bus de mensajes")
origin = fx.card_slide("origin", titular="Qué es el bus de mensajes")
later = fx.card_slide("later", titular="Otro uso del bus de mensajes")
rule = [{"concepto": "bus de mensajes", "historia": "origin"}]

assert check([early, origin, later]).returncode == 0, "no contexto key must check as before"

failing = check([early, origin, later], rule)
assert failing.returncode == 1, failing.stdout
assert "'early'" in failing.stdout and "'bus de mensajes'" in failing.stdout and "'origin'" in failing.stdout, failing.stdout
assert "'later'" not in failing.stdout and failing.stdout.count("antes de la lámina") == 1, failing.stdout

passing = check([fx.card_slide("neutral", titular="Un paso previo"), origin, later], rule)
assert passing.returncode == 0 and "Contenido OK" in passing.stdout, passing.stdout

missing = check([origin], [{"concepto": "bus de mensajes", "historia": "nope"}])
assert missing.returncode == 1 and "'nope'" in missing.stdout and "no existe" in missing.stdout, missing.stdout
