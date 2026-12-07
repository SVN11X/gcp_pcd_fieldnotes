"""Checks renderer_extensions (.webp support, r_responsibility, custom diagrams) and new lint_deck rules."""
import io
import json
import sys
import tempfile
from pathlib import Path

from PIL import Image
from pptx import Presentation

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts"))

import build_decks as bd  # noqa: E402
import lint_deck as ld  # noqa: E402
import renderer_extensions as rx  # noqa: E402

# 1. Verify .webp conversion and RGB flattening in memory
with tempfile.TemporaryDirectory() as tmp:
    tmp_path = Path(tmp)
    webp_path = tmp_path / "sample.webp"
    Image.new("RGBA", (120, 80), (66, 133, 244, 180)).save(webp_path, "WEBP")
    stream, sz = rx._image_stream_and_size(webp_path)
    assert isinstance(stream, io.BytesIO), "expected BytesIO PNG stream for .webp"
    assert sz == (120, 80), sz
    with Image.open(stream) as converted:
        assert converted.format == "PNG" and converted.mode == "RGB", (converted.format, converted.mode)

# 2. Verify term_variants keeps A/B testing intact while splitting 'A / B'
assert bd.term_variants("A/B testing") == ["A/B testing"]
assert bd.term_variants("CI/CD") == ["CI/CD"]
assert bd.term_variants("SLO / SLOs") == ["SLO", "SLOs"]

# 3. Verify lint_deck catches prediction streaks, duplicate quizzes, external image URLs, and ambiguous terms
with tempfile.TemporaryDirectory() as tmp:
    dd = Path(tmp) / "01-foundations"
    dd.mkdir(parents=True)
    (dd / "deck.json").write_text(
        json.dumps(
            {
                "titulo_presentacion": "Test",
                "pie_marca": "Test",
                "modo_uso": "aprendizaje_gcp",
                "capitulos": [{"titulo": "Cap 1", "resumen": "10 min: base", "icono": "code", "archivo": "01-ch.json"}],
                "inicio": [{"tipo": "portada", "titulo": "T", "subtitulo": "S", "notas": "N"}],
                "final": [{"tipo": "cierre", "capitulo": 1, "titular": "Fin", "conclusion": "Ok", "decisiones": [{"decision": "D", "responsable": "R", "semana": "S1"}], "notas": "N"}],
            }
        ),
        encoding="utf-8",
    )
    (dd / "01-ch.json").write_text(
        json.dumps(
            {
                "terminos": [{"termino": "Standard", "definicion": "Modo ambiguo."}],
                "laminas": [
                    {
                        "tipo": "concepto_visual",
                        "id": "c01-ext",
                        "titular": "Prueba [[imagen]] en modo Standard",
                        "visual": {"imagen": "https://example.com/pic.png"},
                        "pasos": [
                            {"titulo": "Uno", "detalle": "Paso uno claro.", "icono": "code"},
                            {"titulo": "Dos", "detalle": "Paso dos claro.", "icono": "code"},
                        ],
                        "notas": "ESCENARIO: x. DICCIONARIO: https://cloud.google.com",
                    },
                    *[
                        {
                            "tipo": "prediccion",
                            "id": f"c01-p{k}",
                            "titular": f"Predicción [[{k}]]",
                            "opciones": [{"texto": "Opción uno", "correcta": True}, {"texto": "Opción dos"}],
                            "explicacion": "Por qué.",
                            "notas": "ESCENARIO: x.",
                        }
                        for k in (1, 2, 3)
                    ],
                ],
                "quiz": [
                    {
                        "id": "m01-c1-q1",
                        "titular": "¿Pregunta uno?",
                        "pregunta": "You need to deploy a Python microservice on Google Cloud with minimal effort.",
                        "alternativas": [{"letra": "A", "texto": "Cloud Run", "correcta": True}, {"letra": "B", "texto": "VMs"}],
                        "respuesta": ["A"],
                        "explicacion": " ".join(["texto"] * 45),
                        "referencias": ["c01-ext"],
                        "notas": "N",
                        "evidencia": "https://cloud.google.com/run",
                    },
                    {
                        "id": "m01-c1-q2",
                        "titular": "¿Pregunta dos?",
                        "pregunta": "You need to deploy a Python microservice on Google Cloud with minimal effort.",
                        "alternativas": [{"letra": "A", "texto": "Cloud Run", "correcta": True}, {"letra": "B", "texto": "VMs"}],
                        "respuesta": ["A"],
                        "explicacion": " ".join(["texto"] * 45),
                        "referencias": ["c01-ext"],
                        "notas": "N",
                        "evidencia": "https://cloud.google.com/run",
                    },
                ],
            }
        ),
        encoding="utf-8",
    )
    errs, _ = ld.lint_deck(dd, {}, {}, check_quiz_split=False)
    blob = "\n".join(errs)
    assert "URL externa prohibida" in blob, errs
    assert "racha de 3+ respuestas seguidas" in blob, errs
    assert "pregunta casi duplicada" in blob, errs
    assert "término ambiguo" in blob, errs

print("extensions and lint checks OK")
