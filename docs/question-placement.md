# Question placement

Where each question of `content/question-bank/` goes. A question goes to the earliest module of path 82 that teaches its concept, unless a later module teaches the exact detail it asks (see `docs/assumptions.md`). The chapter files in `content/` are the source of truth once a question is written there. For module 01 chapters 1 and 2, edited in PowerPoint, the source is the speaker notes of their `.pptx` in `decks/01-foundations/` (decision 0006). This file records the plan.

## Module 01, Developing Applications with Google Cloud: Foundations (236 bank questions, 6 own questions)

| Chapter | Bank numbers |
|---|---|
| 1. Buenas prácticas | 17, 18, 26, 29, 36, 93, 119, 121, 160, 237, 260, 287, 296, 318, 355, 377 |
| 2. Primeros pasos | 1, 6, 72, 90, 124, 142, 190, 202, 231, 282, 283, 299 |
| 3. Datos | 3, 8, 10, 11, 13, 19, 21, 24, 32, 33, 37, 38, 53, 56, 59, 63, 71, 75, 87, 108, 112, 118, 130, 136, 164, 182, 185, 193, 205, 210, 220, 227, 232, 238, 242, 259, 272, 285, 286, 288, 298, 300, 311, 315, 321, 325, 329, 330, 334, 338, 349, 351, 354, 358, 360, 366, 369, 370, 371 |
| 4. Identidad y acceso | 27, 30, 58, 65, 69, 77, 78, 99, 101, 104, 105, 115, 123, 128, 134, 145, 148, 159, 173, 184, 191, 200, 214, 218, 230, 267, 308, 310, 327, 335, 337, 356 |
| 5. Inteligencia | 340, own m01-c5-q1 to m01-c5-q5 |
| 6. Despliegue | 5, 9, 39, 41, 52, 73, 76, 84, 92, 98, 100, 122, 133, 138, 140, 141, 149, 150, 165, 228, 229, 234, 245, 248, 252, 257, 264, 269, 289, 292, 295, 297, 304, 319, 323, 326, 341, 342, 344, 345, 346, 350, 359 |
| 7. Ejecución | 4, 28, 34, 57, 60, 64, 66, 67, 68, 86, 89, 103, 109, 110, 127, 144, 147, 154, 156, 162, 163, 170, 196, 226, 312, 316, 379 |
| 8. Observabilidad | 2, 7, 16, 22, 23, 25, 31, 35, 51, 54, 55, 61, 62, 79, 91, 102, 120, 132, 137, 172, 179, 195, 201, 206, 208, 235, 244, 250, 254, 255, 262, 273, 278, 284, 314, 332, 333, 367, 368, own m01-c8-q1 |
| 9. Repaso integrador (several chapters) | 95, 114, 161, 181, 293, 322, 373 |

Retired or deduplicated from Module 01: `270` (retired Cloud Source Repositories, kept as historical note on `c01-version-control`), `353` (duplicate of `260`), `374` (duplicate of `318`), `223` (duplicate of `345`), `221` (duplicate of `278`), and `266` (duplicate of `373`).

## Module 02, Service Orchestration and Choreography (12 questions)

| Chapter | Bank numbers |
|---|---|
| 1. Introducción a los microservicios | 251 |
| 2. Aplicaciones orientadas a eventos | 152, 274 |
| 3. Coreografía y orquestación | 74, 263, 268, 290, 302, 313, 365, 378 |
| 4. Repaso integrador (several chapters) | 279 |

A local model (Ollama qwen3.5:4b) classified the 62 unplaced questions that mention these topics and agreed with the reviewer on 42. The 20 differences were settled with the course text. Pub/Sub detail questions (emulator, subscriptions, ordering, exactly-once delivery) wait for module 05, which teaches Pub/Sub, by the owner's choice.

## Module 03, Developing Applications with Cloud Run Functions

| Chapter | Bank numbers |
|---|---|
| 1. Introducción a Cloud Run functions | 176, 216, 233 |
| 2. Disparadores y conexiones | 125, 129, 212, 249, 339 |
| 3. Acceso y seguridad | 42, 96, 126, 183, 243, 352, 303, 199 |
| 4. Bases de datos | 117, 241, 361, 188 |
| 5. Buenas prácticas | own questions m03-c5-q1 to m03-c5-q4 |
| 6. Integración | own questions m03-c6-q1 to m03-c6-q3 |

The local model (Ollama qwen3.5:4b) classified the 26 unplaced questions that mention functions. It agreed with the reviewer on 19. The course text settled the other 7, for example 176 and 216 go to chapter 1 because its deploy lesson teaches the Cloud Functions Developer role and its lab teaches unit tests before deploying.

Chapters 2 to 4 follow the plan written for them, plus 303, 199 and 188, which the research for chapters 3 and 4 verified as fitting. 361 shows the verified answer A, with the bank's D marked in amber. Chapter 5 has no fitting bank question: by the owner's choice it uses own exam style questions, and 151 and 301 stay for module 08. The HipLocal case questions 43, 47, 49 and 187 go to the cross-module deck. 107 and 336 wait for module 09 (APIs), 139 for module 04, 328 for module 07, and 157 for module 05.

## Module 04, Developing Containerized Applications on Google Cloud (18 questions)

| Chapter | Bank numbers |
|---|---|
| 1. Contenedores en la nube | 15, 139, 158, 174, 213, 219, 247, 253, 348, own m04-c1-q1 |
| 2. Plataformas de ejecución | 151, 309, 357, 363, 364, own m04-c2-q1 |
| 3. Integración y examen | own m04-c3-q1 to m04-c3-q2 |

## Module 05, Developing Applications with Cloud Run on Google Cloud: Fundamentals (22 questions)

| Chapter | Bank numbers |
|---|---|
| 1. Fundamentos de Cloud Run | 204, 301, own m05-c1-q1 to m05-c1-q2 |
| 2. Identidad y autenticación | 215, 256, 343, own m05-c2-q1 to m05-c2-q2 |
| 3. Desarrollo, revisiones e integración | 88, 94, 135, 197, 217, 271, 275, 276, 306, 320 |
| 4. Repaso integrador RutaExpress | own m05-c4-q1 to m05-c4-q3 |

261 is an OCR duplicate of 275 with typos ("Project IWhen"), so only 275 is placed. Both 271 (ordering key enabled) and 276 (high volume without ordering or exactly-once delivery) are placed to contrast the two exam variants. Advanced Cloud Run questions 153, 155, 157, 225 and 331 are reserved for module 08, and 305 waits for module 09, by the owner's choice.

## Module 06, Integrate Applications with Gemini on Google Cloud (0 bank questions, 22 original practice questions)

The exported question bank (`content/question-bank/preguntas.json`) contains 0 unplaced questions about Gemini, Vertex AI Generative AI, or Gemini Enterprise Agent Platform (`Q379`, which mentions Gemini Cloud Assist vs official Persistent Disk documentation, remains in `content/01-foundations/07-compute.json`).

To keep submodule-end testing intact, Module 06 adds 22 original PCD-style questions authored directly inside `content/06-gemini/` (`m06-c1-q1` to `m06-c4-q4`: seven in chapter 1, five in chapter 2, six in chapter 3, and four cumulative questions in chapter 4), each verified against live Google Cloud documentation and flagged as original practice questions in `docs/reports/06-gemini-quiz.md`. A conceptual bridge slide (`c01-assist-vs-api-vs-docs`) also teaches the boundary between Gemini Cloud Assist, Gemini API, and official documentation without duplicating `Q379`.

## Module 07, Deploy Kubernetes Applications on Google Cloud (39 bank questions and 14 own questions placed)

| Chapter | Bank numbers |
|---|---|
| 1. Docker por dentro | own questions m07-c1-q1 to m07-c1-q5 (B, D, A, C, B), no bank question fits |
| 2. Tu primer clúster GKE | 209, 372, 265, 362, 376 (answers B, C, A, D, A) |
| 3. Pods, Services y Deployments | 291, 14, 194 (C, B, A) |
| 4. Reto del laboratorio | own questions m07-c4-q1 to m07-c4-q4 (C, A, D, B) that combine chapters 1 to 3 |
| 5. GKE para el examen | probes 12, 222, 85 (B, A, A). Scaling 106, 203 (C, A and C). Rollouts m07-c5-q20, 146, 224, 198, 324 (B, C, A, C, C). Workloads and storage 40, 166, 175, 116, 280 (B, A, C, B, C). Teams and security 207, 240, 113, 97 (D, D, B and C, B). Exposure 70, 143, 180 (A, B, A). Service mesh 131, 177, 192, 178, 239, 328, 171 (B, C, D, B, C, A and E, D) |
| 6. Repaso integrador LigaBarrio | 258, m07-c6-q1 to m07-c6-q4, 277 (C, B, D, A, C, A and E) |

Owner decision of 2026-12-14: 211 is retired, because its answer B rests on a liveness probe that checks the database, which the current docs advise against (`docs/specs/module-07-ch5a-facts.md`, P5). The probes block still teaches liveness, readiness and the preStop hook. Owner decisions of 2026-12-13: 111 is retired, because options A and C now name the same product (Anthos Service Mesh and Traffic Director became Cloud Service Mesh). 246 is skipped as a near duplicate of 277. 277 is placed with answer A and E, not the bank key A and C, because GKE NEG backends are health-checked centrally by Google Cloud and not by the Envoy proxies (`docs/specs/module-07-ch5c-facts.md`, M16). The chapter 2 answers were checked against the live official pages and agree with the bank. 362 is still valid: today the simplest request is `kubernetes.io/arch: arm64` or the `autopilot-arm` compute class, and neither is among the options. 209 shows `--zone` and a stray trailing backslash in its stem image, and today `--location` is preferred. HipLocal questions 43 to 50, 80 to 83, 167 to 169, 186, 187 and 189 go to the cross-module deck. Apigee and API management questions 107, 236, 281, 294, 305, 307, 317, 336, 347 and 375 go to module 09. 153, 155, 157, 225 and 331 stay reserved for module 08. 146 and 198 moved from the scaling quiz to the rollouts quiz to break a run of C answers. 20 stays unplaced: its Deployment YAML is an image too tall for the quiz slide, so the rollouts quiz asks the same scenario as own question m07-c5-q20 (answer B, like the bank). 239 is answered C, not the bank key B: B switches every user at once, which is blue-green and not the subset the stem asks for, and an Ingress cannot point at a Service in another namespace (`docs/specs/module-07-ch5a-facts.md`). Its option still says Anthos Service Mesh, and the explanation gives today's name, Cloud Service Mesh.

## Module 08, Develop Serverless Applications on Cloud Run (3 bank questions and 22 own questions placed)

| Chapter | Bank numbers |
|---|---|
| 1. De Word a PDF con eventos | own questions m08-c1-q1 to m08-c1-q4 (C, B, D, A), no bank question fits |
| 2. Pedidos que sobreviven a una caída | 157, then m08-c2-q1 to m08-c2-q3 (B, C, A, D) |
| 3. Una API REST en Go | own questions m08-c3-q1 to m08-c3-q4 (C, B, D, A) |
| 4. Convertir en Go | own questions m08-c4-q1 to m08-c4-q3 (B, D, A) |
| 5. Reto del laboratorio | own questions m08-c5-q1 to m08-c5-q4 (C, A, D, B) that combine chapters 1 to 3 |
| 6. Repaso integrador Copistería | 331, 225, then m08-c6-q1 to m08-c6-q4 (A, B, C, D, A, C) |

The answers were checked against the live official pages on 2026-12-14 (`docs/specs/module-08-facts.md`, section 5) and agree with the bank. 225 names Anthos Service Mesh, now Cloud Service Mesh, and the explanation gives today's name. Owner rule of 2026-12-13 (apply the research's recommendation): 153 is retired because it tests the retired name Cloud Run for Anthos (now Knative serving on GKE Enterprise), and 155 is retired because its diagram is missing from the bank. HipLocal questions 47 and 168 stay for the cross-module deck.

## Module 09, Develop and Secure APIs with Apigee X (10 bank questions and 22 own questions placed)

| Chapter | Bank numbers |
|---|---|
| 1. Explorar APIs en Google Cloud | 236, then own questions m09-c1-q1 to m09-c1-q4 (B, A, C, D, A) |
| 2. Tu primer proxy de Apigee | 281, 317, then m09-c2-q1 to m09-c2-q3 (D, D, B, A, C) |
| 3. Publicar APIs | 307, m09-c3-q1, 375, m09-c3-q2 (A, B, A, D) |
| 4. Proteger APIs | 336, 347, m09-c4-q1, m09-c4-q2 (C, D, B, A) |
| 5. Apigee con Google Cloud | m09-c5-q1, m09-c5-q2, 294, m09-c5-q3 (C, A, B, D) |
| 6. Reto del laboratorio | own questions m09-c6-q1 to m09-c6-q4 (B, D, A, C) that combine chapters 1 to 5 |
| 7. Repaso integrador FeriaVecinal | m09-c7-q1, 107, m09-c7-q2, m09-c7-q3, 305, m09-c7-q4 (B, C, A, D, A, C) |

The ten answers were checked against the live official pages on 2026-12-14 (`docs/specs/module-09-facts.md`, section 5). 347 is answered D, not the bank key C: in Google's WAAP architecture Cloud Armor filters the attack and Apigee validates the OAuth token and returns 403, so D repeats the documented flow. reCAPTCHA Enterprise in its options is now reCAPTCHA in Google Cloud Fraud Defense, and the explanation says so. 281, 307 and 347 had OCR typos, fixed in both bank files.

## Deck 10, HipLocal case study (17 bank questions and 8 own questions placed)

| Chapter | Bank numbers |
|---|---|
| 1. Leer el caso HipLocal | own questions m10-c1-q1 and m10-c1-q2 (C, B) |
| 2. Apps que escalan solas | 43, then m10-c2-q1 and m10-c2-q2 (A, B, C) |
| 3. Estado y datos | 83, 50, 186, 48, 80 (A, C, B, C, A) |
| 4. Red, acceso y privacidad | 45, 81, 46, 169, 82, 49 (A, C, D, C, B, C) |
| 5. Lanzar, medir y prometer | 44, 168, 187, then m10-c5-q1 (B, A, B, C) |
| 6. Repaso integrador | 189, 167, then cumulative own questions m10-c6-q1 to m10-c6-q3 (D, C, A, B, A) |

The answers were checked against the live official pages on 2026-12-15 (`docs/specs/hiplocal-facts.md`, section 5). Owner rule of 2026-12-13 (apply the research's recommendation): 47 is retired, because today every compute option it offers scales on its own, so the question is ambiguous. 169 keeps the bank answer C with a visible note: today you attach the service account and export no key. 43, 44, 49, 82, 167, 186 and 189 keep the bank answer with the visible note of the facts file, for example "Hoy elegirías Cloud Run" on 43 and the Ops Agent on 44.

## Not placed yet (8 questions)

No module is left to write, so these stay unplaced on purpose: skipped duplicates 261 and 246, retired 47, 111, 153, 155 and 211, and 20, asked as own question m07-c5-q20. The module 01 duplicates and retirements are listed at the top of this file.

20, 47, 111, 153, 155, 211, 246, 261.
