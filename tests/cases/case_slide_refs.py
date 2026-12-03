"""Check that {lamina:slide-id} in slide text renders as the slide number, and that a bare slide id in visible text fails the check."""
import sys
import tempfile
from pathlib import Path

from pptx import Presentation

sys.path.insert(0, str(Path(__file__).resolve().parent))
import deck_fixture as fx  # noqa: E402

target = fx.card_slide("c01-target", titular="La idea que se repasa")
cited = fx.card_slide("c01-cites", titular="Un repaso", tarjetas=[{"titulo": "Vuelve", "detalle": "Repasa la lámina {lamina:c01-target} antes de seguir."}])
bare = fx.card_slide("c01-bare", titular="Un repaso", tarjetas=[{"titulo": "Vuelve", "detalle": "Repasa la lámina c01-target antes de seguir."}])
unknown = fx.card_slide("c01-unknown", titular="Un repaso", tarjetas=[{"titulo": "Vuelve", "detalle": "Repasa la lámina {lamina:c01-nope}."}])

with tempfile.TemporaryDirectory() as tmp:
    fx.write_deck(tmp, [target, bare])
    failing = fx.run_build("--deck", "99-test", "--check", content_dir=tmp)
    assert failing.returncode == 1 and "c01-bare" in failing.stdout and "{lamina:c01-target}" in failing.stdout, failing.stdout

with tempfile.TemporaryDirectory() as tmp:
    fx.write_deck(tmp, [target, unknown])
    failing = fx.run_build("--deck", "99-test", "--check", content_dir=tmp)
    assert failing.returncode == 1 and "c01-nope" in failing.stdout, failing.stdout

with tempfile.TemporaryDirectory() as tmp:
    fx.write_deck(tmp, [target, cited])
    assert fx.run_build("--deck", "99-test", "--check", content_dir=tmp).returncode == 0
    out = Path(tmp) / "out"
    done = fx.run_build("--deck", "99-test", "--out", str(out), "--no-report", content_dir=tmp)
    assert done.returncode == 0, done.stdout + done.stderr
    # cover 1, agenda 2, chapter break 3, block map 4, c01-target 5
    texts = [sh.text_frame.text for s in Presentation(str(out / "99-test.pptx")).slides for sh in s.shapes if sh.has_text_frame]
    assert any("Repasa la lámina 5 antes de seguir." in t for t in texts), texts
    assert not any("{lamina" in t or "c01-target" in t for t in texts), texts
