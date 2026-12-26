# Deck sources

How a deck is written in `content/` and what `scripts/build_decks.py` does with it. Read this before writing or changing a chapter. `docs/specs/slide-style.md` says which slide type and visual to choose.

## Files

```
content/01-foundations/
  deck.json                 title, chapters, opening and closing slides, shared terms
  03-data-storage.json      chapter 3: slides, terms and quiz
  ...
  09-module-review.json     questions that need several chapters
```

Module 02 splits its longest chapter into one file per block:

```
content/02-orchestration/
  deck.json
  01-microservices.json
  02-event-driven.json
  03-coordination.json      chapter 3, lists its blocks as paths
  03-coordination/          one file per block, 01-coordinate.json ... 08-lab.json
  04-module-review.json
```

`deck.json` keys: `titulo_presentacion`, `pie_marca`, `modo_uso` (`aprendizaje_gcp`), `tesis_central`, `transiciones`, `capitulos` (each with `titulo`, `resumen`, `icono` and `archivo`), `inicio` (slides before chapter 1) and `final` (the closing slide), `caso` (`{"nombre", "icono"}`, the running case of the deck) and `ritmo` (`{"pausa_cada_minutos", "minutos_pausa", "prediccion_cada"}`). Its slides follow the gcp-pptx-template schema (`ai/esquema-presentacion.json` in the template).

Optional `division_por_capitulo` (`{"etiqueta", "pie", "curso"}`) publishes the module as one `.pptx` per chapter in `decks/<deck>/`, named `NN-<chapter file>.pptx`. `etiqueta` starts the cover pill, `pie` starts the footer and `curso` is the Google Skills course name for the speaker notes and the folder README. Each chapter then may carry `google_skills`, the exact title of its Google Skills module, shown on its cover. Only the first chapter file keeps the `inicio` slides after the cover and agenda, and only the last keeps `final`. Module 01 uses it (decision 0004). A chapter with `"editado_en_powerpoint": true` is edited in PowerPoint: its file in `decks/<deck>/` is the source, the build copies it as it is and never renders it from JSON. It has no JSON file, `archivo` only names its `.pptx`, and the build reads its bank questions from the speaker notes (`QUIZ N DE M. Pregunta X del banco` and `RESPUESTA:`). Module 01 chapters 1 and 2 use it (decisions 0005 and 0006). In a split module, `terminos` in `deck.json` is a shared glossary: a chapter uses one of its terms when it mentions it and does not define it itself. Module 01 keeps there the terms of chapters 1 and 2 that later chapters use.

A chapter file:

```json
{
  "notas_portadilla": "Speaker notes for the chapter's section break.",
  "terminos": [{"termino": "IAM", "definicion": "Roles que definen quién hace qué en cada recurso."}],
  "laminas": [
    {"tipo": "concepto_visual", "id": "c04-iam-roles", "subtema": "Roles", "titular": "...", "notas": "..."}
  ],
  "quiz": [
    {
      "numero": 145,
      "titular": "¿Cómo das acceso a varios equipos sin repetir permisos?",
      "respuesta": ["C"],
      "explicacion": "Spanish explanation, 40 to 90 words.",
      "descartes": {"A": "Why A fails.", "B": "Why B fails.", "D": "Why D fails."},
      "referencias": ["c04-iam-roles"],
      "notas": "What to say before revealing the answer.",
      "evidencia": "https://cloud.google.com/iam/docs/..."
    }
  ]
}
```

The build adds `capitulo` to every slide, the section break before the chapter, and one quiz slide per entry after the chapter's slides, with the pill `Quiz k de N`.

A quiz entry can also carry `resumen` (one Spanish line of up to 25 words that sums up the English scenario, shown as "En corto") and `claves` (up to 3 phrases copied exactly from the English stem that decide the answer, shown blue and underlined from the start). Both help a learner with little English. The owner chose to show them before the answer.

Review and editing tools: `--show 12,34` prints where each slide comes from and its source fields without the notes. `--answers` lists the answer and the start of the explanation of every prediction, question anatomy and quiz, to check they match. `--changed` renders only slides modified since `HEAD` (or `--since <ref>`) onto one PNG sheet. `--wraps` compares command lines against the exported PDF to list only commands that split across lines. `scripts/edit_slide.py` updates one field by slide id, and `scripts/review_check.py` checks pasted review points against the deck, git history and PDF. `--check` also warns on repeated photos, repeated terms, dangling ids and hardcoded slide numbers like `lámina 75`.

## Blocks, rhythm and badges

- A chapter can hold `bloques` instead of `laminas`. A block is `{"titulo", "icono", "meta", "notas", "terminos", "laminas", "quiz"}`. An item of `bloques` can also be a path to a JSON file with one block, relative to the deck folder, so several people write one long chapter at once. Block terms and quiz entries join the chapter's.
- The build adds a `mapa_progreso` slide before each block, titled "Bloque b de m: titulo", with the block goal. It sets `progreso` on every slide of the block (a bar in the footer) and uses the block title as the default `subtema`.
- With `ritmo`, the build estimates the study minutes of each slide type (`SLIDE_MINUTES` in `scripts/build_decks.py`) and adds a `pausa` slide before the next block, or before the chapter quiz, once `pausa_cada_minutos` have passed. It reports an error when more than `prediccion_cada` + 1 slides of a chapter pass without a `prediccion` slide. The minutes at the start of a chapter `resumen` ("70 min + 50 quiz") come from the same table: study slides plus pauses first, then the quiz, each rounded up to 5 minutes. Update them when a chapter grows.
- `"mas_alla": true` on a slide adds the badge "Más allá del curso". Use it for content the course does not cover, and cite the official page in its DICCIONARIO. `"caso": true` adds the badge "Caso <nombre>".
- A full module build shows a map per block. `docs/reports/02-orchestration-quiz.md` is the quiz map of module 02.

## Slides

- Use the learning types of gcp-pptx-template: `concepto_visual` (photo or `gcloud` terminal with 2 to 4 steps revealed per click), `tarjetas`, `arquitectura`, `capas`, `matriz_capas`, `pilares`, `antes_despues`, `hoja_de_ruta`, `kpi_heroe` and `repaso`. Newer types are `prediccion` (a quick question of the author's own, answered with a click), `flujo_eventos` (events travel between services one per click, layouts `fila` and `estrella`, with an event log), `arbol_decision` (a yes or no tree that opens one question per click) and `codigo_paso` (code with one highlighted block per click). Module 03 added `caza_error` (code with a hidden bug: a hint, then the faulty lines and the fix, one click each), `terminal_paso` (one gcloud command per click with its real output), `linea_instancias` (instance states on lanes over relative time, one bar per click) and `anatomia_pregunta` (an exam style stem whose deciding words light up one per click before the answer). Their fields are in the template guide, `docs/guia-usuario.md`. `mapa_progreso` and `pausa` are added by the build and not written by hand. Do not write a new `tabla`: `lint_deck.py` rejects it because rows of text read as a spreadsheet. No deck holds one since decision 0007.
- `scripts/renderer_extensions.py` adds full-width diagrams to `concepto_visual` through `visual`: `comparador`, `estados`, `barras_tiempo`, `estructuras`, `cluster`, `ui_mockup` and `http_codes`. A `comparador` has two `paneles`, each with `etiqueta`, `color`, `icono`, `ejemplo` and `nodos`, a list of 2 to 4 `{"icono", "texto"}` drawn as icons with a short caption. Add `"secuencia": true` to a panel only when its nodes are steps in order: it draws arrows between them. A panel with `pasos` (stacked text rows that read like a spreadsheet) fails `lint_deck.py`.
- `estructuras` columns accept an optional `icono`, drawn before the column title in the column color. A column without it keeps its title as before.
- `cluster` draws a frame labeled with `nombre` and an optional `icono`. On the left is `plano_control` with `etiqueta`, 2 to 4 `componentes` (`{icono, texto}` in a 2x2 grid) and an optional `nota`. A labeled arrow from `conector` runs to `nodos`, 1 to 3 `{nombre, pods}` drawn as boxes with 1 to 3 Pod chips (`{nombre, color}`), and `nota_nodos` sits under them. Both notes are badges with an icon (`nota_icono`, `nota_nodos_icono` change it). The reveal order is control plane, arrow, nodes, notes. The diagram uses the body height the title and the `hallazgo` band leave.
- `cluster` limits: each component text takes 2 lines at 12 pt in a cell about 1.6 in wide (about 28 characters). The arrow gap is the width of `conector` plus 0.3 in (at least 1.3 in) and the nodes get the rest, about 5.4 in with a short connector. A node draws its name and Pod chips in one row when they fit in that width minus 0.36 in. With 1 or 2 nodes, a row that does not fit stacks the chips under the name. With 3 nodes, or with a `hallazgo` band, a node is about 0.6 in tall and only the one-row form fits, so use short Pod names (3 chips of 8 characters fit with `nodo-1`). Each note takes 2 lines at 12 pt. The whole slide still counts against the 65 word limit of lint R4.
- Every slide has `notas` with a full teaching script: ESCENARIO (what to say, an analogy for a beginner, what appears on each click) and DICCIONARIO (exam details, limits, commands and the official documentation URL).
- One idea per slide. Title of 14 words at most that states a conclusion, with 1 to 3 key words marked `[[like this]]`. Body of 65 words at most.
- Give an `id` to every slide a quiz can point to, `cNN-short-name` in English kebab-case, for example `c03-gcs-signed-urls`.
- To send the reader to another slide, write `lámina {lamina:c03-gcs-signed-urls}` in the slide text or the notes, or `lámina {lamina:02-orchestration:c02-eventarc-origin}` for a slide in another deck. The build prints the slide number there. A bare slide id in slide text fails `--check`, since it would print as is, and writing a slide number by hand (such as `lámina 75`) prints a warning.
- Spanish, active voice, no exclamation marks. Never use `;`, `—`, `•`, `·`, `~`, single quotes or the word "cómputo" on a slide. Keep official product names in English.
- Acronyms and English concepts go in `terminos` with a short Spanish definition. The template prints each one as a footnote the first time it appears, at most 3 new terms per slide. A term that never appears on a slide is dropped by the build. Matching ignores URLs, HTTP or CLI paths, `Cloud Run` when matching `RUN`, and `Cloud Run service` when matching Kubernetes `Service`. Add `"glossary_exclude": ["Service"]` on a slide to suppress false positives explicitly.
- Photos must be registered in gcp-pptx-template (`assets/photos/manifest.json`). Their credits go to the notes and `CREDITS.md` automatically.
- Original text only. Explain the course in your own words. Do not paste transcripts.

- A `tabla` cell, a card text or an option must not be only a difficulty or intensity word. The words are Fácil, Media, Medio, Difícil, Baja, Bajo, Alta and Alto, in any case. Write a semaforo cell instead: `{"semaforo": "verde"|"amarillo"|"rojo", "texto": "Fácil"}`. A longer text such as "Alta disponibilidad" is not flagged, and `--check` names the file, the slide id and the element.
- `deck.json` can list `"contexto": [{"concepto": "bus de mensajes", "historia": "c01-esb-hub"}]`. `concepto` is a word or phrase and `historia` is the id of the slide that introduces it. `--check` fails when a slide placed before the `historia` slide shows the concepto, and when the `historia` id does not exist. The `historia` slide and the ones after it may use it. Without the key nothing changes.

## Quiz entries

- `numero` is the question number in `content/question-bank/preguntas.json`. The build copies the question, the options and the images from the bank, in English, exactly as they are.
- `respuesta` is the answer you verified. When it differs from the bank, `evidencia` must link the official documentation that proves it, and the slide shows "La fuente marcaba X" in amber. The report in `docs/reports/` lists every such case for the owner.
- `explicacion` says what the scenario asks and why the right option meets it. 30 to 70 words, Spanish, `[[accent]]` allowed.
- `descartes` argues every wrong option, one Spanish reason per letter (about 15 to 30 words): the mechanism that makes it fail, never only "es incorrecta". The build checks that every wrong letter has one and the right letter has none, and hands each reason to the template as the option's `motivo`, shown under that option on the answer slide. Owner request of 2026-12-09.
- `referencias` lists 1 or 2 slide ids where the concept is explained. The slide shows "Repasa lámina N" buttons to them.
- `titular` is a Spanish question of one line (about 60 characters) that summarizes the scenario.
- Each bank question appears in one place only. The build fails on duplicates.

## Build and check

```bash
python scripts/build_decks.py --check                           # content only
python scripts/build_decks.py --deck 01-foundations --chapter 3 --out <folder>   # one chapter, fast
python scripts/build_decks.py                                   # every deck into decks/ and reports
python scripts/build_decks.py --deck 02-orchestration --where 17,150   # locate slides by number, no render
python scripts/build_decks.py --deck 02-orchestration --probe          # every layout error at once
python scripts/build_decks.py --deck 02-orchestration --only c01-esb-hub --out <folder>/partial.pptx [--png]
```

`--where`, `--probe` and `--only` need `--deck`, use the numbering of the render (quiz answer slides count) and accept any template commit.

A chapter is done when its build reports 0 errors. The lint applies the template rules: footnotes, acronyms, density, contrast, links, forbidden characters, click timing (no quiz answer before its click, no automatic step waiting for a click) and one-line text (footnotes in at most two lines, no word wider than its box). The verbatim exam text is outside those rules.

## Quality, pedagogy and anti-regression

Every deck in `content/` must satisfy these rules (enforced automatically by `scripts/lint_deck.py` and in CI):

1. **Level 0 pedagogy**: Every module opens with a short fundamentals block using everyday analogies before showing YAML, bash or architecture internals. No new technical term appears without prior explanation or a slide footnote. If `exit code 0` ("sale en 0") is mentioned, explain that in operating systems `0` means finished without errors and non-zero means failure.
2. **Two reading passes and session pacing**: Tag each slide or block with `"pasada": 1` (Pasada 1, essential concepts for beginners) or `"pasada": 2` (Pasada 2, advanced details and exam drills), and show estimated study times per chapter on the agenda slide.
3. **Visual coherence**: Never use stock photos that contradict the technical concept (such as hard drives for RAM cache like Memorystore) or outdated console screenshots (older than 18 months, marked `PREVIEW`, or showing a different resource type such as a Job for a Service). For networking, IAM or traffic flow, use structured native visuals (`visual.flujo`, `flujo_eventos`, `maqueta`).
4. **Numeric and technical coherence**: When a title states an exact count ("cuatro pasos", "cinco reglas"), the slide's list or table must match that exact count. When a bug-hunt slide identifies two root causes, its fix must address both.
5. **CLI syntax and question bank hygiene**: Verify exact `gcloud` syntax (spaces around flags, `--` prefix, real GCP regions such as `us-central1` and `asia-southeast1`) and fix inherited OCR typos in `content/question-bank/` before using exam questions.
6. **Every answer argues the wrong options**: a `quiz` entry carries `descartes` and each wrong option of a `prediccion` carries `motivo` (one sentence, about 14 words). `build_decks.py --check` warns with the count of quiz and prediction slides of a deck that still lack them.
7. **Zero-spoiler quizzes and challenges**: Every `quiz`, `prediccion` and `ordena_pasos` separates the question/challenge slide from the answer/solution slide, keeping option letters (`A`-`D`) neutral and unobstructed in both screen and PDF exports. When the study guide promises highlighted key phrases, every `quiz` entry includes `claves`.
8. **Multiline shell syntax and variable consistency**: In multi-line bash/shell commands, every intermediate line followed by a continuation flag or argument must end with `\`, and the final line of a command must never end with `\`. Coupled CLI arguments (`serviceAccount:$SA`, `--role=roles/...`) must not contain stray spaces. In dual code blocks (`caza_error`), the fix must use the same shell variable names declared or referenced in the buggy block rather than introducing undeclared abbreviations. Every command line must fit its terminal in the PDF: split it at a space with ` \` and indent the next line, and put a value longer than a line, such as a service account email or an image path, in a short shell variable. `qa_pdf.py` flags a command the PDF breaks inside a word or a flag.
9. **ES/EN spelling and `En corto` semantic alignment**: Check both Spanish prose and English quiz text for merged words (`bucketin`, `Pub/Subcorre`), missing spaces before `¿`/`¡`, and clipped words (`ecomendación`). Every `En corto` (`resumen`) must match the frequency (`nightly`/`daily`/`weekly`/`monthly`), percentages, HTTP status codes and numeric durations of its English question stem.
10. **PPTX width budget and zero unintended truncation**: Mockup sidebar labels (`maqueta.menu`), `completa_comando` flag pills and table headers must fit within their `.pptx` box widths without literal or rendered `…` / `...` truncation or horizontal overlaps.
11. **Forward beginner context in code examples**: When a code block uses a Google Cloud service that will be covered in depth in a later chapter (for example Pub/Sub inside Chapter 2 Identity), include a 1-line beginner note (`nota` on `codigo_paso` or beside the code) explaining what that service is in plain words.
