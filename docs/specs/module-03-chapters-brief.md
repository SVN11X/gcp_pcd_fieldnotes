# Module 03 writer brief: chapters 2 to 6

Chapter 1 is written and reviewed twice. This brief adds chapters 2 to 5, one writer each, and chapter 6, written by the coordinator. Read `docs/specs/module-03-brief.md` first: its sections "Owner rules that apply to every block", "Slide rules" and "The running case: Boletería" apply here unchanged, including the lessons from the pilot review.

## Files

| Chapter | Chapter file | Block folder | Ids |
|---|---|---|---|
| 2 Disparadores y conexiones | `content/03-functions/02-triggers.json` | `content/03-functions/02-triggers/` | `c02-...` |
| 3 Acceso y seguridad | `content/03-functions/03-security.json` | `content/03-functions/03-security/` | `c03-...` |
| 4 Bases de datos | `content/03-functions/04-databases.json` | `content/03-functions/04-databases/` | `c04-...` |
| 5 Buenas prácticas | `content/03-functions/05-best-practices.json` | `content/03-functions/05-best-practices/` | `c05-...` |
| 6 Integración | `content/03-functions/06-integration.json` | `content/03-functions/06-integration/` | `c06-...` |

Copy the shape of `content/03-functions/01-introduction.json` and its block files: `notas_portadilla`, `terminos`, `bloques` as paths to one JSON file per block, and `quiz`. `deck.json` already lists every chapter. Edit only your chapter file and your block folder.

Check your chapter alone with `python scripts/build_decks.py --deck 03-functions --chapter N --out <temp folder>` and `python scripts/build_decks.py --deck 03-functions --answers`. The full `--check` fails until every chapter exists.

## What each chapter owns

Teach a topic only in the chapter that owns it. Elsewhere, recall it in one slide or one line of notes and name the owning slide id.

- Chapter 2: trigger types, Eventarc triggers and event types, event filters and trigger location, the trigger service account, Workflows calling functions, and private networking: Direct VPC egress (current, recommended) and the Serverless VPC Access connector (the course version, one line). Retries get one line that points to chapter 5.
- Chapter 3: who may invoke (Cloud Run Invoker, allUsers, authentication by default), calls between services with ID tokens, the runtime service account and least privilege, ingress settings, VPC Service Controls if the course covers it, and CMEK. Egress points to chapter 2. Secrets point to chapter 4.
- Chapter 4: Memorystore (its VPC path recalls chapter 2), Firestore and its triggers, Secret Manager (the course teaches it here), Cloud SQL connections and pools created in global scope, and BigQuery remote functions (the Invoker grant recalls chapter 3).
- Chapter 5: idempotency, always ending the request, retries and how to stop endless retries, cold starts, minimum instances, global scope and lazy initialization (recall the chapter 4 pool slide), memory, CPU and concurrency, and the course closing.
- Chapter 1 slides to recall by id: `c01-scale-to-zero` (scaling to zero), `c01-concurrency`, `c01-runtime-identity`, `c01-deploy-roles`, `c01-http-function`, `c01-event-function`, `c01-background-bug`, `c01-local-framework`, `c01-names-translator`.
- Module 02 slides to recall by number instead of teaching again: Pub/Sub origin #74, Eventarc origin #75, Google event brokers #77, Eventarc sources #125, Eventarc event flow #126, CloudEvents origin #127, Workflows origin #139. Pub/Sub internals wait for module 05.

## Analogies

One analogy per concept, used the same way in every chapter. Chapter 1 already owns the smart bulb (functions and scaling), the vending machine (HTTP function), the kitchen ticket printer (deploy), the recipe and taste test (lab and tests), the messenger (background work), the building door (entry point) and the doorbell (storage trigger). Do not reuse them for something else.

- Chapter 2: a post office sorting center for Eventarc (each notice goes to the box of its type), and an inner corridor of a building for private networking.
- Chapter 3: a guard with a guest list for the Invoker role, an employee badge for the service account, and your own padlock key for CMEK.
- Chapter 4: a safe for Secret Manager, taxis waiting at a stand for a connection pool, and a notebook that rings when someone writes in it for Firestore triggers.
- Chapter 5: the elevator button that does not call twice for idempotency, and a pilot light that stays on for minimum instances.

## Terms

Do not define again a term that chapter 1 defines: AWS, FaaS, serverless, evento, instancia, arranque en frío, webhook, Cloud Run, Pub/Sub, Eventarc, CloudEvent, gcloud, Terraform, bucket, disparador, Cloud Storage, Firebase, Firestore, HTTP, HTTPS, background, Functions Framework, punto de entrada, vCPU, GiB, revisión, IoT, Flask, curl, Cloud Tasks, Cloud Build, Artifact Registry, buildpacks, imagen, cuenta de servicio, actAs, entry point, runtime, IDE, stage bucket, Cloud Shell, token, service agent, Mocha, Sinon, mock, trigger-bucket, Node.js, QR. New shared terms belong to one chapter: VPC and Workflows to chapter 2, IAM, ID token, ingress and CMEK to chapter 3, Secret Manager, Memorystore, Cloud SQL and BigQuery to chapter 4, idempotente and instancias mínimas to chapter 5.

## Mechanics

Each chapter uses its new mechanic at least once and at least two of `caza_error`, `terminal_paso`, `linea_instancias` and `anatomia_pregunta`. Fields and limits are in `gcp-pptx-template/docs/guia-usuario.md`, section "3 bis".

- Chapter 2: `completa_comando` (a real command with one blank `____`).
- Chapter 3: `matriz_permisos` (who can call what, one cell per click).
- Chapter 4: `ordena_pasos` (shuffled steps, `desorden` gives the shown order).
- Chapter 5: `mito_realidad` (3 or 4 statements, mixing myths and facts).

A `prediccion` at most every 6 slides, as in chapter 1. Pauses are added by the build.

## Labs

Chapter 2 walks through lab 621687 "Connect Cloud Run Functions" and chapter 4 through lab 621697 "Integrate Cloud Run Functions with Firestore", each as a walkthrough plus a final "hazlo tú" checklist with the checkpoints and points exactly as the lab text shows them. Use the lab's own language. Commands come verbatim from the lab. Outputs only when the lab text prints them, trimmed, with `"nota_salida": "Salida resumida del laboratorio"`. Do not teach a lab workaround that no doc explains.

## Quiz

| Chapter | Questions |
|---|---|
| 2 | bank 125, 129, 212, 249, 339 |
| 3 | bank 42, 96, 126, 183, 243, 352, 303, 199 |
| 4 | bank 117, 241, 361, 188 |
| 5 | 4 own questions, ids `m03-c5-q1` to `m03-c5-q4` |

Every entry has `titular`, `resumen` (one Spanish line), `claves` (up to 3 phrases copied from the English stem), `respuesta` (the answer that is true today), `explicacion` (40 to 90 words), `referencias` (1 or 2 slide ids that teach the concept), `notas` and `evidencia` (an official URL). When the bank marks another answer, keep the verified one: the build shows "la fuente marcaba X" in amber. Bank 42, 126, 183 and 361 need this check: their bank answers or explanations disagree with the current docs.

An own question (`deck-sources.md`) is written like the exam: a short English scenario with a constraint ("least operational effort", "without changing code"), 4 options of similar length, one correct, and distractors that are real Google Cloud features used in the wrong place. Each needs `evidencia` with the page that proves the answer.

## Done when

- `--chapter N` builds with 0 lint errors and `--answers` shows each answer matching its explanation.
- Every fact on a slide is in the research notes given to you or in an official page cited in the slide's DICCIONARIO.
- The notes of each slide have ESCENARIO and DICCIONARIO, and the course version of an outdated fact is one line of notes.
