"""Check that --only renders the cover, agenda, chapter break and just the requested slides."""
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

    fake = Path(tmp) / "fake-template"
    (fake / "scripts").mkdir(parents=True)
    assert fx.bd.export_png(fake, out) is None, "--png must be skipped when preview_deck.py is missing"
