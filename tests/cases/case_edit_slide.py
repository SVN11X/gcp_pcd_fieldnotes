"""Check that edit_slide.py updates a slide field by id with UTF-8 LF output and rejects bad inputs."""
import json
import os
import subprocess
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import deck_fixture as fx  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]
SCRIPT = ROOT / "scripts" / "edit_slide.py"


def run_edit(content_dir: Path, *args: str) -> subprocess.CompletedProcess[str]:
    env = {**os.environ, "PYTHONIOENCODING": "utf-8"}
    return subprocess.run(
        [sys.executable, str(SCRIPT), *args, "--content", str(content_dir)],
        capture_output=True,
        text=True,
        encoding="utf-8",
        env=env,
    )


with tempfile.TemporaryDirectory() as tmp:
    content = Path(tmp) / "content"
    content.mkdir()

    deck1 = fx.write_deck(content, [fx.card_slide("c01-idea", titular="Título viejo")], name="98-uno")
    block_path = deck1 / "01-b2.json"
    block_data = {
        "titulo": "Bloque externo",
        "icono": "school",
        "meta": "probar bloque",
        "laminas": [fx.card_slide("c01-ext", titular="Viejo externo")],
    }
    block_path.write_text(json.dumps(block_data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")
    ch_path = deck1 / "01.json"
    ch = json.loads(ch_path.read_text(encoding="utf-8"))
    ch["bloques"].append("01-b2.json")
    ch_path.write_text(json.dumps(ch, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")

    deck2 = fx.write_deck(content, [fx.card_slide("c01-dup", titular="En dos")], name="99-dos")
    ch2_path = deck2 / "01.json"
    ch2 = json.loads(ch2_path.read_text(encoding="utf-8"))
    ch2["bloques"][0]["laminas"].append(fx.card_slide("c01-idea", titular="Otra copia"))
    ch2_path.write_text(json.dumps(ch2, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")

    # 1. Edit top-level field in external block file and check UTF-8 + LF
    ok_ext = run_edit(content, "c01-ext", "titular", "Nuevo título con áéíóú")
    assert ok_ext.returncode == 0, ok_ext.stderr + ok_ext.stdout
    raw_ext = block_path.read_bytes()
    assert b"\r\n" not in raw_ext, "CRLF found after edit"
    updated_ext = json.loads(raw_ext.decode("utf-8"))
    assert updated_ext["laminas"][0]["titular"] == "Nuevo título con áéíóú", updated_ext

    # 2. Edit nested dotted/indexed field in chapter file (specifying --deck for ambiguous id)
    ok_nested = run_edit(content, "c01-idea", "tarjetas.0.detalle", "Detalle nuevo", "--deck", "98-uno")
    assert ok_nested.returncode == 0, ok_nested.stderr + ok_nested.stdout
    raw_ch = ch_path.read_bytes()
    assert b"\r\n" not in raw_ch, "CRLF found after edit"
    updated_ch = json.loads(raw_ch.decode("utf-8"))
    assert updated_ch["bloques"][0]["laminas"][0]["tarjetas"][0]["detalle"] == "Detalle nuevo", updated_ch

    # 3. Missing slide id -> exit 1, file untouched
    before_bytes = block_path.read_bytes()
    missing_id = run_edit(content, "c99-nope", "titular", "X")
    assert missing_id.returncode == 1 and "c99-nope" in missing_id.stderr, missing_id.stderr
    assert block_path.read_bytes() == before_bytes

    # 4. Missing field -> exit 1 listing existing keys, file untouched
    missing_field = run_edit(content, "c01-ext", "no_existe", "X")
    assert missing_field.returncode == 1 and "titular" in missing_field.stderr, missing_field.stderr
    assert block_path.read_bytes() == before_bytes

    # 4b. Out-of-range index -> exit 1, file untouched
    bad_idx = run_edit(content, "c01-ext", "tarjetas.9.detalle", "X")
    assert bad_idx.returncode == 1, bad_idx.stderr
    assert block_path.read_bytes() == before_bytes

    # 5. Non-string field without --json -> exit 1, file untouched; with --json -> exit 0
    bad_type = run_edit(content, "c01-ext", "tarjetas", "texto plano")
    assert bad_type.returncode == 1 and "--json" in bad_type.stderr, bad_type.stderr
    assert block_path.read_bytes() == before_bytes

    ok_json = run_edit(content, "c01-ext", "tarjetas", '[{"titulo": "C", "detalle": "D"}]', "--json")
    assert ok_json.returncode == 0, ok_json.stderr
    assert json.loads(block_path.read_text(encoding="utf-8"))["laminas"][0]["tarjetas"] == [{"titulo": "C", "detalle": "D"}]

    # 6. Ambiguous slide id across two decks without --deck -> exit 1 listing decks
    ambig = run_edit(content, "c01-idea", "titular", "Choque")
    assert ambig.returncode == 1 and "98-uno" in ambig.stderr and "99-dos" in ambig.stderr, ambig.stderr
