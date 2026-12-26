# Module 01, chapters 1 and 2: applied edits

Applied to both `.pptx` files on 2026-12-26, at the owner's request. The owner still edits these two decks in PowerPoint (decision 0006). Every item gives the slide number and the Spanish text. Slide numbers are those of the files of 2026-12-07, before the edit. Chapter 1 went from 132 to 137 slides and chapter 2 from 74 to 75.

What differs from the list below:

- A6 uses `--log-filter='severity>=ERROR'`, because the longer filter does not fit in the terminal of slide 83.
- C9, slide 47 splits the address into `API` and `OBJ`, for the same reason.
- D2 keeps the four diagrams of slide 62 on the new slide. The queue and the laundry example got their own slide.
- Some texts are shorter than the ones below, to fit their boxes.
- Found while editing: the 87 "Repasa lámina" and "Ver pregunta" buttons of both files had lost their target. They work again, and their numbers match the slides.

How it was made: the text of all 206 slides was read, both decks were exported to PDF with `qa_pdf.py`, and the claims marked with a source were compared with the official docs on 2026-12-26. No command was run in a Google Cloud project.

Work in this order. Group A teaches something wrong or a command that fails. Group B answers questions a beginner asks. Group C is layout. Group D adds slides.

## A. Fix first

| # | Slide | Problem | Change |
|---|---|---|---|
| A1 | 02, 28 | `gcloud sql databases list` fails without an instance. It lists the databases inside one instance | `gcloud sql instances list` |
| A2 | 02, 28 | `gcloud redis instances list` needs a region, unless one is saved in the configuration | `gcloud redis instances list --region=us-central1` |
| A3 | 01, 37 | Cloud Run cannot reach Memorystore with this command. It lacks the VPC network and the `REDIS_HOST` value | Command below |
| A4 | 01, 72 | Redis stores text or bytes, so saving a book object fails and reading it returns bytes | Code below |
| A5 | 01, 50 | An upload is safe to repeat only with a precondition. The slide contradicts slide 44 | Line below |
| A6 | 01, 83 | The metric filters `textPayload`, but slide 84 writes JSON, which lands in `jsonPayload` | `--log-filter='jsonPayload.message:"timeout"'` |
| A7 | 02, 26 | kubectl is marked "Incluida en el SDK". The install page says the package does not include it, and slide 18 installs it | "Se agrega con gcloud components install kubectl" |
| A8 | 02, 16 | "SDK: paquete con todo lo anterior" says that the SDK holds a terminal and an IDE | "Paquete con la CLI y las bibliotecas. No trae terminal ni IDE." |
| A9 | 02, 38 | The local disk is said to be erased on restart. The docs tie the loss to stopping or deleting the VM | "Se pierde al detener o borrar la VM." |
| A10 | 02, 22 | "filtra en la nube" is not always true. The client, the server or both can filter | "cada comando list acepta --filter, sin que programes nada" |
| A11 | 01, 67 | "Cloud Run, job procesa" suggests a Cloud Run job. A push subscription calls a service | "Cloud Run, servicio procesa". Footnote: "Trabajador: servicio suscrito que procesa los mensajes" |
| A12 | 01, 82 | "Tres herramientas" leaves out Trace and Profiler, and Monitoring does not only turn logs into numbers | Title: "Tres herramientas de Observability para empezar a vigilar tu app". Monitoring: "Mide la app (CPU, latencia, errores) y te avisa con alertas". Key idea, add: "Trace y Profiler llegan en el capítulo 8." |
| A13 | 02, 5 | "8 lenguajes" is out of date. The page now also lists Rust, Dart and Swift | "8+ lenguajes" and "Python, Node.js, Java, Go, C#, Ruby, PHP, C++ y otros" |
| A14 | 02, 58 | The answer about disks sends the reader to slides 35 and 36 (Cloud Shell) | First link: "Repasa lámina 38" |

A3, slide 37, replace the deploy command. The address is an example:

```bash
gcloud run deploy bookshelf --image=$IMG \
  --region=us-central1 \
  --network=default --subnet=default \
  --set-env-vars=REDIS_HOST=10.0.0.3 \
  --min-instances=0 --max-instances=20
```

Card 3: "Red: Memorystore solo tiene IP privada. Con --network, Cloud Run entra a tu red y llega a Redis."

A4, slide 72:

```python
def obtener_libro(id):
    dato = r.get(f"libro:{id}")
    if dato:
        return json.loads(dato)
    libro = db.buscar_libro(id)
    r.set(f"libro:{id}", json.dumps(libro), ex=300)
    return libro
```

Card 3, add: "json.dumps convierte el libro en texto, porque Redis no guarda objetos."

A5, slide 50, last line:

```python
blob.upload_from_filename("dune.jpg", retry=reintento, if_generation_match=0)
```

Card 4: "if_generation_match=0 significa «solo si el archivo aún no existe». Así repetir la subida no pisa nada."

## B. Questions a beginner would ask

| # | Slide | Question | Text to add |
|---|---|---|---|
| B1 | 01, 15 | Where does `$_IMG` come from? | At the end of the file: `substitutions:` and `_IMG: us-central1-docker.pkg.dev/mi-proyecto/bookshelf/app:v1.4`. Card 3: "Las variables tuyas empiezan con guion bajo." |
| B2 | 01, 10 and 16 | Is SCM "Source Control" or "Source Code"? | Use one name in both: "Source Code Management, gestión del código fuente" |
| B3 | 01, 41 | What is backoff? It is used here and explained on slide 45 | Footnote: "Backoff: esperar cada vez más antes de reintentar" |
| B4 | 01, 40 | Why does 429 go with the server errors if it starts with 4? | "429 empieza con 4, pero tu petición estaba bien. Solo llegaron demasiadas." |
| B5 | 01, 61 | Is the time the same in Cloud Run? | "En GKE tienes 30 s por defecto. En Cloud Run son 10 s." |
| B6 | 01, 80 | Does writing ERROR make it an error in Logging? | "La palabra ERROR en el texto no basta. El nivel va en el campo severity (lámina 84)." |
| B7 | 02, 9 | Do I enable it once or on every deploy? | "Se habilita una sola vez por proyecto." |
| B8 | 02, 12 | How is `gcloud auth login` different from `application-default login`? | "El primero es para los comandos que escribes tú. El segundo es para el código que pruebas en tu equipo." |
| B9 | 02, 18 | Why does `components install` fail for me? | "Si instalaste gcloud con apt o yum, agrega las piezas con apt o yum." |
| B10 | 02, 28 | Are these the only four? | Title: "Cuatro bases de datos para empezar". Key idea, add: "Firestore, AlloyDB y BigQuery llegan en el capítulo 3." |
| B11 | 02, 32 | Do I type `$` before Python? | Remove `$` from the three Python lines and keep it only on `pip install` |
| B12 | 02, 43 | Why does step 3 have two `$`, and what do I do on Windows? | Remove the first `$`. Add: "En Windows: gcloud beta emulators pubsub env-init > set_vars.cmd y luego set_vars.cmd" |

## C. Times, counts and layout

| # | Slide | Change |
|---|---|---|
| C1 | 01, 2 and 02, 2 | Agenda times, in order: 145 min + 25 quiz, 65 + 20, 130 + 90, 70 + 50, 55 + 10, 55 + 65, 55 + 40, 75 + 60, 15 + 10 |
| C2 | 01, 7 and 02, 3 | "145 min + 25 quiz" and "65 min + 20 quiz" |
| C3 | 01, 132 and 02, 74 | Next chapter: "65 min" and "130 min" |
| C4 | 01, 3 | 242 questions, "236 del banco y 6 propias" (it says 241 and 5) |
| C5 | 01, 90 | The last line of each card runs over the bottom edge. Make the three white cards taller, or move the last line up |
| C6 | 01, 53, 57, 59, 63, 64 and 65 | The footer says "Bloque 1 de 3". They belong to block 2 |
| C7 | 01, 38 to 99 | There is no pause for 60 slides, and slide 4 promises one every 15 minutes. Copy slide 38 after 56, 68 and 84 |
| C8 | 02, 48 | Copy the pause of slide 33 before the quiz, with "Al volver: el quiz del capítulo" |

The minutes of these two chapters were counted by hand with the table `SLIDE_MINUTES`, because the decks have no JSON. They are estimates.

C9. `qa_pdf.py` reports 11 commands cut inside a word: one on slide 83 of chapter 1 and ten on slides 19, 23, 25, 43, 46 and 47 of chapter 2. Break each at a space, with `\` at the end of the line:

```text
01, 83   gcloud logging metrics create errores-app \
           --log-filter='jsonPayload.message:"timeout"'
02, 19   gcloud config set compute/region \
           us-central1
02, 23   gcloud compute instances list \
           --filter="zone:us-central1-a status=RUNNING"
         gcloud compute instances list \
           --format="table(name,zone,status)"
         gcloud compute instances list \
           --format="value(name)"
02, 25   bq query --use_legacy_sql=false \
           'SELECT COUNT(*) FROM
           `bigquery-public-data.samples.shakespeare`'
02, 43   gcloud components install \
           pubsub-emulator
         gcloud beta emulators pubsub start \
           --project=mi-proyecto
02, 46   gcloud storage cp ./datos.csv \
           gs://mi-bucket/
         gcloud compute scp --recurse \
           ./local-scripts mi-vm:server-scripts \
           --zone=us-east1-b
02, 47   URL=https://storage.googleapis.com/storage/v1
         TOKEN=$(gcloud auth print-access-token)
         curl -H "Authorization: Bearer $TOKEN" \
           "$URL/b/mi-bucket/o/informe.csv?fields=name,size"
```

Slide 25 also changes the outer quotes to single ones. Inside double quotes, Bash runs the text between backticks as a command. Slide 47 now asks for two properties, so its comment says "Pide solo dos propiedades".

## D. New slides

**D1. Chapter 1, after 44. Title: "Una clave única evita cobrar dos veces al reintentar".**
Drawing: Bookshelf sends `POST /cobro` with `clave: pedido-881` twice, and Pagos charges once.
1. "Primer intento: Pagos cobra $10 y anota la clave pedido-881."
2. "La respuesta se pierde en la red y la app reintenta con la misma clave."
3. "Pagos reconoce la clave, no cobra otra vez y devuelve el mismo resultado."

Key idea: "con una clave única, repetir un POST también es seguro." Footnote: "Clave de idempotencia: identificador que el servidor usa para reconocer una petición repetida".

**D2. Chapter 1, split 62 in two.** It explains the queue and four services at once. Keep the queue and the laundry example on 62. Move the four services to a new slide, "Cuatro servicios para trabajo en segundo plano, según lo que necesitas":
- "¿Muchos deben enterarse? Pub/Sub."
- "¿Una tarea para un servicio, a ritmo controlado? Cloud Tasks."
- "¿Un hecho debe disparar una acción? Eventarc."
- "¿Varios pasos en orden, con manejo de errores? Workflows."

Key idea: "el módulo 02 explica cada uno. Aquí basta con reconocerlos."

## After editing

Copying or adding slides moves the ones after them. The "Repasa lámina" buttons keep their link in PowerPoint, but the number written on them does not change. Groups A and B move nothing. Do C7, C8 and D last, then correct the numbers on the buttons and run:

```powershell
python scripts/qa_pdf.py --pptx decks/01-foundations/01-01-best-practices.pptx
python scripts/qa_pdf.py --pptx decks/01-foundations/01-02-getting-started.pptx
```

## Sources

- A1: <https://docs.cloud.google.com/sdk/gcloud/reference/sql/databases/list>
- A2: <https://docs.cloud.google.com/sdk/gcloud/reference/redis/instances/list>
- A3: <https://docs.cloud.google.com/memorystore/docs/redis/connect-redis-instance-cloud-run>
- A5: <https://docs.cloud.google.com/storage/docs/retry-strategy>
- A6: <https://docs.cloud.google.com/run/docs/logging>
- A7: <https://docs.cloud.google.com/sdk/docs/install-sdk>
- A9: <https://docs.cloud.google.com/compute/docs/disks/local-ssd>
- A10: <https://docs.cloud.google.com/sdk/gcloud/reference/topic/filters>
- A11: <https://docs.cloud.google.com/run/docs/triggering/pubsub-triggers>
- A13: <https://docs.cloud.google.com/apis/docs/cloud-client-libraries>
- B5, Cloud Run: <https://docs.cloud.google.com/run/docs/container-contract>
- B9: <https://docs.cloud.google.com/sdk/docs/components>
- B12: <https://docs.cloud.google.com/pubsub/docs/emulator>
