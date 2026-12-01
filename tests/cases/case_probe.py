"""Check that --probe lists every broken slide at once and numbers them as --where does."""
import re
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import deck_fixture as fx  # noqa: E402

bad_icon = {"tarjetas": [{"titulo": "A", "detalle": "B", "icono": "no_such_icon"}]}
with tempfile.TemporaryDirectory() as tmp:
    slides = [fx.card_slide("good1"), fx.card_slide("bad1", **bad_icon), fx.card_slide("good2"), fx.card_slide("bad2", **bad_icon)]
    fx.write_deck(tmp, slides)
    probe = fx.run_build("--deck", "99-test", "--probe", content_dir=tmp)
    assert probe.returncode == 1, probe.stdout + probe.stderr
    found = re.findall(r"lámina (\d+) \| id: (\w+) \|[^\n]*desconocido", probe.stdout)
    assert [i for _, i in found] == ["bad1", "bad2"], probe.stdout
    # cover 1, agenda 2, chapter break 3, block map 4, good1 5, bad1 6, good2 7, bad2 8
    assert [n for n, _ in found] == ["6", "8"], found
    where = fx.run_build("--deck", "99-test", "--where", "6,8", content_dir=tmp)
    assert "id: bad1" in where.stdout.splitlines()[0] and "id: bad2" in where.stdout.splitlines()[1], where.stdout
    assert not list(Path(tmp).rglob("*.pptx")), "--probe must not write a pptx"
    plain = fx.run_build("--deck", "99-test", "--any-template-commit", "--out", str(Path(tmp) / "out"), content_dir=tmp)
    assert plain.returncode != 0 and plain.stderr.count("'no_such_icon'") == 1, plain.stderr[-300:]

    clean = Path(tmp) / "clean"
    clean.mkdir()
    fx.write_deck(clean, [fx.card_slide("good1"), fx.card_slide("good2")])
    ok = fx.run_build("--deck", "99-test", "--probe", content_dir=clean)
    assert ok.returncode == 0 and "0 láminas con error" in ok.stdout, ok.stdout + ok.stderr
