"""Many problems in a chapter of a split module are saved to a temporary file, even though the chapter name has a folder."""
import contextlib
import io
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts"))
import build_decks as bd  # noqa: E402

problems = [f"[R4] lámina {i}: cuerpo de 70 palabras" for i in range(bd.PRINT_ALL + 1)]
out = io.StringIO()
with contextlib.redirect_stdout(out):
    bd.print_problems(problems, "99-test/99-01-chapter")
saved = Path(out.getvalue().split("lista completa: ")[1].strip())
assert saved.read_text(encoding="utf-8").count("[R4]") == len(problems), saved
saved.unlink()

print("print problems split checks OK")
