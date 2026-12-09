"""The quiz map reads the 'Repasa lámina' buttons of every slide of a question, so an extra Descartes slide keeps them."""
import sys
import tempfile
from pathlib import Path

from pptx import Presentation
from pptx.util import Inches

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts"))
import build_decks as bd  # noqa: E402

prs = Presentation()
for part, link in (("pregunta", None), ("respuesta", 1), ("descartes", None)):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    slide.notes_slide.notes_text_frame.text = f"QUIZ 1 DE 1. Pregunta 209 del banco, {part}."
    if link:
        box = slide.shapes.add_textbox(Inches(1), Inches(1), Inches(2), Inches(1))
        box.name = "Link visual Repasa lámina 1"
        box.text_frame.text = f"Repasa lámina {link}"

index = [{"numero": 209, "capitulo": 1, "respuesta": ["B"], "fuente": ["B"], "evidencia": ""}]
with tempfile.TemporaryDirectory() as tmp:
    bd.REPORTS = Path(tmp)
    out = bd.write_report("99-test", "Prueba", [("99-test", prs, index)], [{"titulo": "Uno"}])
    row = next(line for line in out.read_text(encoding="utf-8").splitlines() if line.startswith("| 209 "))
assert row.split(" | ")[2] == "1-2-3", row
assert row.split(" | ")[5] == "1", row

print("report refs checks OK")
