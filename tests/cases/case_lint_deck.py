"""Check lint_deck.py catches leaked Q### refs, anatomy mismatch, CLI syntax bugs, Spanish typos and broken refs."""
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import deck_fixture as fx  # noqa: E402
sys.path.insert(0, str(fx.ROOT / "scripts"))
import build_decks as bd  # noqa: E402
import lint_deck as ld  # noqa: E402

bad_slides = [
    fx.card_slide("c01-leak", titular="Balanceador para tu app (Q364)"),
    {
        "tipo": "anatomia_pregunta",
        "id": "c01-bad-anat",
        "titular": "Anatomía rota",
        "fuente": "Estilo examen",
        "enunciado": "Pick A.",
        "pistas": [{"frase": "Pick A", "nota": "Clave."}],
        "opciones": [
            {"letra": "A", "texto": "First option"},
            {"letra": "B", "texto": "Second option"},
        ],
        "respuesta": "B",
        "por_que": "Respuesta A es la correcta.",
        "notas": "n",
    },
    {
        "tipo": "anatomia_pregunta",
        "id": "c01-bad-anat-order",
        "titular": "Orden incorrecto",
        "fuente": "Estilo examen",
        "enunciado": "Pick A.",
        "pistas": [{"frase": "Pick A", "nota": "Clave."}],
        "opciones": [
            {"letra": "B", "texto": "First option"},
            {"letra": "A", "texto": "Second option"},
        ],
        "respuesta": "A",
        "por_que": "Explicación simple.",
        "notas": "n",
    },
    {
        "tipo": "anatomia_pregunta",
        "id": "c01-bad-anat-text",
        "titular": "Texto copiado de otra opción",
        "fuente": "Estilo examen",
        "enunciado": "What should you do?",
        "pistas": [{"frase": "alerts", "nota": "Clave."}],
        "opciones": [
            {"letra": "A", "texto": "Enable Container Analysis and push images to Artifact Registry."},
            {"letra": "B", "texto": "Disable internet access inside Cloud Build."},
        ],
        "respuesta": "B",
        "respuesta_texto": "Enable Container Analysis and push images to Artifact Registry.",
        "por_que": "Porque Enable Container Analysis and push images to Artifact Registry. resuelve el problema.",
        "notas": "n",
    },
    {
        "tipo": "completa_comando",
        "id": "c01-bad-cli",
        "titular": "Comando con error",
        "lineas": ["gcloud run deploy app --source. --region=$REGION"],
        "pista": "Usa --source con espacio.",
        "opciones": [
            {"letra": "A", "texto": "--image"},
            {"letra": "B", "texto": "--source"},
        ],
        "respuesta": "B",
        "por_que": "Porque sube la carpeta.",
        "notas": "n",
    },
    {
        "tipo": "completa_comando",
        "id": "c01-bad-cli-prose",
        "titular": "Comando válido y explicación rota",
        "lineas": ["gcloud run deploy app ____ . --region=$REGION"],
        "pista": "Le entregas la carpeta.",
        "opciones": [
            {"letra": "A", "texto": "--image"},
            {"letra": "B", "texto": "--source"},
        ],
        "respuesta": "B",
        "por_que": "Usa --source. Sube tu carpeta actual.",
        "notas": "n",
    },
    {
        "tipo": "concepto_visual",
        "id": "c01-long-step",
        "titular": "Paso largo en tarjeta",
        "pasos": [
            {"titulo": "Por qué ocurre", "detalle": "Artifact Analysis monitorea imágenes descargadas en 30 días."}
        ],
        "notas": "n",
    },
    fx.card_slide(
        "c01-typos",
        titular="Red y IP con By C",
        tarjetas=[{"titulo": "A", "detalle": "Drevisa el log con {lamina:c01-no-existe}."}],
    ),
    {
        "tipo": "terminal_paso",
        "id": "c01-bad-gcloud",
        "titular": "Comandos y regiones rotas en 65 despliegue",
        "pasos": [
            {
                "comando": [
                    "gcloud run deploy app --region us-central-max-instances 25",
                    "gcloud run services update app -concurrency 10 --region us-centrall",
                    "gcloud run services add-iam-policy-binding app --member=\"serviceAccount:$=SSA$\"",
                ],
                "salida": ["OK"],
                "titulo": "Error CLI",
                "detalle": "Usa gcr.io/demo/app sin etiqueta.",
            }
        ],
        "notas": "n",
    },
    {
        "tipo": "tabla",
        "id": "c01-count-mismatch",
        "titular": "El contrato exige cinco reglas clave",
        "encabezados": ["Regla", "Detalle"],
        "filas": [["1", "A"], ["2", "B"], ["3", "C"], ["4", "D"]],
        "notas": "n",
    },
    {
        "tipo": "quiz",
        "id": "c01-bad-ocr-quiz",
        "titular": "Pregunta con OCR roto",
        "pregunta": ["Pub/Subcorre con three pieces or information and high volume messages."],
        "alternativas": [
            {"letra": "A", "texto": "Configure applicat.cn for Google Project IWhen running.", "correcta": True},
            {"letra": "B", "texto": "X"},
        ],
        "explicacion": "HTTP 200¿Qué pasa?",
        "referencias": ["c01-clean-step"],
        "notas": "n",
    },
    {
        "tipo": "completa_comando",
        "id": "c01-bad-bash-cont",
        "titular": "Continuación bash rota",
        "lineas": [
            "gcloud run deploy app \\",
            "  --region us-central1",
            "  --____ . \\",
        ],
        "pista": "Falta barra intermedia y sobra al final.",
        "opciones": [
            {"letra": "A", "texto": "source"},
            {"letra": "B", "texto": "image"},
        ],
        "respuesta": "A",
        "por_que": "Porque sube la carpeta local.",
        "notas": "n",
    },
    {
        "tipo": "caza_error",
        "id": "c01-bad-vars-and-args",
        "titular": "Variables inconsistentes y espacios en flags",
        "archivo": "fix.sh",
        "lineas": [
            "gcloud projects add-iam-policy-binding $PROJECT_ID \\",
            "  --member=serviceAccount: $SA_EMAIL \\",
            "  --role=roles/run.invoker",
        ],
        "pista": "Usa el proyecto y el rol completo.",
        "error": {"desde": 1, "hasta": 3, "titulo": "Error", "detalle": "Falla en proyecto."},
        "arreglo": {
            "titulo": "Solución rota",
            "detalle": "Usa nombres consistentes.",
            "lineas": [
                "gcloud run services add-iam-policy-binding billing \\",
                "  --project=$ID --member=\"serviceAccount:$SA\" --role = $R",
            ],
        },
        "notas": "n",
    },
    {
        "tipo": "quiz",
        "id": "c01-bad-en-corto",
        "titular": "En corto con frecuencia contradictoria",
        "resumen": "Un script mensual de 30 minutos falla con HTTP 404 por superar el 15% de error.",
        "pregunta": ["A nightly 90 minutes batch job fails with a 504 timeout after 10% failure."],
        "alternativas": [
            {"letra": "A", "texto": "Cloud Storage bucketin the same project works here.", "correcta": True},
            {"letra": "B", "texto": "Use Cloud Run Jobs to run nightly batches safely."},
        ],
        "explicacion": "La ecomendación vigente es usar Cloud Run Jobs.",
        "referencias": ["c01-clean-step"],
        "notas": "n",
    },
    {
        "tipo": "maqueta",
        "id": "c01-bad-mockup-width",
        "titular": "Pestaña truncada en maqueta",
        "ventana": "Cloud Run > Service",
        "menu": ["Contenedor", "Variables y secretos demasiado largos", "Red…"],
        "paneles": [
            {"titulo": "Variables", "icono": "key", "detalle": "Texto breve."},
            {"titulo": "Red", "icono": "hub", "detalle": "Texto breve."},
        ],
        "notas": "n",
    },
]

with tempfile.TemporaryDirectory() as tmp:
    deck = fx.write_deck(tmp, bad_slides)
    orig_content = bd.CONTENT
    try:
        bd.CONTENT = Path(tmp)
        bank, assets = bd.load_bank()
        errors, warnings = ld.lint_deck(deck, bank, assets, check_quiz_split=False)
    finally:
        bd.CONTENT = orig_content

joined = "\n".join(errors)
joined_warn = "\n".join(warnings)
assert "Q364" in joined, joined
assert "Respuesta A" in joined, joined
assert any("c01-bad-anat-order" in e and "fuera de orden" in e for e in errors), joined
assert any("c01-bad-anat-text" in e and "copia el texto de opción 'A'" in e for e in errors), joined
assert any("c01-bad-anat-text" in e and "respuesta_texto no coincide" in e for e in errors), joined
assert "--source." in joined, joined
assert any("c01-bad-cli-prose" in e and "--source." in e for e in errors), joined
assert "y IP" in joined, joined
assert "By C" in joined, joined
assert "Drevisa" in joined, joined
assert "c01-no-existe" in joined, joined
assert any("c01-long-step" in w and "> 55" in w for w in warnings), joined_warn
assert any("c01-bad-gcloud" in e and "us-central-max-instances" in e for e in errors), joined
assert any("c01-bad-gcloud" in e and "-concurrency" in e for e in errors), joined
assert any("c01-bad-gcloud" in e and "$=SSA$" in e for e in errors), joined
assert any("c01-bad-gcloud" in e and "us-centrall" in e for e in errors), joined
assert any("c01-bad-gcloud" in e and "65" in e for e in errors), joined
assert any("c01-bad-gcloud" in w and "gcr.io" in w for w in warnings), joined_warn
assert any("c01-count-mismatch" in w and "cinco reglas" in w for w in warnings), joined_warn
assert any("c01-bad-ocr-quiz" in e and "applicat.cn" in e for e in errors), joined
assert any("c01-bad-ocr-quiz" in e and "Project IWhen" in e for e in errors), joined
assert any("c01-bad-ocr-quiz" in e and "three pieces or information" in e for e in errors), joined
assert any("c01-bad-ocr-quiz" in e and "high volume messages" in e for e in errors), joined
assert any("c01-bad-ocr-quiz" in e and "Pub/Subcorre" in e for e in errors), joined
assert any("c01-bad-ocr-quiz" in e and "200¿" in e for e in errors), joined
assert any("c01-bad-ocr-quiz" in e and "sin texto legible" in e for e in errors), joined
assert any("c01-bad-bash-cont" in e and "falta '\\'" in e for e in errors), joined
assert any("c01-bad-bash-cont" in e and "no debe terminar en '\\'" in e for e in errors), joined
assert any("c01-bad-vars-and-args" in e and "espacio indebido" in e for e in errors), joined
assert any("c01-bad-vars-and-args" in e and "no declaradas" in e and "'ID'" in e and "'SA'" in e and "'R'" in e for e in errors), joined
assert any("c01-bad-en-corto" in e and "contradice la frecuencia" in e for e in errors), joined
assert any("c01-bad-en-corto" in e and "cita 15%" in e for e in errors), joined
assert any("c01-bad-en-corto" in e and "cita HTTP ['404']" in e for e in errors), joined
assert any("c01-bad-en-corto" in e and "duración ['30'] min" in e for e in errors), joined
assert any("c01-bad-en-corto" in e and "bucketin" in e for e in errors), joined
assert any("c01-bad-en-corto" in e and "ecomendación" in e for e in errors), joined
assert any("c01-bad-mockup-width" in e and "menu[1]" in e for e in errors), joined
assert any("c01-bad-mockup-width" in e and "contiene truncamiento" in e for e in errors), joined

clean_slides = [
    {
        "tipo": "anatomia_pregunta",
        "id": "c01-clean-anat",
        "titular": "Anatomía válida",
        "fuente": "Estilo examen oficial",
        "enunciado": "What should you do?",
        "pistas": [{"frase": "alerts", "nota": "Pide escaneo."}],
        "opciones": [
            {"letra": "A", "texto": "Write a Cloud Run function to inspect Dockerfiles on each commit."},
            {"letra": "B", "texto": "Enable Container Analysis and push images to Artifact Registry."},
        ],
        "respuesta": "B",
        "por_que": "Container Analysis integrado con Artifact Registry escanea cada imagen subida.",
        "notas": "n",
    },
    {
        "tipo": "completa_comando",
        "id": "c01-clean-cli",
        "titular": "Qué bandera usa gcloud run deploy",
        "lineas": ["gcloud run deploy app ____ . --region=$REGION"],
        "pista": "Le entregas la carpeta.",
        "opciones": [
            {"letra": "A", "texto": "--image"},
            {"letra": "B", "texto": "--source"},
        ],
        "respuesta": "B",
        "por_que": "--source . sube tu código fuente a Cloud Build.",
        "notas": "n",
    },
    {
        "tipo": "concepto_visual",
        "id": "c01-clean-step",
        "titular": "Paso corto válido",
        "pasos": [
            {"titulo": "Por qué ocurre", "detalle": "Artifact Analysis vigila imágenes usadas en 30 días."}
        ],
        "hallazgo": "Vigila las imágenes usadas en los últimos 30 días.",
        "notas": "n",
    },
    {
        "tipo": "caza_error",
        "id": "c01-clean-vars",
        "titular": "Variables consistentes y bash válido",
        "archivo": "fix.sh",
        "lineas": [
            "gcloud projects add-iam-policy-binding $PROJECT_ID \\",
            "  --member=\"serviceAccount:$SA_EMAIL\" \\",
            "  --role=roles/run.invoker",
        ],
        "pista": "Acota al servicio.",
        "error": {"desde": 1, "hasta": 3, "titulo": "Proyecto", "detalle": "Hereda demasiado."},
        "arreglo": {
            "titulo": "Solución limpia",
            "detalle": "Usa las mismas variables.",
            "lineas": [
                "gcloud run services add-iam-policy-binding billing \\",
                "  --project=$PROJECT_ID --region=$REGION \\",
                "  --member=\"serviceAccount:$SA_EMAIL\" \\",
                "  --role=roles/run.invoker",
            ],
        },
        "notas": "n",
    },
    {
        "tipo": "maqueta",
        "id": "c01-clean-mockup",
        "titular": "Pestañas completas sin truncar",
        "ventana": "Cloud Run > Service",
        "menu": ["Contenedor", "Variables y secretos", "Seguridad"],
        "paneles": [
            {"titulo": "Variables", "icono": "key", "detalle": "Separadas."},
            {"titulo": "Seguridad", "icono": "verified_user", "detalle": "Sin default."},
        ],
        "notas": "n",
    },
]

with tempfile.TemporaryDirectory() as tmp:
    deck = fx.write_deck(tmp, clean_slides)
    orig_content = bd.CONTENT
    try:
        bd.CONTENT = Path(tmp)
        bank, assets = bd.load_bank()
        c_errors, c_warnings = ld.lint_deck(deck, bank, assets, check_quiz_split=False)
    finally:
        bd.CONTENT = orig_content

assert not c_errors, c_errors
assert not c_warnings, c_warnings
