# Module 07 writer brief: chapters 1 and 3 to 6

Chapter 2 is written, reviewed twice by the owner and merged. This brief adds chapters 1, 3, 4 and 5, one writer per chapter or per half chapter, and chapter 6, written by the coordinator once the others exist. Read first:

- `docs/specs/module-07-brief.md`: owner decisions, chapter list, question plan, the LigaBarrio case, chapter 2 analogies and term ownership, and the overlap with modules 01 and 04.
- `docs/specs/module-03-brief.md`, sections "Owner rules that apply to every block" and "Slide rules": they apply here unchanged, except that the running case is LigaBarrio and the code language follows the lab.
- `docs/specs/deck-sources.md` and `docs/specs/slide-style.md`: the field rules the build enforces and the look of every concept slide.
- The facts file of your chapter (table below). Every fact on a slide comes from it or from an official page you cite in the slide's DICCIONARIO. Items under UNVERIFIED never go on a slide.

## Files

| Chapter | Chapter file | Block folder | Ids | Facts |
|---|---|---|---|---|
| 1 Docker por dentro | `content/07-kubernetes/01-docker.json` | `content/07-kubernetes/01-docker/` | `c01-...` | `docs/specs/module-07-ch1-ch4-facts.md` |
| 3 Pods, Services y Deployments | `content/07-kubernetes/03-pods-services.json` | `content/07-kubernetes/03-pods-services/` | `c03-...` | `docs/specs/module-07-ch3-facts.md` |
| 4 Reto del laboratorio | `content/07-kubernetes/04-challenge.json` | `content/07-kubernetes/04-challenge/` | `c04-...` | `docs/specs/module-07-ch1-ch4-facts.md` |
| 5 GKE para el examen | `content/07-kubernetes/05-exam-gke.json` | `content/07-kubernetes/05-exam-gke/` | `c05-...` | `docs/specs/module-07-ch5a-facts.md`, `docs/specs/module-07-ch5b-facts.md`, `docs/specs/module-07-ch5c-facts.md` |
| 6 Repaso integrador LigaBarrio | `content/07-kubernetes/06-module-review.json` | none | `c06-...` | all of the above |

Copy the shape of `content/07-kubernetes/02-first-cluster.json` and its block files: `notas_portadilla`, `terminos`, `bloques` as paths to one JSON file per block, and `quiz`. In `deck.json`, delete only the `"pendiente": true` line of your own chapter. Edit nothing else outside your chapter file and block folder, except the question bank fix your task names.

## How to work

1. Your worktree starts from main. First run `git fetch origin` and `git reset --hard origin/feat/module-07-chapters`.
2. Set `GCP_PPTX_TEMPLATE=C:\my_drive\Portafolio\gcp-pptx-template`. That clone is on the commit the lock pins. Do not change it or commit to it.
3. Check often: `python scripts/build_decks.py --check`, then `python scripts/build_decks.py --deck 07-kubernetes --chapter N --out <scratch folder>`, then `python scripts/build_decks.py --deck 07-kubernetes --answers`. `--probe` lists every layout error at once. When the build prints more than 12 problems it shows only 3 examples per rule: read the full list in the report file it names before you say the chapter is clean.
4. `--only <ids> --png` renders a few slides to look at. Close PowerPoint afterwards (other writers use it too). Do not run `qa_pdf.py`: the coordinator runs it on the full deck.
5. Commit only your files, in small commits with Conventional Commits messages, for example `feat(07-kubernetes): write chapter 3 block on labels and selectors`. Do not commit `decks/07-kubernetes.pptx`: the coordinator builds the deck once all chapters are in.

## Order in the deck and references

Chapter 1 comes before chapter 2 in the deck, so a term chapter 2 defines gets its footnote on the first chapter 1 slide that uses it. Chapter 1 stays about Docker: say "clúster" or "Pod" only where the slide needs it, with the meaning chapter 2 gives it.

Slide numbers change as chapters land. Never write a slide number by hand. Point with `lámina {lamina:c02-reconcile-loop}` in this deck and `lámina {lamina:04-containers:c02-gke-origin}` in another deck. Chapter 2 ids worth recalling: `c02-k8s-origin`, `c02-recall-k8s`, `c02-cluster-anatomy`, `c02-node-pools`, `c02-objects-recall`, `c02-reconcile-loop`, `c02-kubectl-kubeconfig`, `c02-imperative-declarative`, `c02-modes-compare`, `c02-default-requests`, `c02-compute-classes`, `c02-arm-spot`, `c02-lab-deploy`, `c02-pred-port`, `c02-lab-expose`, `c02-kube-contexts`, `c02-endpoints`, `c02-release-channels`.

## What each chapter owns

Teach a topic only in the chapter that owns it. Elsewhere, recall it in one slide or one line of notes and point to the owning slide.

- Chapter 1: module 04 (`04-containers`) already teaches most of lab GSP055, so chapter 1 opens with two recall slides ("Ya sabes construir", "Ya sabes publicar", the deck numbers are in the facts file, cite them by id) and then teaches only what is new: client and daemon, Docker Hub as the default registry, image name rules, ADD versus COPY, EXPOSE versus publishing a port, `.dockerignore`, `-d` versus the shell `&`, the container lifecycle (`ps -a`, exit codes, the writable layer, `stop`, `rm`, `rmi`), port conflicts, Artifact Registry repositories, the four-part image path, its IAM roles and listing images, and images for several architectures. The Docker origin is in module 04: no origin slide.
- Chapter 2 (written): cluster, control plane, node, node pool, kubectl, kubeconfig, context, namespace (first definition), Autopilot, Standard, release channel, compute class, Spot Pod, authorized networks, default requests, `port` versus `targetPort`, the reconciliation loop.
- Chapter 3: manifests (`apiVersion`, `kind`, `metadata`, `spec`, `status`), `kubectl create -f` versus `apply -f`, Pod in depth, multi-container Pods, sidecar in one line, volumes, ConfigMap, Secret, labels, selectors (equality and set based, `matchLabels`, `matchExpressions`), annotations in one line, Service in depth (ClusterIP, NodePort, LoadBalancer recalled, ExternalName and headless in one line each), EndpointSlice, the cluster DNS name of a Service, the NodePort firewall rule, Deployment and ReplicaSet in depth, `kubectl scale`, `port-forward`, `logs`, `exec`, `describe`, `label`, CrashLoopBackOff and ImagePullBackOff. Probes get one first-look line that points to chapter 5.
- Chapter 4: the challenge lab GSP318 as a challenge with escalating hints. It teaches nothing new: every hint points to the chapter 1 to 3 slide that teaches it.
- Chapter 5: probes and lifecycle, scaling (HPA, VPA, cluster autoscaler, how Autopilot scales), rollouts and disruptions (RollingUpdate, Recreate, `kubectl rollout`, PodDisruptionBudget, canary and blue/green), workloads and storage (StatefulSet, DaemonSet, Job, CronJob, PersistentVolume, PersistentVolumeClaim, StorageClass, Filestore), teams and security (RBAC, ResourceQuota, LimitRange, Workload Identity Federation for GKE, NetworkPolicy, Binary Authorization), exposure (Ingress, Gateway API, NEG, internal load balancing) and service mesh (Cloud Service Mesh, Istio, mTLS, traffic splitting).
- Chapter 6: integrates chapters 1 to 5 with LigaBarrio end to end, spaced review and a short mock exam.

## Words that collide

- A Docker image tag is "tag" (English, in `terminos` of chapter 1). A Kubernetes label is "etiqueta". Never call a Docker tag "etiqueta".
- Chapter 2 owns "endpoint / endpoints" for the control plane endpoint. Chapter 3 defines EndpointSlice as its own term and says once that the two are unrelated. Check with `--terms` that the chapter 2 footnote does not land on an EndpointSlice slide.
- "Service" in Kubernetes is the object. A Cloud Run service is another thing: use `glossary_exclude` when the build matches the wrong one.

## Analogies

One image per concept, used the same way everywhere. Chapter 2 owns: the helmsman (Kubernetes), the thermostat (reconciliation loop), a club paying its full squad all month versus paying the minutes played (Standard versus Autopilot), the match day checklist (lab walkthrough), stadium gates with an accredited list (endpoints and authorized networks), a key ring (kubeconfig contexts), phone and contacts (kubectl and kubeconfig), the club's fixed phone number (Service), the stadium door versus the locker room door (`port` versus `targetPort`), the locker room (node pool), ball types (compute classes), ordering a pizza versus following a recipe (imperative versus declarative).

- Chapter 1 (first in the deck, so it introduces the images it shares with later chapters): the coach calling plays from the bench and the kit manager doing the work in the back room (`docker` client and daemon), the kit bag and the list taped to it of what never goes in (build context and `.dockerignore`), the shirt number plus season (tag, `latest` is "today's starter" and changes without warning), the stadium door outside leading to the locker room door inside (`-p 4000:80`, the same image chapter 2 uses for `port` and `targetPort`), the door number printed in the match program that opens nothing (EXPOSE), leaving the radio broadcast on while you do other things (`-d`), the referee's match report (`logs`), stepping down to the bench to ask in person (`exec`), the kit manager's detailed inventory sheet (`inspect`), substituted, released from the squad, removed from the league register (`stop`, `rm`, `rmi`), the league office archive where region, club, folder and player are all needed (the four-part Artifact Registry path), fan, delegate and league secretary (Reader, Writer, Administrator), one box with the same boots in adult and youth sizes (multi-architecture image, `exec format error` is youth boots on an adult), the VAR review (`detective_sintomas`: disputed play, camera angles, verdict, decision).
- Chapter 3: the league registration form with four fixed boxes (manifest), the radio booth where narrator and commentator share one line (multi-container Pod), the tactics sheet on the booth wall (ConfigMap volume) and a sealed envelope (Secret volume, base64 is not a lock), training bibs with written tags (labels), the coach who calls "yellow bib and under 17 to the middle" (selector, AND only), the switchboard list of who answers today (EndpointSlice), the club phone extensions (ClusterIP internal, NodePort dialable from every field office, LoadBalancer the public line with a receptionist), a walkie-talkie that works while you hold the button (`port-forward`), the chapter 1 match report again for `logs` (`-f` is the live commentary, `--previous` the report of the player taken off), the chapter 1 bench visit again for `exec`, the player's career record with cards and substitutions (`describe` and its events), the player who falls and the referee who waits longer each time (CrashLoopBackOff), Sunday ticket windows with a shift supervisor (Deployment and ReplicaSet, `kubectl scale`). First look at probes, reused by chapter 5: a substitute waits at the touchline until the referee checks his kit (readiness), the medic checks he is conscious or he is replaced (liveness).
- Chapter 4: the cup final without the script, with the assistant coach shouting hints from the touchline, first general, then concrete, then the exact play (`reto_pistas`), and a team sheet with "NOMBRE AQUÍ" still printed in two rows (the `IMAGE_HERE` placeholder). Two containers that talk over localhost reuse the chapter 3 radio booth.
- Chapter 5: each part takes the images in section 7 of its facts file, with three changes. Probes and CrashLoopBackOff reuse the chapter 3 images (substitute at the touchline, the medic, the player who falls and the referee who waits longer), so part A drops its own versions of those four. The canary image of part A (one of four stands sells the new recipe) is the one part C extends for weights. Part C's "Words that collide" list (Ingress, Gateway, backend service, two control planes, two proxies, health check versus probe) applies to the whole chapter.

## Chapter 5 in three parts

Three writers share chapter 5. Each owns its block files and puts its terms and quiz entries inside those block files (a block's `terminos` and `quiz` join the chapter's, see `docs/specs/deck-sources.md`). Each adds only its own block paths to the `bloques` list of `content/07-kubernetes/05-exam-gke.json`, in this order. Part A creates that chapter file, removes the chapter 5 `"pendiente": true` line of `deck.json` and writes `notas_portadilla`. The coordinator joins the three branches.

| Part | Blocks, in order | Files | Facts | Quiz |
|---|---|---|---|---|
| A | probes and lifecycle, scaling, rollouts and disruptions | `05-exam-gke/01-probes.json`, `02-scaling.json`, `03-rollouts.json` | ch5a | 12, 85, 211, 222, 106, 146, 198, 203, 20, 224, 324 |
| B | workloads and storage, teams and security | `05-exam-gke/04-workloads-storage.json`, `05-teams-security.json` | ch5b | 40, 116, 166, 175, 280, 97, 113, 207, 240 |
| C | exposure, service mesh | `05-exam-gke/06-exposure.json`, `07-service-mesh.json` | ch5c | 70, 143, 180, 131, 177, 178, 192, 328, then 239 and 171 at the end of the mesh block |

- Q239 (part A facts) and Q171 (part B facts) need the mesh taught first, so part C asks them. Q111 is retired (owner decision of 2026-12-13): nobody places it. Q246 and Q277 are the same question: chapter 6 uses only Q277, with answer A and E as the part C facts verify (owner decision of 2026-12-13).
- Letters: no run of 3 across the whole chapter. Part B ends with Q97 (B), so part C does not open with B. The coordinator reorders inside a block at join time when a run crosses parts.
- Terms: a term goes in the `terminos` of the first block that uses it. Part B recalls the Workload Identity and Secret terms part C needs, never the other way.

## Mechanics

Each chapter uses its new mechanic at least once, and at least two of `caza_error`, `terminal_paso`, `codigo_paso`, `anatomia_pregunta`, `ordena_pasos`, `mito_realidad`, `completa_comando`, `arbol_decision` and `flujo_eventos`. Fields and limits are in `gcp-pptx-template/docs/guia-usuario.md`, section "3 bis", and the chapter 2 block files are working examples.

- Chapter 1: `detective_sintomas` (symptom, clues, cause, fix).
- Chapter 3: `selector_etiquetas` (a selector lights the Pods whose labels match).
- Chapter 4: `reto_pistas` (a challenge with hints in three escalating levels).
- Chapter 5: `rollout_en_vivo` (old and new Pods swap step by step).

A `prediccion` at most every 6 slides. Every wrong prediction option carries `motivo` (5 to 8 words, acronyms written out, they get no footnotes) and the answer explanation stays at 8 to 12 words, so the answer slide stays under the 65 word limit. Pauses and block maps are added by the build.

## Labs

Teach only the current way per the official docs, even when the lab commands differ (owner decision). The lab's own command goes in one line of the notes as the course version. Outputs only when the lab text or the docs print them, trimmed, with `"nota_salida": "Salida resumida del laboratorio"` or `"Salida resumida de la documentación oficial"`. Each lab walkthrough ends with a "hazlo tú" slide that lists the lab's checkpoints by their real names. In code cards, split long lines, never rename a variable or a resource name.

## Quiz

| Chapter | Questions |
|---|---|
| 1 | 4 or 5 own questions, ids `m07-c1-q1` and up |
| 3 | bank 14 (B), 194 (A), 291 (C) |
| 4 | 3 or 4 own questions that combine chapters 1 to 3, ids `m07-c4-q1` and up |
| 5 | bank 12, 85, 211, 222, 106, 146, 198, 203, 20, 224, 239, 324, 40, 116, 166, 175, 280, 97, 113, 171, 207, 240, 70, 143, 180, 111, 131, 177, 178, 192, 328, in the block that teaches each one |
| 6 | spaced review and own cumulative questions, see the chapter 5 facts for 246 and 277 |

Every entry has `titular`, `resumen` (one Spanish line that matches the English stem in numbers and frequency), `claves` (up to 3 phrases copied from the English stem), `respuesta` (the answer that is true today), `explicacion` (30 to 70 words), `descartes` (one reason per wrong letter), `referencias` (1 or 2 slide ids that teach the concept, earlier in the same chapter), `notas` and `evidencia` (an official URL). Every term, service, command and distractor a question uses is taught on a visible slide before it. No run of 3 or more answers with the same letter in a chapter's quiz or in its predictions. Balance option lengths in own questions so the right one does not stand out.

An own question is written like the exam: a short English scenario with a constraint ("least operational effort", "without changing code"), 4 options of similar length, one correct, distractors that are real features used in the wrong place, and `evidencia` with the page that proves the answer.

## Done when

- `--chapter N` builds with 0 lint errors in the full problem list, `--check` passes, and `--answers` shows each answer matching its explanation.
- Every fact on a slide is in the chapter's facts file or in an official page cited in the slide's DICCIONARIO.
- The notes of each slide have ESCENARIO and DICCIONARIO, and the course version of an outdated fact is one line of notes.
- Every concept slide has an icon on every item and a "Concepto clave" band. A slide that cannot hold its band within 65 words is split into `<id>`, `<id>-2` and a full-width `<id>-resumen`, never trimmed.
