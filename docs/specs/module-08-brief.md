# Module 08 writer brief: Develop Serverless Applications on Cloud Run

Module 08 follows course_templates/741: four labs and a challenge lab. The whole module lands in one pull request, without a pilot (owner decision of 2026-12-14). One writer per chapter. The coordinator writes chapter 6, joins the branches, builds the full deck and runs `qa_pdf.py`. Read first:

- `docs/specs/module-08-facts.md`: verified facts with quotes and URLs, errata, the bank questions, overlap with earlier decks (section 6), analogies and term ownership (section 7), images (section 8), UNVERIFIED items (section 9) and the block plan per chapter (section 10). Section 10 is your slide list. Items under UNVERIFIED never go on a slide.
- `docs/specs/module-03-brief.md`, sections "Owner rules that apply to every block" and "Slide rules": they apply here unchanged, except that the running case is Copistería.
- `docs/specs/deck-sources.md` and `docs/specs/slide-style.md`: the field rules the build enforces and the look of every concept slide.
- `docs/specs/module-07-chapters-brief.md`, sections "How to work", "Mechanics", "Labs", "Quiz" and "Done when": they apply here with the module 08 names below.

## Owner decisions

- Running case Copistería: a neighborhood print and copy shop that turns customer documents into PDFs, takes orders and serves prices to partners. It stays on documents, because FotoLab (deck 04) already owns photos and RutaExpress (deck 05) owns deliveries. The lab's own story stays in one line of notes.
- One chapter per lab. Chapter 5 is the challenge lab taught as `reto_pistas`. Chapter 6 is the integrator with the exam topics beyond the labs.
- Reuse the template mechanics that exist. No new layout.
- Teach only the current way of the official docs. The lab's own command goes in one line of notes as the course version.
- Recommended options of the research apply without asking (owner rule of 2026-12-13): Q153 and Q155 are retired from this module (facts section 5). Q153 tests the retired name "Cloud Run for Anthos" and Q155 depends on a missing diagram. The bank keeps both.
- The study plan has no exam date. Never ask the learner for one.

## Files

| Chapter | Chapter file | Block folder | Ids | Lab |
|---|---|---|---|---|
| 1 De Word a PDF con eventos | `content/08-serverless/01-pdf-events.json` | `content/08-serverless/01-pdf-events/` | `c01-...` | GSP644 |
| 2 Pedidos que sobreviven a una caída | `content/08-serverless/02-resilient-async.json` | `content/08-serverless/02-resilient-async/` | `c02-...` | GSP650 |
| 3 Una API REST en Go | `content/08-serverless/03-go-rest-api.json` | `content/08-serverless/03-go-rest-api/` | `c03-...` | GSP761 |
| 4 PDFs con Go y Cloud Run | `content/08-serverless/04-go-pdfs.json` | `content/08-serverless/04-go-pdfs/` | `c04-...` | GSP762 |
| 5 Reto del laboratorio | `content/08-serverless/05-challenge.json` | `content/08-serverless/05-challenge/` | `c05-...` | GSP328 |
| 6 Repaso integrador Copistería | `content/08-serverless/06-module-review.json` | none | `c06-...` | none |

Copy the shape of `content/07-kubernetes/03-pods-services.json` and its block files: `notas_portadilla`, `terminos`, `bloques` as paths to one JSON file per block, and `quiz`. In `content/08-serverless/deck.json`, delete only the `"pendiente": true` line of your own chapter. Edit nothing else outside your chapter file and block folder. Do not edit `content/question-bank/`.

## How to work

1. Your worktree starts from main. First run `git fetch origin` and `git reset --hard origin/feat/module-08`.
2. Set `GCP_PPTX_TEMPLATE=C:\my_drive\Portafolio\gcp-pptx-template`. That clone is on the commit the lock pins. Do not change it or commit to it.
3. Build in your own scratch folder, never a shared one: `python scripts/build_decks.py --check`, then `python scripts/build_decks.py --deck 08-serverless --chapter N --out <your scratch folder>`, then `--answers`. `--probe` lists every layout error at once. When the build prints more than 12 problems it shows only 3 examples per rule: read the full list in the report file it names. Also run `python scripts/build_decks.py --deck 08-serverless --chapter N --wraps` (commands cut mid-token in the PDF), it is not part of the build.
4. `--only <ids> --png` renders a few slides to look at. Close PowerPoint afterwards. Do not run `qa_pdf.py`: the coordinator runs it on the full deck.
5. Commit only your files, in small commits with Conventional Commits messages, for example `feat(08-serverless): write chapter 2 block on dead-letter topics`. Do not commit `decks/08-serverless.pptx`.
6. Your own report of 0 errors is not evidence: the coordinator rebuilds. Paste the last lines of the build output in your final report.

## Order in the deck and references

Never write a slide number by hand. Point with `lámina {lamina:c02-dead-letter}` in this deck and `lámina {lamina:05-cloud-run:c02-s2s-flow}` in another deck. Section 6 of the facts file lists the slides of decks 01 to 07 to recall by id. Deck 05 is the closest one: read its chapter index before writing. A term an earlier deck or chapter defines gets no new definition: recall it in one line.

## What each chapter owns

Teach a topic only in the chapter that owns it. Elsewhere, recall it in one line and point to the owning slide.

- Chapter 1: the Copistería case, a container with headless LibreOffice, Cloud Storage notifications (`OBJECT_FINALIZE`, notification configuration, delivery guarantees), push subscriptions with an OIDC token, the Pub/Sub service agent, the acknowledgment deadline, two buckets so a finished PDF never triggers a new order, `/tmp` in memory and the memory limit, and locking the service so only the push subscription can call it.
- Chapter 2: why decouple, breaking the email service on purpose, the retry policy and push backoff, negative acknowledgment, message retention, dead-letter topics and their permissions, exactly-once limits, at-least-once with idempotent handlers (recall deck 02), with Q157.
- Chapter 3: Go in one slide for beginners (package, function, error value), a REST API in Go on Cloud Run reading Firestore, the `PORT` variable, JSON responses, Go errors and security (command injection, input checks), with own questions.
- Chapter 4: the same PDF chain in Go, the Dockerfile, memory and concurrency for a heavy converter, and the file that never converts (poison message, dead-letter recall, retries that never end).
- Chapter 5: the challenge lab GSP328 with hints in three levels, staging public and production private with `roles/run.invoker` and the audience of the ID token. It teaches nothing new: every hint points to the chapter 1 to 4 slide or the deck 05 slide that teaches it. Keep the lab's exact resource names. Every hint and its solution go on separate slides.
- Chapter 6 (coordinator): the journey of one file through every piece, choosing protocol and deployment with Q331 and Q225, hybrid and renamed names, spaced review and own cumulative questions.

## Words that collide

- "Notification" is a Cloud Storage notification configuration. A Pub/Sub message is not a notification. Say "aviso" only in analogies.
- "Push" is a Pub/Sub subscription type. Do not use it for `docker push` or `git push` without the tool name.
- "Subscription" is always a Pub/Sub subscription in this deck, never a billing plan.
- "Revision" and "tag" are Cloud Run terms owned by deck 05. A Docker tag is "tag de imagen".
- "Retry" in Pub/Sub (retry policy) and in Eventarc are configured differently. Doc conflict 1 of the facts file: never state a default for Eventarc retries.
- Cloud Run for Anthos is Knative serving on GKE Enterprise. Anthos Service Mesh is Cloud Service Mesh. Cloud Functions is Cloud Run functions. Container Registry is gone.

## Analogies

Use the images of section 7 of the facts file, one per concept, the same way everywhere. Chapter 1 introduces the staff who come only when a customer is at the counter, the cubicle with its own photocopier, the two trays, the bell, the order board, the clerk with a stamped badge, the 10 second wait and the scratch desk. Chapters 2 to 5 reuse them and add only their own.

## Mechanics

Each chapter uses at least two of `caza_error`, `terminal_paso`, `codigo_paso`, `anatomia_pregunta`, `ordena_pasos`, `mito_realidad`, `completa_comando`, `arbol_decision`, `flujo_eventos` and `detective_sintomas`. Suggested:

- Chapter 1: `flujo_eventos` (upload, notification, push, convert, processed bucket) and `terminal_paso` (`gcloud storage buckets notifications create`).
- Chapter 2: `detective_sintomas` (messages that come back again and again) and `completa_comando` (dead-letter flags of `gcloud pubsub subscriptions create`).
- Chapter 3: `codigo_paso` (the Go handler) and `caza_error` (an unchecked Go error or a command built from a file name).
- Chapter 4: `codigo_paso` (the Go converter) and `mito_realidad` (more memory always fixes a slow converter).
- Chapter 5: `reto_pistas`.
- Chapter 6: `arbol_decision` (REST, gRPC or events).

Fields and limits are in `gcp-pptx-template/docs/guia-usuario.md`, section "3 bis". A `prediccion` at most every 6 slides, and every wrong prediction option carries `motivo`.

## Quiz

| Chapter | Bank questions | Own questions |
|---|---|---|
| 1 | none | 3 or 4, ids `m08-c1-q1` and up |
| 2 | 157 (B) | 2 or 3 |
| 3 | none | 3 or 4 |
| 4 | none | 2 or 3 |
| 5 | none | 3 or 4 that combine chapters 1 to 4 |
| 6 | 331 (A), 225 (B) | spaced review and cumulative questions |

Every entry follows the "Quiz" section of `docs/specs/module-07-chapters-brief.md`: `titular`, `resumen`, `claves`, `respuesta`, `explicacion`, `descartes`, `referencias`, `notas` and `evidencia`, with the distractor reasons of facts section 5. Every term, service and distractor a question uses is taught on a visible slide before it. No run of 3 or more answers with the same letter in a chapter's quiz or in its predictions. Own questions are written like the exam: a short English scenario with a constraint, 4 options of similar length, one correct.

## Done when

- `--chapter N` builds with 0 lint errors in the full problem list, `--check` passes, `--answers` shows each answer matching its explanation and `--wraps` reports no cut command.
- Every fact on a slide is in the facts file or in an official page cited in the slide's DICCIONARIO.
- The notes of each slide have ESCENARIO and DICCIONARIO, and the course version of an outdated fact is one line of notes.
- Every concept slide has an icon on every item and a "Concepto clave" band. A slide that cannot hold its band within 65 words is split, never trimmed.
