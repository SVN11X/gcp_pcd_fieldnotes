# Module 09 writer brief: Develop and Secure APIs with Apigee X

Module 09 follows course_templates/714, the last course of the Professional Cloud Developer path: five labs and a challenge lab. The whole module lands in one pull request, without a pilot (owner decision of 2026-12-14). One writer per chapter. The coordinator writes chapter 7, joins the branches, builds the full deck and runs `qa_pdf.py`. Read first:

- `docs/specs/module-09-facts.md`: verified facts with quotes and URLs, errata, the ten bank questions, overlap with earlier decks (section 6), analogies and term ownership (section 7), images (section 8), UNVERIFIED items (section 9) and the block plan per chapter (section 10). Section 10 is your slide list. Items under UNVERIFIED never go on a slide.
- `docs/specs/module-03-brief.md`, sections "Owner rules that apply to every block" and "Slide rules": they apply here unchanged, except that the running case is FeriaVecinal.
- `docs/specs/deck-sources.md` and `docs/specs/slide-style.md`: the field rules the build enforces and the look of every concept slide.
- `docs/specs/module-07-chapters-brief.md`, sections "How to work", "Mechanics", "Labs", "Quiz" and "Done when": they apply here with the module 09 names below.

## Owner decisions

- Running case FeriaVecinal: a neighborhood farmers' market cooperative whose stock and orders API (`feria-v1`) serves partner delivery apps. The lab's SimpleBank and Cymbal Shops stay as the official story in one line of notes.
- One chapter per lab. Chapter 6 is the challenge lab taught as `reto_pistas`. Chapter 7 is the integrator with the exam topics beyond the labs.
- Reuse the template mechanics that exist. No new layout.
- Teach only the current way of the official docs. The lab's own command or name goes in one line of notes as the course version.
- Recommended options of the research apply without asking (owner rule of 2026-12-13): Q347 is answered D, not the bank key C (facts section 5). Its explanation says "la fuente marcaba C" and why.
- The study plan has no exam date. Never ask the learner for one.

## Files

| Chapter | Chapter file | Block folder | Ids | Lab |
|---|---|---|---|---|
| 1 Explorar APIs en Google Cloud | `content/09-apis/01-explore-apis.json` | `content/09-apis/01-explore-apis/` | `c01-...` | GSP294 |
| 2 Tu primer proxy de Apigee | `content/09-apis/02-apigee-proxy.json` | `content/09-apis/02-apigee-proxy/` | `c02-...` | GSP842 |
| 3 Publicar APIs | `content/09-apis/03-publish-apis.json` | `content/09-apis/03-publish-apis/` | `c03-...` | GSP843 |
| 4 Proteger APIs | `content/09-apis/04-secure-apis.json` | `content/09-apis/04-secure-apis/` | `c04-...` | GSP844 |
| 5 Servicios de Google Cloud desde Apigee | `content/09-apis/05-cloud-services.json` | `content/09-apis/05-cloud-services/` | `c05-...` | GSP845 |
| 6 Reto del laboratorio | `content/09-apis/06-challenge.json` | `content/09-apis/06-challenge/` | `c06-...` | GSP363 |
| 7 Repaso integrador FeriaVecinal | `content/09-apis/07-module-review.json` | none | `c07-...` | none |

Copy the shape of `content/07-kubernetes/03-pods-services.json` and its block files: `notas_portadilla`, `terminos`, `bloques` as paths to one JSON file per block, and `quiz`. In `content/09-apis/deck.json`, delete only the `"pendiente": true` line of your own chapter. Edit nothing else outside your chapter file and block folder. The bank fixes of the facts file are already applied (commit 8b89151): do not edit `content/question-bank/`.

## How to work

1. Your worktree starts from main. First run `git fetch origin` and `git reset --hard origin/feat/module-09`.
2. Set `GCP_PPTX_TEMPLATE=C:\my_drive\Portafolio\gcp-pptx-template`. That clone is on the commit the lock pins. Do not change it or commit to it.
3. Build in your own scratch folder, never a shared one: `python scripts/build_decks.py --check`, then `python scripts/build_decks.py --deck 09-apis --chapter N --out <your scratch folder>`, then `--answers`. `--probe` lists every layout error at once. When the build prints more than 12 problems it shows only 3 examples per rule: read the full list in the report file it names. Also run `python scripts/build_decks.py --deck 09-apis --chapter N --wraps` (commands cut mid-token in the PDF), it is not part of the build.
4. `--only <ids> --png` renders a few slides to look at. Close PowerPoint afterwards. Do not run `qa_pdf.py`: the coordinator runs it on the full deck.
5. Commit only your files, in small commits with Conventional Commits messages, for example `feat(09-apis): write chapter 3 block on API products`. Do not commit `decks/09-apis.pptx`.
6. Your own report of 0 errors is not evidence: the coordinator rebuilds. Paste the last lines of the build output in your final report.

## Order in the deck and references

Never write a slide number by hand. Point with `lámina {lamina:c02-proxy-facade}` in this deck and `lámina {lamina:05-cloud-run:c02-s2s-flow}` in another deck. Section 6 of the facts file lists the slides of decks 01 to 07 to recall by id. A term an earlier chapter defines gets no new definition: recall it in one line.

## What each chapter owns

Teach a topic only in the chapter that owns it. Elsewhere, recall it in one line and point to the owning slide.

- Chapter 1: what an API is, REST resources and standard methods, the API Library, API keys and their restrictions, calling Cloud Storage with curl and an access token, and the API product family map (Apigee, Apigee hybrid, API Gateway, Cloud Endpoints, API hub) with Q236.
- Chapter 2: Apigee origin, organization, environment, environment group, hostname, eval org, instance, API proxy as a facade, ProxyEndpoint and TargetEndpoint, base path, revision, flows (PreFlow, conditional flow, PostFlow, PostClientFlow), policies, shared flows and FlowCallout, flow variables and conditions, calling a private Cloud Run service with `GoogleIDToken`, ServiceCallout, ExtractVariables, AssignMessage, the JavaScript policy, LookupCache and PopulateCache, property sets and KVM, TargetServer and regions with Q281 and Q317.
- Chapter 3: API products, developers, apps, consumer keys, VerifyAPIKey, Quota and its counters, ResetQuota, CORS in Apigee (recall the 03-functions preflight slides) and the developer portal, with Q307 and Q375.
- Chapter 4: OAuth client credentials with JWT in Apigee, SpikeArrest versus Quota, `private.` variables and the Debug mask, Debug as the renamed Trace, fault rules and RaiseFault, and edge security (Cloud Armor as a concept for the first time in the guide, WAAP) with Q336 and Q347.
- Chapter 5: a proxy without a backend, `GoogleAccessToken`, PublishMessage to Pub/Sub, MessageLogging to Cloud Logging in PostClientFlow, the Natural Language call of the lab, API Analytics and the Apigee IAM roles with Q294.
- Chapter 6: the challenge lab GSP363 with hints in three levels. It teaches nothing new: every hint points to the chapter 1 to 5 slide that teaches it. Keep the lab's exact resource names, the checks look for them. Every hint and its solution go on separate slides.
- Chapter 7 (coordinator): the journey of one order through every piece, the product decision tree with Q107, versioning, cache and backoff with Q305, the renamed names review, spaced review and own cumulative questions.

## Words that collide

- "API gateway" in lowercase is a product category. "API Gateway" is a Google Cloud product. Kubernetes "Gateway API" (07 chapter 5) is a third thing: recall `{lamina:07-kubernetes:c05-gateway-roles}` once in chapter 1 so the three never mix.
- "Apigee X" is the course name. Today's docs say "Apigee". Write "Apigee" on slides and say once, in chapter 1 notes and chapter 2, that the course calls it Apigee X.
- "Trace" is now "Debug". Debug v1 was turned down on January 20, 2026.
- "Revision" is a new edition of one proxy. "Version" (v1, v2) is the contract partners rely on. Never use one for the other.
- "Environment" in Apigee is the place a proxy revision is deployed. Do not use the word for anything else in this deck.
- "Product" alone means an API product. Say "producto de Google Cloud" for the cloud products.
- "Key": the consumer key of an Apigee app and a Google Cloud API key are different things. Chapter 3 says so once.
- Cloud Functions is Cloud Run functions (recall deck 03).

## Analogies

Use the images of section 7 of the facts file, one per concept, the same way everywhere. Chapter 1 introduces the order window and the membership number. Chapter 2 introduces the reception desk, the front counter and back door, the stamps, the shared routine, the halls and the street sign, the printed editions, the phone call plus whiteboard, the notice and the locked drawer. Chapters 3 to 6 reuse them and add only their own.

## Mechanics

Each chapter uses at least two of `caza_error`, `terminal_paso`, `codigo_paso`, `anatomia_pregunta`, `ordena_pasos`, `mito_realidad`, `completa_comando`, `arbol_decision`, `flujo_eventos` and `detective_sintomas`. Suggested:

- Chapter 1: `terminal_paso` (curl to the Cloud Storage JSON API) and `completa_comando` (`gcloud services api-keys create`).
- Chapter 2: `flujo_eventos` (a request through the flows) and `codigo_paso` (the ServiceCallout and cache policies).
- Chapter 3: `ordena_pasos` (product, developer, app, key) and `caza_error` (a Quota that counts per hour while the text says per month, erratum E20).
- Chapter 4: `detective_sintomas` (401, 403 and 429 from the proxy) and `mito_realidad` (an API key is not a security token).
- Chapter 5: `flujo_eventos` (review, sentiment, Pub/Sub, log) and `codigo_paso` (PublishMessage and MessageLogging).
- Chapter 6: `reto_pistas`.
- Chapter 7: `arbol_decision` (which API product).

Fields and limits are in `gcp-pptx-template/docs/guia-usuario.md`, section "3 bis". A `prediccion` at most every 6 slides, and every wrong prediction option carries `motivo`.

## Quiz

| Chapter | Bank questions | Own questions |
|---|---|---|
| 1 | 236 (B) | 2 or 3, ids `m09-c1-q1` and up |
| 2 | 281 (D), 317 (D) | 2 or 3 |
| 3 | 307 (A), 375 (A) | 2 |
| 4 | 336 (C), 347 (D, bank C) | 2 |
| 5 | 294 (B) | 2 or 3 |
| 6 | none | 3 or 4 that combine chapters 1 to 5 |
| 7 | 107 (C), 305 (A) | spaced review and cumulative questions |

Every entry follows the "Quiz" section of `docs/specs/module-07-chapters-brief.md`: `titular`, `resumen`, `claves`, `respuesta`, `explicacion`, `descartes`, `referencias`, `notas` and `evidencia`, with the distractor reasons of facts section 5. Every term, service and distractor a question uses is taught on a visible slide before it. No run of 3 or more answers with the same letter in a chapter's quiz or in its predictions. Own questions are written like the exam: a short English scenario with a constraint, 4 options of similar length, one correct.

## Done when

- `--chapter N` builds with 0 lint errors in the full problem list, `--check` passes, `--answers` shows each answer matching its explanation and `--wraps` reports no cut command.
- Every fact on a slide is in the facts file or in an official page cited in the slide's DICCIONARIO.
- The notes of each slide have ESCENARIO and DICCIONARIO, and the course version of an outdated fact is one line of notes.
- Every concept slide has an icon on every item and a "Concepto clave" band. A slide that cannot hold its band within 65 words is split, never trimmed.
