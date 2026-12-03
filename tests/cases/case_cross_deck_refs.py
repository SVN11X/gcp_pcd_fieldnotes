"""Check cross-deck {lamina:deck:id} resolution and hardcoded slide number warnings."""
import sys
import tempfile
from pathlib import Path

from pptx import Presentation

sys.path.insert(0, str(Path(__file__).resolve().parent))
import deck_fixture as fx  # noqa: E402

with tempfile.TemporaryDirectory() as tmp:
    fx.write_deck(tmp, [fx.card_slide("c02-other-origin", titular="El origen de Eventarc")], name="98-other")
    cites_cross = fx.card_slide(
        "c01-cites-other",
        titular="Un repaso entre mazos",
        tarjetas=[{"titulo": "Vuelve", "detalle": "Repasa la lámina {lamina:98-other:c02-other-origin} del módulo 98."}],
        notas="ESCENARIO: repasa la lámina {lamina:98-other:c02-other-origin} para recordar Eventarc.",
    )
    fx.write_deck(tmp, [cites_cross], name="99-test")

    check_ok = fx.run_build("--deck", "99-test", "--check", content_dir=tmp)
    assert check_ok.returncode == 0, check_ok.stdout + check_ok.stderr
    assert "AVISO" not in check_ok.stdout, check_ok.stdout

    out = Path(tmp) / "out"
    built = fx.run_build("--deck", "99-test", "--out", str(out), "--no-report", content_dir=tmp)
    assert built.returncode == 0, built.stdout + built.stderr
    prs = Presentation(str(out / "99-test.pptx"))
    texts = [sh.text_frame.text for s in prs.slides for sh in s.shapes if sh.has_text_frame]
    notes = [s.notes_slide.notes_text_frame.text for s in prs.slides if s.has_notes_slide]
    assert any("Repasa la lámina 5 del módulo 98." in t for t in texts), texts
    assert any("repasa la lámina 5 para recordar Eventarc." in n for n in notes), notes
    assert not any("{lamina" in t for t in texts + notes), texts + notes

with tempfile.TemporaryDirectory() as tmp:
    fx.write_deck(tmp, [fx.card_slide("c02-other-origin", titular="El origen")], name="98-other")
    bad_id = fx.card_slide("c01-bad-id", tarjetas=[{"titulo": "A", "detalle": "Mira {lamina:98-other:c02-nope}."}])
    fx.write_deck(tmp, [bad_id], name="99-test")
    fail1 = fx.run_build("--deck", "99-test", "--check", content_dir=tmp)
    assert fail1.returncode == 1 and "c02-nope" in fail1.stdout, fail1.stdout

with tempfile.TemporaryDirectory() as tmp:
    bad_deck = fx.card_slide("c01-bad-deck", notas="Mira {lamina:97-missing:c01-x}.")
    fx.write_deck(tmp, [bad_deck], name="99-test")
    fail2 = fx.run_build("--deck", "99-test", "--check", content_dir=tmp)
    assert fail2.returncode == 1 and "97-missing" in fail2.stdout, fail2.stdout

with tempfile.TemporaryDirectory() as tmp:
    manual = fx.card_slide("c01-manual", notas="ESCENARIO: repasa la lámina 75 del módulo 02.")
    fx.write_deck(tmp, [manual], name="99-test")
    warn = fx.run_build("--deck", "99-test", "--check", content_dir=tmp)
    assert warn.returncode == 0, warn.stdout + warn.stderr
    assert "AVISO" in warn.stdout and "lámina 75" in warn.stdout, warn.stdout
