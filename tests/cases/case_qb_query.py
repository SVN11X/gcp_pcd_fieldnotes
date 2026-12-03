"""Check that qb_query.py streams questions by id, search, format and limit without reading preguntas.json."""
import json
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SCRIPT = ROOT / "scripts" / "qb_query.py"

rows = [
    {
        "number": 15,
        "question": {"text": "Cloud Build needs a custom build tool.", "html": ""},
        "choices": [
            {"letter": "A", "text": "Download binary every build."},
            {"letter": "B", "text": "Build a custom cloud builder image."},
        ],
        "answer": {"choices": ["B"], "attribution": "ExamBase"},
        "explanation": {"text": "Custom builders stay versioned."},
    },
    {
        "number": 348,
        "question": {"text": "Artifact Analysis metadata over 30 days is stale.", "html": ""},
        "choices": [
            {"letter": "B", "text": "Check buckets."},
            {"letter": "C", "text": "Push or pull from Artifact Registry."},
        ],
        "answer": {"choices": ["B"], "attribution": "ExamBase"},
        "explanation": {"text": ""},
    },
    {
        "number": 364,
        "question": {"text": "Cloud Run custom domain for a global portal.", "html": ""},
        "choices": [
            {"letter": "C", "text": "Global external Application Load Balancer."},
            {"letter": "D", "text": "Direct CNAME."},
        ],
        "answer": {"choices": ["C"], "attribution": "ExamBase"},
        "explanation": {"text": "Use LB + DNS."},
    },
]

with tempfile.TemporaryDirectory() as tmp:
    bank = Path(tmp) / "preguntas.jsonl"
    bank.write_text("\n".join(json.dumps(r) for r in rows) + "\n", encoding="utf-8", newline="\n")

    by_id = subprocess.run(
        [sys.executable, str(SCRIPT), "--bank", str(bank), "--ids", "Q15,348"],
        capture_output=True, text=True, encoding="utf-8",
    )
    assert by_id.returncode == 0, by_id.stderr
    assert "Q15 [bank: B]" in by_id.stdout
    assert "Q348 [bank: B]" in by_id.stdout
    assert "Q364" not in by_id.stdout

    by_search = subprocess.run(
        [sys.executable, str(SCRIPT), "--bank", str(bank), "--search", "cloud", "--format", "json", "--limit", "1"],
        capture_output=True, text=True, encoding="utf-8",
    )
    assert by_search.returncode == 0, by_search.stderr
    parsed = json.loads(by_search.stdout)
    assert len(parsed) == 1 and parsed[0]["number"] == 15

    verbatim = subprocess.run(
        [sys.executable, str(SCRIPT), "--bank", str(bank), "--ids", "15", "--format", "verbatim"],
        capture_output=True, text=True, encoding="utf-8",
    )
    assert verbatim.returncode == 0, verbatim.stderr
    assert "Custom builders stay versioned." in verbatim.stdout
