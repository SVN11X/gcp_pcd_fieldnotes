# Question placement

Where each question of `content/question-bank/` goes. A question goes to the earliest module of path 82 that teaches its concept, unless a later module teaches the exact detail it asks (see `docs/assumptions.md`). The chapter files in `content/` are the source of truth once a question is written there. This file records the plan.

## Module 01, Developing Applications with Google Cloud: Foundations (242 questions)

| Chapter | Bank numbers |
|---|---|
| 1. Buenas prácticas | 17, 18, 26, 29, 36, 93, 119, 121, 160, 237, 260, 270, 287, 296, 318, 353, 355, 374, 377 |
| 2. Primeros pasos | 1, 6, 72, 90, 124, 142, 190, 202, 231, 282, 283, 299 |
| 3. Datos | 3, 8, 10, 11, 13, 19, 21, 24, 32, 33, 37, 38, 53, 56, 59, 63, 71, 75, 87, 108, 112, 118, 130, 136, 164, 182, 185, 193, 205, 210, 220, 227, 232, 238, 242, 259, 272, 285, 286, 288, 298, 300, 311, 315, 321, 325, 329, 330, 334, 338, 349, 351, 354, 358, 360, 366, 369, 370, 371 |
| 4. Identidad y acceso | 27, 30, 58, 65, 69, 77, 78, 99, 101, 104, 105, 115, 123, 128, 134, 145, 148, 159, 173, 184, 191, 200, 214, 218, 230, 267, 308, 310, 327, 335, 337, 356 |
| 5. Inteligencia | 340 |
| 6. Despliegue | 5, 9, 39, 41, 52, 73, 76, 84, 92, 98, 100, 122, 133, 138, 140, 141, 149, 150, 165, 223, 228, 229, 234, 245, 248, 252, 257, 264, 269, 289, 292, 295, 297, 304, 319, 323, 326, 341, 342, 344, 345, 346, 350, 359 |
| 7. Ejecución | 4, 28, 34, 57, 60, 64, 66, 67, 68, 86, 89, 103, 109, 110, 127, 144, 147, 154, 156, 162, 163, 170, 196, 226, 312, 316, 379 |
| 8. Observabilidad | 2, 7, 16, 22, 23, 25, 31, 35, 51, 54, 55, 61, 62, 79, 91, 102, 120, 132, 137, 172, 179, 195, 201, 206, 208, 221, 235, 244, 250, 254, 255, 262, 273, 278, 284, 314, 332, 333, 367, 368 |
| 9. Repaso integrador (several chapters) | 95, 114, 161, 181, 266, 293, 322, 373 |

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

## Not placed yet (105 questions)

To be placed when their module is written: container tooling (module 04), Pub/Sub details and Cloud Run (modules 05 and 08), Gemini (module 06), GKE objects (module 07), Apigee and API management (module 09), the HipLocal case study (cross-module deck) and topics no module teaches.

12, 14, 15, 20, 40, 43, 44, 45, 46, 47, 48, 49, 50, 70, 80, 81, 82, 83, 85, 88, 94, 97, 106, 107, 111, 113, 116, 131, 135, 139, 143, 146, 151, 153, 155, 157, 158, 166, 167, 168, 169, 171, 174, 175, 177, 178, 180, 186, 187, 189, 192, 194, 197, 198, 203, 204, 207, 209, 211, 213, 215, 217, 219, 222, 224, 225, 236, 239, 240, 246, 247, 253, 256, 258, 261, 265, 271, 275, 276, 277, 280, 281, 291, 294, 301, 305, 306, 307, 309, 317, 320, 324, 328, 331, 336, 343, 347, 348, 357, 362, 363, 364, 372, 375, 376.
