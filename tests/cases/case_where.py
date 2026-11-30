"""Check that --where numbers slides as the render does, with the quiz answer slide counted."""
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import deck_fixture as fx  # noqa: E402

bank, _ = fx.bd.load_bank()
with tempfile.TemporaryDirectory() as tmp:
    fx.write_deck(tmp, [fx.card_slide("s1"), fx.card_slide("s2")], quiz=fx.quiz_entry(bank))
    # cover 1, agenda 2, chapter break 3, block map 4, s1 5, s2 6, second block map 7, quiz question 8, quiz options 9, quiz answer 10 (the longest bank question uses the grid plan)
    ok = fx.run_build("--deck", "99-test", "--where", "5,8,9,10", content_dir=tmp)
    assert ok.returncode == 0, ok.stderr
    lines = ok.stdout.strip().splitlines()
    assert len(lines) == 4, lines
    assert "id: s1" in lines[0] and "tipo: tarjetas" in lines[0] and "bloque: Primero" in lines[0], lines[0]
    assert "01.json" in lines[0] and "capítulo: Uno" in lines[0], lines[0]
    assert "tipo: quiz |" in lines[1] and "bloque: quiz" in lines[1], lines[1]
    assert "tipo: quiz (options)" in lines[2] and "tipo: quiz (answer)" in lines[3] and "titular: Una pregunta" in lines[3], lines[3]
    bad = fx.run_build("--deck", "99-test", "--where", "11", content_dir=tmp)
    assert bad.returncode == 1 and "no existe" in bad.stderr and "tiene 10" in bad.stderr, bad.stderr
    assert not list(Path(tmp).rglob("*.pptx")), "--where must not write a pptx"
