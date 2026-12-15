# HipLocal deck writer brief: deck 10-hiplocal

The HipLocal case study questions need several modules, so they go to a separate cross-module deck (`docs/goals.md`). The deck follows no course of path 82: it reads the official case, then each chapter takes one kind of decision with services that modules 01 to 09 already teach. The whole deck lands in one pull request, without a pilot (owner decision of 2026-12-14 for modules 08 and 09, applied here). One writer per chapter group. Read first:

- `docs/specs/hiplocal-facts.md`: the case summary (section 1), the exam status and the framing sentence (section 2), origins (3), concepts (4), the 18 questions with distractor reasons (5), slides of earlier decks to recall by id (6), analogies and term ownership (7), images (8), UNVERIFIED items (9), the chapter plan (10) and the only commands allowed on slides (11). Items under UNVERIFIED never go on a slide.
- `docs/specs/module-03-brief.md`, sections "Owner rules that apply to every block" and "Slide rules": they apply here unchanged, except that the running case is HipLocal itself.
- `docs/specs/deck-sources.md` and `docs/specs/slide-style.md`: the field rules the build enforces and the look of every concept slide.
- `docs/specs/module-07-chapters-brief.md`, sections "How to work", "Mechanics", "Quiz" and "Done when": they apply here with the names below.
- `docs/specs/module-09-brief.md`: the most recent brief, for the shape of a finished chapter.

## Owner decisions

- Running case: HipLocal, the community app of the official case study (https://services.google.com/fh/files/blogs/master_case_study_hiplocal.pdf). Paraphrase the case in Spanish, never copy it. The question stems stay verbatim in English.
- Framing, once on the chapter 1 case slide: HipLocal is a historical case study. The current exam guide does not mention case studies, but the services the case makes you choose are still in it (facts section 2). Never claim the exam has or has no case questions.
- Recommended options of the research apply without asking (owner rule of 2026-12-13): Q47 is retired (ambiguous today, every compute option scales on its own). Q169 stays with a visible note in its explanation: today you attach the service account and export no key. Q43, Q44, Q49, Q82, Q167, Q186 and Q189 keep the bank answer with the visible note of facts section 5.
- Reuse the template mechanics that exist. No new layout.
- Teach only the current way and the current names: Sensitive Data Protection (antes Cloud DLP), Cloud Run functions, Ops Agent, Firestore in Datastore mode, Managed Service for Apache Spark (Dataproc), regional Cloud SQL HA.
- The study plan has no exam date. Never ask the learner for one.

## Files

| Chapter | Chapter file | Block folder | Ids | Writer |
|---|---|---|---|---|
| 1 Leer el caso HipLocal | `content/10-hiplocal/01-read-the-case.json` | `content/10-hiplocal/01-read-the-case/` | `c01-...` | A |
| 2 Cómputo que escala solo | `content/10-hiplocal/02-compute.json` | `content/10-hiplocal/02-compute/` | `c02-...` | A |
| 3 Estado y datos | `content/10-hiplocal/03-state-data.json` | `content/10-hiplocal/03-state-data/` | `c03-...` | B |
| 4 Red, acceso y privacidad | `content/10-hiplocal/04-network-access.json` | `content/10-hiplocal/04-network-access/` | `c04-...` | C |
| 5 Lanzar, medir y prometer | `content/10-hiplocal/05-release-observe.json` | `content/10-hiplocal/05-release-observe/` | `c05-...` | D |
| 6 Repaso integrador | `content/10-hiplocal/06-case-review.json` | none | `c06-...` | E, after the others |

Copy the shape of `content/09-apis/03-publish-apis.json` and its block files: `notas_portadilla`, `terminos`, `bloques` as paths to one JSON file per block, and `quiz`. In `content/10-hiplocal/deck.json`, delete only the `"pendiente": true` line of your own chapters. Edit nothing else outside your chapter files and block folders. Do not edit `content/question-bank/`.

## How to work

1. Your worktree starts from main. First run `git fetch origin` and `git reset --hard origin/feat/hiplocal-deck`.
2. Set `GCP_PPTX_TEMPLATE=C:\my_drive\Portafolio\gcp-pptx-template`. That clone is on the commit the lock pins. Do not change it or commit to it.
3. Build in your own scratch folder, never a shared one: `python scripts/build_decks.py --check`, then `python scripts/build_decks.py --deck 10-hiplocal --chapter N --out <your scratch folder>` (if `--chapter` fails, build the whole deck), then `--answers`. `--probe` lists every layout error at once. When the build prints more than 12 problems it shows only 3 examples per rule: read the full list in the report file it names. Also run `python scripts/build_decks.py --deck 10-hiplocal --wraps`, it is not part of the build. Run `python scripts/lint_deck.py --deck 10-hiplocal`.
4. `--only <ids> --png` renders a few slides to look at. Look at every slide you wrote at least once. Close PowerPoint afterwards. Do not run `qa_pdf.py`: the coordinator runs it on the full deck.
5. Commit only your files, in small commits with Conventional Commits messages, for example `feat(10-hiplocal): write chapter 3 block on Spanner`. Do not commit `decks/10-hiplocal.pptx`. Do not push.
6. Your own report of 0 errors is not evidence: the coordinator rebuilds. Paste the last lines of the build output in your final report.

## Order in the deck and references

Never write a slide number by hand. Point with `lámina {lamina:c03-spanner-global}` in this deck and `lámina {lamina:01-foundations:c03-spanner-intro}` in another deck. Facts section 6 lists the slides of decks 01 to 09 to recall by id. A term an earlier deck defines gets no new definition: recall it in one line with its slide link. Every quiz `referencias` entry names a slide of this deck that teaches the deciding idea, and the explanation may add the earlier deck's slide.

## What each chapter owns

Teach a topic only in the chapter that owns it. Elsewhere, recall it in one line and point to the owning slide.

- Chapter 1: the case as a brief (the neighborhood festival analogy), the six facts of today's environment and the pain each one causes, the seven business requirements (the seventh has parts a and b) and the six technical requirements, how to read a case question (underline the requirement that decides), and the framing slide. Terms owned: "caso de estudio", "requisito de negocio", "requisito técnico".
- Chapter 2: why manual scaling hurts HipLocal (C12, C15), recall App Engine, Cloud Run, Knative serving and GKE autoscaling, and a decision tree for HipLocal's APIs today. Q43 with the note "Hoy elegirías Cloud Run". Q47 is retired: do not ask it.
- Chapter 3: origins of Spanner, BigQuery, Bigtable, Firestore and Dataproc (facts O1 to O9), Spanner for global state, regional Cloud SQL HA that you must turn on, BigQuery for user activity, Bigtable and Firestore as distractors, and the store decision for each HipLocal need.
- Chapter 4: VPC auto and custom mode (the bank's "manual subnets" is custom mode), Cloud Interconnect, firewall rules with network tags (commands G1 and G2), IAP (recall), Cloud Endpoints versus Apigee and API Gateway (recall 09-apis), service accounts without keys (recall 01-foundations), and Sensitive Data Protection with de-identification. Terms owned: "VPC modo personalizado", "VPC modo automático", "etiqueta de red", "Cloud Interconnect", "Sensitive Data Protection", "desidentificación".
- Chapter 5: unit tests as the first gate (recall), traffic splitting (recall), the Firestore emulator for local tests (command G3, term owned "emulador de Firestore"), Ops Agent and logs (the legacy Logging agent ended support on 2026-09-28), SLI, SLO and error budget (recall 01-foundations `c08-slo`).
- Chapter 6: every requirement mapped to the service chosen in chapters 2 to 5, drawn as cards with icons (no text table), the two integrator questions, the five question pairs of facts section 5 as spaced review, and own cumulative questions.

## Words that collide

- "Caso" alone means the HipLocal case study. Say "caso de uso" for a use case.
- "Requisito de negocio" and "requisito técnico" are the two lists of the case. Never mix them on one slide without saying which list each item comes from.
- "Manual subnets" in Q45 is the custom mode of a VPC. Teach both words once in chapter 4.
- "Estado" is the data the app must keep between requests (state). A "sesión" is short-lived state in a cache. Chapter 3 says so once.
- "Cloud Functions" in a stem is Cloud Run functions today (recall `03-functions`).
- "Agente de Logging" in Q44 is the legacy agent. Today it is the Ops Agent.

## Analogies

Use the images of facts section 7, one per concept, the same way everywhere. Chapter 1 introduces the festival brief. Chapters 2 to 6 reuse it and add only their own images. Never reuse an image of an earlier deck (copy shop, stadium, thermostat, hotel, parking guard).

## Mechanics

Each chapter uses at least two of `anatomia_pregunta`, `arbol_decision`, `mito_realidad`, `detective_sintomas`, `flujo_eventos`, `caza_error`, `completa_comando`, `terminal_paso`, `ordena_pasos` and `codigo_paso`. Suggested:

- Chapter 1: `anatomia_pregunta` (an own HipLocal style stem, the deciding requirement highlighted) and `mito_realidad` (ideas about case questions).
- Chapter 2: `detective_sintomas` (night alerts and manual deploys point to managed scaling) and `arbol_decision` (which compute for HipLocal's APIs).
- Chapter 3: `arbol_decision` (which store for each need) and `mito_realidad` (Cloud SQL HA turns itself on: myth).
- Chapter 4: `flujo_eventos` (an employee reaches an internal app through IAP) and `caza_error` or `completa_comando` with command G2.
- Chapter 5: `ordena_pasos` (unit tests, build, split traffic, watch the SLO) and `detective_sintomas` (logs, metrics or traces for each symptom).
- Chapter 6: `anatomia_pregunta` and `arbol_decision`.

Fields and limits are in `gcp-pptx-template/docs/guia-usuario.md`, section "3 bis". A `prediccion` at most every 6 slides, and every wrong prediction option carries `motivo`.

## Quiz

| Chapter | Bank questions, in this order | Own questions |
|---|---|---|
| 1 | none | 2, ids `m10-c1-q1` and up |
| 2 | 43 (A) | 2 |
| 3 | 83 (A), 50 (C), 186 (B), 48 (C), 80 (A) | none |
| 4 | 45 (A), 81 (C), 46 (D), 169 (C, note), 82 (B), 49 (C) | none |
| 5 | 44 (B), 168 (A), 187 (B) | 1 |
| 6 | 189 (D), 167 (C) | 2 or 3 cumulative |

Every entry follows the "Quiz" section of `docs/specs/module-07-chapters-brief.md`: `titular`, `resumen`, `claves`, `respuesta`, `explicacion`, `descartes`, `referencias`, `notas` and `evidencia`, with the distractor reasons of facts section 5. Every term, service and distractor a question uses is taught or recalled on a visible slide before it. No run of 3 or more answers with the same letter in a chapter's quiz or in its predictions. Own questions are written like the exam: a short English scenario about HipLocal with a constraint from the case, 4 options of similar length, one correct, verified against the facts file.

## Done when

- The chapter builds with 0 lint errors in the full problem list, `--check` passes, `--answers` shows each answer matching its explanation, `--wraps` reports no cut command and `lint_deck.py` reports 0 errors.
- Every fact on a slide is in the facts file or in an official page cited in the slide's DICCIONARIO.
- The notes of each slide have ESCENARIO and DICCIONARIO.
- Every concept slide has an icon on every item and a "Concepto clave" band. A slide that cannot hold its band within 65 words is split, never trimmed.
