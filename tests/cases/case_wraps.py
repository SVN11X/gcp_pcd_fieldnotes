"""Check that find_wrapped_commands detects only command lines split across PDF lines."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts"))
import build_decks as bd  # noqa: E402

slides = [
    {
        "numero": 1,
        "id": "c01-ok",
        "archivo": "01.json",
        "lam": {
            "tipo": "terminal_paso",
            "pasos": [{"comando": ["gcloud run deploy vender \\", "  --region us-central1"], "titulo": "Desplegar", "detalle": "Ok"}],
        },
    },
    {
        "numero": 2,
        "id": "c02-hyphen",
        "archivo": "02.json",
        "lam": {
            "tipo": "terminal_paso",
            "pasos": [
                {
                    "comando": [
                        "gcloud functions deploy fn \\",
                        "  --vpc-connector projects/$PROJECT_ID/locations/$REGION/connectors/test-connector \\",
                        "  --no-allow-unauthenticated",
                    ],
                    "titulo": "Desplegar",
                    "detalle": "Con conector",
                }
            ],
        },
    },
    {
        "numero": 3,
        "id": "c02-space-3lines",
        "archivo": "02.json",
        "lam": {
            "tipo": "terminal_paso",
            "pasos": [
                {
                    "comando": [
                        'gcloud pubsub topics publish $TOPIC --message=\'{"id": 1234, "firstName": "Lucas", "Phone": "555-555-5555"}\''
                    ],
                    "titulo": "Publicar",
                    "detalle": "Mensaje",
                }
            ],
        },
    },
    {
        "numero": 4,
        "id": "c02-complete",
        "archivo": "02.json",
        "lam": {
            "tipo": "completa_comando",
            "lineas": [
                "gcloud functions deploy fn \\",
                "  --____=$TOPIC \\",
                "  --vpc-connector projects/$PROJECT_ID/locations/$REGION/connectors/very-long-connector-name",
            ],
            "opciones": [{"letra": "A", "texto": "trigger-topic"}],
            "respuesta": "A",
        },
    },
    {
        "numero": 5,
        "id": "c01-visual-term",
        "archivo": "01.json",
        "lam": {
            "tipo": "concepto_visual",
            "visual": {"titulo": "Cloud Shell", "terminal": ["gcloud functions describe very-long-function-name --region us-central1"]},
        },
    },
]

pdf_pages = [
    "$ gcloud run deploy vender \\\n--region us-central1\n1 Desplegar\nOk\n",
    "Antes de la linea\n$ gcloud functions deploy fn \\\n--vpc-connector projects/$PROJECT_ID/locations/$REGION/connectors/test-\nconnector \\\n--no-allow-unauthenticated\nDespues de la linea\n",
    "Encabezado\n$ gcloud pubsub topics publish $TOPIC --message='{\"id\": 1234,\n\"firstName\": \"Lucas\", \"Phone\": \"555-555-\n5555\"}'\nPie\n",
    "$ gcloud functions deploy fn \\\n--trigger-topic=$TOPIC \\\n--vpc-connector projects/$PROJECT_ID/locations/$REGION/connectors/very-long-\nconnector-name\nA trigger-topic\n",
    "Cloud Shell\n$ gcloud functions describe very-long-function-name --region\nus-central1\n",
]

wraps = bd.find_wrapped_commands(slides, pdf_pages)
by_id = {w["id"]: w for w in wraps}

assert "c01-ok" not in by_id, wraps
assert by_id["c02-hyphen"]["pdf"] == [
    "--vpc-connector projects/$PROJECT_ID/locations/$REGION/connectors/test-",
    "connector \\",
], by_id["c02-hyphen"]
assert by_id["c02-space-3lines"]["pdf"] == [
    "$ gcloud pubsub topics publish $TOPIC --message='{\"id\": 1234,",
    '"firstName": "Lucas", "Phone": "555-555-',
    "5555\"}'",
], by_id["c02-space-3lines"]
assert by_id["c02-complete"]["pdf"] == [
    "--vpc-connector projects/$PROJECT_ID/locations/$REGION/connectors/very-long-",
    "connector-name",
], by_id["c02-complete"]
assert by_id["c01-visual-term"]["pdf"] == [
    "$ gcloud functions describe very-long-function-name --region",
    "us-central1",
], by_id["c01-visual-term"]
assert len(wraps) == 4, wraps
