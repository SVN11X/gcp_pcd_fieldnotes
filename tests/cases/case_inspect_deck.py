"""Check inspect_deck.py --index, --slide (by id and number) and --grep."""
import json
import os
import subprocess
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import deck_fixture as fx  # noqa: E402

slides = [
    fx.card_slide("c01-alpha", titular="Primera idea del bloque", notas="Nota secreta Alpha"),
    fx.card_slide("c01-beta", titular="Segunda idea con IAM", notas="Otra nota"),
]

with tempfile.TemporaryDirectory() as tmp:
    deck = fx.write_deck(tmp, slides)
    ch = json.loads((deck / "01.json").read_text(encoding="utf-8"))
    ch["terminos"] = [{"termino": "IAM", "definicion": "Control de acceso."}]
    (deck / "01.json").write_text(json.dumps(ch), encoding="utf-8", newline="\n")

    env = {**os.environ, "GCP_PPTX_TEMPLATE": str(fx.TEMPLATE), "PYTHONIOENCODING": "utf-8"}
    script = fx.ROOT / "scripts" / "inspect_deck.py"

    def run_inspect(*args):
        code = (
            "import sys; sys.path.insert(0, %r); import build_decks as bd; import inspect_deck as ind; "
            "from pathlib import Path; bd.CONTENT = Path(%r); sys.argv = ['inspect_deck.py'] + %r; raise SystemExit(ind.main())"
            % (str(fx.ROOT / "scripts"), str(tmp), list(args))
        )
        return subprocess.run([sys.executable, "-c", code], capture_output=True, text=True, encoding="utf-8", env=env)

    idx = run_inspect("--deck", "99-test", "--index")
    assert idx.returncode == 0, idx.stderr
    assert "| c01-beta | tarjetas | Segunda idea con IAM | IAM" in idx.stdout, idx.stdout

    by_id = run_inspect("--deck", "99-test", "--slide", "c01-alpha")
    assert by_id.returncode == 0, by_id.stderr
    assert "Nota secreta Alpha" in by_id.stdout

    by_num = run_inspect("--deck", "99-test", "--slide", "5")
    assert by_num.returncode == 0, by_num.stderr
    assert '"id": "c01-alpha"' in by_num.stdout

    grp = run_inspect("--deck", "99-test", "--grep", "secreta")
    assert grp.returncode == 0, grp.stderr
    assert "| c01-alpha |" in grp.stdout
