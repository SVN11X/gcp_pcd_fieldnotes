"""Check that --only renders the cover, agenda, chapter break and just the requested slides, and lints them."""
import json
import sys
import tempfile
from pathlib import Path

from pptx import Presentation

sys.path.insert(0, str(Path(__file__).resolve().parent))
import deck_fixture as fx  # noqa: E402


def slide_text(slide):
    return " ".join(shape.text_frame.text for shape in slide.shapes if shape.has_text_frame)


with tempfile.TemporaryDirectory() as tmp:
    slides = [fx.card_slide(f"s{i}", titular=f"Titular numero {i}") for i in (1, 2, 3)]
    fx.write_deck(tmp, slides)
    out = Path(tmp) / "partial" / "two.pptx"
    run = fx.run_build("--deck", "99-test", "--only", "s3,s1", "--out", str(out), "--any-template-commit", content_dir=tmp)
    assert run.returncode == 0, run.stdout + run.stderr
    prs = Presentation(str(out))
    assert len(prs.slides) == 5, len(prs.slides)
    texts = [slide_text(s) for s in prs.slides]
    assert "Titular numero 3" in texts[3] and "Titular numero 1" in texts[4], texts
    assert not any("Titular numero 2" in t for t in texts), "slide s2 was not requested"

    unknown = fx.run_build("--deck", "99-test", "--only", "s1,nope", "--out", str(out), content_dir=tmp)
    assert unknown.returncode == 1 and "'nope'" in unknown.stdout, unknown.stdout + unknown.stderr
    no_out = fx.run_build("--deck", "99-test", "--only", "s1", content_dir=tmp)
    assert no_out.returncode == 1 and "--out" in no_out.stderr, no_out.stderr

    bad = Path(tmp) / "bad"
    bad.mkdir()
    fx.write_deck(bad, [fx.card_slide("s1", titular="Titular numero 1", tarjetas=[{"titulo": "A", "detalle": "Uno; dos"}])])
    flagged = fx.run_build("--deck", "99-test", "--only", "s1", "--out", str(Path(tmp) / "bad.pptx"), "--any-template-commit", content_dir=bad)
    assert flagged.returncode == 1 and "prohibido" in flagged.stdout, "--only must run the design lint: " + flagged.stdout + flagged.stderr

    two = Path(tmp) / "two-chapters"
    two.mkdir()
    deck = fx.write_deck(two, [fx.card_slide("s1", titular="Titular numero 1")])
    meta = json.loads((deck / "deck.json").read_text(encoding="utf-8"))
    meta["capitulos"].append({"titulo": "Dos", "resumen": "r", "icono": "school", "archivo": "02.json"})
    (deck / "deck.json").write_text(json.dumps(meta), encoding="utf-8")
    second = {"terminos": [], "bloques": [{"titulo": "Tercero", "meta": "entender C", "laminas": [fx.card_slide("s9", titular="Titular numero 9")]},
                                          {"titulo": "Cuarto", "meta": "entender D", "laminas": []}]}
    (deck / "02.json").write_text(json.dumps(second), encoding="utf-8")
    partial = fx.run_build("--deck", "99-test", "--only", "s9", "--out", str(Path(tmp) / "second.pptx"), "--any-template-commit", content_dir=two)
    assert partial.returncode == 0, "a partial file must not fail on the agenda or context pill it lacks: " + partial.stdout + partial.stderr

    fake = Path(tmp) / "fake-template"
    (fake / "scripts").mkdir(parents=True)
    assert fx.bd.export_png(fake, out) is None, "--png must be skipped when preview_deck.py is missing"
