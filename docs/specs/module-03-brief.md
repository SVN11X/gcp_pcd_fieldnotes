# Module 03 writer brief: Cloud Run functions, chapter 1 pilot

The brief every writer of a module 03 block follows. Read it whole, then `docs/specs/deck-sources.md`, before writing.

## Scope

The pilot covers chapter 1 of module 03, the first submodule of course 505 in path 82, "Introduction to Cloud Run functions". It ends with a review by the owner before chapters 2 to 6 are written.

| Block file | Title | Course sources (path 82, folder `03_developing-applications-with-cloud-run-functions-on-goog`) |
|---|---|---|
| `01-introduction/01-what-is-a-function.json` | Qué es una función | `02_video_621678` from the start to "Let's now discuss the features and benefits" |
| `01-introduction/02-types-and-code.json` | Tipos y código | `02_video_621678` from "features and benefits" to the end |
| `01-introduction/03-deploy.json` | Despliegue | `03_video_621679` |
| `01-introduction/04-lab.json` | Laboratorio | `04_video_621680`, `05_lab_621681` |
| `01-introduction/05-review.json` | Repaso | `07_video_621683`, written by the coordinator |

Course root: `C:\my_drive\Portafolio\google_skills_pde_extractor\certifications\pcd_path_82\ai_library\by_path\path_82\`. Read only your sources. Explain them in your own Spanish words. Never paste transcript text.

## How to work

1. Your worktree starts from main. First run `git fetch origin` and `git reset --hard origin/feat/module-03-functions`.
2. Set `GCP_PPTX_TEMPLATE=C:\my_drive\Portafolio\gcp-pptx-template`. That clone is on the commit the lock pins. Do not change it.
3. Edit only your block file. Do not touch `deck.json`, the chapter file, other blocks, scripts or the template.
4. Check often: `python scripts/build_decks.py --check`, then `python scripts/build_decks.py --deck 03-functions --chapter 1 --out <scratch folder>`. Done means 0 errors from both. `--probe` lists every layout error at once.
5. Commit only your block file with a Conventional Commits message, for example `feat(content): write the module 03 block on deploying functions`, ending with the attribution line the session gives you.

## Owner rules that apply to every block

- Teach from zero for a person with attention deficit: one idea per slide, a visual on every slide, short sentences, a clear analogy, and a change of pace every few slides. No walls of text.
- Depth is maximum: the course plus official documentation plus code and extra cases. Mark content the course does not cover with `"mas_alla": true` and cite the official page in DICCIONARIO.
- Teach what is true today per the official docs. When the course is outdated, say the course version in one line of the notes, never on its own slide. The facts below are already verified. Any other fact needs an official source in DICCIONARIO, or leave it out.
- Never introduce a technology out of nothing. An `origen` slide comes first (year, who, the problem, 1 to 3 real cases), with an open photo. The deck `contexto` requires `c01-lambda-origin` before the word FaaS and `c01-gcf-origin` before the words Cloud Functions on any slide.
- Show what working in Google Cloud looks like. The docs have no current console screenshots of functions, so use a `maqueta` for console screens, or the registered Cloud Shell editor screenshot `assets/photos/collected/gcp-docs-cloud-shell-editor.png`.
- Arrows show direction. Intensity or difficulty words (Fácil, Media, Alta, Baja and so on) go in a semáforo cell, never as plain text. Decision trees are ladders (the template does it).
- Do not repeat one visual pattern. Module 02 leaned on `prediccion`, `flujo_eventos`, `tabla` and `concepto_visual`. Here use the new types where they fit, and at least one of them per block: `caza_error`, `terminal_paso`, `linea_instancias`, `anatomia_pregunta`. Their fields and examples are in `gcp-pptx-template/docs/guia-usuario.md`, section "3 bis".
- A `prediccion` slide (your own quick question, answered with a click) at most every 6 slides. The build fails otherwise.
- Analogies: the clearest one per concept. Do not reuse one another block owns: the smart bulb with a motion sensor belongs to block 1, the vending machine is free for block 2, the restaurant kitchen ticket printer for block 3, the cooking recipe and taste test for block 4.
- Code: Python for explanatory examples. The lab walkthrough uses the lab's own language (Node.js in this lab).
- Terminal outputs: only outputs that appear in the lab text or the official docs, trimmed, with `"nota_salida": "Salida resumida del laboratorio"` or `"Salida resumida de la documentación oficial"`. No documented output, then show the command alone.
- No real company may look endorsed or imitated. Boletería, its festival and its payment gateway are fictional.
- Lessons from the pilot review (2026-12-02):
  - A visual shows what the text says. No unrelated screenshot: use `visual.codigo` with `visual.archivo` for a code file, or an icon.
  - Never write an authoring remark on a slide, such as why an output is missing. It goes in the notes or nowhere.
  - `antes_despues` needs `etiqueta_actual` and `etiqueta_propuesta` when the generic labels ("Situación actual", "Propuesta Google Cloud") would call an old method current.
  - A prediction about a diagram comes before the diagram, and the diagram then shows the answer.
  - A fix in `caza_error` is the simplest correct code, not a workaround. Offloading work goes to a queue such as Cloud Tasks.
  - Every quiz entry carries `resumen` and up to 3 `claves` (see deck-sources.md).
  - Run `--answers` after writing predictions, anatomies and quizzes, and check each answer against its explanation.

## Slide rules (from deck-sources.md, enforced by the build)

- Every slide has `id` `c01-short-name` (English kebab-case, unique in the deck), `notas` with ESCENARIO (what to say, the analogy, what each click shows) and DICCIONARIO (exam details, limits, commands, official URL).
- Title of 14 words at most that states a conclusion, with 1 to 3 key words in `[[...]]`. Body of 65 words at most.
- Spanish, active voice, no exclamation marks. Never `;`, `—`, `•`, `·`, `~`, single quotes or the word "cómputo" on a slide. Keep product names in English.
- Acronyms and English concepts go in the block `terminos` with a short Spanish definition, at most 3 new terms per slide.
- Photos must already be registered in the template manifest. Useful ones: `wikimedia-werner-vogels-1.jpg` (Lambda origin), `wikimedia-googleplex-hq.jpg` (Google origin place), `unsplash-people-gathering-on-concert-field.jpg` (Boletería), `unsplash-a-close-up-of-a-light-bulb-on-a-table.jpg` (smart bulb with sensors), `gcp-docs-cloud-shell-editor.png`, `unsplash-man-programming-using-laptop.jpg`, `unsplash-round-black-and-white-analog-alarm-clock.jpg`. All live under `assets/photos/collected/`.
- Icons are Material Symbols ids from the template catalog. New ones for this module: `confirmation_number`, `qr_code`, `music_note`, `device_thermostat`. Also available: functions, bolt, rocket_launch, science, terminal, code, bug_report, payments, cloud_upload, deployed_code, timer, speed, history, call_split, webhook, http, storage, database, lock, key, person, group, shopping_cart, check_circle, schedule, tune, build, lightbulb, sensors, cloud, hub, description, folder, verified_user, badge, security, search.
- `"caso": true` on slides about Boletería.

## The running case: Boletería

A fictional app that sells tickets for a music festival. Quiet most of the year, huge peaks when sales open. Its pieces, one function each:

- `vender`: HTTP function the website calls to buy a ticket.
- `pago-confirmado`: HTTP webhook that a fictional payment gateway calls when a charge is approved.
- `crear-entrada`: event function that wakes when a paid order file lands in a Cloud Storage bucket and creates the ticket with its QR code.
- `validar-puerta`: HTTP function the gate scanner calls to check a QR code.

Chapter 1 uses `vender` and `crear-entrada` mostly. Later chapters add triggers, security, Firestore and best practices.

## Verified facts (use these, cite the URL in DICCIONARIO)

1. AWS Lambda was announced on November 13, 2014 at AWS re:Invent. Werner Vogels presented it in his keynote as an event-driven computing service. At launch it reacted to events from S3, DynamoDB and Kinesis. https://press.aboutamazon.com/2014/11/amazon-web-services-announces-aws-lambda and https://techcrunch.com/2014/11/13/amazon-launches-lambda-an-event-driven-compute-service/
2. Google first announced Cloud Functions in 2016 and it stayed in beta for a long time. It became generally available at Google Cloud Next in San Francisco on July 24, 2018, with Python 3.7 and Node.js 8 support. https://techcrunch.com/2018/07/24/googles-cloud-functions-serverless-platform-is-now-generally-available and https://cloud.google.com/blog/products/gcp/cloud-functions-serverless-platform-is-generally-available
3. Cloud Functions 2nd gen reached general availability on August 9, 2022. https://cloud.google.com/blog/products/serverless/cloud-functions-2nd-generation-now-generally-available
4. On August 21, 2024 Google renamed Cloud Functions to Cloud Run functions. 2nd gen functions were converted automatically into Cloud Run functions. Existing APIs, gcloud commands and Terraform modules keep working. 1st gen continues as Cloud Run functions (1st gen) and must be upgraded for full Cloud Run features. https://cloud.google.com/blog/products/serverless/google-cloud-functions-is-now-cloud-run-functions
5. Limits from the comparison table. Cloud Run functions: up to 16 GiB of memory and 4 vCPU, HTTP timeout up to 60 minutes, event-driven timeout up to 9 minutes for functions created with the Cloud Functions v2 API, up to 1000 concurrent requests per instance. 1st gen: up to 8 GB and 2 vCPU, 9 minutes, 1 request per instance. https://docs.cloud.google.com/run/docs/functions/comparison (the course says 32 GB and 10 minutes, mention that in one line of notes only).
6. Current deploy from source: `gcloud run deploy FUNCTION --source . --function FUNCTION_ENTRYPOINT --base-image BASE_IMAGE --region REGION`, with base images such as `python314` or `nodejs24`. The source goes to the Cloud Storage bucket `run-sources-PROJECT_ID-REGION`, Cloud Build builds it with Google Cloud buildpacks, and the image is stored in the Artifact Registry repository `cloud-run-source-deploy`. `gcloud functions deploy` stays for backward compatibility. https://docs.cloud.google.com/run/docs/deploy-functions
7. With `gcloud functions deploy`, the image goes to the Artifact Registry repository `gcf-artifacts`. https://docs.cloud.google.com/functions/docs/building
8. Source layout. Python: `main.py` at the root and a `requirements.txt` that must include the Functions Framework (`functions-framework==3.*`). Node.js: `index.js` by default, the `main` field of `package.json` changes it, and `@google-cloud/functions-framework` is a dependency. https://docs.cloud.google.com/functions/docs/writing
9. Python samples from the same page. HTTP: `import functions_framework`, `@functions_framework.http`, `def my_http_function(request):`, `return 'OK'`. The handler takes a Flask request and returns a value Flask turns into a response. CloudEvent: `@functions_framework.cloud_event`, `def my_cloudevent_function(cloud_event):`, data in `cloud_event.data`.
10. Background tasks (threads, futures, promises, callbacks, processes) must be terminated or resolved before the HTTP response is sent. Tasks not finished before the response might not complete and can cause undefined behavior. Same page.
11. Local testing: `pip install functions-framework`, then `functions-framework --target=YOUR_FUNCTION_NAME`. The function listens on `localhost:8080` by default. Test it from a second terminal with `curl localhost:8080`. https://docs.cloud.google.com/run/docs/local-dev-functions
12. Deploy permissions: Cloud Functions Developer (`roles/cloudfunctions.developer`), plus Service Account User (`roles/iam.serviceAccountUser`) on the runtime service identity, which holds `iam.serviceAccounts.actAs`. https://docs.cloud.google.com/functions/docs/reference/iam/roles and https://docs.cloud.google.com/run/docs/configuring/services/service-identity
13. By default the service identity is the Compute Engine default service account. Google recommends a user-managed service account with the most minimal set of permissions. https://docs.cloud.google.com/run/docs/reference/iam/roles
14. To deploy functions from Cloud Build, the build service account needs Cloud Functions Developer, Cloud Run Admin, Storage Admin, Artifact Registry Writer, Logs Writer and Cloud Build Editor, and Service Account User to act as the runtime account. https://docs.cloud.google.com/build/docs/deploying-builds/deploy-functions
15. Event-driven functions can be configured to retry failed invocations. A trigger created in the console from the Cloud Run page makes a single attempt with no retries by default. https://docs.cloud.google.com/functions/docs/bestpractices/retries (chapter 2 teaches triggers, mention only).

## Module 02 slides to recall instead of teaching again

Point to them by number in the notes and on a short recall slide: Pub/Sub origin #74, Eventarc origin #75, Google event brokers #77, Eventarc sources #125, Eventarc event flow #126, CloudEvents origin #127, Workflows origin #139.

## What each block must cover

### Block 1, Qué es una función

- Origin first: `c01-lambda-origin` (2014, Werner Vogels, the problem of servers idle between events, the 3 launch sources), then `c01-gcf-origin` (Google, 2016 announcement and 2018 general availability, Googleplex photo).
- A names translator (`c01-names-translator`): Cloud Functions 1st gen, 2nd gen, Cloud Run functions, Cloud Run functions (1st gen), with the 2022 and 2024 dates. Exam questions still say "Cloud Functions".
- What a function is: single-purpose code, fully managed, scales from zero, pay per use, observability built in. The smart bulb analogy.
- A function runs as a Cloud Run service. How to use one: write the code, deploy it, set a trigger.
- Benefits from the course and the pricing model (invocations, run time, compute time, outbound data).
- A `linea_instancias` slide (`c01-scale-to-zero`) where Boletería's `vender` goes from zero instances to several at sales opening and back to zero. Use relative time only, no invented durations.
- Introduce Boletería's 4 functions with `"caso": true`.

### Block 2, Tipos y código

- HTTP functions versus event-driven functions, with Boletería examples (`vender` and `crear-entrada`). HTTP functions require authentication by default.
- `codigo_paso` with a Python HTTP function and a Python CloudEvent function based on facts 8 and 9.
- CloudEvent functions versus background functions (1st gen only), and the Functions Framework as the library that wraps your function in an HTTP server.
- A `caza_error` about a background task not finished before the response (fact 10).
- Source layout per runtime and the entry point. Runtimes and regions (latency, other services, generations differ).
- Features with the verified limits of fact 5 (`c01-limits`), concurrency and minimum instances, traffic splitting between revisions, Eventarc sources. Recall module 02 slides for Eventarc and CloudEvents.
- Use cases from the course: data processing, webhooks and APIs, mobile backends with Firebase, IoT with Pub/Sub.
- Local testing with the Functions Framework, fact 11 (`c01-local-framework`, quiz 233 points here).

### Block 3, Despliegue

- Who can deploy (`c01-deploy-roles`, quiz 176 and 216 point here): fact 12 and fact 14.
- Where the source can come from: local folder with `.gcloudignore` and an optional stage bucket, a zip in Cloud Storage, a repository, or the console inline editor.
- What happens on deploy, as a `flujo_eventos` or another directional visual (`c01-build-pipeline`): Cloud Storage, Cloud Build with buildpacks, Artifact Registry, Cloud Run service. Facts 6 and 7.
- `terminal_paso` (`c01-deploy-terminal`) with today's `gcloud run deploy --function` command, and the course's `gcloud functions deploy --gen2` flags (`--region`, `--runtime`, `--source`, `--entry-point`, trigger flags).
- Revisions: each deploy creates an immutable revision, traffic can be split and rolled back.
- Cloud Code in the IDE, mention only.
- An `anatomia_pregunta` with an own question about the actAs permission (fuente "Práctica propia"), not about Cloud Build, so quiz 176 stays a surprise.

### Block 4, Laboratorio

- What the lab builds, as a map of its 5 tasks: enable APIs, HTTP function in the console, Cloud Storage function from Cloud Shell, local unit tests, revisions.
- `terminal_paso` slides with the lab commands and outputs (task 1, task 3 deploy and log read, task 2 curl tests with their outputs).
- A `maqueta` of the console "Write a function" form with the fields the lab sets (service name, region, runtime, authentication, maximum instances 1).
- `codigo_paso` of the lab's Node.js `convertTemp` and of its CloudEvent `checkTempData`.
- A `caza_error` with the lab's `convertTemp`: when `temp` is missing it sends the 400 but does not return, so it keeps going and tries to answer again. Mark it `"mas_alla": true`. Say only what the code shows, without claiming an exact runtime error message.
- Unit tests with Mocha and Sinon (`c01-lab-unit-tests`, quiz 216 points here), output "4 passing".
- Revisions and the environment variable `TEMP_CONVERT_TO` (`c01-lab-revisions`).
- A final "hazlo tú" checklist slide (`c01-lab-checklist`) for doing the real lab in Google Skills: the 3 checkpoints and the order of the tasks.

### Block 5, Repaso

Written by the coordinator: a `repaso` of the chapter, `anatomia_pregunta` slides (own questions and bank question 25 from module 01 as spaced review), a prediction and the chapter quiz (bank questions 176, 216 and 233).
