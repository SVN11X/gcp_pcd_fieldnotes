"""A problem with a character the Windows console code page lacks, such as an arrow, is printed without crashing the build."""
import os
import subprocess
import sys
from pathlib import Path

scripts = Path(__file__).resolve().parents[2] / "scripts"
code = (
    "import sys; sys.path.insert(0, sys.argv[1]); import build_decks as bd; bd.safe_console(); "
    "bd.print_problems(['[R4] lámina 1: v1 → v2'], 'x')"
)
env = {**os.environ, "PYTHONIOENCODING": "cp1252"}
run = subprocess.run([sys.executable, "-c", code, str(scripts)], env=env, capture_output=True)
assert run.returncode == 0, run.stderr.decode("utf-8", "replace")
assert b"ERROR" in run.stdout, run.stdout

print("print problems console checks OK")
