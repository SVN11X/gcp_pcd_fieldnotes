#!/usr/bin/env python3
"""Static content quality linter for slide JSON sources before PPTX compilation.

Usage:
    python scripts/lint_deck.py --deck 04-containers
    python scripts/lint_deck.py                         # checks every deck in content/

Checks:
    1. Internal question-bank refs (Q123) leaked into visible text -> ERROR
    2. Quiz and question-anatomy answer letter consistency       -> ERROR
    3. Quiz split-slide format consistency per chapter          -> WARNING
    4. Broken CLI syntax (e.g. '--source.', missing build ctx)  -> ERROR
    5. Recurring Spanish typos (y IP, By C, Drevisa, double sp) -> ERROR
    6. Safe text character budgets per layout slot              -> WARNING
    7. Cross-references ({lamina:...}, referencias, lámina NN)  -> ERROR / WARNING
    8. Title count coherence & stray numbers                    -> ERROR / WARNING
    9. CLI flags, regions, bash '\' continuations & var match   -> ERROR
   10. OCR/ES/EN typos, 'En corto' semantics & width budgets    -> ERROR / WARNING

Exit codes: 0 no errors (warnings allowed), 1 at least one error.
"""

from __future__ import annotations

import argparse
import re
import sys
from difflib import SequenceMatcher
from pathlib import Path
from typing import Any

SCRIPTS_DIR = Path(__file__).resolve().parent
if str(SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_DIR))

import build_decks as bd  # noqa: E402

LEAKED_Q_RE = re.compile(r"\bQ\d{2,4}\b")
ATTACHED_DOT_CLI_RE = re.compile(r"(?:^|\s)(--[a-z0-9-]+\.)(?=\s|$|[\"'])")
ATTACHED_DOT_PROSE_RE = re.compile(r"(?:^|\s)(--[a-z0-9-]+\.)\s+[a-záéíóúüñ]")
ATTACHED_DOT_PATH_FLAG_RE = re.compile(r"(?:^|\s)(--source\.)(?=\s|$|[\"'),;:])")
EXPLICIT_RESP_RE = re.compile(r"\bRespuesta\s+([A-E])\b", re.IGNORECASE)
Y_BEFORE_I_RE = re.compile(r"\by\s+(I(?:[Pp]\b|[A-Za-zÁÉÍÓÚÜÑáéíóúüñ]{2,})|i[A-Za-zÁÉÍÓÚÜÑáéíóúüñ]*)")
STICKY_PAIR_RE = re.compile(r"\b([A-D])y\s+([A-D])\b")
STICKY_OPT_VERB_RE = re.compile(
    r"\b([A-D])(revisa|recompila|descarga|escanea|copia|crea|usa|corre|apunta|falla|mantiene|prueba|corta|opera|envía|agrega|sube|empeora|procesa|reinicia|ignora|invalida|cambia|mira|ejecuta)\b"
)
VALID_SPANISH_A_WORDS = {"Aprueba", "Acorta", "Amira", "Acrea"}
DOUBLE_SPACE_RE = re.compile(r"\S  +\S")
ROMAN_II_PLUS = {"II", "III", "IV", "IX"}

CODE_TYPES = {"codigo_paso", "caza_error", "terminal_paso", "completa_comando"}

GCLOUD_KNOWN_FLAGS = (
    "max-instances|min-instances|concurrency|region|service-account|member|role|"
    "network|subnet|no-traffic|tag|allow-unauthenticated|no-allow-unauthenticated|"
    "update-env-vars|update-secrets|vpc-connector|push-endpoint|push-auth-service-account"
)
GLUED_FLAG_RE = re.compile(
    rf"(?:^|\s)([^\s=\"'(\[]*[a-z0-9]--(?:{GCLOUD_KNOWN_FLAGS})|"
    rf"(?:us|europe|asia|australia|northamerica|southamerica)-[a-z0-9]+-(?:{GCLOUD_KNOWN_FLAGS}))\b"
)
SINGLE_DASH_FLAG_RE = re.compile(rf"(?:^|\s)(-(?:{GCLOUD_KNOWN_FLAGS}))\b")
BROKEN_VAR_RE = re.compile(r"\$=[A-Za-z_][A-Za-z0-9_]*\$")
BAD_REGION_RE = re.compile(
    r"\b((?:us|europe|asia|australia|northamerica|southamerica)-(?:central|east|west|north|south|northeast|northwest|southeast|southwest)l)\b"
)
SPANISH_NUMBERS = {"dos": 2, "tres": 3, "cuatro": 4, "cinco": 5, "seis": 6, "siete": 7}
TITLE_COUNT_RE = re.compile(
    r"\b(dos|tres|cuatro|cinco|seis|siete|[2-7])\s+"
    r"(reglas|pasos|l[ií]mites|banderas|palancas|claves|ideas|estados|confusiones|frases|pilares|capas|niveles|respuestas|criterios|preguntas|formatos|fallos|piezas|grupos|etapas|t[eé]cnicas)\b",
    re.IGNORECASE,
)
AGENT_LAYER_LABELS = {
    "entrada": "entrada",
    "razonamiento": "razonamiento",
    "herramienta": "herramienta",
    "gobernanza": "gobernanza",
    "operacion": "operación",
}
ITEM_LIST_KEY = {
    "tabla": "filas",
    "concepto_visual": "pasos",
    "ordena_pasos": "pasos",
    "terminal_paso": "pasos",
    "pilares": "columnas",
    "tarjetas": "tarjetas",
    "mito_realidad": "frases",
    "ciclo_contenedor": "estados",
    "cascada_iam": "niveles",
    "capas": "capas",
    "repaso": "preguntas",
    "antes_despues": "criterios",
    "anatomia_pregunta": "pistas",
    "laboratorio_prompt": "escenarios",
    "selector_modelo": "modelos",
    "anatomia_agente": "piezas",
}

# Tables of the decks that CI lints strictly (01-foundations, 05-cloud-run, 06-gemini), written before the owner
# banned text tables. Convert each one to a visual and remove its id. Older decks are linted with --warn-only in CI.
TABLE_DEBT = frozenset({
    "01-foundations:c03-bigquery-jobs", "01-foundations:c03-bigtable-rowkey", "01-foundations:c03-decision-other",
    "01-foundations:c03-decision-structured", "01-foundations:c03-gcs-classes", "01-foundations:c03-spanner-keys",
    "01-foundations:c04-api-keys", "01-foundations:c04-choose-method", "01-foundations:c04-iam-roles",
    "01-foundations:c04-identity-platform", "01-foundations:c04-role-examples", "01-foundations:c04-secret-delivery",
    "01-foundations:c04-workforce-federation", "01-foundations:c05-genai-uses", "01-foundations:c05-lab-endpoints",
    "01-foundations:c05-ml-apis-table", "01-foundations:c06-ci-cd-compared", "01-foundations:c06-release-strategies",
    "01-foundations:c06-tags-digests", "01-foundations:c07-app-engine", "01-foundations:c07-decision-table",
    "01-foundations:c07-persistent-disks", "01-foundations:c08-alerting", "01-foundations:c08-log-buckets",
    "01-foundations:c08-ops-agent", "01-foundations:c08-which-tool",
    "05-cloud-run:c01-iam-invoker-gate", "05-cloud-run:c01-scaling-knobs", "05-cloud-run:c02-effective-policy",
    "05-cloud-run:c02-secret-mount-vs-env", "05-cloud-run:c03-pubsub-push-vs-pull", "05-cloud-run:c03-runtime-contract",
    "05-cloud-run:c04-exam-traps",
    "06-gemini:c01-model-garden-families", "06-gemini:c02-all-sdk-languages", "06-gemini:c02-endpoints-and-regions",
    "06-gemini:c02-iam-roles-matrix", "06-gemini:c03-when-to-use-matrix", "06-gemini:c04-cheat-sheet-table",
})

OCR_TYPO_PATTERNS = [
    (re.compile(r"\b[A-Za-z]+\.cn\b"), "posible typo OCR '.cn'"),
    (re.compile(r"\bProject\s+I[A-Z][a-z]+\b"), "posible typo OCR en Project ID"),
    (re.compile(r"\bthree pieces or information\b", re.IGNORECASE), "typo OCR 'three pieces or information'"),
    (re.compile(r"\bhigh volume messages\b", re.IGNORECASE), "falta 'of' en 'high volume messages'"),
    (re.compile(r"\bPub/Sub[a-záéíóúüñ]{2,}\b"), "palabra pegada a 'Pub/Sub'"),
    (re.compile(r"(?:HTTP\s+\d{3}|\b\d+)¿"), "falta espacio o punto antes de '¿'"),
]
LEGACY_REF_RE = re.compile(r"\b(?:gcr\.io|vpc-connector|key\.json)\b", re.IGNORECASE)
LEGACY_ALLOW_RE = re.compile(
    r"\b(?:legado|heredad[oa]s?|evitar|evita|solo did[aá]ctica|desaconsej\w*|obsolet\w*|no usar|sin llaves|antigu[oa]s?)\b",
    re.IGNORECASE,
)
STRAY_TITLE_NUM_RE = re.compile(
    r"\b(?:y|e|o|de|en|para|con|sobre|entre)\s+(\d{2,3})\s+"
    r"(?!minutos\b|min\b|segundos\b|horas\b|d[ií]as\b|ms\b|bits\b|gb\b|mb\b|mib\b|gib\b|vcpu\b|"
    r"conexiones\b|instancias\b|tareas\b|veces\b|pasos\b|reglas\b|zonas\b|regiones\b|"
    r"a[ñn]os\b|meses\b|pesos\b|d[oó]lares\b|peticiones\b|mensajes\b|clientes\b|nodos\b|puertos\b|servicios\b)"
    r"[a-záéíóúüñ]{3,}\b",
    re.IGNORECASE,
)

# Check 12: Multiline bash/shell syntax
SHELL_CMD_START_RE = re.compile(
    r"^\s*(?:gcloud|docker|curl|kubectl|bq|gsutil|export|chmod|pip\d*|python\d*|npm|terraform|git)\b"
)
SHELL_FLAG_LINE_RE = re.compile(r"^\s+--?[a-z0-9-]+")
SHELL_ASSIGN_RE = re.compile(r"(?:^|\s|export\s+)([A-Za-z_][A-Za-z0-9_]*)=")
SHELL_VAR_REF_RE = re.compile(r"\$\{?([A-Za-z_][A-Za-z0-9_]*)\}?")
SHELL_ARG_SPACE_RE = re.compile(r"(?:\b(?:serviceAccount|user|group|domain):\s+\S|(?:^|\s)(--[a-z0-9-]+(?:\s+=\s*|=\s+)))")
SHELL_EXTS = (".sh", ".bash", ".zsh")
STANDARD_GCP_VARS = {
    "REGION", "ZONE", "PORT", "K_SERVICE", "K_REVISION",
    "CLOUD_RUN_TASK_INDEX", "CLOUD_RUN_TASK_COUNT", "GOOGLE_CLOUD_PROJECT",
    "GOOGLE_CLOUD_LOCATION", "GOOGLE_GENAI_USE_VERTEXAI",
    "GEMINI_API_KEY", "SERVICE_NAME", "IMAGE_URI", "AR_REPO",
}

# Check 14: Stuck ES/EN words, headless Spanish words, missing space before '¿/¡'
STUCK_EN_PREP_RE = re.compile(
    r"\b(?:bucket|service|project|cluster|container|function|secret|network|subnet|"
    r"endpoint|database|instance|revision|topic|subscription|message|trigger|storage)"
    r"(?:in|on|at|to|of|by|for|with|and|the|from|into)\b"
)
SPACE_BEFORE_OPEN_PUNCT_RE = re.compile(r"[A-Za-zÁÉÍÓÚÜÑáéíóúüñ0-9][¿¡]")
HEADLESS_SPANISH_RE = re.compile(
    r"\b(?:ecomendaci[oó]n|xplicaci[oó]n|onfiguraci[oó]n|utenticaci[oó]n|nformaci[oó]n|"
    r"plicaci[oó]n|nstancias?|ontenedor(?:es)?|ervicios?|royectos?|ecretos?|"
    r"evisiones|evisi[oó]n|ermisos?|omandos?|ariables?|egiones|egi[oó]n|"
    r"espuestas?|reguntas?|oluciones|oluci[oó]n|jecuciones|jecuci[oó]n)\b",
    re.IGNORECASE,
)
REPEATED_PROSE_WORD_RE = re.compile(
    r"\b(de|la|el|los|las|en|que|con|por|para|un|una|the|to|of|and|in|is|for|with|on)\s+\1\b",
    re.IGNORECASE,
)

# Check 15: Semantic alignment between 'En corto' (ES) and exam stem (EN)
FREQ_PATTERNS = {
    "nightly": (re.compile(r"\bnightly\b", re.I), re.compile(r"\b(?:nocturn[oa]s?|cada\s+noche|por\s+la\s+noche)\b", re.I)),
    "daily": (re.compile(r"\b(?:daily|every\s+day)\b", re.I), re.compile(r"\b(?:diari[oa]s?|cada\s+d[ií]a|todos\s+los\s+d[ií]as|al\s+d[ií]a)\b", re.I)),
    "weekly": (re.compile(r"\b(?:weekly|every\s+week)\b", re.I), re.compile(r"\b(?:semanal(?:es|mente)?|cada\s+semana|por\s+semana)\b", re.I)),
    "monthly": (re.compile(r"\b(?:monthly|every\s+month)\b", re.I), re.compile(r"\b(?:mensual(?:es|mente)?|cada\s+mes|al\s+mes|por\s+mes)\b", re.I)),
    "hourly": (re.compile(r"\b(?:hourly|every\s+hour)\b", re.I), re.compile(r"\b(?:cada\s+hora|por\s+hora)\b", re.I)),
    "yearly": (re.compile(r"\b(?:yearly|annually|annual|every\s+year)\b", re.I), re.compile(r"\b(?:anual(?:es|mente)?|cada\s+a[ñn]o|al\s+a[ñn]o)\b", re.I)),
}
PCT_RE = re.compile(r"\b(\d+(?:[.,]\d+)?)\s*%")
HTTP_STATUS_RE = re.compile(r"\b(?:HTTP\s+)?([45]\d{2})\b")
DURATION_RE = re.compile(
    r"\b(\d+(?:[.,]\d+)?)\s*(minutos?|minutes?|min|horas?|hours?|h|segundos?|seconds?|seg|s|d[ií]as?|days?)\b",
    re.IGNORECASE,
)
LITERAL_ELLIPSIS_RE = re.compile(r"…|\.\.\.")
PART_FROM_URI_RE = re.compile(r"Part\.from_uri\(\s*([^)]*)\)", re.DOTALL)
PARALLEL_PREFIX_RE = re.compile(r"^(?:Google|Socios|Abiertos)\s*:", re.IGNORECASE)
SPANISH_STOPWORDS = {
    "para", "como", "entre", "sobre", "desde", "hasta", "cada", "todo", "toda", "todos",
    "todas", "este", "esta", "estos", "estas", "solo", "cuando", "donde", "antes", "luego",
    "pero", "porque", "aunque", "tiene", "tienen", "hacer", "puede", "pueden", "paso",
    "pasos", "detalle", "titulo", "ejemplo", "color", "icono",
}
CONTENT_WORD_RE = re.compile(r"[a-záéíóúüñ]{4,}")
REVERSE_QUIZ_TERMS = (
    "Provisioned Throughput",
    "Model Armor",
    "Structured Outputs",
    "Context Caching",
    "Function Calling",
    "Agent Registry",
    "Agent Identity",
    "Agent Gateway",
    "Model Garden",
    "Express Mode",
    "Part.from_uri",
    "streamGenerateContent",
)


def _norm_durations(text: str) -> dict[str, set[str]]:
    out: dict[str, set[str]] = {}
    for val, raw_unit in DURATION_RE.findall(text):
        u = raw_unit.lower()
        unit = "min" if u.startswith("min") else "h" if u.startswith("h") else "s" if u.startswith("s") else "d"
        out.setdefault(unit, set()).add(val.replace(",", "."))
    return out


def _shell_blocks(lam: dict[str, Any]) -> list[tuple[str, list[str]]]:
    """Return (label, lines) pairs for shell/bash command blocks on this slide."""
    blocks: list[tuple[str, list[str]]] = []
    tipo = lam.get("tipo")
    archivo = str(lam.get("archivo") or lam.get("titulo") or "")

    def looks_shell(lines: list[str]) -> bool:
        return archivo.lower().endswith(SHELL_EXTS) or "cloud shell" in archivo.lower() or any(
            SHELL_CMD_START_RE.match(ln) for ln in lines
        )

    if tipo == "completa_comando":
        lines = [str(x) for x in lam.get("lineas") or []]
        ans = next((str(o.get("texto") or "") for o in lam.get("opciones") or [] if o.get("letra") == lam.get("respuesta")), "")
        filled = [ln.replace("____", ans) for ln in lines]
        if looks_shell(filled):
            blocks.append(("lineas", filled))
    elif tipo == "terminal_paso":
        for i, p in enumerate(lam.get("pasos") or []):
            if not isinstance(p, dict):
                continue
            cmd = p.get("comando")
            lines = [str(x) for x in cmd] if isinstance(cmd, list) else ([str(cmd)] if isinstance(cmd, str) else [])
            if lines:
                blocks.append((f"pasos[{i}].comando", lines))
    elif tipo in ("caza_error", "codigo_paso"):
        main_lines = [str(x) for x in lam.get("lineas") or []]
        if main_lines and looks_shell(main_lines):
            blocks.append(("lineas", main_lines))
        arr = lam.get("arreglo")
        if isinstance(arr, dict):
            fix_lines = [str(x) for x in arr.get("lineas") or []]
            if fix_lines and (looks_shell(fix_lines) or looks_shell(main_lines)):
                blocks.append(("arreglo.lineas", fix_lines))
    if isinstance(lam.get("visual"), dict):
        term = lam["visual"].get("terminal")
        t_lines = [str(x) for x in term] if isinstance(term, list) else (term.splitlines() if isinstance(term, str) else [])
        if t_lines:
            blocks.append(("visual.terminal", t_lines))
    return blocks


def _check_shell_block(where: str, label: str, lines: list[str], errors: list[str]) -> None:
    """Validate multiline backslash continuations and space-free CLI option arguments."""
    in_cmd = False
    for i, raw in enumerate(lines):
        s = raw.rstrip()
        stripped = s.lstrip()
        if not stripped or stripped.startswith("#"):
            in_cmd = False
            continue
        for m in SHELL_ARG_SPACE_RE.finditer(s):
            errors.append(f"{where} ({label}): espacio indebido en argumento CLI '{m.group(0).strip()}'")
        nxt = lines[i + 1].rstrip() if i + 1 < len(lines) else None
        nxt_s = nxt.lstrip() if nxt is not None else ""
        nxt_is_comment_or_end = nxt is None or not nxt_s or nxt_s.startswith("#")
        nxt_is_indented = nxt is not None and len(nxt) > len(nxt_s)
        nxt_is_new_top_cmd = bool(
            nxt is not None
            and not nxt_is_indented
            and (SHELL_CMD_START_RE.match(nxt_s) or SHELL_ASSIGN_RE.match(nxt_s))
        )
        if SHELL_CMD_START_RE.match(s) or in_cmd or SHELL_FLAG_LINE_RE.match(s):
            if s.endswith("\\"):
                if nxt_is_comment_or_end or nxt_is_new_top_cmd:
                    errors.append(f"{where} ({label}): la última línea de comando '{stripped}' no debe terminar en '\\'")
                    in_cmd = False
                else:
                    in_cmd = True
            else:
                if not nxt_is_comment_or_end and not s.endswith(("|", "&&", "||", ";")):
                    is_cont_flag = bool(SHELL_FLAG_LINE_RE.match(nxt))
                    is_cont_arg = nxt_is_indented and not SHELL_CMD_START_RE.match(nxt_s) and not SHELL_ASSIGN_RE.match(nxt_s)
                    if is_cont_flag or (in_cmd and is_cont_arg) or (SHELL_CMD_START_RE.match(s) and is_cont_arg):
                        errors.append(f"{where} ({label}): falta '\\' al final de '{stripped}' antes de '{nxt_s}'")
                in_cmd = False

    # Validate logical curl POST commands include Content-Type: application/json
    logical_cmds: list[str] = []
    cur = ""
    for raw in lines:
        s = raw.strip()
        if not s or s.startswith("#"):
            if cur:
                logical_cmds.append(cur)
                cur = ""
            continue
        if s.endswith("\\"):
            cur = f"{cur} {s[:-1].strip()}".strip()
        else:
            logical_cmds.append(f"{cur} {s}".strip())
            cur = ""
    if cur:
        logical_cmds.append(cur)
    for cmd in logical_cmds:
        if (
            cmd.startswith("curl ")
            and "-X POST" in cmd
            and (" -d " in cmd or " --data" in cmd)
            and any(tok in cmd for tok in ("contents", "aiplatform", "generateContent"))
        ):
            if "content-type: application/json" not in cmd.lower():
                errors.append(f"{where} ({label}): comando curl POST con payload JSON omite '-H \"Content-Type: application/json\"'")


def _clean_label(raw: str) -> str:
    return re.sub(r"\[\[|\]\]|\{\{|\}\}", "", raw or "")


def _non_code_visible_strings(lam: dict[str, Any]) -> list[str]:
    """Return visible strings excluding HIDDEN_KEYS, verbatim exam stems/choices and code snippets."""
    skip = set(bd.HIDDEN_KEYS)
    if lam.get("tipo") == "quiz":
        skip |= {"pregunta", "alternativas"}
    elif lam.get("tipo") == "anatomia_pregunta":
        skip |= {"enunciado", "opciones", "frase"}
    if lam.get("tipo") in CODE_TYPES:
        skip |= {"lineas", "comando", "salida"}

    out: list[str] = []

    def walk(key_name: str, val: Any) -> None:
        if key_name in skip:
            return
        if isinstance(val, str):
            out.append(_clean_label(val))
        elif isinstance(val, list):
            for item in val:
                walk(key_name, item)
        elif isinstance(val, dict):
            for k, v in val.items():
                walk(k, v)

    for k, v in lam.items():
        if k == "arreglo" and isinstance(v, dict):
            for ak, av in v.items():
                if ak != "lineas":
                    walk(ak, av)
            continue
        walk(k, v)
    return out


def _slide_where(deck: str, origin: dict[str, str], lam: dict[str, Any], num: int | None = None) -> str:
    sid = lam.get("id") or "-"
    prefix = f"{deck} #{num}" if num is not None else deck
    return f"{prefix} | {origin.get('archivo', '-')} | {sid}"


def lint_deck(deck_dir: Path, bank: dict[int, dict[str, Any]], assets: dict[str, Any], check_quiz_split: bool = True) -> tuple[list[str], list[str]]:
    """Run static quality checks on one deck directory. Returns (errors, warnings)."""
    origins: list[dict[str, str]] = []
    spec, quiz_index, build_errors = bd.assemble(deck_dir, bank, assets, origins=origins)
    errors: list[str] = list(build_errors)
    warnings: list[str] = []

    gl = None
    slides: list[dict[str, Any]] = []
    if check_quiz_split:
        try:
            gl = bd.load_renderer()
            slides = bd.numbered_slides(spec, origins, gl)
        except SystemExit:
            gl = None

    by_indice: dict[int, int] = {}
    for s in slides:
        by_indice.setdefault(s["indice"], s["numero"])

    all_ids = {lam["id"] for lam in spec["laminas"] if lam.get("id")}
    other_ids_cache: dict[str, set[str] | None] = {}

    def external_ids(target_deck: str) -> set[str] | None:
        if target_deck not in other_ids_cache:
            target_dir = bd.CONTENT / target_deck
            other_ids_cache[target_deck] = bd.deck_slide_ids(target_dir) if (target_dir / "deck.json").exists() else None
        return other_ids_cache[target_deck]

    # Chapter quiz format consistency check and no-spoiler check
    if gl is not None:
        chapter_parts: dict[str, list[tuple[int, str, str]]] = {}
        for s in slides:
            if s["tipo"].startswith("quiz"):
                chapter_parts.setdefault(s["archivo"], []).append((s["numero"], s["tipo"], s.get("_part", "")))
        for archivo, items in chapter_parts.items():
            full_nums = [n for n, tp, pt in items if pt == "full" or (pt == "" and tp == "quiz")]
            split_nums = [n for n, tp, pt in items if pt == "question" or tp == "quiz (question)"]
            if full_nums:
                errors.append(
                    f"{deck_dir.name} ({archivo}): quizzes {full_nums} muestran pregunta y explicación en una sola lámina (spoiler)"
                )
            if full_nums and split_nums:
                warnings.append(
                    f"{deck_dir.name} ({archivo}): mezcla quizzes en 1 lámina ({full_nums}) y en 2-3 láminas ({split_nums}) según extensión del enunciado"
                )

    # Check chapter titles in deck.json for anomalous stray numbers
    for ch in spec.get("capitulos") or []:
        ch_title = _clean_label(str(ch.get("titulo") or ""))
        for m in STRAY_TITLE_NUM_RE.finditer(ch_title):
            errors.append(f"{deck_dir.name}/deck.json: número suelto anómalo '{m.group(1)}' en título de capítulo '{ch_title}'")

    id_index = {lam["id"]: i for i, lam in enumerate(spec["laminas"]) if lam.get("id")}
    prior_conceptual_chunks: list[str] = []
    split_50_50_streak = 0
    sdk_enterprise_hits: list[str] = []
    sdk_vertex_hits: list[str] = []

    def _collect_strings(obj: Any, skip_keys: set[str] | None = None) -> list[str]:
        skip = skip_keys or {"icono", "color", "imagen", "archivo", "path", "slug"}
        if isinstance(obj, str):
            return [_clean_label(obj)]
        if isinstance(obj, list):
            return [s for x in obj for s in _collect_strings(x, skip)]
        if isinstance(obj, dict):
            return [s for k, v in obj.items() if k not in skip for s in _collect_strings(v, skip)]
        return []

    def _content_tokens(chunks: list[str]) -> set[str]:
        cleaned = bd.URL_RE.sub(" ", "\n".join(chunks)).lower()
        return {w for w in CONTENT_WORD_RE.findall(cleaned) if w not in SPANISH_STOPWORDS}

    meta = bd.load_json(deck_dir / "deck.json")
    manual_titles = {c.get("titulo") for c in meta.get("capitulos", []) if c.get("editado_en_powerpoint")}

    for idx, (lam, origin) in enumerate(zip(spec["laminas"], origins)):
        where = _slide_where(deck_dir.name, origin, lam, by_indice.get(idx))
        if origin.get("capitulo") not in manual_titles:
            vis = lam.get("visual")
            if isinstance(vis, dict) and isinstance(vis.get("comparador"), dict):
                for i, pan in enumerate(vis["comparador"].get("paneles") or [], 1):
                    if isinstance(pan, dict) and isinstance(pan.get("pasos"), list) and pan["pasos"]:
                        errors.append(
                            f"{where}: comparador panel {i} usa 'pasos' (filas de texto que parecen tabla de Excel). Usa 'nodos' con íconos y flechas"
                        )
            if lam.get("tipo") == "tabla" and f"{deck_dir.name}:{lam.get('id')}" not in TABLE_DEBT:
                errors.append(
                    f"{where}: lámina 'tabla' (filas de texto que parecen planilla de Excel). Usa 'tarjetas' con íconos y 'idea_clave', 'visual.comparador' con 'nodos' o 'visual.barras_tiempo' para cifras"
                )
            if lam.get("tipo") == "concepto_visual" and not lam.get("hallazgo"):
                warnings.append(f"{where}: concepto_visual sin 'hallazgo' (la barra 'Concepto clave' que cierra la lámina)")
            if lam.get("tipo") == "tarjetas" and not lam.get("idea_clave"):
                warnings.append(f"{where}: tarjetas sin 'idea_clave' (la frase que cierra la lámina)")
        visible = bd.visible_text(lam)
        non_code_parts = _non_code_visible_strings(lam)
        prior_conceptual_text = "\n".join(prior_conceptual_chunks)
        raw_blob = "\n".join(_collect_strings(lam, set()))
        if "GOOGLE_GENAI_USE_ENTERPRISE" in raw_blob:
            sdk_enterprise_hits.append(where)
        if "GOOGLE_GENAI_USE_VERTEXAI" in raw_blob:
            sdk_vertex_hits.append(where)

        # 1. Internal bank references (Q###) leaked into visible text
        for leak in sorted(set(LEAKED_Q_RE.findall(visible))):
            errors.append(f"{where}: referencia interna filtrada '{leak}' en texto visible (muévela a notas)")

        # 2. Quiz and anatomia_pregunta answer coherence
        tipo = lam.get("tipo")
        if tipo == "anatomia_pregunta":
            opts = lam.get("opciones") or []
            letters = [o.get("letra") for o in opts]
            expected_letters = [chr(65 + i) for i in range(len(opts))]
            ans = lam.get("respuesta")
            if letters != expected_letters:
                errors.append(f"{where}: letras de opciones fuera de orden {letters} (esperado {expected_letters})")
            if ans not in letters:
                errors.append(f"{where}: respuesta '{ans}' no existe entre opciones {letters}")
            if len(letters) != len(set(letters)):
                errors.append(f"{where}: letras duplicadas en opciones de anatomia_pregunta")
            por_que = str(lam.get("por_que") or "")
            m = EXPLICIT_RESP_RE.search(por_que)
            if m and m.group(1).upper() != str(ans).upper():
                errors.append(f"{where}: por_que dice 'Respuesta {m.group(1)}' pero respuesta es '{ans}'")
            chosen_text = next((str(o.get("texto") or "").strip() for o in opts if o.get("letra") == ans), "")
            for o in opts:
                if o.get("letra") == ans:
                    continue
                other_text = str(o.get("texto") or "").strip()
                if len(other_text) >= 12 and other_text in por_que:
                    errors.append(f"{where}: por_que copia el texto de opción '{o.get('letra')}' pero respuesta es '{ans}'")
            if lam.get("respuesta_texto") is not None and str(lam.get("respuesta_texto") or "").strip() != chosen_text:
                errors.append(f"{where}: respuesta_texto no coincide con la opción '{ans}'")
        elif tipo == "quiz":
            alts = lam.get("alternativas") or []
            marked = sorted(c.get("letra") for c in alts if c.get("correcta"))
            if not marked:
                errors.append(f"{where}: ninguna alternativa marcada como correcta")
            letters = [str(c.get("letra") or "").strip() for c in alts]
            if not alts or any(not lt for lt in letters) or len(letters) != len(set(letters)):
                errors.append(f"{where}: opciones de quiz con letras inválidas o duplicadas {letters}")
            for c in alts:
                txt = str(c.get("texto") or "").strip()
                if len(txt) < 2 and not c.get("imagen"):
                    errors.append(f"{where}: opción '{c.get('letra')}' sin texto legible")
            m = EXPLICIT_RESP_RE.search(lam.get("explicacion", ""))
            if m and m.group(1).upper() not in {x.upper() for x in marked}:
                errors.append(f"{where}: explicacion dice 'Respuesta {m.group(1)}' pero correctas son {marked}")

        # 4. Broken CLI syntax, shell vars and misspelled GCP regions
        cli_lines: list[str] = []
        if isinstance(lam.get("lineas"), list):
            cli_lines.extend(str(x) for x in lam["lineas"])
        if isinstance(lam.get("arreglo"), dict) and isinstance(lam["arreglo"].get("lineas"), list):
            cli_lines.extend(str(x) for x in lam["arreglo"]["lineas"])
        if isinstance(lam.get("visual"), dict):
            for vkey in ("terminal", "codigo"):
                vval = lam["visual"].get(vkey)
                if isinstance(vval, list):
                    cli_lines.extend(str(x) for x in vval)
                elif isinstance(vval, str):
                    cli_lines.append(vval)
        if isinstance(lam.get("pasos"), list):
            for p in lam["pasos"]:
                cmd = p.get("comando") if isinstance(p, dict) else None
                if isinstance(cmd, list):
                    cli_lines.extend(cmd)
                elif isinstance(cmd, str):
                    cli_lines.append(cmd)
        cli_blob = "\n".join(cli_lines)
        for m in ATTACHED_DOT_CLI_RE.finditer(cli_blob):
            errors.append(f"{where}: falta espacio antes del punto en '{m.group(1)}'")
        seen_prose_dots: set[int] = set()
        for regex in (ATTACHED_DOT_PROSE_RE, ATTACHED_DOT_PATH_FLAG_RE):
            for m in regex.finditer(visible):
                if m.start(1) in seen_prose_dots:
                    continue
                seen_prose_dots.add(m.start(1))
                errors.append(f"{where}: falta espacio antes del punto en '{m.group(1)}'")
        all_slide_text = "\n".join([visible, cli_blob])
        if tipo == "quiz":
            stem_txt = "\n".join(str(x) for x in lam.get("pregunta") or [] if isinstance(x, str))
            alts_txt = "\n".join(str(o.get("texto") or "") for o in lam.get("alternativas") or [])
            all_slide_text = "\n".join([all_slide_text, stem_txt, alts_txt])
        elif tipo == "anatomia_pregunta":
            alts_txt = "\n".join(str(o.get("texto") or "") for o in lam.get("opciones") or [])
            all_slide_text = "\n".join([all_slide_text, str(lam.get("enunciado") or ""), alts_txt])
        for m in GLUED_FLAG_RE.finditer(all_slide_text):
            errors.append(f"{where}: bandera CLI pegada sin espacio en '{m.group(1)}'")
        for m in SINGLE_DASH_FLAG_RE.finditer(all_slide_text):
            errors.append(f"{where}: bandera gcloud con un solo guión '{m.group(1)}' (usa '--')")
        for m in BROKEN_VAR_RE.finditer(all_slide_text):
            errors.append(f"{where}: variable de shell mal formada '{m.group(0)}'")
        for m in BAD_REGION_RE.finditer(all_slide_text):
            errors.append(f"{where}: región GCP mal escrita '{m.group(1)}' (termina en 'l' en vez de '1')")
        if tipo == "completa_comando":
            cmd_text = " ".join(str(x) for x in lam.get("lineas") or [])
            hint = str(lam.get("pista") or "")
            if "docker build" in cmd_text and ("punto final" in hint.lower() or "build context" in hint.lower()):
                tokens = cmd_text.split()
                if not any(tok in (".", "./") or tok.startswith(("$", "/")) for tok in tokens):
                    errors.append(f"{where}: 'docker build' en completa_comando omite el build context ('.')")

        # 5. Recurring Spanish typos in visible Spanish strings
        for part in non_code_parts:
            for m in Y_BEFORE_I_RE.finditer(part):
                word = m.group(1)
                if word in ROMAN_II_PLUS:
                    continue
                errors.append(f"{where}: posible cacofonía '{m.group(0)}' (usa 'e {word}')")
            for m in STICKY_PAIR_RE.finditer(part):
                errors.append(f"{where}: espacio faltante '{m.group(0)}' (usa '{m.group(1)} y {m.group(2)}')")
            for m in STICKY_OPT_VERB_RE.finditer(part):
                if m.group(0) in VALID_SPANISH_A_WORDS:
                    continue
                errors.append(f"{where}: falta espacio tras opción en '{m.group(0)}' (usa '{m.group(1)} {m.group(2)}')")
            if DOUBLE_SPACE_RE.search(part):
                errors.append(f"{where}: doble espacio en texto visible '{part[:70]}'")

        # 6. Safe text character budget per layout
        if tipo == "concepto_visual":
            for i_step, step in enumerate(lam.get("pasos") or [], 1):
                det = str(step.get("detalle") or "")
                if len(det) > 55:
                    warnings.append(f"{where}: pasos[{i_step - 1}].detalle mide {len(det)} chars (> 55), riesgo de corte")
        elif tipo == "origen":
            nombre = str(lam.get("nombre") or "")
            if len(nombre) > 18:
                warnings.append(f"{where}: origen 'nombre' mide {len(nombre)} chars (> 18), puede envolver en 2 líneas")
        elif tipo == "tarjetas":
            for i_card, card in enumerate(lam.get("tarjetas") or [], 1):
                det = str(card.get("detalle") or "")
                if len(det) > 85:
                    warnings.append(f"{where}: tarjetas[{i_card - 1}].detalle mide {len(det)} chars (> 85)")
        elif tipo == "capas_imagen":
            layers = lam.get("capas_imagen") or []
            max_chars = 26 if len(layers) >= 5 else 58
            for i_layer, layer in enumerate(layers, 1):
                det = str(layer.get("detalle") or "")
                if len(det) > max_chars:
                    warnings.append(f"{where}: capas_imagen[{i_layer - 1}].detalle mide {len(det)} chars (> {max_chars})")

        # 7. Cross-references and manual slide numbers
        for ref_id in lam.get("referencias") or []:
            if ref_id not in all_ids:
                errors.append(f"{where}: referencia '{ref_id}' no existe en {deck_dir.name}")
        for m in bd.SLIDE_REF.finditer(visible + "\n" + str(lam.get("notas") or "")):
            t_deck, t_id = m.group(1), m.group(2)
            if t_deck:
                target_set = external_ids(t_deck)
                if target_set is None:
                    errors.append(f"{where}: mazo inexistente en {{lamina:{t_deck}:{t_id}}}")
                elif t_id not in target_set:
                    errors.append(f"{where}: id '{t_id}' inexistente en mazo '{t_deck}'")
            elif t_id not in all_ids:
                errors.append(f"{where}: id '{t_id}' inexistente en {deck_dir.name}")

        # 8. Title item-count coherence + card/architecture integrity
        clean_title = _clean_label(str(lam.get("titular") or ""))
        if tipo == "arbol_decision" and isinstance(lam.get("arbol"), dict):
            def _tree_counts(node: dict[str, Any]) -> tuple[int, int]:
                if "respuesta" in node:
                    return 0, 1
                q_si, l_si = _tree_counts(node.get("si") or {})
                q_no, l_no = _tree_counts(node.get("no") or {})
                return 1 + q_si + q_no, l_si + l_no

            q_cnt, l_cnt = _tree_counts(lam["arbol"])
            for m in TITLE_COUNT_RE.finditer(clean_title):
                tok = m.group(1).lower()
                noun = m.group(2).lower()
                expected_count = SPANISH_NUMBERS.get(tok) or int(tok)
                actual_tree = l_cnt if noun == "respuestas" else q_cnt
                if expected_count != actual_tree:
                    errors.append(
                        f"{where}: titular menciona '{m.group(0)}' ({expected_count}) pero el árbol tiene {actual_tree} {noun}"
                    )
        else:
            list_key = ITEM_LIST_KEY.get(tipo)
            items_for_count = lam.get(list_key) if list_key and isinstance(lam.get(list_key), list) else None
            if tipo == "concepto_visual" and not (lam.get("pasos") or []):
                vis_d = lam.get("visual") or {}
                for vk in ("cuadrante", "columnas", "flujo", "escalera", "video_linea"):
                    vv = vis_d.get(vk)
                    if isinstance(vv, list):
                        items_for_count = vv
                        break
                    if isinstance(vv, dict):
                        for dk in ("items", "grupos", "nodos", "niveles", "salidas"):
                            if isinstance(vv.get(dk), list):
                                items_for_count = vv[dk]
                                break
                        if items_for_count is not None:
                            break
            if items_for_count is not None:
                actual_count = len(items_for_count)
                for m in TITLE_COUNT_RE.finditer(clean_title):
                    tok = m.group(1).lower()
                    expected_count = SPANISH_NUMBERS.get(tok) or int(tok)
                    if expected_count != actual_count:
                        warnings.append(
                            f"{where}: titular menciona '{m.group(0)}' ({expected_count}) pero hay {actual_count} elementos"
                        )

        if tipo == "anatomia_agente":
            for k_p, pieza in enumerate(lam.get("piezas") or [], 1):
                rol = " ".join(str(pieza.get("rol") or "").strip().lower().split())
                capa_lbl = AGENT_LAYER_LABELS.get(str(pieza.get("capa") or "").strip(), "")
                if rol and capa_lbl and rol == capa_lbl:
                    errors.append(f"{where}: piezas[{k_p - 1}].rol ('{pieza.get('rol')}') repite la etiqueta de capa '{capa_lbl}'")
        elif tipo in ("tarjetas", "riesgos"):
            for k_t, card in enumerate(lam.get("tarjetas") or [], 1):
                t_norm = " ".join(str(card.get("titulo") or "").strip().lower().split())
                e_norm = " ".join(str(card.get("etiqueta") or "").strip().lower().split())
                if t_norm and e_norm and t_norm == e_norm:
                    errors.append(f"{where}: tarjetas[{k_t - 1}] repite texto idéntico en título y etiqueta ('{card.get('titulo')}')")
        elif tipo == "arquitectura" and not (lam.get("servicios_2026") or []):
            zonas = lam.get("zonas")
            if not isinstance(zonas, list) or not zonas:
                errors.append(f"{where}: arquitectura sin 'servicios_2026' ni 'zonas' pobladas")
            else:
                for zi, z in enumerate(zonas, 1):
                    if not isinstance(z, dict) or not z.get("servicios"):
                        errors.append(f"{where}: zonas[{zi - 1}] carece de 'servicios' (revisa si usaste 'nodos' por error)")

        # 9. Stray anomalous numbers in slide titles
        for m in STRAY_TITLE_NUM_RE.finditer(clean_title):
            errors.append(f"{where}: número suelto anómalo '{m.group(1)}' en titular '{clean_title}'")

        # 10. OCR typos in visible text and exam stems/choices
        ocr_target = bd.URL_RE.sub(" ", all_slide_text)
        for pat, desc in OCR_TYPO_PATTERNS:
            m = pat.search(ocr_target)
            if m:
                errors.append(f"{where}: {desc} en '{m.group(0)}'")

        # 11. Legacy references without explicit legacy/avoid label
        if LEGACY_REF_RE.search(visible) and not LEGACY_ALLOW_RE.search(visible):
            warnings.append(
                f"{where}: referencia obsoleta ({LEGACY_REF_RE.findall(visible)[0]}) sin etiqueta explícita de legado/evitar/solo didáctica"
            )

        # 12. Multiline bash/shell syntax & CLI argument spaces
        for blk_label, blk_lines in _shell_blocks(lam):
            _check_shell_block(where, blk_label, blk_lines, errors)

        # 13. Variable consistency between problem and solution blocks in caza_error
        if tipo == "caza_error" and isinstance(lam.get("arreglo"), dict):
            orig_lines = [str(x) for x in lam.get("lineas") or []]
            fix_lines = [str(x) for x in lam["arreglo"].get("lineas") or []]
            orig_vars = {m.group(1) for ln in orig_lines for m in SHELL_VAR_REF_RE.finditer(ln)}
            orig_vars |= {m.group(1) for ln in orig_lines for m in SHELL_ASSIGN_RE.finditer(ln)}
            fix_assigned = {m.group(1) for ln in fix_lines for m in SHELL_ASSIGN_RE.finditer(ln)}
            fix_vars = {m.group(1) for ln in fix_lines for m in SHELL_VAR_REF_RE.finditer(ln)}
            unknown_vars = sorted(fix_vars - orig_vars - fix_assigned - STANDARD_GCP_VARS)
            if unknown_vars:
                errors.append(
                    f"{where}: solución usa variables {unknown_vars} no declaradas en el bloque original {sorted(orig_vars)}"
                )

        # 14. ES/EN stuck words, missing space before '¿/¡', and headless Spanish words
        prose_clean = bd.URL_RE.sub(" ", bd.PATH_RE.sub(" ", "\n".join(non_code_parts)))
        for m in SPACE_BEFORE_OPEN_PUNCT_RE.finditer(prose_clean):
            errors.append(f"{where}: falta espacio o punto antes de '¿/¡' en '{m.group(0)}'")
        for m in HEADLESS_SPANISH_RE.finditer(prose_clean):
            errors.append(f"{where}: posible palabra truncada al inicio '{m.group(0)}'")
        for m in REPEATED_PROSE_WORD_RE.finditer(prose_clean):
            warnings.append(f"{where}: palabra repetida '{m.group(0)}'")
        quiz_text = ocr_target if tipo in ("quiz", "anatomia_pregunta") else prose_clean
        for m in STUCK_EN_PREP_RE.finditer(quiz_text):
            errors.append(f"{where}: palabras pegadas en inglés '{m.group(0)}'")

        # 15. 'En corto' vs English stem semantic alignment
        if tipo == "quiz" and lam.get("resumen"):
            es_sum = str(lam.get("resumen") or "")
            en_stem = "\n".join(str(x) for x in lam.get("pregunta") or [] if isinstance(x, str))
            en_freqs = {k for k, (re_en, _) in FREQ_PATTERNS.items() if re_en.search(en_stem)}
            es_freqs = {k for k, (_, re_es) in FREQ_PATTERNS.items() if re_es.search(es_sum)}
            if en_freqs and es_freqs and not (en_freqs & es_freqs):
                errors.append(
                    f"{where}: resumen 'En corto' ({sorted(es_freqs)}) contradice la frecuencia del enunciado ({sorted(en_freqs)})"
                )
            en_pcts = {p.replace(",", ".") for p in PCT_RE.findall(en_stem)}
            es_pcts = {p.replace(",", ".") for p in PCT_RE.findall(es_sum)}
            if en_pcts and es_pcts:
                for pct in sorted(es_pcts - en_pcts):
                    try:
                        comp = str(100 - int(float(pct))) if float(pct).is_integer() else ""
                    except ValueError:
                        comp = ""
                    if comp not in en_pcts:
                        errors.append(
                            f"{where}: resumen 'En corto' cita {pct}% pero el enunciado menciona {sorted(en_pcts)}%"
                        )
            en_codes = set(HTTP_STATUS_RE.findall(en_stem))
            es_codes = set(HTTP_STATUS_RE.findall(es_sum))
            if en_codes and es_codes and (es_codes - en_codes):
                errors.append(
                    f"{where}: resumen 'En corto' cita HTTP {sorted(es_codes)} pero el enunciado menciona {sorted(en_codes)}"
                )
            en_dur = _norm_durations(en_stem)
            es_dur = _norm_durations(es_sum)
            for unit, es_vals in es_dur.items():
                en_vals = en_dur.get(unit)
                if en_vals and not (es_vals & en_vals):
                    errors.append(
                        f"{where}: resumen 'En corto' cita duración {sorted(es_vals)} {unit} pero el enunciado menciona {sorted(en_vals)} {unit}"
                    )

        # 16. PPTX width budget & zero literal ellipsis truncation in UI labels
        ui_labels: list[tuple[str, str]] = []
        for lkey in ("subtema", "etiqueta_actual", "etiqueta_propuesta"):
            if lam.get(lkey):
                ui_labels.append((lkey, str(lam[lkey])))
        for i_m, m_txt in enumerate(lam.get("menu") or []):
            ui_labels.append((f"menu[{i_m}]", str(m_txt)))
        for i_h, h_txt in enumerate(lam.get("encabezados") or []):
            ui_labels.append((f"encabezados[{i_h}]", str(h_txt)))
        for i_b, badge in enumerate(lam.get("insignias") or []):
            if isinstance(badge, dict) and badge.get("texto"):
                ui_labels.append((f"insignias[{i_b}].texto", str(badge["texto"])))
        for lkey, lval in ui_labels:
            if LITERAL_ELLIPSIS_RE.search(lval):
                errors.append(f"{where}: etiqueta UI '{lkey}' contiene truncamiento '{lval}'")

        if tipo == "maqueta":
            menu_items = lam.get("menu") or []
            if gl is not None:
                import gcp_design as d  # loaded alongside gl

                for i_m, m_txt in enumerate(menu_items):
                    mw = d.text_width_in(str(m_txt), 12, d.FONT["medium"])
                    if mw > 2.07:
                        errors.append(
                            f"{where}: menu[{i_m}] ('{m_txt}') mide {mw:.2f} in (> 2.07 in) y se truncará con '…' en .pptx"
                        )
                panels = lam.get("paneles") or []
                if panels:
                    pw = (12.03 - 2.55 - 0.6 - 0.25 * (len(panels) - 1)) / len(panels)
                    tw = pw - 0.5
                    for i_p, p in enumerate(panels):
                        if len(d.wrap_lines(str(p.get("titulo") or ""), 12, tw, d.FONT["semibold"])) > 2:
                            warnings.append(f"{where}: paneles[{i_p}].titulo excede 2 líneas en .pptx y se truncará")
                        if p.get("detalle") and len(d.wrap_lines(str(p["detalle"]), 12, tw, d.FONT["regular"])) > 3:
                            warnings.append(f"{where}: paneles[{i_p}].detalle excede 3 líneas en .pptx y se truncará")
            else:
                for i_m, m_txt in enumerate(menu_items):
                    if len(str(m_txt)) > 22:
                        errors.append(f"{where}: menu[{i_m}] ('{m_txt}') mide {len(str(m_txt))} chars (> 22)")

        if tipo == "completa_comando":
            cmd_lines = [ln if ln[:1].isspace() or ln.startswith("#") else f"$ {ln}" for ln in (lam.get("lineas") or [])]
            ans = next((str(o.get("texto") or "") for o in lam.get("opciones") or [] if o.get("letra") == lam.get("respuesta")), "")
            filled_cmd = [ln.replace("____", ans) for ln in cmd_lines]
            row_idx = next((i for i, ln in enumerate(cmd_lines) if "____" in ln), None)
            if gl is not None and row_idx is not None and ans:
                import gcp_design as d

                mono = d.FONT["mono"]
                card_w = 0.58 * d.CONTENT_W
                before, after = cmd_lines[row_idx].split("____", 1)
                pad_l = 0.03 if (before and not before.endswith(" ")) else 0.0
                pad_r = 0.03 if after else 0.0
                exact10 = lambda t: d.text_width_in(t, 10, mono) / d.MEASURE_SAFETY  # noqa: E731
                fits_all = all(exact10(ln) + 0.05 <= card_w - 0.6 for ln in filled_cmd)
                fits_gap = exact10(before) + pad_l + exact10(ans) + pad_r + exact10(after) + 0.04 <= card_w - 0.6
                if not (fits_all and fits_gap):
                    errors.append(f"{where}: comando en completa_comando excede el ancho máximo de caja a 10 pt en .pptx")
            elif row_idx is not None:
                for ln in filled_cmd:
                    if len(ln) > 76:
                        errors.append(f"{where}: línea de completa_comando mide {len(ln)} chars (> 76)")

        for i_h, h_txt in enumerate(lam.get("encabezados") or []):
            if len(str(h_txt)) > 30:
                warnings.append(f"{where}: encabezados[{i_h}] mide {len(str(h_txt))} chars (> 30)")

        # 17. SDK keyword-only syntax and undefined helper guardrails
        sdk_snippets: list[str] = []
        if tipo == "codigo_paso":
            sdk_snippets.append("\n".join(str(x) for x in (lam.get("lineas") or [])))
        elif tipo == "caza_error" and isinstance(lam.get("arreglo"), dict):
            sdk_snippets.append("\n".join(str(x) for x in (lam["arreglo"].get("lineas") or [])))
        elif tipo == "concepto_visual":
            sdk_snippets.extend(str(s.get("detalle") or "") for s in (lam.get("pasos") or []) if isinstance(s, dict))
            vis_code = (lam.get("visual") or {}).get("codigo")
            if isinstance(vis_code, list):
                sdk_snippets.append("\n".join(str(x) for x in vis_code))
            elif isinstance(vis_code, str):
                sdk_snippets.append(vis_code)
        for snip in sdk_snippets:
            for m in PART_FROM_URI_RE.finditer(snip):
                args_str = m.group(1)
                if ("'" in args_str or '"' in args_str) and "file_uri=" not in args_str:
                    errors.append(
                        f"{where}: Part.from_uri({args_str.strip()}) usa argumentos posicionales; exige file_uri=... y mime_type=..."
                    )
            if "get_gemini_response(" in snip and "def get_gemini_response" not in snip and "# Helper propio" not in snip:
                errors.append(
                    f"{where}: llama a 'get_gemini_response(...)' sin definirla ni marcar '# Helper propio'"
                )

        # 18. Label coherence: mito_realidad, laboratorio_prompt badges, and parallel visual.flujo
        if tipo == "mito_realidad":
            tl = clean_title.lower()
            if ("ideas equivocadas" in tl or "mitos" in tl) and "realidad" not in tl:
                for i_f, fr in enumerate(lam.get("frases") or [], 1):
                    if isinstance(fr, dict) and str(fr.get("veredicto") or "").strip().lower() == "realidad":
                        errors.append(
                            f"{where}: el titular promete mitos o ideas equivocadas pero frases[{i_f - 1}] tiene veredicto 'realidad'"
                        )
        elif tipo == "laboratorio_prompt":
            for i_sc, sc in enumerate(lam.get("escenarios") or [], 1):
                if isinstance(sc, dict) and sc.get("efecto") == "estructurado":
                    sc_blob = f"{sc.get('etiqueta', '')} {sc.get('config', '')} {sc.get('salida', '')}".lower()
                    if ("caché" in sc_blob or "cache" in sc_blob or "cached_content" in sc_blob) and not any(
                        tok in sc_blob for tok in ("json", "schema", "pydantic", "zod")
                    ):
                        errors.append(
                            f"{where}: escenarios[{i_sc - 1}] usa efecto 'estructurado' para un caso de caché; usa 'ahorro'"
                        )
        elif tipo == "concepto_visual":
            flow_nodes = (lam.get("visual") or {}).get("flujo") or []
            prefixed = sum(
                1 for nd in flow_nodes
                if isinstance(nd, dict) and PARALLEL_PREFIX_RE.match(str(nd.get("texto") or "").strip())
            )
            if prefixed >= 2:
                errors.append(
                    f"{where}: visual.flujo usa flechas secuenciales entre categorías paralelas; usa visual.columnas o visual.cuadrante"
                )

        # 19. Reverse quiz audit: references precede quiz and evaluated technical terms are taught beforehand
        if tipo == "quiz":
            for ref_id in lam.get("referencias") or []:
                if ref_id in id_index and id_index[ref_id] > idx:
                    errors.append(
                        f"{where}: la referencia '{ref_id}' apunta a una lámina posterior al quiz"
                    )
            alts = lam.get("alternativas") or []
            correct_text = " ".join(str(c.get("texto") or "") for c in alts if c.get("correcta"))
            prior_low = prior_conceptual_text.lower()
            for term in REVERSE_QUIZ_TERMS:
                if term.lower() in correct_text.lower() and term.lower() not in prior_low:
                    errors.append(
                        f"{where}: término técnico '{term}' de la respuesta correcta no está explicado en una lámina conceptual previa"
                    )
            stem_low = "\n".join(str(x) for x in (lam.get("pregunta") or []) if isinstance(x, str)).lower()
            if "5 minutes" in stem_low and "--timeout" in correct_text.lower():
                if not any(k in prior_low for k in ("300 s", "300 segundos", "5 min")):
                    errors.append(
                        f"{where}: la respuesta sobre timeout de 5 min requiere explicar antes el default de 300 s"
                    )
        else:
            prior_conceptual_chunks.append(visible)

        # 20. Anti-monotony (>2 consecutive 50/50 split) & left/right textual redundancy (>50%)
        is_50_50 = tipo == "concepto_visual" and bool(lam.get("pasos"))
        if is_50_50:
            split_50_50_streak += 1
            if split_50_50_streak > 2:
                errors.append(
                    f"{where}: más de 2 láminas 50/50 consecutivas ({split_50_50_streak}); alterna con ancho completo u otra mecánica"
                )
            vis_d = lam.get("visual") or {}
            left_chunks = _collect_strings(vis_d, {"icono", "color", "imagen", "archivo", "path", "codigo", "terminal", "vectores"})
            right_chunks = _collect_strings(lam.get("pasos") or [])
            left_toks = _content_tokens(left_chunks)
            right_toks = _content_tokens(right_chunks)
            if len(right_toks) >= 4 and len(left_toks & right_toks) / len(right_toks) > 0.50:
                errors.append(
                    f"{where}: diagrama izquierdo y pasos derechos repiten >50% de palabras clave ({sorted(left_toks & right_toks)}); usa ancho completo"
                )
        else:
            split_50_50_streak = 0

        # 21. Balanced multiple-choice option lengths
        if tipo in ("prediccion", "quiz"):
            opts = lam.get("opciones" if tipo == "prediccion" else "alternativas") or []
            correct_opts = [str(o.get("texto") or "").strip() for o in opts if o.get("correcta")]
            wrong_opts = [str(o.get("texto") or "").strip() for o in opts if not o.get("correcta") and str(o.get("texto") or "").strip()]
            if len(correct_opts) == 1 and wrong_opts:
                c_len = len(correct_opts[0])
                w_mean = sum(len(w) for w in wrong_opts) / len(wrong_opts)
                if w_mean > 0 and c_len > 50 and c_len / w_mean > 2.5:
                    msg = f"{where}: la opción correcta ({c_len} chars) mide {c_len / w_mean:.1f}x más que los distractores ({w_mean:.0f} chars)"
                    if tipo == "prediccion" and c_len / w_mean > 2.8:
                        errors.append(msg)
                    else:
                        warnings.append(msg)

        # 22. Event-flow node subtitles preservation when nota band is used
        if tipo == "flujo_eventos" and str(lam.get("nota") or "").strip():
            nodes = lam.get("nodos") or []
            if nodes and all(not str(nd.get("detalle") or "").strip() for nd in nodes):
                errors.append(
                    f"{where}: flujo_eventos con 'nota' omite subtítulos 'detalle' en todos sus nodos"
                )

        # 23. No external image URLs inside content/
        def _iter_image_values(obj: Any) -> list[str]:
            vals: list[str] = []
            if isinstance(obj, dict):
                for k, v in obj.items():
                    if k == "imagen" and isinstance(v, str):
                        vals.append(v)
                    else:
                        vals.extend(_iter_image_values(v))
            elif isinstance(obj, list):
                for item in obj:
                    vals.extend(_iter_image_values(item))
            return vals

        for img_val in _iter_image_values(lam):
            if img_val.strip().lower().startswith(("http://", "https://")):
                errors.append(f"{where}: URL externa prohibida en campo 'imagen': '{img_val}' (usa fetch_visual.py)")

    # 24. Prediction letter streak check (3+ identical consecutive correct letters per chapter)
    strict_pedagogy = deck_dir.name == "01-foundations"
    pred_by_ch: dict[Any, list[tuple[str, str]]] = {}
    quiz_stems_by_ch: dict[Any, list[tuple[str, str, bool]]] = {}
    for idx, (lam, origin) in enumerate(zip(spec["laminas"], origins)):
        where = _slide_where(deck_dir.name, origin, lam, by_indice.get(idx))
        chap = lam.get("capitulo")
        if lam.get("tipo") == "prediccion":
            let = next((chr(65 + i) for i, o in enumerate(lam.get("opciones") or []) if o.get("correcta")), "?")
            pred_by_ch.setdefault(chap, []).append((where, let))
        elif lam.get("tipo") == "quiz":
            stem = " ".join(str(x) for x in (lam.get("pregunta") or []) if isinstance(x, str))
            is_var = bool(lam.get("variante_intencional"))
            quiz_stems_by_ch.setdefault(chap, []).append((where, stem, is_var))
    for chap, seq in pred_by_ch.items():
        streak_len = 0
        prev_let = ""
        for where, let in seq:
            streak_len = streak_len + 1 if let == prev_let else 1
            prev_let = let
            if streak_len == 3:
                msg = f"{where}: racha de 3+ respuestas seguidas '{let}' en 'prediccion' del capítulo {chap}"
                (errors if strict_pedagogy else warnings).append(msg)

    # 25. Near-duplicate quiz stems in the same chapter
    for chap, qlist in quiz_stems_by_ch.items():
        for i in range(len(qlist)):
            w1, s1, v1 = qlist[i]
            if not s1.strip():
                continue
            for j in range(i + 1, len(qlist)):
                w2, s2, v2 = qlist[j]
                if not s2.strip() or v1 or v2:
                    continue
                ratio = SequenceMatcher(None, s1.lower(), s2.lower()).ratio()
                if ratio >= 0.88:
                    msg = f"{w2}: pregunta casi duplicada ({ratio:.0%}) respecto a '{w1}' en capítulo {chap}"
                    (errors if strict_pedagogy else warnings).append(msg)

    # 26. Contextual glossary: ban bare ambiguous terms and backwards chapter definitions
    ambiguous_bare = {"standard", "latest", "deployment"}
    meta_json = bd.load_json(deck_dir / "deck.json")
    term_def_chapter: dict[str, int] = {t["termino"].lower(): 0 for t in meta_json.get("terminos", []) if t.get("termino")}
    for c_idx, ch_cfg in enumerate(meta_json.get("capitulos", []), 1):
        if ch_cfg.get("editado_en_powerpoint"):
            continue
        ch_data = bd.load_json(deck_dir / ch_cfg["archivo"])
        tlist = list(ch_data.get("terminos", []))
        for b_item in ch_data.get("bloques", []):
            b_obj = bd.load_json(deck_dir / b_item) if isinstance(b_item, str) else b_item
            tlist.extend(b_obj.get("terminos", []))
        for t in tlist:
            if t.get("termino"):
                term_def_chapter.setdefault(t["termino"].lower(), c_idx)
    for term in spec.get("terminos") or []:
        tname = str(term.get("termino") or "")
        if tname.strip().lower() in ambiguous_bare and not term.get("capitulos"):
            errors.append(f"{deck_dir.name} | término '{tname}': término ambiguo sin cualificador de dominio ni 'capitulos'")
    _, _, first_placed = bd.place_terms(spec["laminas"], spec.get("terminos") or [])
    for tname, sidx in first_placed.items():
        lam = spec["laminas"][sidx]
        def_ch = term_def_chapter.get(tname.lower(), 0)
        use_ch = lam.get("capitulo", 0)
        if def_ch > 0 and isinstance(use_ch, int) and use_ch < def_ch and lam.get("tipo") != "quiz":
            msg = f"{deck_dir.name}: término '{tname}' definido en cap. {def_ch} aparece antes en cap. {use_ch} ({lam.get('id') or lam.get('tipo')})"
            (errors if strict_pedagogy else warnings).append(msg)

    # Deck-wide SDK env var consistency
    if sdk_enterprise_hits and sdk_vertex_hits:
        errors.append(
            f"{deck_dir.name}: variables SDK contradictorias GOOGLE_GENAI_USE_ENTERPRISE ({sdk_enterprise_hits}) vs GOOGLE_GENAI_USE_VERTEXAI ({sdk_vertex_hits})"
        )
    elif sdk_enterprise_hits:
        errors.append(
            f"{deck_dir.name}: usa GOOGLE_GENAI_USE_ENTERPRISE ({sdk_enterprise_hits}) en vez de GOOGLE_GENAI_USE_VERTEXAI"
        )

    # Terms definition typo check (outside visible slide scan)
    for term in spec.get("terminos") or []:
        defn = str(term.get("definicion") or "")
        for m in Y_BEFORE_I_RE.finditer(defn):
            if m.group(1) not in ROMAN_II_PLUS:
                errors.append(f"{deck_dir.name} | término '{term['termino']}': cacofonía '{m.group(0)}'")
        if DOUBLE_SPACE_RE.search(defn):
            errors.append(f"{deck_dir.name} | término '{term['termino']}': doble espacio en definición")

    # Warnings for hardcoded slide numbers and bare ids
    for w in bd.hardcoded_slide_numbers(deck_dir.name, spec):
        warnings.append(w)

    return errors, warnings


def main() -> int:
    parser = argparse.ArgumentParser(description="Linter estático rápido de calidad de contenido para mazos en content/.")
    parser.add_argument("--deck", help="Mazo a revisar, por ejemplo 04-containers. Por defecto todos.")
    parser.add_argument("--no-quiz-split", action="store_true", help="Omite la comprobación de división de quizzes.")
    parser.add_argument("--warn-only", action="store_true", help="Imprime errores y avisos pero sale con código 0.")
    args = parser.parse_args()

    bank, assets = bd.load_bank()
    dirs = [d for d in bd.deck_dirs() if not args.deck or d.name == args.deck]
    if args.deck and not dirs:
        print(f"No existe el mazo '{args.deck}' en {bd.CONTENT}.", file=sys.stderr)
        return 1

    total_errors = 0
    total_warnings = 0
    for d in dirs:
        errors, warnings = lint_deck(d, bank, assets, check_quiz_split=not args.no_quiz_split)
        total_errors += len(errors)
        total_warnings += len(warnings)
        for e in errors:
            print(f"ERROR {e}")
        for w in warnings:
            print(f"AVISO {w}")
        print(f"{d.name}: {len(errors)} errores, {len(warnings)} avisos.")
    return 0 if args.warn_only else (1 if total_errors else 0)


if __name__ == "__main__":
    raise SystemExit(main())
