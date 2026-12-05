"""Regression tests for lint_deck structural rules and qa_pdf checks."""
import sys
import tempfile
import unittest
from pathlib import Path
from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts"))

import lint_deck as ld  # noqa: E402
import qa_pdf as qp  # noqa: E402


class QaChecksTest(unittest.TestCase):
    def test_lint_tree_count_and_repeated_agent_role(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            deck_dir = Path(tmp) / "06-test"
            deck_dir.mkdir()
            (deck_dir / "deck.json").write_text(
                '{"titulo_presentacion": "Test", "capitulos": [{"titulo": "Cap 1", "archivo": "01-cap.json"}]}',
                encoding="utf-8",
            )
            (deck_dir / "01-cap.json").write_text(
                """{
                  "laminas": [
                    {
                      "tipo": "arbol_decision",
                      "id": "t1",
                      "titular": "Cinco preguntas deciden qué hacer",
                      "arbol": {"pregunta": "Q1", "si": {"respuesta": "A"}, "no": {"respuesta": "B"}},
                      "notas": "ok"
                    },
                    {
                      "tipo": "anatomia_agente",
                      "id": "a1",
                      "titular": "Ciclo limpio",
                      "piezas": [
                        {"rol": "Entrada", "componente": "U", "detalle": "d", "capa": "entrada"},
                        {"rol": "B", "componente": "M", "detalle": "d", "capa": "razonamiento"},
                        {"rol": "C", "componente": "T", "detalle": "d", "capa": "herramienta"},
                        {"rol": "D", "componente": "R", "detalle": "d", "capa": "operacion"}
                      ],
                      "notas": "ok"
                    },
                    {
                      "tipo": "arquitectura",
                      "id": "ar1",
                      "titular": "Arquitectura rota",
                      "zonas": [{"titulo": "Z1", "nodos": []}],
                      "notas": "ok"
                    }
                  ]
                }""",
                encoding="utf-8",
            )
            errors, _ = ld.lint_deck(deck_dir, {}, {}, check_quiz_split=False)
            blob = "\n".join(errors)
            self.assertIn("el árbol tiene 1 preguntas", blob)
            self.assertIn("repite la etiqueta de capa 'entrada'", blob)
            self.assertIn("carece de 'servicios'", blob)

    def test_detect_black_block_ignores_charcoal_catches_pure_black(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            clean_png = Path(tmp) / "clean.png"
            im = Image.new("RGB", (80, 60), (248, 249, 250))
            draw = ImageDraw.Draw(im)
            # Intentional charcoal code box (#202124) should pass cleanly
            draw.rectangle([10, 10, 50, 45], fill=(32, 33, 36))
            im.save(clean_png)
            self.assertIsNone(qp.detect_black_block(clean_png))

            bad_png = Path(tmp) / "bad.png"
            draw.rectangle([15, 15, 35, 35], fill=(0, 0, 0))
            im.save(bad_png)
            self.assertEqual(qp.detect_black_block(bad_png), (15, 15))


if __name__ == "__main__":
    suite = unittest.defaultTestLoader.loadTestsFromTestCase(QaChecksTest)
    result = unittest.TextTestRunner(verbosity=1).run(suite)
    if not result.wasSuccessful():
        raise SystemExit(1)
    print("qa checks OK")
