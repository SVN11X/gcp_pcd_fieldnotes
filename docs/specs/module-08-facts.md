# Module 08: verified facts (Develop Serverless Applications on Cloud Run)

Research for the writer brief of the deck `08-serverless` (course_templates/741, five labs, intermediate skill badge course). Facts only, no deck content. Checked on 2026-12-14 against the live official pages (downloaded and read as text, then searched for the exact wording). Every quote has at most 25 words. Anything not confirmed in an official page is in the UNVERIFIED list.

- Course source: `google_skills_pde_extractor/certifications/pcd_path_82/ai_library/by_path/path_82/08_develop-serverless-applications-on-cloud-run/`. Labs GSP644 (manual updated Nov 20, 2026, tested Nov 4, 2026), GSP650 (Nov 20, 2026, tested Nov 5, 2026), GSP761 (Nov 20, 2026, tested Oct 6, 2026), GSP762 (Nov 4, 2026, tested Nov 4, 2026) and the challenge GSP328 (manual Nov 20, 2026, tested **Nov 28, 2023**, E37). The lab case is "Pet Theory" (veterinary clinics). The deck case is Copistería, so do not copy the Pet Theory names.
- Fact id prefixes: O origins, CS customer cases, P PDF pipeline with Cloud Storage, Pub/Sub and Cloud Run (ch1), R resilient asynchronous delivery (ch2), G Go REST API on Cloud Run with Firestore (ch3), D PDFs with Go (ch4), C service-to-service access for the challenge (ch5), X exam topics beyond the labs (ch6), E errata, K commands.
- URL moves found today: `cloud.google.com/run/docs/triggering/pubsub-push` answers a redirect to `docs.cloud.google.com/run/docs/tutorials/pubsub`. `pubsub/docs/handling-failures` moves to `pubsub/docs/dead-letter-topics`. The Container Registry deprecation page now lands on the Artifact Registry overview. `artifact-registry/docs/transition/setup-gcr-repo` moves to `.../transition/gcr-repositories`. `anthos/docs` lands on `kubernetes-engine/docs`, and `anthos/run/docs` lands on `kubernetes-engine/enterprise/knative-serving/docs`. `traffic-director/docs/overview` lands on `service-mesh/docs/overview`. `eventarc/docs/run/route-trigger-cloud-storage` moves to `eventarc/standard/docs/run/route-trigger-cloud-storage`. `firestore/native/docs/firestore-or-datastore` moves to `datastore/docs/firestore-or-datastore`. `libreoffice.org/about-us/who-are-we/` moves to `libreoffice.org/who-are-we/`. 404 today: `run/docs/tutorials/pdf`, `run/docs/choosing-compute-option`, `eventarc/standard/docs/retry`, the GA page `gcloud services identity create` (only the beta page exists), and the 2019 blog URL `.../announcing-cloud-run-containers-without-infrastructure`.
- Name changes found today: "Cloud Run for Anthos" is now "Knative serving" on GKE Enterprise (O3, X5). Anthos Service Mesh and Traffic Director are now Cloud Service Mesh (X6). Cloud Functions is Cloud Run functions (recall 03). Container Registry is gone, `gcr.io` paths are served by Artifact Registry (P15). `gcloud beta firestore import` is now `gcloud firestore import` (E26). `gcloud beta services identity create` is marked BETA, the GA command is `gcloud workload-identity service-agents generate` (E8). Anthos is now GKE Enterprise (the Knative serving docs sit under "GKE Enterprise").
- Running case Copistería: no collision. The running cases in `content/*/deck.json` are Bookshelf (01), Comanda (02), Boletería (03), FotoLab (04), RutaExpress (05, deliveries), MenteClara (06), LigaBarrio (07) and FeriaVecinal (09, other worktree). No file under `content/` or `docs/` contains "copister". FotoLab processes customer photos in containers (04), so keep Copistería on documents (DOCX, XLSX to PDF) and on counter orders, and do not use photo examples.

## 1. Origin facts

Already covered elsewhere, recall only:
- Pub/Sub origin: 02-orchestration #83 `c02-pubsub-origin` (also #66 `c02-origin-pubsub`). Eventarc origin: 02 #84 `c02-eventarc-origin`. CloudEvents origin: 02 #145.
- Docker and OCI origin: 04-containers #9 `c01-docker-oci-origin`. Kubernetes origin: 04 #133 and 07 #81.
- Cloud Functions origin: 03-functions #8 `c01-gcf-origin`. Firestore origin: 03 #364 `c04-firestore-origin`. Istio and mesh names: 07 #448 `c05-mesh-why`, #452 `c05-csm-names`.
- Cloud Build and Artifact Registry have no origin slide in the older decks. Not researched here (optional, Cloud Build could get one in ch1 if the owner wants).

New in this module (first time in the guide): Cloud Run, Knative, Go, LibreOffice, gRPC.

O1. Cloud Run launched at Google Cloud Next 2019 (April). Steren Giannini, May 20, 2019: "we launched Cloud Run, a serverless compute platform that lets you run any stateless request-driven container on a fully managed environment." The same post says it "scales it up and down, all the way to zero" and "Run publicly accessible web services or APIs, or securely push Pub/Sub events to private Cloud Run microservices." The course video for lab 01 is that Next '19 session. https://cloud.google.com/blog/products/serverless/cloud-run-bringing-serverless-to-containers

O2. Cloud Run became generally available on November 14, 2019 (Oren Teich, Pali Bhat): "Cloud Run is generally available". Same post, now with an editor's note: "Cloud Run for Anthos" was renamed "Knative serving", and "Cloud Run" now means fully managed Cloud Run, which "does not use Knative but offers portability with the Knative API." https://cloud.google.com/blog/products/serverless/knative-based-cloud-run-services-are-ga

O3. Knative (same GA post): "Knative, the open API and runtime environment on which Cloud Run is based". Today the Knative serving docs say it is "Google's managed and fully supported Knative offering" for "hybrid and multi-cloud environments", under GKE Enterprise. https://docs.cloud.google.com/kubernetes-engine/enterprise/knative-serving/docs

O4. Go. Robert Griesemer, Rob Pike and Ken Thompson "started sketching the goals for a new language on the white board on September 21, 2007." "Go became a public open source project on November 10, 2009." Reason in the FAQ: "we had become frustrated by the undue complexity required to build large software projects". Go 1 was announced March 28, 2012 as "a stable foundation". The release page lists go1.27.0 released 2026-08-19 as the newest. https://go.dev/doc/faq, https://go.dev/blog/go1, https://go.dev/doc/devel/release

O5. LibreOffice. Launched "as a fork of OpenOffice.org on September 28, 2010" by community project leaders (TDF blog, 2015). Today: "LibreOffice is free and open source software, originally based on OpenOffice.org", a project of the not-for-profit The Document Foundation, under the Mozilla Public License v2.0. https://blog.documentfoundation.org/blog/2015/09/28/five-years-of-libreoffice/, https://www.libreoffice.org/who-are-we/, https://www.libreoffice.org/licenses/

O6. gRPC. Google Developers Blog, February 26, 2015: "Today, we are open sourcing gRPC, a brand new framework for handling remote procedure calls." grpc.io adds that Google used an internal RPC system called Stubby "for over a decade" and "In March 2015, Google decided to build the next version of Stubby and make it open source." The two pages differ by a month (UNVERIFIED which to teach, use the blog date). https://developers.googleblog.com/en/introducing-grpc-a-new-open-source-http2-rpc-framework/, https://grpc.io/about/

Customer cases (figures are self-reported by the customer):

CS1. Airbus Defence and Space, Thomas Bonfort, Cloud Run alpha tester (same May 2019 post): "Cloud Run allows us to access, process and serve large amounts of imagery data stored in Google Cloud Storage". The Next '19 video says the images are several gigabytes each and that a binary toolchain runs in the container. Fits ch1 (custom binaries in containers). https://cloud.google.com/blog/products/serverless/cloud-run-bringing-serverless-to-containers

CS2. Narvar (GA post, CTO Ram Ravichandran): Cloud Run "accelerated our developer velocity by 3X" and let developers "create new services at scale with ZERO dev-ops involvement". Fits ch2 (small team, no operations). https://cloud.google.com/blog/products/serverless/knative-based-cloud-run-services-are-ga

CS3. QI Tech (same post, about Cloud Run for Anthos, now Knative serving): the lead DevOps engineer says it brings "application level auto scaling to our Kubernetes clusters". Fits Q153 (hybrid). https://cloud.google.com/blog/products/serverless/knative-based-cloud-run-services-are-ga

## 2. Core concepts at beginner level

### 2a. A PDF converter driven by Cloud Storage events (chapter 1, GSP644)

P1. Cloud Storage can announce changes to Pub/Sub. "Sent when a new object (or a new generation of an existing object) is successfully created in the bucket." That is `OBJECT_FINALIZE`. "A failed upload does not trigger this event." Each message carries attributes `eventType`, `objectId` and `bucketId`, and with `JSON_API_V1` the payload is "a UTF-8 string containing the resource representation of the object's metadata." https://docs.cloud.google.com/storage/docs/pubsub-notifications

P2. Not exactly once and not in order. "Cloud Storage guarantees at-least-once delivery to Pub/Sub", so "you could receive multiple messages, with multiple IDs, that represent the same Cloud Storage event." "Notifications are not guaranteed to be published in the order Pub/Sub receives them." If you change the object because of a notification, "use the object's generation and metageneration numbers as preconditions on your update request." https://docs.cloud.google.com/storage/docs/pubsub-notifications

P3. The command does the setup. `gcloud storage buckets notifications create` "verifies that the destination Cloud Pub/Sub topic exists, creating it if necessary", and checks that the Cloud Storage service agent may publish, "granting the permission if necessary." That is why the lab never runs `gcloud pubsub topics create new-doc`. Limit: "up to 100 total notification configurations and up to 10 notification configurations set to trigger for a specific event." `--object-prefix` filters by name prefix. https://docs.cloud.google.com/sdk/gcloud/reference/storage/buckets/notifications/create

P4. The service agent that delivers events "must have the Pub/Sub Publisher role" (`roles/pubsub.publisher`) on the topic. https://docs.cloud.google.com/storage/docs/reporting-changes

P5. Other ways to react to a bucket (recall 02 #150 `c03-eventarc-filters`, 03 #30 and #84 to #87). "In Cloud Run, you can trigger services from Cloud Storage using Eventarc", the event type is `google.cloud.storage.object.v1.finalized`, and "the service and the bucket must be in the same Google Cloud project." The Cloud Storage page points to Cloud Run functions "if you only want to trigger a lightweight, stand-alone function". The lab uses the older and more manual route (notification, topic, push subscription) because it shows each piece. https://docs.cloud.google.com/run/docs/triggering/storage-triggers, https://docs.cloud.google.com/storage/docs/pubsub-notifications

P6. Official twin of the lab. The Cloud Run tutorial "process images from Cloud Storage" follows the same chain: upload, Cloud Storage publishes to Pub/Sub, Pub/Sub pushes to Cloud Run, the service reads the file, processes it with a command-line tool (ImageMagick) and uploads the result "to another Cloud Storage bucket". "Using a separate bucket prevents processed images from re-triggering the service." https://docs.cloud.google.com/run/docs/tutorials/image-processing

P7. Push delivery. "In push delivery, Pub/Sub initiates requests to your subscriber application to deliver messages." The body is wrapped by default and "The message data is in the message.data field and is base64-encoded" (hence the lab's `decodeBase64Json`). Push works well with "Cloud Run functions, Cloud Run, and Google Kubernetes Engine". https://docs.cloud.google.com/pubsub/docs/push

P8. How a push endpoint answers. "To acknowledge the message, return one of the following status codes": 102, 200, 201, 202 or 204. "To send a negative acknowledgment for the message, return any other status code." Then "Pub/Sub resends the message." The lab's service returns "OK" (200) even when its `catch` block caught an error, so a failed conversion is acknowledged and never retried (E4). https://docs.cloud.google.com/pubsub/docs/push

P9. Push authentication. "the Pub/Sub service signs a JWT and sends the JWT in the authorization header of the push request." The JWT is an OpenID Connect token whose `email` and `aud` claims you can check, and it "may be up to an hour old." Creating the subscription needs `iam.serviceAccounts.actAs` on the chosen service account. The Pub/Sub service agent `service-PROJECT_NUMBER@gcp-sa-pubsub.iam.gserviceaccount.com` signs it and needs `roles/iam.serviceAccountTokenCreator`. https://docs.cloud.google.com/pubsub/docs/authenticate-push-subscriptions

P10. Cloud Run's version of that rule. "if your project was created after that date, you do not need to grant it this role" (cut-off April 8, 2021, because the service agent already has `roles/pubsub.serviceAgent`). For Cloud Run, "there is a built-in authentication check that the token is valid" and an authorization check that the service account may invoke the service. https://docs.cloud.google.com/run/docs/triggering/pubsub-triggers

P11. Acknowledgment deadline. Pub/Sub's default is 10 seconds, minimum 10, maximum 600. Cloud Run's own page says push subscriptions "have a default acknowledgment deadline of 10 seconds and a maximum of 10 minutes". The Cloud Run docs create the subscription with `--ack-deadline=600`, "the 10-minute maximum". The lab leaves the default, so a conversion that takes longer than 10 seconds is delivered again (E5). "You can't modify the acknowledgment deadline of individual messages that you receive from push subscriptions." https://docs.cloud.google.com/pubsub/docs/subscription-properties, https://docs.cloud.google.com/run/docs/configuring/request-timeout, https://docs.cloud.google.com/run/docs/tutorials/pubsub

P12. The Cloud Run request timeout is a different clock: default 300 seconds, up to 3600. Recall 05 #141 `c03-predict-504-timeout`. https://docs.cloud.google.com/run/docs/configuring/request-timeout

P13. Run any binary in a container. "You can deploy code written in any programming language on Cloud Run if you can build a container image from it." The official "using system packages" tutorial installs a command-line tool in the Dockerfile exactly like the lab does with LibreOffice: `RUN apt-get update -y && apt-get install -y graphviz && apt-get clean`. Alpine needs `RUN apk --no-cache add graphviz`. https://docs.cloud.google.com/run/docs/overview/what-is-cloud-run, https://docs.cloud.google.com/run/docs/tutorials/system-packages

P14. LibreOffice without a screen. `--headless` "Starts in 'headless mode' which allows using the application without user interface." The conversion syntax is `soffice --convert-to OutputFileExtension[:OutputFilterName[:OutputFilterParams[,param]]] [--outdir output_dir]`, for example `--convert-to pdf *.doc`. The lab's `libreoffice` command name is the Debian launcher (UNVERIFIED, see section 9). https://help.libreoffice.org/latest/en-US/text/shared/guide/start_parameters.html, https://help.libreoffice.org/latest/en-US/text/shared/guide/convertfilters.html

P15. The disk is memory. Cloud Run's file system "is an in-memory file system, so writing to it uses the instance's memory." "Data written to the file system doesn't persist when the instance stops." "You cannot specify a size limit for this files system", so a big file can "crash the instance". Default memory is 512 MiB, which is why the lab deploys with `--memory=2Gi`. Recall 05 #143 `c03-filesystem-storage` and 04 #178. https://docs.cloud.google.com/run/docs/container-contract, https://docs.cloud.google.com/run/docs/configuring/services/memory-limits

P16. A converter runs commands on names the user chose, so mind injection. The system-packages tutorial warns: "If you extend the current sample to accept user input as command-line parameters, you should protect against command-injection attacks." Ways to prevent it: map inputs to supported values, validate against known-safe values, escape. It also advises a service account "that has not been granted any permissions" instead of "the default account". The lab's Node code builds a shell string with the object name (E3). https://docs.cloud.google.com/run/docs/tutorials/system-packages

P17. Concurrency and parallel work. Default maximum concurrent requests is "80 times the number of vCPUs" for services created with gcloud or Terraform (80 in the console), up to 1,000. "if your code cannot process parallel requests, set concurrency to 1". The lab pins `--max-instances=1` (lab 01) and `3` (lab 04). The maximum "can be exceeded for a brief period due to circumstances such as traffic spikes." https://docs.cloud.google.com/run/docs/about-concurrency, https://docs.cloud.google.com/run/docs/configuring/max-instances

P18. Container images and `gcr.io`. "All gcr.io URLs are hosted on Artifact Registry, including Google-owned images with gcr.io URLs." The Cloud Build `--tag` "must be in the gcr.io or pkg.dev namespace." The current Cloud Run tutorials use `REGION-docker.pkg.dev/PROJECT_ID/REPOSITORY/IMAGE`. Labs 03 and 04 already use `pkg.dev`, labs 01, 02 and 05 still use `gcr.io` (E1). https://docs.cloud.google.com/artifact-registry/docs/transition/gcr-repositories, https://docs.cloud.google.com/sdk/gcloud/reference/builds/submit, https://docs.cloud.google.com/run/docs/tutorials/pubsub

P19. Private by default for callers. "By default, each request must include a Google-signed ID token or access token that identifies the caller." The Cloud Run Invoker role (`roles/run.invoker`) "Can invoke Cloud Run services, instances and execute Cloud Run jobs." Today's recommended way to make a service public is to "Disable the Cloud Run Invoker IAM check" (`--no-invoker-iam-check`), `--allow-unauthenticated` still works. Recall 05 #56 `c01-iam-invoker-gate`. https://docs.cloud.google.com/run/docs/authenticating/overview, https://docs.cloud.google.com/run/docs/authenticating/public, https://docs.cloud.google.com/iam/docs/roles-permissions/run

P20. Who the service runs as. If you do not pass a service account, Cloud Run "uses the Compute Engine default service account", which, depending on the organization policy, "might automatically be granted the Editor role". "If you created your organization after May 3, 2024, this constraint is enforced by default." Recall 05 #98 `c02-default-sa-risk`. https://docs.cloud.google.com/run/docs/securing/service-identity

### 2b. Resilient asynchronous delivery (chapter 2, GSP650)

R1. Default delivery is at least once. "By default, Pub/Sub performs at-least-once message delivery." "Retries might also occur before the acknowledgment deadline, or after a message has been acknowledged." So a service must tolerate repeats. Recall 02 #101 `c02-at-least-once`, #104 `c02-idempotent`, 03 #469 to #472. https://docs.cloud.google.com/dataflow/docs/concepts/streaming-with-cloud-pubsub

R2. Retry policy. "By default, the retry policy for a subscription is set to use Retry immediately." The alternative is "Retry after exponential backoff delay" with a minimum delay (default 10 seconds) and a maximum (default 600 seconds, the longest allowed). Flags: `--min-retry-delay`, `--max-retry-delay`. https://docs.cloud.google.com/pubsub/docs/subscription-properties, https://docs.cloud.google.com/sdk/gcloud/reference/pubsub/subscriptions/create

R3. Push backoff is separate and automatic. "If a push subscriber sends too many negative acknowledgments, Pub/Sub might start delivering messages using a push backoff", between 100 milliseconds and 60 seconds. "Push backoff can't be turned on or off." It applies to the whole subscription, not one message. https://docs.cloud.google.com/pubsub/docs/push

R4. How long a message waits. Message retention defaults to 7 days (minimum 10 minutes, maximum 31 days). After that, "Pub/Sub might discard the message independent of the acknowledgment state". So the lab's "no data was lost" holds only while the service is fixed inside the retention window (E12). https://docs.cloud.google.com/pubsub/docs/subscription-properties

R5. Dead-letter topic. "To manage undeliverable messages that subscribers can't acknowledge, Pub/Sub can forward them to a dead-letter topic". "You configure a dead-letter topic on a subscription, not on the topic it pulls from." Maximum delivery attempts: minimum 5, maximum 100, default 5, and it is approximate ("best-effort"). Attempts are counted only "when a dead-letter topic is configured correctly and includes the correct IAM permissions." https://docs.cloud.google.com/pubsub/docs/dead-letter-topics

R6. Dead-letter permissions. The Pub/Sub service agent needs the publisher role on the dead-letter topic and the subscriber role on the subscription. "To process dead letter messages, remember to add a subscription to your dead letter topic." Messages "published to a topic with no subscriptions are lost." The forwarded message is wrapped and carries attributes naming the source subscription. Concept already in 02 #107 `c02-dead-letter` (the card has no numbers or roles). https://docs.cloud.google.com/pubsub/docs/dead-letter-topics

R7. Exactly-once delivery is not for push. "Only the pull subscription type supports exactly-once delivery." "Push and export subscriptions don't support exactly-once delivery." It applies "within a cloud region", costs "significantly higher publish-to-subscribe latency" and is enabled with `--enable-exactly-once-delivery`. So a Cloud Run push consumer must be idempotent. https://docs.cloud.google.com/pubsub/docs/exactly-once-delivery

R8. Fan out. Pub/Sub "delivers events to all the services that react to them", one subscription per consumer (the lab's `email-service-sub` and `sms-service-sub` on the same topic). Adding a consumer does not touch the publisher. Recall 02 #131 `c03-pubsub-parts`, 05 #168 to #170 and #174 to #178 (RutaExpress lab 2, public producer, private consumer). https://docs.cloud.google.com/pubsub/docs/overview

R9. Which service for which asynchronous call. Cloud Run docs: "Cloud Tasks for one to one asynchronous communication", "Pub/Sub for one to many, one to one, and many to one", "Cloud Scheduler for regularly scheduled", "Eventarc for event-based communication". Recall 02 #186 `c03-tasks-origin`, #196 `c03-tasks-delivery`. https://docs.cloud.google.com/run/docs/authenticating/service-to-service

R10. Two supported Pub/Sub triggers for Cloud Run. "Direct Pub/Sub trigger (Recommended): Route messages directly to your service or function using Pub/Sub." The service receives "the standard Pub/Sub push request". The Eventarc-based trigger delivers CloudEvents and is for "Eventarc's advanced filtering or routing features". The lab builds the direct kind by hand. https://docs.cloud.google.com/run/docs/triggering/pubsub-triggers

R11. What a good handler returns (official sample): "Success codes, such as HTTP 200 or 204, acknowledge complete processing of the Pub/Sub message." "Error codes, such as HTTP 400 or 500, indicate the message will be retried". The lab's services return 204 on success and 500 on failure, which matches. https://docs.cloud.google.com/run/docs/tutorials/pubsub

R12. Public front door, private workers. The Cloud Run tutorial deploys the consumer with `--no-allow-unauthenticated` so "you can rely on Cloud Run's automatic Pub/Sub integration to authenticate requests". In the lab the lab-report service is public on purpose (the lab company posts to it) and email and SMS are private. https://docs.cloud.google.com/run/docs/tutorials/pubsub

### 2c. A REST API in Go with Firestore (chapter 3, GSP761)

G1. Cloud Run can build Go for you. "Cloud Run automatically builds a Dockerfile for you when you deploy from source code." Command `gcloud run deploy --source .`. The quickstart server listens on the `PORT` variable and defaults to 8080 (the lab's `main.go` does the same). Recall 05 #152 `c03-complete-source-deploy`. https://docs.cloud.google.com/run/docs/quickstarts/build-and-deploy/deploy-go-service, https://docs.cloud.google.com/run/docs/container-contract

G2. The lab's way, a prebuilt binary in a small image. Distroless images "do not contain package managers, shells or any other programs you would expect to find in a standard Linux distribution". The smallest, `gcr.io/distroless/static-debian13`, "is around 2 MiB." The README's Go example is a multi-stage build with `CGO_ENABLED=0` copying the binary into the static image. Cloud Run "specifically supports the Linux x86_64 ABI format". Recall 04 #61 `c01-distroless-size`, #62 `c01-multistage-layers`. https://raw.githubusercontent.com/GoogleContainerTools/distroless/main/README.md, https://docs.cloud.google.com/run/docs/container-contract

G3. Routing in the standard library today. Go 1.22: "Registering a handler with a method, like "POST /items/create", restricts invocations of the handler to requests with the given method." "Wildcards in patterns, like /items/{id}, match segments of the URL path" and the value comes from `Request.PathValue`. The lab pulls in `gorilla/mux` only for `/v1/customer/{id}`. https://go.dev/doc/go1.22

G4. A common Go mistake the lab makes. Go 1.24: the `printf` check "now reports a diagnostic for calls of the form fmt.Printf(s), where s is a non-constant format string, with no other arguments." The lab writes `fmt.Fprintf(w, fmt.Sprintf(...))`. https://go.dev/doc/go1.24

G5. Firestore from server code uses IAM, not rules. "The server client libraries bypass all Firestore Security Rules and instead authenticate through Google Application Default Credentials." The create-database page says "Select Restrictive if you don't plan to use the Firebase mobile and web SDKs." The lab picks "Open", which is irrelevant to the Go server and wrong for a database with customer data (E23). https://docs.cloud.google.com/firestore/native/docs/security/get-started, https://docs.cloud.google.com/firestore/native/docs/manage-databases

G6. Firestore roles and editions. `roles/datastore.user` has `datastore.entities.*` and `datastore.databases.get`, enough for the lab's API. Editions: "Standard edition: provides the core Firestore capabilities including a standard query engine, automated indexing". The Go client is `firestore.NewClient(ctx, projectID)` (the docs also hard-code the project id). Recall 01 #23, #24 and 03 #364. https://docs.cloud.google.com/firestore/native/docs/security/iam, https://docs.cloud.google.com/firestore/native/docs/editions-overview, https://docs.cloud.google.com/firestore/native/docs/create-database-server-client-library

G7. The service identity of the Go API. Cloud Run separates the deployer account from "a service identity for runtime requests to Google Cloud services with Cloud Client Libraries, such as Cloud Storage, Firestore". The lab never sets `--service-account`, so the API runs as the Compute Engine default service account (P20). https://docs.cloud.google.com/run/docs/securing/service-identity

G8. Public on purpose or by accident. The lab goal is to let insurers see totals "without exposing Personal Identifiable Information", step 4 of Ruby's plan is "Add authentication to the REST API", but the lab deploys with `--allow-unauthenticated` and never adds step 4 (E19). Authentication options: P19 and C1. A product called "API Gateway" exists (module 09 F8), the lab's "REST API gateway" is a plain Cloud Run service.

### 2d. PDFs with Go (chapter 4, GSP762)

D1. A Go service that shells out safely. The official sample runs the tool with `exec.Command("/usr/bin/dot", args...)` and feeds stdin and stdout, no shell string. The lab's Go converter does the same with `exec.Command("libreoffice", "--headless", "--convert-to", "pdf", "--outdir", localDir, localFilePath)`, which is the safer shape compared with lab 01's `exec` of a string (E3). https://docs.cloud.google.com/run/docs/tutorials/system-packages

D2. Private temp folder per request. `os.MkdirTemp` "creates a new temporary directory", and "Multiple programs or goroutines calling MkdirTemp simultaneously will not choose the same directory." The lab removes it with `defer os.RemoveAll(localDir)`. https://pkg.go.dev/os

D3. Artifact Registry and Cloud Build in the current form (lab 04 already uses it). https://docs.cloud.google.com/run/docs/tutorials/pubsub (commands in section 3, K9 and K10).

D4. Retries and poison files. The lab's Go handler answers 500 when download, conversion or upload fails, so Pub/Sub keeps retrying a file LibreOffice can never convert (a corrupt DOCX) until retention ends or a dead-letter policy removes it (R5). Deleting the original is "not a blocking error" in the code, so a duplicate delivery for an already converted file fails at download and returns 500 as well (UNVERIFIED by running, from reading the lab code).

D5. Amd64 base image. Cloud Run runs x86_64 containers only, so `FROM amd64/debian` is fine on Apple Silicon builds too. The lab's image tag is not pinned (E32). https://docs.cloud.google.com/run/docs/container-contract

### 2e. Service-to-service access for the challenge (chapter 5, GSP328)

C1. Calling a private Cloud Run service. "Google recommends that you use IAM and a service identity based on a per-service user-managed service account that has been granted the minimum set of permissions". Steps: make the calling service's service account a principal on the receiving service with `roles/run.invoker`, fetch a Google-signed ID token, set its audience (`aud`) "to the URL of the receiving service or a configured custom audience", and send it in `Authorization: Bearer ID_TOKEN` or `X-Serverless-Authorization: Bearer ID_TOKEN`. Custom domains are not supported as the audience. Recall 05 #84 `c02-oauth-vs-oidc`, #87 `c02-s2s-flow`, #104 to #109 (billing-service lab 1). https://docs.cloud.google.com/run/docs/authenticating/service-to-service

C2. Inside Cloud Run the token comes from the metadata server: `curl "http://metadata.google.internal/computeMetadata/v1/instance/service-accounts/default/identity?audience=[AUDIENCE]" -H "Metadata-Flavor: Google"`. The header "lets the metadata server return the data you requested". https://docs.cloud.google.com/run/docs/authenticating/service-to-service

C3. A newer shortcut, Preview: "express links (Preview) on ambient networking" connect services in the same project and region and "automatically handle authentication token injection". Do not teach as exam material. https://docs.cloud.google.com/run/docs/authenticating/service-to-service

C4. The identity of a service is chosen at deploy time with `--service-account`: "the email address of an IAM service account associated with the revision of the service." https://docs.cloud.google.com/sdk/gcloud/reference/run/deploy

C5. Public staging, private production. A public frontend with a private backend is the usual shape. The front calls the back with its own service account. Ingress is a separate switch, `--ingress` default `all`, and "the --[no-]allow-unauthenticated flag separately controls the identities allowed to call the service." Recall 05 #56 to #58. https://docs.cloud.google.com/sdk/gcloud/reference/run/deploy

### 2f. Exam topics beyond the labs (chapter 6)

X1. gRPC on Cloud Run (Q331). The page is about "simple, high performance communication between internal microservices" and says "You can use all gRPC types, streaming or unary". "Configure your service to use HTTP/2 if you are using streaming gRPC." "Google recommends configuring your service to use HTTP/2 if you use gRPC with Cloud Run." Protocol buffers are "up to seven times faster than REST calls". The server "should listen to the PORT environment variable". Enable with `--use-http2`. Recall 04 #122 `c02-cr-grpc`, #182. https://docs.cloud.google.com/run/docs/triggering/grpc

X2. HTTP/2 end to end. "Cloud Run downgrades those requests from HTTP/2 to HTTP/1 with the exception of native gRPC traffic, which requires HTTP/2 to function correctly." Your service must accept cleartext HTTP/2 (`h2c`). https://docs.cloud.google.com/run/docs/configuring/http2

X3. Cloud Run splits traffic by percent and by tag (Q225). Gradual rollout: `gcloud run deploy --image IMAGE --no-traffic`, then `gcloud run services update-traffic SERVICE --to-revisions REVISION=PERCENTAGE`, "percentages must add up to 100". A tagged revision gets its own URL, for example `https://green---myservice-abcdef.a.run.app`, "without serving traffic". Rollback is the same command with the old revision at 100. The page has no rule that routes by header or by operating system. Recall 05 #157 `c03-traffic-split`, #159, #160 and #217. https://docs.cloud.google.com/run/docs/rollouts-rollbacks-traffic-migration

X4. App Engine splits by "either a sender IP address or HTTP cookie" (Q225 option C). https://docs.cloud.google.com/appengine/docs/standard/splitting-traffic

X5. Header routing lives in the mesh (Q225 option B). A route can match on header name "against a regular expression or on other criteria such as checking for the presence of a header", combining host, path, header and query parameters, and supports "Weight-based traffic splitting". Recall 07 #437 `c05-route-matches`, #461, #462. https://docs.cloud.google.com/service-mesh/docs/service-routing/advanced-traffic-management

X6. Names (Q225). "Anthos Service Mesh and Traffic Director are now Cloud Service Mesh." Recall 07 #452 `c05-csm-names`. https://docs.cloud.google.com/service-mesh/docs/overview

X7. Hybrid Cloud Run (Q153). The old name was Cloud Run for Anthos, today "Knative serving is supported on GKE Enterprise through fleets and in-cluster Cloud Service Mesh", on clusters "on Google Cloud" or "Outside Google Cloud". Fully managed Cloud Run "implements the Knative Serving API specification" and the docs have a guide to migrate Knative serving services to Cloud Run. Recall 04 #128 `c02-cr-global-lb` (Knative gives portability). https://docs.cloud.google.com/kubernetes-engine/enterprise/knative-serving/docs/install, https://docs.cloud.google.com/kubernetes-engine/enterprise/knative-serving/docs/migrate/cloud-run

X8. Exactly-once processing (Q157). "By default, Pub/Sub performs at-least-once message delivery." Dataflow "acknowledges messages after they are successfully processed", and in exactly-once streaming mode "Dataflow deduplicates these messages to achieve exactly-once semantics." By default it deduplicates "based on message ID". "Pub/Sub also supports exactly-once delivery. However, it's not recommended to use exactly-once delivery with Dataflow." https://docs.cloud.google.com/dataflow/docs/concepts/streaming-with-cloud-pubsub, https://docs.cloud.google.com/dataflow/docs/concepts/exactly-once

X9. Streaming into SQL analysis (Q155). The Pub/Sub to BigQuery template "is a streaming pipeline that reads JSON-formatted messages from Pub/Sub and writes them to a BigQuery table", and the page says to "consider whether a Pub/Sub BigQuery subscription with a UDF meets your requirements" first. Pub/Sub is "used for streaming analytics and data integration pipelines". https://docs.cloud.google.com/dataflow/docs/guides/templates/provided/pubsub-to-bigquery, https://docs.cloud.google.com/pubsub/docs/overview

## 3. Current commands and manifests (exactly as the docs show them)

Every non-final line of a multi-line command ends with a backslash. Placeholders in capitals come from the docs. Real region in examples: us-central1.

K1. Cloud Storage notification (lab 01 uses the short flags, the reference shows the long ones, https://docs.cloud.google.com/sdk/gcloud/reference/storage/buckets/notifications/create):

```bash
gcloud storage buckets notifications create --event-types=OBJECT_FINALIZE,OBJECT_DELETE gs://example-bucket
gcloud storage buckets notifications create --object-prefix=photos/ gs://example-bucket
gcloud storage buckets notifications create --topic=files-to-process gs://example-bucket
```

K2. Authenticated push subscription for Cloud Run, with the long ack deadline (https://docs.cloud.google.com/run/docs/triggering/pubsub-triggers):

```bash
gcloud iam service-accounts create SERVICE_ACCOUNT_NAME \
  --display-name "Cloud Run Pub/Sub Invoker"

gcloud run services add-iam-policy-binding SERVICE_NAME \
  --member=serviceAccount:SERVICE_ACCOUNT_NAME@PROJECT_ID.iam.gserviceaccount.com \
  --role=roles/run.invoker

gcloud pubsub subscriptions create SUBSCRIPTION_NAME \
  --topic TOPIC_NAME \
  --ack-deadline=600 \
  --push-endpoint=SERVICE_URL/ \
  --push-auth-service-account=SERVICE_ACCOUNT_NAME@PROJECT_ID.iam.gserviceaccount.com
```

K3. Only for projects created on or before April 8, 2021 (same page):

```bash
gcloud projects add-iam-policy-binding PROJECT_ID \
  --member=serviceAccount:service-PROJECT_NUMBER@gcp-sa-pubsub.iam.gserviceaccount.com \
  --role=roles/iam.serviceAccountTokenCreator
```

K4. Dead-letter topic on a subscription (https://docs.cloud.google.com/pubsub/docs/dead-letter-topics):

```bash
gcloud pubsub subscriptions create subscription-id \
  --topic=topic-id \
  --dead-letter-topic=dead-letter-topic-name \
  [--max-delivery-attempts=max-delivery-attempts] \
  [--dead-letter-topic-project=dead-letter-topic-project]

gcloud pubsub topics add-iam-policy-binding dead-letter-topic-name \
  --member="serviceAccount:$PUBSUB_SERVICE_ACCOUNT"\
  --role="roles/pubsub.publisher"

gcloud pubsub subscriptions add-iam-policy-binding subscription-id \
  --member="serviceAccount:$PUBSUB_SERVICE_ACCOUNT"\
  --role="roles/pubsub.subscriber"
```

K5. Retry policy flags (https://docs.cloud.google.com/sdk/gcloud/reference/pubsub/subscriptions/create): `--min-retry-delay` (default 10 seconds, range 0 to 600) and `--max-retry-delay` (default 600 seconds). The page shows no complete sample command, so write `gcloud pubsub subscriptions create SUBSCRIPTION --topic=TOPIC --min-retry-delay=10s --max-retry-delay=600s` only after the owner accepts that it is built from the flag list (value suffix `s` UNVERIFIED).

K6. Dockerfile line for a headless converter, same shape as the official tutorial (https://docs.cloud.google.com/run/docs/tutorials/system-packages):

```dockerfile
RUN apt-get update -y && apt-get install -y \
  graphviz \
  && apt-get clean
```

Teach it with `libreoffice` in place of `graphviz` as the lab does, and say the line is the lab's, not a Google sample.

K7. LibreOffice conversion (https://help.libreoffice.org/latest/en-US/text/shared/guide/convertfilters.html):

```bash
soffice --convert-to pdf *.doc
soffice --convert-to pdf:writer_pdf_Export --outdir /home/user *.doc
```

K8. Deploy flags used by the labs, from the `gcloud run deploy` reference (https://docs.cloud.google.com/sdk/gcloud/reference/run/deploy): `--memory` ("Set a memory limit. Ex: 1024Mi, 4Gi."), `--max-instances`, `--set-env-vars`, `--[no-]allow-unauthenticated`, `--service-account`, `--no-traffic`, `--tag`, `--use-http2`, `--ingress` (default `all`). Public by the recommended route: `gcloud run deploy SERVICE_NAME --no-invoker-iam-check` (https://docs.cloud.google.com/run/docs/authenticating/public).

K9. Artifact Registry repository and build (https://docs.cloud.google.com/run/docs/tutorials/pubsub):

```bash
gcloud artifacts repositories create REPOSITORY \
  --repository-format=docker \
  --location=REGION

gcloud builds submit --tag REGION-docker.pkg.dev/PROJECT_ID/REPOSITORY/pubsub
```

K10. Deploy from source (https://docs.cloud.google.com/run/docs/quickstarts/build-and-deploy/deploy-go-service): `gcloud run deploy --source .`

K11. Gradual rollout and tag test (https://docs.cloud.google.com/run/docs/rollouts-rollbacks-traffic-migration):

```bash
gcloud run deploy myservice --image IMAGE_URL --no-traffic --tag TAG_NAME
gcloud run services update-traffic SERVICE --to-revisions REVISION=PERCENTAGE
gcloud run services update-traffic SERVICE --to-latest
```

K12. gRPC and HTTP/2 (https://docs.cloud.google.com/run/docs/configuring/http2):

```bash
gcloud run services update SERVICE --use-http2
gcloud run deploy --image IMAGE_URL --use-http2
```

K13. Exactly-once delivery, pull subscriptions only (https://docs.cloud.google.com/pubsub/docs/exactly-once-delivery): `gcloud pubsub subscriptions create` with `--enable-exactly-once-delivery`.

K14. ID token from a terminal for a private service (the lab's own test). The reference page for `gcloud auth print-identity-token` exists today. Form used by the labs: `curl -X POST -H "Authorization: Bearer $(gcloud auth print-identity-token)" $SERVICE_URL`. Keep `-X POST` uppercase (E36). https://docs.cloud.google.com/sdk/gcloud/reference/auth/print-identity-token

K15. Firestore import, GA (https://docs.cloud.google.com/sdk/gcloud/reference/firestore/import): `gcloud firestore import gs://mybucket/my/path`

K16. Go 1.22 route with a wildcard. The docs show only the patterns (`"POST /items/create"`, `/items/{id}`) and `Request.PathValue`, not a full sample. A derived line for the deck: `mux.HandleFunc("GET /v1/customer/{id}", customerHandler)` with `r.PathValue("id")`, mark it "adapted from the Go 1.22 notes" if used (https://go.dev/doc/go1.22).

K17. Service account display name (challenge): `gcloud iam service-accounts update my-iam-account@my-project.iam.gserviceaccount.com --description="Updated description." --display-name="Updated Name"` (https://docs.cloud.google.com/sdk/gcloud/reference/iam/service-accounts/update).

## 4. Errata table

Ready to copy into `08_develop-serverless-applications-on-cloud-run/ERRATA.md` in the extractor, with the same header as module 07:

- Title: `# Errata: Develop Serverless Applications on Cloud Run (course_templates/741)`
- Line 2: `Checked on 2026-12-14 against the official Google Cloud, Pub/Sub, Go and LibreOffice documentation for the gcp_pcd_fieldnotes module 08 deck.`
- Lines 3 and 4: copy from the module 07 file.

### Lab GSP644, Build a Serverless App with Cloud Run that Creates PDF Files

| # | Course says | Current fact | URL |
|---|---|---|---|
| E1 | Images are built and deployed as `gcr.io/$GOOGLE_CLOUD_PROJECT/pdf-converter` and "stores it in Artifact Registry" under the `gcr.io` repository | Still works: "All gcr.io URLs are hosted on Artifact Registry". Current Cloud Run docs use `REGION-docker.pkg.dev/PROJECT_ID/REPOSITORY/IMAGE`, as labs 03 and 04 do | https://docs.cloud.google.com/artifact-registry/docs/transition/gcr-repositories, https://docs.cloud.google.com/run/docs/tutorials/pubsub |
| E2 | Overview: Cloud Run "supports custom binary packages in containers", the lab installs LibreOffice with `apt-get` | Correct and documented: the official system-packages tutorial uses the same `RUN apt-get update -y && apt-get install -y ... && apt-get clean` pattern | https://docs.cloud.google.com/run/docs/tutorials/system-packages |
| E3 | Node code runs `exec("libreoffice --headless --convert-to pdf --outdir /tmp \"/tmp/${fileName}\"")` | A shell string built from the object name is open to command injection ("protect against command-injection attacks"). Lab 04's Go code passes arguments without a shell. Teach the Go form as the safer one | https://docs.cloud.google.com/run/docs/tutorials/system-packages |
| E4 | `app.post` catches every error, logs it and always answers `res.send("\n\nOK\n\n")` | A 200 acknowledges the message, "Error codes, such as HTTP 400 or 500, indicate the message will be retried". The lab as written never retries a failed conversion (compare lab 02, which returns 500) | https://docs.cloud.google.com/pubsub/docs/push, https://docs.cloud.google.com/run/docs/tutorials/pubsub |
| E5 | `gcloud pubsub subscriptions create pdf-conv-sub --topic new-doc --push-endpoint=$SERVICE_URL --push-auth-service-account=...` with no deadline flag | Default acknowledgment deadline is 10 seconds. Cloud Run docs add `--ack-deadline=600`. A slow LibreOffice run is delivered again | https://docs.cloud.google.com/pubsub/docs/subscription-properties, https://docs.cloud.google.com/run/docs/triggering/pubsub-triggers |
| E6 | Step "Re-run the command if you don't see all converted PDF files" | Consequence of E4 and E5 plus `--max-instances=1`: failures are swallowed and slow runs overlap. Not a Google docs statement, treat as a lab note | (course text, task 7) |
| E7 | Step 10 `gcloud beta services identity create --service=pubsub.googleapis.com` | The reference marks it "(BETA)" and names the GA command `gcloud workload-identity service-agents generate`. The push page says the service agent may need to be created by hand | https://docs.cloud.google.com/sdk/gcloud/reference/beta/services/identity/create, https://docs.cloud.google.com/sdk/gcloud/reference/workload-identity/service-agents/generate |
| E8 | Step 11 checks that the Pub/Sub service agent has `roles/iam.serviceAccountTokenCreator` ("pre-configures") | For projects created after April 8, 2021 the agent already has `roles/pubsub.serviceAgent` with identical permissions, the explicit grant is only for older projects | https://docs.cloud.google.com/run/docs/triggering/pubsub-triggers |
| E9 | `index.js` calls `fs.promises.access` and `fs.promises.unlink` but never requires `fs`; `pdfFileName = ...` has no declaration | From reading the code: `fs` is undefined, `fileExists` falls into its `catch` and always returns false, the leftover-file check never runs. Add `const fs = require("fs");` and `const pdfFileName`. Not run by this research | (course text, task 6) |
| E10 | `gcloud storage buckets notifications create -t new-doc -f json -e OBJECT_FINALIZE gs://...` | Valid: short flags of `--topic`, `--payload-format` and `--event-types`. The command also creates the topic and grants the publish permission | https://docs.cloud.google.com/sdk/gcloud/reference/storage/buckets/notifications/create |
| E11 | Lab 01 uses `$SERVICE_URL` from `--format="value(status.url)"` and lab 02 uses `value(status.address.url)` | Cloud Run docs show `--format 'value(status.url)'` ("The deterministic URL is given priority when displayed"). `status.address.url` is not in the docs | https://docs.cloud.google.com/run/docs/triggering/https-request |

### Lab GSP650, Build a Resilient Asynchronous System with Cloud Run and Pub/Sub

| # | Course says | Current fact | URL |
|---|---|---|---|
| E12 | "Pub/Sub kept retrying until it was finally successful. No data was lost" | True only inside the retention window (default 7 days, "Pub/Sub might discard the message independent of the acknowledgment state"). With the default "Retry immediately" policy and no dead-letter topic a message that never succeeds is retried until it expires | https://docs.cloud.google.com/pubsub/docs/subscription-properties, https://docs.cloud.google.com/pubsub/docs/dead-letter-topics |
| E13 | "the service returns status code 500 so that Pub/Sub knows the message was not processed" | Any status outside 102, 200, 201, 202 and 204 is a negative acknowledgment, and an expired acknowledgment deadline also causes redelivery | https://docs.cloud.google.com/pubsub/docs/push |
| E14 | Takeaway 3: "Cloud Pub/Sub handled the retries, the services didn't have to" | Delivery is at least once: "Retries might also occur before the acknowledgment deadline, or after a message has been acknowledged." Handlers must be idempotent. The lab only logs and never does | https://docs.cloud.google.com/dataflow/docs/concepts/streaming-with-cloud-pubsub |
| E15 | `lab-report-service` deployed with `--allow-unauthenticated` | Works. Today's recommended public switch is `--no-invoker-iam-check`. Say the service is public on purpose because the lab company posts to it | https://docs.cloud.google.com/run/docs/authenticating/public |
| E16 | `--format="value(status.address.url)"` for the three service URLs | See E11, docs use `value(status.url)` | https://docs.cloud.google.com/run/docs/triggering/https-request |
| E17 | Task 1 list: item 2 "Email the test result to the client", item 3 "Send a text message (SMS) and an email" | Item 3 repeats the email. The design has one email service and one SMS service | (course text, task 1) |
| E18 | Subscriptions `email-service-sub` and `sms-service-sub` get no `--ack-deadline`, retry policy or dead-letter topic | Defaults: 10 second deadline, retry immediately, no dead-letter topic. Add them as the "what the lab leaves out" slide (R2, R5) | https://docs.cloud.google.com/pubsub/docs/subscription-properties |
| E19b | Step "gcloud iam service-accounts create pubsub-cloud-run-invoker" | Note in the lab itself: the account is "pre-created". Same as lab 01, so the learner only describes it | (course text, task 3) |

### Lab GSP761, Developing a REST API with Go and Cloud Run

| # | Course says | Current fact | URL |
|---|---|---|---|
| E19 | Ruby's plan has four steps and step 4 is "Add authentication to the REST API". The lab ends after step 3 and deploys with `--allow-unauthenticated` | No authentication is ever added. By default a Cloud Run request "must include a Google-signed ID token or access token", so the lab removes that on purpose. Do not present the result as "secure" | https://docs.cloud.google.com/run/docs/authenticating/overview |
| E20 | Task numbers jump from Task 4 to Task 6 (no Task 5), then Task 7 | Course text numbering error, the "Pop quiz" is Task 6 | (course text) |
| E21 | "A file named Dockerfile tells Cloud Run which Go version to use" | The lab's Dockerfile has no Go version, it copies a binary built in Cloud Shell onto a distroless base (`go build -o server`). Cloud Run needs x86_64 images only | https://docs.cloud.google.com/run/docs/container-contract |
| E22 | Build with `go build -o server` then `COPY server .` | Works, but the official ways are a multi-stage build (`CGO_ENABLED=0`, static distroless image) or `gcloud run deploy --source .` | https://raw.githubusercontent.com/GoogleContainerTools/distroless/main/README.md, https://docs.cloud.google.com/run/docs/quickstarts/build-and-deploy/deploy-go-service |
| E23 | Firestore step: "For Security rules, choose Open" | "Select Restrictive if you don't plan to use the Firebase mobile and web SDKs." Server client libraries "bypass all Firestore Security Rules" and use IAM | https://docs.cloud.google.com/firestore/native/docs/manage-databases, https://docs.cloud.google.com/firestore/native/docs/security/get-started |
| E24 | Console says "Select Standard Edition" | Correct, Firestore has Standard and Enterprise editions | https://docs.cloud.google.com/firestore/native/docs/editions-overview |
| E25 | `r.HandleFunc("/v1/customer/{id}", customerHandler)` with `gorilla/mux` | Go 1.22 added method and wildcard patterns and `Request.PathValue` to the standard library. The extra dependency is no longer needed | https://go.dev/doc/go1.22 |
| E26 | `gcloud beta firestore import gs://...` | GA command `gcloud firestore import gs://mybucket/my/path` | https://docs.cloud.google.com/sdk/gcloud/reference/firestore/import |
| E27 | Handler writes `fmt.Fprintf(w, fmt.Sprintf(...))`, JSON like `{status: 'running'}` and `{"status": "fail", "data": '%s'}` | `go vet` reports non-constant format strings since Go 1.24. The strings are not valid JSON (unquoted key, single quotes). Use `json.NewEncoder(w).Encode(...)` or `w.Write` | https://go.dev/doc/go1.24 |
| E28 | Text says an unknown customer returns 404 and "an error message", the test step says 12345 should return "Query is nil" | From reading the code: `getCustomer` returns `&c` even when nothing matched, so `customer == nil` is never true and id 12345 reaches `getAmounts`, ends in a 500. The 404 branch is dead. Not run by this research | (course text, task 4 and 7) |
| E29 | The API runs without `--service-account` and reads Firestore | It runs as the Compute Engine default service account, which may hold the Editor role. Use a dedicated account with `roles/datastore.user` | https://docs.cloud.google.com/run/docs/securing/service-identity, https://docs.cloud.google.com/firestore/native/docs/security/iam |

### Lab GSP762, Create PDFs with Go and Cloud Run

| # | Course says | Current fact | URL |
|---|---|---|---|
| E30 | Overview: "convert files stored in Google Drive into PDFs stored in segregated Google Drive folders" | The lab uses Cloud Storage buckets (`-upload`, `-processed`), no Google Drive | (course text) |
| E31 | Task 3: "Building the invoice module requires the integration of two components", then no list. Task 2 refers to `notification.go` and `gcs.go` that are never shown. The source comes from `git clone https://github.com/Deleplace/pet-theory.git` | A personal GitHub repository, not a Google bucket like labs 01 to 03. Tell learners that the other two files are in that clone | (course text, tasks 1 to 3) |
| E32 | `FROM amd64/debian` | The image tag is not pinned, so builds change over time. Cloud Run runs only x86_64, so `amd64` is the right architecture | https://docs.cloud.google.com/run/docs/container-contract |
| E33 | Task 4 intro: "you update the code to notify the application when a file has been uploaded" | Nothing is changed in the code: the step creates a Cloud Storage notification (and the topic) with `gcloud storage buckets notifications create` | https://docs.cloud.google.com/sdk/gcloud/reference/storage/buckets/notifications/create |
| E34 | Task 4 step 1 "verify that two buckets have been created" and Task 3 deploys with `PDF_BUCKET=$GOOGLE_CLOUD_PROJECT-processed` | No step creates the buckets (the lab pre-provisions them, as lab 01 creates them by hand). Say so | (course text) |
| E35 | `--max-instances=3` and default concurrency while each request runs LibreOffice with `--memory=2Gi`; subscription again without `--ack-deadline` | Default concurrency is 80 per vCPU and "if your code cannot process parallel requests, set concurrency to 1". Same 10 second deadline problem as E5. In the Go code the upload error message says "Error downloading Cloud Storage file", copied from the download step | https://docs.cloud.google.com/run/docs/about-concurrency, https://docs.cloud.google.com/run/docs/triggering/pubsub-triggers |

### Lab GSP328, Develop Serverless Applications on Cloud Run: Challenge Lab

| # | Course says | Current fact | URL |
|---|---|---|---|
| E36 | `curl -X get -H "Authorization: Bearer $(gcloud auth print-identity-token)" $BILLING_URL` (also for `$PROD_BILLING_URL`) | "The method token is case-sensitive" and standard methods are uppercase, so `-X get` sends a method named `get`. Use `-X GET` or no `-X` | https://www.rfc-editor.org/rfc/rfc9110.html |
| E37 | "Lab Last Tested November 28, 2023" next to "Manual Last Updated on November 20, 2026" | The challenge was last tested three years before the manual date. Expect other drift, check each hint before teaching it | (course text) |
| E38 | Task 7 table: "Authentication: unauthenticated", bullets: "Enable Authentication", "Enable Service Account" | The table and the bullet disagree. The frontend must be reachable by browsers (unauthenticated) and call the private billing service with its service account. Teach that reading | https://docs.cloud.google.com/run/docs/authenticating/service-to-service |
| E39 | Tasks 4 and 6 are titled "Create a ... service account" and show a table with "Service Account" blank | The notes say the accounts are "pre-provisioned": the learner updates the display name with `gcloud iam service-accounts update` and grants `roles/run.invoker` | https://docs.cloud.google.com/sdk/gcloud/reference/iam/service-accounts/update |
| E40 | Repository column says `gcr.io` for tasks 3, 5 and 7 and is empty for tasks 1 and 2 | See E1. Use an Artifact Registry repository path in `pkg.dev` for the pistas, and say `gcr.io` still works | https://docs.cloud.google.com/artifact-registry/docs/transition/gcr-repositories |
| E41 | Task 6: "Service Name: frontend-prod-service" but the production frontend is deployed in Task 7 | The account is bound before the service exists, the order of the tasks is the lab's, keep it for the checks | (course text) |

Renamed or deprecated, one line each for a names translator slide: Cloud Run for Anthos to Knative serving (GKE Enterprise). Anthos to GKE Enterprise. Anthos Service Mesh and Traffic Director to Cloud Service Mesh. Cloud Functions to Cloud Run functions. Container Registry to Artifact Registry (`gcr.io` paths stay, served by Artifact Registry). `gcloud beta services identity create` to `gcloud workload-identity service-agents generate`. `gcloud beta firestore import` to `gcloud firestore import`. Open Firestore rules to Restrictive for server-only databases. `--allow-unauthenticated` to `--no-invoker-iam-check` as the recommended public switch. `gorilla/mux` route to Go 1.22 `ServeMux` patterns.

Doc conflicts and doc errors (for notes, never on a slide as fact):
1. Eventarc triggers: the Cloud Run console text says "the default behavior is a single delivery attempt with no retries", while the gcloud text says that if you omit `--max-retry-attempts` "the standard retry behavior applies". Do not state a default for Eventarc retries.
2. gRPC date: the Google Developers Blog says gRPC was open sourced on February 26, 2015, grpc.io says Google decided in March 2015 (O6).
3. Cloud Run concurrency default: the page says 80 times the number of vCPUs for gcloud and Terraform deployments and 80 for the console. Teach "80 per instance by default, scaled with vCPUs when deployed from the CLI" only if asked, otherwise say 80.
4. The Pub/Sub push page names no default acknowledgment deadline and says it cannot be changed per message, while the subscription property page gives 10 seconds default and 600 maximum for the subscription. Both are consistent, teach the subscription property.

Earlier decks to flag to the owner (not errata of the course): deck 05 #170 `c03-predict-ack-code` and #177 `c03-lab2-topic-sa-sub` teach the same push subscription. Check that they do not claim the lab's subscription needs no `--ack-deadline` (not read here beyond the index).

## 5. Bank questions

Suggested order, which keeps REGLA 8 (no run of 3 letters): ch2 Q157 B. ch6 Q331 A, Q225 B, Q153 B (a run of two B is allowed, put a prediccion with another letter between them if more spread is wanted). Q155 is a discard candidate and is not placed.

No other unplaced question is about serverless Cloud Run apps, Pub/Sub delivery, Cloud Storage events or service-to-service authentication. Queried and rejected: Q20 (GKE rolling update, module 07), Q43, Q47, Q168 and Q167 (HipLocal case study, cross-module deck). Q47 (option C "Knative to build and deploy serverless applications", bank C,D) is a legacy-name cousin of Q153, leave it to the HipLocal deck. Q168 option D (App Engine traffic splitting) is a cousin of Q225.

### Q153 (bank B, verified B, concept agrees, DISCARD or rename)
- B right in concept: Knative serving on GKE clusters gives serverless scaling in each environment on managed clusters, "Knative serving is supported on GKE Enterprise through fleets" on clusters "on Google Cloud" or "Outside Google Cloud" (X7).
- The product named in the option, "Cloud Run for Anthos", was renamed Knative serving, and "Anthos" is GKE Enterprise (O2, X7). No page today uses the old name except as a rename note.
- A: Istio propio sin gestionar, no es servicio gestionado.
- C: Cloud Build compila y despliega, no escala sin servidor.
- D: Kubernetes abierto en local, sin gestión ni escalado.
- Owner decision: keep only with the option text rewritten ("Knative serving on GKE Enterprise, formerly Cloud Run for Anthos") or discard. My suggestion: discard, because fully managed Cloud Run, the product this module teaches, cannot run on premises, and the question tests a retired name.
- OCR: none found. The bank explanation still uses "Cloud Run for Anthos".
- Teach first (if kept): Knative and Knative serving origin (O3), GKE Enterprise one line, recall 04 #128.

### Q155 (bank D, verified UNVERIFIED, DISCARD candidate)
- The stem depends on an image whose bank description is empty ("[Imagen: sin descripción]"), so steps 1 to 4 cannot be checked against Google docs.
- By the stem order (ingest, process in a pipeline, store, analyze with SQL), D (Pub/Sub, Dataflow, Firestore, BigQuery) is the only option that ends with SQL analysis in BigQuery and starts with Pub/Sub ingestion (X9, 02 #131). But a stream stored in Firestore before BigQuery is an unusual pipeline, and Google's own template writes Pub/Sub messages straight to BigQuery (X9), so D may only be the exam's intended answer because of the missing diagram.
- A: App Engine no ingiere flujos de miles de dispositivos.
- B: Dataflow no recibe datos, Pub/Sub va primero.
- C: Firestore no analiza con SQL, BigQuery va al final.
- Not a Cloud Run question (module 03 or the data-streaming topic). Recommend discard unless the owner supplies the image.

### Q157 (bank B, verified B, agree with a note)
- B right: Pub/Sub is at least once, "Dataflow deduplicates these messages to achieve exactly-once semantics", by message ID (X8). Dataflow is serverless, so no cluster is needed.
- A: Dataproc exige clúster, más caro y complejo.
- C: Una función repite y deduplicar en BigQuery es trabajo extra.
- D: Segunda pipeline y Bigtable agregan costo y complejidad.
- Note: Pub/Sub now has exactly-once delivery for pull subscriptions, but Google says not to use it with Dataflow, and push subscriptions (Cloud Run) do not support it (R7, X8). Name fix: "Cloud Function" is Cloud Run functions. The bank explanation writes "Pub/SubIO", the package is `PubsubIO` (name not verified on a page today).
- Teach first: at-least-once delivery (R1, recall 02 #101), idempotency (02 #104), Dataflow in one line (not taught elsewhere in 02 to 05).

### Q225 (bank B, verified B, agree with name fixes)
- B right: routing by operating system needs a header match, and the mesh matches on headers and splits by weight (X5). Rolling back is switching the route weights.
- A: Cloud Run reparte por porcentaje o etiqueta, no por sistema operativo (X3).
- C: App Engine divide por IP o cookie, no por sistema (X4).
- D: Pesos predefinidos no eligen usuarios por sistema.
- Name fixes: "Anthos Service Mesh" and "Traffic Director" are now Cloud Service Mesh (X6). A reader may notice that Traffic Director (now Cloud Service Mesh) also matches headers, so D is weak because the option says "predefined weights", not because the product cannot do it.
- Teach first: Cloud Run revisions, tags and percentages (recall 05 #157 to #161), HTTPRoute matches (recall 07 #437), then X3 versus X5 as a two-card comparison.

### Q331 (bank A, verified A, agree)
- A right: "Configure your service to use HTTP/2 if you are using streaming gRPC", gRPC with Cloud Run is for "simple, high performance communication between internal microservices", protocol buffers are "up to seven times faster than REST calls", and streaming helps with large data (X1, X2). Command `--use-http2` (K12).
- B: REST más Apigee limita tasas, no baja la latencia.
- C: SOAP con XML es más pesado y lento.
- D: Paginación e índices no cambian el protocolo.
- OCR: none found.
- Teach first: REST versus gRPC in one slide with the protocol buffer idea (O6), HTTP/2 downgrade rule (X2), recall 04 #122.

## 6. Overlap with earlier decks (recall, do not repeat)

Slide numbers are the ones `inspect_deck.py --index` prints today (deck-wide).

- 05-cloud-run (the closest deck, read it before writing): #20 what Cloud Run is, #24 `c01-services-vs-jobs`, #39 `c01-lifecycle-states`, #41 `c01-predict-idle-background` (work after the response), #50 `c01-scaling-knobs` (max-instances), #54 `c01-bug-concurrency-memory`, #56 `c01-iam-invoker-gate`, #58 `c01-predict-ingress-vs-iam`, #83 `c02-service-account-badge`, #84 `c02-oauth-vs-oidc`, #87 `c02-s2s-flow`, #98 `c02-default-sa-risk`, #104 to #109 lab 1 (billing-service, invoker, impersonation), #114 `c02-secret-manager-vault`, #137 `c03-app-fit`, #138 `c03-runtime-contract`, #141 `c03-predict-504-timeout`, #143 `c03-filesystem-storage` (the in-memory disk), #147 `c03-build-options`, #152 `c03-complete-source-deploy`, #154 `c03-artifact-registry`, #157 `c03-traffic-split`, #159 `c03-bug-deploy-immediate`, #160 and #161 `c03-predict-no-traffic`, #168 `c03-pubsub-concepts`, #169 `c03-pubsub-push-vs-pull`, #170 and #171 `c03-predict-ack-code`, #172 `c03-pubsub-ordering-eod`, #174 to #178 lab 2 (public producer, private consumer, topic, service account and push subscription, verify in logs), #213 `c04-rutaexpress-e2e`, #214 `c04-exam-decision-tree`, #217 `c04-final-predict` (rollback), #220 to #222 quiz public service, Pub/Sub and private receiver. Deck 05 teaches Cloud Run basics, IAM invoker, traffic tags and the lab 2 Pub/Sub flow with RutaExpress. Module 08 ch2 must not re-teach lab 2 step by step: show the resilience test and the new retry, backoff and dead-letter facts (R2 to R7).
- 02-orchestration: #101 `c02-at-least-once`, #102 `c02-predict-duplicate`, #104 `c02-idempotent`, #105 `c02-delivery-rules`, #107 `c02-dead-letter` (concept only), #131 `c03-pubsub-parts`, #136 `c03-pull-push`, #137 `c03-pubsub-lifecycle`, #140 `c03-predict-push-ack`, #150 `c03-eventarc-filters` and #151 `c03-eventarc-create` (direct Cloud Storage trigger), #186 and #188 Cloud Tasks (a 500 from SMS), #196 `c03-tasks-delivery`, #230 to #232 lab (Eventarc trigger, roles, delete predict).
- 03-functions: #30 `c01-event-function` (a file in Cloud Storage wakes a function), #84 to #87 storage roles, deploy and flag lab, #469 to #472 idempotency, #507 `c05-retries-what`, #515 `c05-retry-brakes`, #519 `c05-retry-decision`, #364 `c04-firestore-origin`.
- 04-containers: #9 `c01-docker-oci-origin`, #22 `c01-fotolab-dockerfile`, #53 `c01-artifact-registry`, #55 `c01-builds-submit`, #61 `c01-distroless-size`, #62 `c01-multistage-layers`, #116 `c02-lab-cr-prep`, #122 `c02-cr-grpc`, #128 `c02-cr-global-lb` (Knative portability), #178 `c03-predict-ephemeral` (/tmp).
- 01-foundations: #243 `c04-principals`, #254 `c04-service-accounts`, #256 `c04-impersonation`, #23 and #24 Firestore modes and model, #746 and #748 Cloud Logging overview and sources.
- 07-kubernetes: #437 `c05-route-matches` (match by header), #452 `c05-csm-names` (Cloud Service Mesh names), #461 and #462 mesh traffic split. Recall for Q225.
- 09-apis (other worktree, not merged): F8 API Gateway versus a plain Cloud Run API (G8).

New facts live only here: Cloud Storage notifications and their guarantees (P1 to P4), push authentication details and the acknowledgment deadline (P8 to P11), the retry policy, push backoff, retention and dead-letter configuration (R2 to R6), exactly-once limits (R7), headless LibreOffice in a container and injection risk (P13 to P16), Go with Firestore (G1 to G8), Go PDF service (D1 to D5), service-to-service tokens for the challenge (C1 to C5), gRPC and header routing (X1 to X6).

## 7. Proposed analogies and term ownership

All from Copistería, a neighborhood print and copy shop. None reuses the images of 05 (RutaExpress, motorbike couriers), 04 (FotoLab photo lab), 02 (Comanda kitchen), 07 (LigaBarrio football league) or 09 (market).

- Cloud Run: the shop's staff who show up only when a customer is at the counter and go home when it is empty. You pay for counter time.
- Container with LibreOffice: a work cubicle with its own photocopier installed, ready to be set up in as many shops as needed.
- Cloud Storage bucket upload and processed: the "para imprimir" tray and the "listo" tray. A separate tray prevents a finished PDF from being picked up as a new order (P6).
- OBJECT_FINALIZE notification: the bell that rings when a new sheet is dropped in the tray (and rings only for finished drops, not for failed ones).
- Pub/Sub topic and subscription: the order board with one hook per team, the copy desk and the stapling desk read the same order.
- Push subscription with an authenticated token: the clerk walks the order to the desk and shows a stamped badge, the desk checks the stamp.
- Acknowledgment deadline: the clerk waits 10 seconds for a "got it", if the desk is slow he walks the order back, so ask for 10 minutes if the job is long.
- Retry policy and backoff: knocking at once every time versus waiting longer between knocks.
- Dead-letter topic: the "no se pudo imprimir" folder where a file that fails five times is put for a person to look at.
- At-least-once and idempotent: the same order slip may arrive twice, the desk checks the order number before printing again.
- `/tmp` in memory: the scratch desk is the shop's own memory, a huge file sits on the desk and can push everything off.
- Headless LibreOffice: a printer with no screen, you send it the file and it returns the PDF.
- Command injection: a customer names a file `"; rm -rf /"` and the clerk reads the name aloud as an instruction.
- Go and a Firestore REST API: a price and customer card file the office clerk reads for insurers or partners, with a window that shows totals, never names.
- Service-to-service with ID token and `roles/run.invoker`: the front counter has a key card for the back room, the card says who the person is and the room checks it.
- gRPC and HTTP/2: a pneumatic tube between desks, fast and for staff only, versus a paper form handed over at the counter (REST).
- Traffic tag and percentages: try the new price list at one counter first.

Terms this module defines (max 3 new per slide): OBJECT_FINALIZE, notification configuration, push subscription, push endpoint, acknowledgment deadline, negative acknowledgment, OIDC token for push, Pub/Sub service agent, retry policy, push backoff, message retention, dead-letter topic, maximum delivery attempts, exactly-once delivery, idempotent handler, headless mode, command injection, distroless image, `CGO_ENABLED`, route pattern, `PathValue`, Security rules (Restrictive), `roles/datastore.user`, deploy-time service account, audience (`aud`), `X-Serverless-Authorization`, `--no-invoker-iam-check`, express links (one line, Preview), gRPC, protocol buffers, HTTP/2 and `h2c`, Knative serving, GKE Enterprise (one line), Cloud Service Mesh (recall).

Recall, do not redefine: Cloud Run service, revision, tag and traffic split, max instances, concurrency, request timeout, container, Dockerfile, Cloud Build, Artifact Registry, service account, impersonation, ID token versus access token, `roles/run.invoker`, ingress, Pub/Sub topic, subscription, push versus pull, ack, at-least-once, ordering, Eventarc, Cloud Tasks, Firestore, Cloud Logging, HTTP 200, 204, 403, 404, 429, 500, CORS, Cloud Functions as Cloud Run functions, load balancer, service mesh.

## 8. Candidate images (do not download yet)

Google Cloud docs: CC BY 4.0 per page footer, author Google LLC. I read the pages as text and did not check the image URLs today (the next step is to open each page and copy the real `static/` URL).
1. Cloud Storage to Pub/Sub to Cloud Run flow, page https://docs.cloud.google.com/run/docs/tutorials/image-processing (architecture figure of the tutorial). Ch1. UNVERIFIED image URL.
2. Pub/Sub push flow, page https://docs.cloud.google.com/pubsub/docs/push. Ch1 and ch2. UNVERIFIED image URL.
3. Dead-letter topic, page https://docs.cloud.google.com/pubsub/docs/dead-letter-topics. Ch2. UNVERIFIED image URL.
4. gRPC logo: the Commons file GRPC_logo.svg named in the first draft does not exist (404 on 2026-12-14). No deck slide uses a gRPC logo.
5. Go gopher: the Go blog images are CC BY 3.0 under Renee French's gopher rules, see https://go.dev/blog/gopher. Not verified today, read the page first. Teach with a native shape if unclear.
6. Case intro only (REGLA 9 forbids stock photos on technical slides): a copy shop or photocopier from Wikimedia Commons or Openverse with CC0 or CC BY. No candidate checked today, search "photocopier" on https://commons.wikimedia.org and note author and license before choosing.

Draw with native shapes: Storage to Pub/Sub to Cloud Run (flujo), retry and dead-letter path (estados), acknowledgment deadline against a conversion time (barras_tiempo), tags and percentages (divisor_trafico), REST against gRPC (comparador).

## 9. UNVERIFIED items (do not put on slides)

- Whether `gcloud builds submit --tag gcr.io/PROJECT/IMAGE` creates the `gcr.io` repository when it does not exist. The lab works because its environment is prepared.
- The `libreoffice` command name versus `soffice`. The docs describe `soffice`, the lab and Debian packages call `libreoffice` (alias not checked on a Google page).
- Whether several LibreOffice instances in one container can convert at the same time without sharing a profile. No official page found, so say only "set concurrency to 1 if your code cannot process parallel requests" (P17).
- Whether `firestore.DetectProjectID` or a metadata lookup is the recommended way to avoid hard-coding the project id. The docs sample hard-codes it.
- Whether `gorilla/mux` is still maintained. Its README shows CI badges, no maintenance statement was read. G3 and E25 only say that the standard library covers the lab.
- LibreOffice year 2010 comes from TDF's own blog and timeline (O5). The product page itself only says "originally based on OpenOffice.org".
- The `s` suffix for `--min-retry-delay` and `--max-retry-delay` values (K5).
- Retry defaults of Eventarc triggers (doc conflict 1).
- The exact wording of the Q155 image (empty in the bank) and whether it showed a retired product such as Cloud IoT Core.
- Whether the Pub/Sub library class is named `PubsubIO` (Q157 bank explanation writes `Pub/SubIO`).
- What the challenge lab's frontend code does to obtain the ID token (the source is in the lab bucket, not in the course text).
- How `Deleplace/pet-theory` differs from the lab-bucket copies of lab 04's files.
- Customer figures (3X developer velocity, Airbus data volumes) are self-reported.
- The Cloud Run "express links" feature is Preview and may change.
- Whether `os.MkdirTemp` plus `defer os.RemoveAll` leaves files when the instance is killed mid-request (no official statement read).

## 10. Proposed block plan

Single deck `08-serverless`, slide ids `c01-` to `c06-`. "Más allá del curso" badge on everything not in the labs. A `prediccion` at most every 6 slides, concrete before abstract. Copistería case: customers email Word and Excel files, the shop prints and sends PDFs, adds order notices by email and SMS, offers a price-and-order API to partner offices, and ends with a public order page that reads a private billing service. Lab names (`pdf-converter`, `new-doc`, `pubsub-cloud-run-invoker`, `lab-report-service`, `billing-staging-api`) stay as the labs write them, with a note "el lab usa Pet Theory".

### Chapter 1. De Word a PDF con eventos de Cloud Storage (GSP644)

#### Block 1. Origen y caso Copistería (Pasada 1)
- `c01-case-intro` (tarjetas): the shop, what the module builds, five labs as five improvements.
- `c01-cloud-run-origin` (origen): Next '19, GA, Knative and the rename (O1 to O3), Airbus quote (CS1). Recall 04 #9.

#### Block 2. Un contenedor con su propia fotocopiadora (Pasada 1)
- `c01-binary-in-container` (concepto_visual): any binary in a container, headless LibreOffice, the Dockerfile `RUN apt-get` line (P13, P14, K6). Recall 05 #137 and 04 #22.
- `c01-libreoffice-origin` (origen): TDF 2010 and MPL (O5).
- `c01-tmp-memory` (antes_despues): `/tmp` is memory, why `--memory=2Gi` (P15). Recall 05 #143.

#### Block 3. La campana de la bandeja (Pasada 1)
- `c01-event-chain` (flujo): upload, OBJECT_FINALIZE, topic `new-doc`, push subscription, Cloud Run (P1, P3, P5, P7). Recall 02 #150 and 05 #169.
- `c01-pred-two-trays` (prediccion): the PDF is written to the same tray, what happens? (P6)
- `c01-push-auth` (tarjetas): ID token from the service account, invoker role, service agent (P9, P10, K2, K3). Recall 05 #84.

#### Block 4. Probar y cerrar con llave (Pasada 1)
- `c01-lab-flow` (terminal_paso): create buckets, notification, subscription, upload test files (K1, K2). Mark E1, E7, E8 corrections.
- `c01-bug-swallowed-error` (caza_error, Pasada 2): the handler that always answers OK, and the 10 second deadline. Both fixes in the solution (P8, P11, E4, E5, E9).
- `c01-injection` (antes_despues, Pasada 2, más allá del curso): shell string versus argument list (P16, E3).

### Chapter 2. Pedidos que sobreviven a una caída (GSP650)

#### Block 1. Por qué desacoplar (Pasada 1)
- `c02-why-async` (concepto_visual): one order, three jobs, three services, one topic (R8, R9). Recall 02 #131, 05 #174 to #178. Narvar quote (CS2).
- `c02-lab-map` (hoja_de_ruta): the three services and the two subscriptions, public front desk, private workers (R12, E15).

#### Block 2. Romper el servicio de correo (Pasada 1)
- `c02-pred-email-down` (prediccion): the email service throws, what do the SMS and the lab-report services do?
- `c02-retry-flow` (flujo_eventos): 500, retry, fix, delivered (R11, P8, E13). Recall 02 #140, 05 #170.

#### Block 3. Lo que el lab no configura (Pasada 2, más allá del curso)
- `c02-retry-policy` (comparador): retry immediately versus exponential backoff, push backoff (R2, R3, K5).
- `c02-dead-letter` (estados): max delivery attempts 5 to 100, roles, a subscription on the dead-letter topic (R5, R6, K4). Recall 02 #107.
- `c02-retention` (barras_tiempo): the 7 day window (R4, E12).

#### Block 4. Una orden dos veces (Pasada 2)
- `c02-no-exactly-once-push` (tarjetas): exactly-once is for pull only, so handlers are idempotent (R1, R7, E14). Recall 02 #101 to #105 and 03 #469.
- Question Q157 B (X8). Teach first R1 and Dataflow in one line.

### Chapter 3. Una API de precios y pedidos en Go (GSP761)

#### Block 1. Go en una slide (Pasada 1)
- `c03-go-origin` (origen): 2007 sketch, 2009 open source, Go 1 in 2012, why (O4).
- `c03-go-hello-run` (codigo_paso): the minimal `main.go` on `PORT`, `gcloud run deploy --source .` (G1, K10).
- `c03-image-options` (comparador): prebuilt binary and distroless (the lab), multi-stage, source deploy (G2, E21, E22). Recall 04 #61, #62.

#### Block 2. Leer del archivo de clientes (Pasada 1)
- `c03-firestore-from-go` (flujo): Cloud Run, Firestore client, customers and treatments (G6). Recall 01 #23, #24.
- `c03-rules-vs-iam` (antes_despues): the lab's "Open" rules versus Restrictive, server code uses IAM (G5, E23).
- `c03-pred-unknown-customer` (prediccion): customer 12345, what does the API answer? (E28)

#### Block 3. Errores de Go y de seguridad (Pasada 2)
- `c03-bug-json-format` (caza_error): non-constant format string and invalid JSON, both fixed (G4, E27).
- `c03-router-now` (antes_despues): `gorilla/mux` versus Go 1.22 patterns (G3, E25, K16).
- `c03-public-by-mistake` (tarjetas): no step 4 in the lab, who may call the API and as whom it runs (G7, G8, P19, P20, E19, E29).

### Chapter 4. PDFs con Go y Cloud Run (GSP762)

#### Block 1. La misma cadena, otro lenguaje (Pasada 1)
- `c04-same-chain-go` (flujo): same upload, notification, subscription, now a Go service (D1, P6). Recall chapter 1.
- `c04-go-handler` (codigo_paso): temp dir per request, `exec.Command` with arguments, delete the original (D1, D2).

#### Block 2. Dockerfile, memoria y concurrencia (Pasada 1)
- `c04-dockerfile-debian` (codigo_paso): `FROM amd64/debian`, LibreOffice, `COPY server` (D5, E32). Recall 04 #22.
- `c04-pred-parallel` (prediccion): ten files arrive together, what limits the work? (P17, E35)
- `c04-lab-flow` (terminal_paso, Pasada 2): Artifact Registry repo, build, deploy, notification, subscription (K9, K1, K2).

#### Block 3. El archivo que nunca se convierte (Pasada 2, más allá del curso)
- `c04-poison-file` (estados): 500 forever until retention, then a dead-letter topic ends it (D4, R5, R6).
- `c04-names-translator` (tarjetas): Google Drive in the overview versus Cloud Storage, third-party clone note (E30, E31, E34).

### Chapter 5. Reto con pistas (GSP328)

Keep the lab's exact resource names (the checks look for them). Every hint and solution on separate slides, never the full solution on one slide. Staging first, then production, then secure access between components.

#### Block 1. Misión (Pasada 1)
- `c05-mission` (tarjetas): staging, production, secure access, what "done" means.
- `c05-checklist` (estados): the seven checks and the names to type exactly (E37 to E41).

#### Block 2. Staging público (Pasada 1)
- `c05-hint-public` and `c05-solution-public`: build and deploy `billing-staging-api:0.1` and `frontend-staging:0.1` as unauthenticated (P18, K8, K9).
- `c05-hint-private` and `c05-solution-private`: delete the public billing service, deploy `0.2` authenticated, call it with an ID token (K14, E36, P19).

#### Block 3. Producción y permisos (Pasada 1, Pasada 2 for audience)
- `c05-hint-billing-sa` and `c05-solution-billing-sa`: update the pre-provisioned account, deploy `billing-prod-api:0.1` with `--service-account` (C4, K17, E39).
- `c05-hint-invoker` and `c05-solution-invoker`: frontend account with `roles/run.invoker` on billing, redeploy `frontend-prod` (C1, C5, E38).
- `c05-audience-token` (codigo_paso, Pasada 2, más allá del curso): audience equals the service URL, metadata server (C1, C2).

### Chapter 6. Repaso integrador y examen

#### Block 1. El viaje de un archivo (Pasada 1)
- `c06-file-journey` (flujo): upload, notification, topic, push subscription with token, Cloud Run, Firestore, dead-letter. One line per piece and chapter numbers.
- `c06-trigger-choice` (arbol_decision): Cloud Storage notification to Pub/Sub, Eventarc direct trigger, Cloud Run functions, direct Pub/Sub trigger (P5, R10). Recall 02 #150 and 03 #30.

#### Block 2. Elegir protocolo y despliegue (Pasada 2)
- `c06-rest-vs-grpc` (comparador): HTTP/2, protocol buffers, streaming, `--use-http2` (X1, X2, O6).
- Question Q331 A.
- `c06-header-vs-percent` (comparador): Cloud Run tags and percent against mesh header routing, App Engine IP or cookie (X3 to X6). Question Q225 B.

#### Block 3. Híbrido y nombres (Pasada 2)
- `c06-hybrid-run` (tarjetas): Knative serving on GKE Enterprise, fully managed Cloud Run, migration (X7, O2, O3). Question Q153 B only if the owner keeps it.
- `c06-names-review` (tarjetas): the renamed or deprecated list of section 4.
- `c06-decision-cheatsheet` (repaso): ack, retry, dead-letter, exactly-once in four lines (R2, R5, R7, P11).
