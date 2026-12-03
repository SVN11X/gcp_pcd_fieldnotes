"""Check that --changed renders only slides modified since a git ref and passes sheet options to preview_deck.py."""
import json
import os
import subprocess
import sys
import tempfile
from pathlib import Path

from pptx import Presentation

sys.path.insert(0, str(Path(__file__).resolve().parent))
import deck_fixture as fx  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]


def git(repo: Path, *args: str) -> str:
    env = {
        **os.environ,
        "GIT_AUTHOR_NAME": "t",
        "GIT_AUTHOR_EMAIL": "t@example.com",
        "GIT_COMMITTER_NAME": "t",
        "GIT_COMMITTER_EMAIL": "t@example.com",
    }
    return subprocess.run(
        ["git", "-C", str(repo), *args],
        capture_output=True,
        text=True,
        encoding="utf-8",
        env=env,
        check=True,
    ).stdout.strip()


def run_repo_build(repo: Path, *args: str) -> subprocess.CompletedProcess[str]:
    code = (
        "import sys; sys.path.insert(0, %r); import build_decks as bd; from pathlib import Path; "
        "bd.ROOT = Path(%r); bd.CONTENT = Path(%r); sys.argv = ['build_decks.py'] + %r; raise SystemExit(bd.main())"
        % (str(ROOT / "scripts"), str(repo), str(repo / "content"), list(args))
    )
    env = {**os.environ, "GCP_PPTX_TEMPLATE": str(fx.TEMPLATE), "PYTHONIOENCODING": "utf-8"}
    return subprocess.run([sys.executable, "-c", code], capture_output=True, text=True, encoding="utf-8", env=env)


with tempfile.TemporaryDirectory() as tmp:
    repo = Path(tmp) / "repo"
    (repo / "content").mkdir(parents=True)
    git(repo, "init", "-q")
    slides = [fx.card_slide(f"s{i}", titular=f"Titular {i}") for i in (1, 2, 3)]
    deck_dir = fx.write_deck(repo / "content", slides, name="99-test")
    git(repo, "add", ".")
    git(repo, "commit", "-q", "-m", "initial deck")

    # Modify s2 in working tree
    ch_path = deck_dir / "01.json"
    ch = json.loads(ch_path.read_text(encoding="utf-8"))
    ch["bloques"][0]["laminas"][1]["titular"] = "Titular 2 editado"
    ch_path.write_text(json.dumps(ch, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")

    assert fx.bd.changed_slide_ids(repo, deck_dir, "HEAD") == ["s2"]

    out_pptx = Path(tmp) / "out" / "changed.pptx"
    run = run_repo_build(repo, "--deck", "99-test", "--changed", "--out", str(out_pptx), "--no-png")
    assert run.returncode == 0, run.stdout + run.stderr
    prs = Presentation(str(out_pptx))
    assert len(prs.slides) == 4, len(prs.slides)
    texts = [" ".join(sh.text_frame.text for sh in s.shapes if sh.has_text_frame) for s in prs.slides]
    assert "Titular 2 editado" in texts[3], texts
    assert not any("Titular 1" in t or "Titular 3" in t for t in texts), texts

    # Commit the change -> HEAD has 0 changes, HEAD~1 has s2
    git(repo, "commit", "-q", "-am", "edit s2")
    none_run = run_repo_build(repo, "--deck", "99-test", "--changed", "--no-png")
    assert none_run.returncode == 0 and "--since" in none_run.stdout, none_run.stdout

    since_run = run_repo_build(repo, "--deck", "99-test", "--changed", "--since", "HEAD~1", "--out", str(out_pptx), "--no-png")
    assert since_run.returncode == 0 and "s2" in since_run.stdout, since_run.stdout + since_run.stderr

    # Verify export_png forwards --slides, --per-sheet and --cols to preview_deck.py
    stub = Path(tmp) / "stub-template"
    (stub / "scripts").mkdir(parents=True)
    log_file = Path(tmp) / "argv.json"
    (stub / "scripts" / "preview_deck.py").write_text(
        "import json, sys; from pathlib import Path; "
        f"Path({str(log_file)!r}).write_text(json.dumps(sys.argv[1:]), encoding='utf-8')\n",
        encoding="utf-8",
        newline="\n",
    )
    png_out = fx.bd.export_png(stub, out_pptx, slides=[4], per_sheet=1, cols=1)
    assert png_out == out_pptx.with_name("changed-png"), png_out
    recorded = json.loads(log_file.read_text(encoding="utf-8"))
    assert "--slides" in recorded and recorded[recorded.index("--slides") + 1] == "4", recorded
    assert "--per-sheet" in recorded and recorded[recorded.index("--per-sheet") + 1] == "1", recorded
    assert "--cols" in recorded and recorded[recorded.index("--cols") + 1] == "1", recorded
