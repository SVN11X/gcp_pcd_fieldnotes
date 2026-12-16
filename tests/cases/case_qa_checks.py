"""Regression tests for lint_deck structural rules and qa_pdf checks."""
import sys
import tempfile
import unittest
from pathlib import Path
from PIL import Image, ImageDraw
from pptx import Presentation
from pptx.util import Inches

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

    def test_black_region_check_skips_photos_but_not_icons(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            img = Path(tmp) / "img.png"
            Image.new("RGB", (40, 40), (120, 120, 120)).save(img)
            pptx_path = Path(tmp) / "deck.pptx"
            prs = Presentation()
            prs.slide_width, prs.slide_height = Inches(10), Inches(5)
            for _ in range(2):
                s = prs.slides.add_slide(prs.slide_layouts[6])
                s.shapes.add_picture(str(img), Inches(1), Inches(1), Inches(4), Inches(3))
                s.shapes.add_picture(str(img), Inches(6), Inches(1), Inches(0.5), Inches(0.5))
            prs.save(str(pptx_path))
            photo_png = Path(tmp) / "page-1.png"
            im = Image.new("RGB", (1000, 500), (248, 249, 250))
            ImageDraw.Draw(im).rectangle([150, 150, 200, 200], fill=(0, 0, 0))
            im.save(photo_png)
            icon_png = Path(tmp) / "page-2.png"
            im = Image.new("RGB", (1000, 500), (248, 249, 250))
            ImageDraw.Draw(im).rectangle([605, 105, 640, 140], fill=(0, 0, 0))
            im.save(icon_png)
            errors = qp.check_png_black_regions([photo_png, icon_png], pptx_path)
            self.assertEqual(len(errors), 1, errors)
            self.assertIn("page-2.png", errors[0])
            self.assertEqual(len(qp.check_png_black_regions([photo_png])), 1)

    def test_midtoken_break_flags_a_split_flag_but_not_a_break_at_a_space(self) -> None:
        cmd = "gcloud storage buckets update gs://mi-bucket --lifecycle-file=lifecycle.json"
        split_flag = "$ gcloud storage buckets update gs://mi-bucket --\nlifecycle-file=lifecycle.json\n"
        self.assertEqual(qp.find_midtoken_breaks(split_flag, [cmd]), ["--|lifecycle-file=lifecycle.json"])
        at_space = "$ gcloud storage buckets update gs://mi-bucket\n--lifecycle-file=lifecycle.json\n"
        self.assertEqual(qp.find_midtoken_breaks(at_space, [cmd]), [])
        one_row = "Cloud Shell\n$ gcloud config set project demo\n"
        self.assertEqual(qp.find_midtoken_breaks(one_row, ["gcloud config set project demo"]), [])
        continued = "$ gcloud run deploy api \\\n--region=us-central1\n"
        self.assertEqual(qp.find_midtoken_breaks(continued, ["gcloud run deploy api \\", "--region=us-central1"]), [])

    def test_lint_sdk_rest_coherence_and_reverse_quiz(self) -> None:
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
                      "tipo": "codigo_paso",
                      "id": "c01-pos",
                      "titular": "SDK roto",
                      "archivo": "app.py",
                      "lineas": [
                        "p = types.Part.from_uri('gs://b/v.mp4', 'video/mp4')",
                        "r = get_gemini_response(client, [p], cfg)",
                        "print(r)"
                      ],
                      "focos": [
                        {"desde": 1, "hasta": 1, "titulo": "A", "detalle": "d"},
                        {"desde": 2, "hasta": 3, "titulo": "B", "detalle": "d"}
                      ],
                      "notas": "ok"
                    },
                    {
                      "tipo": "terminal_paso",
                      "id": "c01-curl",
                      "titular": "Curl sin content type",
                      "pasos": [
                        {
                          "titulo": "P1",
                          "comando": ["curl -X POST https://aiplatform.googleapis.com/v1/x:generateContent -d '{\\"contents\\":[]}'"],
                          "salida": ["ok"],
                          "detalle": "d"
                        }
                      ],
                      "notas": "ok"
                    },
                    {
                      "tipo": "mito_realidad",
                      "id": "c01-mito",
                      "titular": "Dos ideas equivocadas sobre IA",
                      "frases": [
                        {"frase": "F1", "veredicto": "mito", "motivo": "m"},
                        {"frase": "F2", "veredicto": "realidad", "motivo": "m"}
                      ],
                      "notas": "ok"
                    },
                    {
                      "tipo": "laboratorio_prompt",
                      "id": "c01-lab",
                      "titular": "Lab",
                      "prompt_entrada": {"texto": "hola"},
                      "escenarios": [
                        {"etiqueta": "Caché explícita", "config": "cached_content=c", "salida": "Ahorra tokens", "efecto": "estructurado"},
                        {"etiqueta": "Normal", "config": "temperature=0.1", "salida": "Exacto", "efecto": "preciso"}
                      ],
                      "notas": "ok"
                    },
                    {
                      "tipo": "concepto_visual",
                      "id": "c01-par",
                      "titular": "Paralelo",
                      "visual": {
                        "flujo": [
                          {"texto": "Google: Gemini", "icono": "auto_awesome"},
                          {"texto": "Socios: Claude", "icono": "hub"}
                        ]
                      },
                      "pasos": [
                        {"titulo": "P1", "detalle": "Uno."},
                        {"titulo": "P2", "detalle": "Dos."}
                      ],
                      "notas": "ok"
                    }
                  ],
                  "quiz": [
                    {
                      "id": "m06-c1-q1",
                      "titular": "Quiz",
                      "pregunta": "Long streaming disconnects after 5 minutes.",
                      "alternativas": [
                        {"letra": "A", "texto": "Use Provisioned Throughput and raise --timeout."},
                        {"letra": "B", "texto": "Do nothing."}
                      ],
                      "respuesta": ["A"],
                      "explicacion": "Explica Provisioned Throughput y timeout.",
                      "referencias": ["c01-pos"],
                      "notas": "ok",
                      "evidencia": "https://cloud.google.com"
                    }
                  ]
                }""",
                encoding="utf-8",
            )
            errors, _ = ld.lint_deck(deck_dir, {}, {}, check_quiz_split=False)
            blob = "\n".join(errors)
            self.assertIn("argumentos posicionales", blob)
            self.assertIn("get_gemini_response", blob)
            self.assertIn("Content-Type: application/json", blob)
            self.assertIn("veredicto 'realidad'", blob)
            self.assertIn("efecto 'estructurado'", blob)
            self.assertIn("categorías paralelas", blob)
            self.assertIn("Provisioned Throughput", blob)
            self.assertIn("default de 300 s", blob)

    def test_check_pdf_text_integrity_catches_bad_unicode_and_missing_band(self) -> None:
        class _FakePage:
            def __init__(self, txt: str) -> None:
                self._txt = txt

            def extract_text(self) -> str:
                return self._txt

        class _FakeReader:
            def __init__(self, pages: list[str]) -> None:
                self.pages = [_FakePage(p) for p in pages]

        with tempfile.TemporaryDirectory() as tmp:
            pptx_path = Path(tmp) / "sample.pptx"
            prs = Presentation()
            s = prs.slides.add_slide(prs.slide_layouts[6])
            tb = s.shapes.add_textbox(Inches(0.5), Inches(5.8), Inches(8.0), Inches(0.5))
            tb.text_frame.text = "Concepto clave: esto debe verse."
            fn = s.shapes.add_textbox(Inches(0.5), Inches(6.4), Inches(8.0), Inches(0.3))
            fn.name = "Term footnote"
            fn.text_frame.text = "RAG: Generación aumentada por recuperación"
            prs.save(str(pptx_path))

            orig_reader = qp.PdfReader
            qp.PdfReader = lambda _p: _FakeReader(["Texto roto up-todate \ufffd sin pie"])  # type: ignore[assignment]
            try:
                errs = qp.check_pdf_text_integrity(Path(tmp) / "fake.pdf", pptx_path)
            finally:
                qp.PdfReader = orig_reader  # type: ignore[assignment]
            blob = "\n".join(errs)
            self.assertIn("U+FFFD", blob)
            self.assertIn("up-todate", blob)
            self.assertIn("Concepto clave:", blob)
            self.assertIn("RAG:", blob)

    def test_lint_anti_monotony_redundancy_env_vars_balance_and_flow_details(self) -> None:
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
                      "tipo": "concepto_visual",
                      "id": "s1",
                      "titular": "Uno",
                      "visual": {"antes_ahora": {"antes": {"etiqueta": "A", "titulo": "Motor", "detalle": "Procesa texto largo."}, "ahora": {"etiqueta": "B", "titulo": "Caché", "detalle": "Reutiliza tokens."}}},
                      "pasos": [
                        {"titulo": "Motor", "detalle": "Procesa texto largo."},
                        {"titulo": "Caché", "detalle": "Reutiliza tokens siempre."}
                      ],
                      "notas": "ok"
                    },
                    {
                      "tipo": "concepto_visual",
                      "id": "s2",
                      "titular": "Dos",
                      "visual": {"icono": "code"},
                      "pasos": [
                        {"titulo": "Primero", "detalle": "Texto uno."},
                        {"titulo": "Segundo", "detalle": "Texto dos."}
                      ],
                      "notas": "ok"
                    },
                    {
                      "tipo": "concepto_visual",
                      "id": "s3",
                      "titular": "Tres",
                      "visual": {"icono": "hub"},
                      "pasos": [
                        {"titulo": "Tercero", "detalle": "Otro dato."},
                        {"titulo": "Cuarto", "detalle": "Otra cosa."}
                      ],
                      "notas": "ok"
                    },
                    {
                      "tipo": "codigo_paso",
                      "id": "s4",
                      "titular": "Env vars conflictivas",
                      "archivo": "app.py",
                      "lineas": [
                        "# GOOGLE_GENAI_USE_VERTEXAI=True",
                        "# GOOGLE_GENAI_USE_ENTERPRISE=True",
                        "print(1)"
                      ],
                      "focos": [
                        {"desde": 1, "hasta": 1, "titulo": "A", "detalle": "d"},
                        {"desde": 2, "hasta": 3, "titulo": "B", "detalle": "d"}
                      ],
                      "notas": "ok"
                    },
                    {
                      "tipo": "flujo_eventos",
                      "id": "s5",
                      "titular": "Sin detalles",
                      "nodos": [
                        {"id": "a", "titulo": "Uno"},
                        {"id": "b", "titulo": "Dos"},
                        {"id": "c", "titulo": "Tres"}
                      ],
                      "eventos": [
                        {"desde": "a", "hasta": "b", "evento": "E1", "detalle": "d1"},
                        {"desde": "b", "hasta": "c", "evento": "E2", "detalle": "d2"}
                      ],
                      "nota": "Nota inferior",
                      "notas": "ok"
                    },
                    {
                      "tipo": "prediccion",
                      "id": "s6",
                      "titular": "Desbalanceada",
                      "opciones": [
                        {"texto": "Esta opción correcta es muchísimo más larga y detallada que todos los distractores juntos para delatarse visualmente", "correcta": true},
                        {"texto": "Corto uno"},
                        {"texto": "Corto dos"}
                      ],
                      "explicacion": "Por qué.",
                      "notas": "ok"
                    }
                  ]
                }""",
                encoding="utf-8",
            )
            errors, _ = ld.lint_deck(deck_dir, {}, {}, check_quiz_split=False)
            blob = "\n".join(errors)
            self.assertIn("más de 2 láminas 50/50 consecutivas", blob)
            self.assertIn("repiten >50% de palabras clave", blob)
            self.assertIn("variables SDK contradictorias", blob)
            self.assertIn("omite subtítulos 'detalle'", blob)
            self.assertIn("la opción correcta", blob)

    def test_check_pdf_text_integrity_catches_soft_hyphen_badge_stepper_and_flow_subtitle(self) -> None:
        class _FakePage:
            def __init__(self, txt: str) -> None:
                self._txt = txt

            def extract_text(self) -> str:
                return self._txt

        class _FakeReader:
            def __init__(self, pages: list[str]) -> None:
                self.pages = [_FakePage(p) for p in pages]

        with tempfile.TemporaryDirectory() as tmp:
            pptx_path = Path(tmp) / "flow_and_ui.pptx"
            prs = Presentation()
            s = prs.slides.add_slide(prs.slide_layouts[6])
            b = s.shapes.add_textbox(Inches(10.0), Inches(0.4), Inches(1.5), Inches(0.32))
            b.name = "!!Badge 1 text"
            b.text_frame.text = "Pasada 1"
            p_lbl = s.shapes.add_textbox(Inches(1.0), Inches(4.1), Inches(2.0), Inches(0.4))
            p_lbl.name = "Progress title 3"
            p_lbl.text_frame.text = "Model Garden"
            fc = s.shapes.add_textbox(Inches(1.0), Inches(2.2), Inches(1.8), Inches(1.3))
            fc.name = "Flow node a"
            fsub = s.shapes.add_textbox(Inches(1.05), Inches(3.0), Inches(1.7), Inches(0.3))
            fsub.name = ""
            fsub.text_frame.text = "Elige herramienta"
            prs.save(str(pptx_path))

            orig_reader = qp.PdfReader
            qp.PdfReader = lambda _p: _FakeReader(["Texto \u00ad \u25a1 sin etiquetas"])  # type: ignore[assignment]
            try:
                errs = qp.check_pdf_text_integrity(Path(tmp) / "fake.pdf", pptx_path)
            finally:
                qp.PdfReader = orig_reader  # type: ignore[assignment]
            blob = "\n".join(errs)
            self.assertIn("U+00AD", blob)
            self.assertIn("U+25A1", blob)
            self.assertIn("insignia 'Pasada 1'", blob)
            self.assertIn("etiqueta stepper 'Model Garden'", blob)
            self.assertIn("subtítulo de nodo 'Elige herramienta'", blob)


if __name__ == "__main__":
    suite = unittest.defaultTestLoader.loadTestsFromTestCase(QaChecksTest)
    result = unittest.TextTestRunner(verbosity=1).run(suite)
    if not result.wasSuccessful():
        raise SystemExit(1)
    print("qa checks OK")
