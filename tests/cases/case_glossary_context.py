"""Check context-aware glossary matching: Cloud Run vs RUN, /service/products vs Service, and glossary_exclude."""
import json
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import deck_fixture as fx  # noqa: E402

assert not fx.bd.mentions("RUN", "Practica Docker, Buildpacks y Cloud Run comando por comando.")
assert fx.bd.mentions("RUN", "Ejecuta pip install con RUN dentro del Dockerfile.")
assert not fx.bd.mentions("Service", "curl http://localhost:8080/service/products | jq")
assert not fx.bd.mentions("Service", "curl $SERVICE_URL/service/products | jq")
assert not fx.bd.mentions("Service", "Despliega un Cloud Run service regional.")
assert fx.bd.mentions("Service", "Un Service de Kubernetes entrega IP fija.")
assert not fx.bd.mentions("Service", "Un Service entrega IP fija.", excluded=["Service"])

slides = [
    fx.card_slide("c01-cr", titular="Usa Cloud Run y rutas /service/products en local"),
    fx.card_slide("c01-excluded", titular="Excluye Service de esta lámina", glossary_exclude=["Service"]),
    fx.card_slide("c01-real", titular="Un Dockerfile usa RUN y Kubernetes usa Service"),
]
terms = [
    {"termino": "RUN", "definicion": "Ejecuta un comando al compilar una imagen."},
    {"termino": "Service", "definicion": "Abstracción de red en Kubernetes."},
]

with tempfile.TemporaryDirectory() as tmp:
    deck = fx.write_deck(tmp, slides)
    ch = json.loads((deck / "01.json").read_text(encoding="utf-8"))
    ch["terminos"] = terms
    (deck / "01.json").write_text(json.dumps(ch), encoding="utf-8", newline="\n")

    out_terms = fx.run_build("--deck", "99-test", "--terms", content_dir=tmp)
    assert out_terms.returncode == 0, out_terms.stdout + out_terms.stderr
    assert out_terms.stdout.strip().splitlines() == [
        "99-test #7 | c01-real | RUN: Ejecuta un comando al compilar una imagen.",
        "99-test #7 | c01-real | Service: Abstracción de red en Kubernetes.",
    ], out_terms.stdout

    out_build = fx.run_build("--deck", "99-test", "--out", tmp, content_dir=tmp)
    assert out_build.returncode == 0, out_build.stdout + out_build.stderr
    assert "0 errores" in out_build.stdout, out_build.stdout
