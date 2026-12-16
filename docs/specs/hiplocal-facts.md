# HipLocal cross-module deck: verified facts (deck `10-hiplocal`)

Research for the writer brief of one separate cross-module deck. Facts only, no deck content. Checked on 2026-12-15 against live official pages (PDFs read as text with pdftotext, web pages read through the fetch tool). Every quote has at most 25 words. Anything not confirmed on an official page is only in section 9.

Questions: Q43 Q44 Q45 Q46 Q47 Q48 Q49 Q50 Q80 Q81 Q82 Q83 Q167 Q168 Q169 Q186 Q187 Q189. Q188 is already in module 03 chapter 4 (Memorystore).

Fact id prefixes: C case study, X exam status, O origins, K concepts, E errata or name changes.

## Big findings

- The live official case study PDF exists and is complete (C0). The text is short, every requirement can be paraphrased in Spanish.
- Neither the old nor the new exam guide text mentions case studies or HipLocal (X1 to X3). The new guide went live on April 24 (X1). HipLocal is a legacy sample case, the technologies it tests are still on the new guide.
- Name changes found today: Cloud Data Loss Prevention is now part of Sensitive Data Protection, the API keeps its name (E1). Dataproc is documented as Managed Service for Apache Spark (E2). Cloud Functions is Cloud Run functions (recall 03). The legacy Logging agent reached end of support on 2026-09-28 (E3). Cloud SQL legacy HA was deprecated on 2025-01-13 (K4).
- Q169 teaches a practice Google now advises against (exported keys). No option is the current practice. Q47 is ambiguous today. See section 5.

## 1. Case study summary

C0. Official document, title "PROFESSIONAL CLOUD DEVELOPER / HipLocal". https://services.google.com/fh/files/blogs/master_case_study_hiplocal.pdf (read 2026-12-15). All quotes below come from it. Dallas is named in the overview. The PDF has no date and no version.

Company overview
- C1. HipLocal is "a community application designed to facilitate communication between people in close proximity." Use: "event planning and organizing sporting events, and for businesses to connect with their local communities."
- C2. "launched recently in a few neighborhoods in Dallas and is rapidly growing into a global phenomenon."

Executive statement
- C3. "it's time to take our local community services global." Investors want "rapid growth and the same great experience for new local and virtual communities."
- C4. Members may be "10 or 10,000 miles away from each other" (the experience must be the same).

Solution concept
- C5. Expand the existing service "with updated functionality in new locations" and hire and train "a new team to support these locations in their time zones."
- C6. They must ensure the app "scales smoothly and provides clear uptime data" and that they "analyze and respond to any issues."

Existing technical environment (six bullets, numbered here as in the PDF order)
- C7. Mixture of on-premises hardware and Google Cloud. The team "has limited experience in globally scaled applications."
- C8. "Existing APIs run on Compute Engine virtual machine instances hosted in Google Cloud."
- C9. "State is stored in a single instance MySQL database in Google Cloud."
- C10. "Release cycles include development freezes to allow for QA testing."
- C11. "The application has no consistent logging."
- C12. "Applications are manually deployed by infrastructure engineers during periods of slow traffic on weekday evenings."
- C13. "There are basic indicators of uptime; alerts are frequently fired when the APIs are unresponsive."

Business requirements (seven items, the last has two sub-items)
- C14. "Expand availability of the application to new locations."
- C15. "Support 10x as many concurrent users."
- C16. "Ensure a consistent experience for users when they travel to different locations."
- C17. "Obtain user activity metrics to better understand how to monetize their product."
- C18. "Ensure compliance with regulations in the new regions (for example, GDPR)."
- C19. "Reduce infrastructure management time and cost."
- C20. "Adopt the Google-recommended practices for cloud computing": (a) "Develop standardized workflows and processes around application lifecycle management." (b) "Define service level indicators (SLIs) and service level objectives (SLOs)."

Technical requirements (six items)
- C21. "Provide secure communications between the on-premises data center and cloud-hosted applications and infrastructure."
- C22. "The application must provide usage metrics and monitoring."
- C23. "APIs require authentication and authorization."
- C24. "Implement faster and more accurate validation of new features."
- C25. "Logging and performance metrics must provide actionable information to be able to provide debugging information and alerts."
- C26. "Must scale to meet user demand."

Count trap for slides: business requirements are 7 items (the seventh has sub-items a and b). Do not title a slide "ocho requisitos". Technical requirements are 6. Existing environment is 6 bullets after the intro sentence.

## 2. Exam status

- X1. Official exam page (https://cloud.google.com/learn/certification/cloud-developer, read today): "The new version of the Professional Cloud Developer exam in English will be live on April 24." The page keeps both guide links. Today (2026-12-15) is after that date, so the new guide applies. The page text gives no year, the new guide file name starts with 042426.
- X2. New exam guide (https://services.google.com/fh/files/misc/042426_professional_cloud_developer_exam_guide_english.pdf): four sections, 32 %, 23 %, 24 % and 21 %. The word "case" and the word "HipLocal" do not appear (searched in the extracted text). It lists no case study.
- X3. Previous exam guide (https://services.google.com/fh/files/misc/professional_cloud_developer_exam_guide_english.pdf): the extracted text contains no "case study" either (only "use case"). So the guides never described case studies in their text. A page that states a retirement date was not found.
- X4. Exam format on the page: "50-60 multiple choice and multiple select questions." Two hours.
- X5. The new guide still names the technologies of these questions, which keeps the deck useful.
  - Storage: "Designing appropriate schemas for structured databases (e.g., AlloyDB, Spanner) and unstructured databases (e.g., Bigtable, Firestore)" (1.3).
  - Consistency: "Understanding the implications of eventual and strongly consistent replication of AlloyDB, Bigtable, Cloud SQL, Spanner, and Cloud Storage" (1.3).
  - BigQuery: "Writing data to BigQuery for analytics and AI/ML workloads" (1.3).
  - IAP: "Using security mechanisms that identify vulnerabilities and protect services and resources (e.g., Identity-Aware Proxy [IAP], Web Security Scanner)" (1.2).
  - API gateways: "Using application rate limiting, authentication, and observability (e.g., Apigee, Cloud API Gateway)" (1.1). Cloud Endpoints is not named.
  - Emulators: "Emulating Google Cloud services using the Google Cloud CLI for local application development and local unit testing" (2.1).
  - Observability: "Instrumenting code to facilitate troubleshooting using metrics, logs, and traces in Google Cloud Observability" (4.3).
  - Service accounts: "Using service accounts to make Cloud API calls" and "Running services with least privileged access" (1.2, 4.2).
  - Not in the new guide text: Dataproc, Cloud Interconnect, VPC firewall rules, Sensitive Data Protection, Cloud Endpoints, App Engine, Knative.
- Recommended framing (for the writer): "Caso de estudio histórico. Google ya no lo publica como caso del examen, pero los servicios que decide siguen en la guía." Say it once on the cover or the case slide, in plain words. Do not claim the exam has no case questions. The pages say nothing either way about question text.

## 3. Origin facts

Already covered elsewhere, recall only:
- Cloud Endpoints, Apigee, API Gateway origins: 09-apis (module-09-facts O1 to O4). Cloud Endpoints is taught at 09-apis #31 `c01-endpoints-espv2`.
- Cloud Run origin: 08-serverless #7 `c01-cloud-run-origin`. Knative and Cloud Run: 08-serverless #226 `c06-hybrid-run`.
- Pub/Sub, Cloud Functions: not needed here.
- Memorystore origin: module 03 chapter 4 (Q188 is there).
- Data services (Spanner, BigQuery, Bigtable, Firestore, Cloud SQL, Dataproc) have no origin slide in 01-foundations (checked: the index has no `origen` slide for them). So the origins below are new.

New origins (facts that I verified on a Google page):

O1. Spanner, general availability on May 16, 2017: "[Cloud Spanner], the world's first horizontally-scalable and strongly-consistent relational database service, is now generally available for your mission-critical OLTP applications." The post lists "ANSI 2011 SQL support, ACID transactions, 99.999% availability and strong consistency". Customer named: "Snap uses Cloud Spanner to power part of its search infrastructure." https://cloud.google.com/blog/products/gcp/cloud-spanner-is-now-production-ready-let-the-migrations-begin
O2. Spanner purpose (Google blog, June 1, 2017): "originally designed to meet Google's internal requirements for a global, fault-tolerant service to power massive business-critical applications." It "drew on Google's experience building the F1 distributed relational database to bring robust relational semantics and SQL". https://cloud.google.com/blog/products/gcp/from-nosql-to-new-sql-how-spanner-became-a-global-mission-critical-database
O3. Spanner case, CJ Olive Young (South Korea health and beauty retailer, page has no date): "CJ Olive Young needed a modern database capable of horizontal scaling". Results: "Boosts combined peak transaction capacity by 160x" and "Cuts database query response latency by 90%". Self-reported. https://cloud.google.com/customers/cj-olive
O4. BigQuery origin (Jordan Tigani, "BigQuery turns 10", 2020): "Dremel was something we had developed internally at Google to analyze data faster, in turn improving our Search product." Problem: "people expected to wait hours to get query results, and we wanted to see how we could get queries processed in seconds." https://cloud.google.com/blog/products/data-analytics/bigquery-turns-10
O5. Dremel to BigQuery (Google Research, PVLDB 2020): "these ideas evolved in the past decade and became the foundation for Google BigQuery". https://research.google/pubs/dremel-a-decade-of-interactive-sql-analysis-at-web-scale/ . The launch year (2011, inferred from a link in O4) is not stated, so the slide must say "hace más de diez años" only.
O6. BigQuery case, Quantum Metric (a user behavior analytics company, an old page that still says "Google Cloud Platform" and "Cloud Functions"): "Google BigQuery ... can query across petabytes of information in seconds." Its founder: "we realized we were limiting ourselves previously using a relational database." It maps to HipLocal's "user activity metrics". https://cloud.google.com/customers/quantum-metric
O7. Bigtable, general availability on August 17, 2016: "Google Cloud Bigtable, a fully-managed database service built on Google's internal Bigtable service, is now generally available." It is "the same managed NoSQL database service that powers Google Search, Google Analytics, Google Maps, Gmail and other Google products". Cases: "Spotify has migrated its production monitoring system, Heroic, from storing time series in Apache Cassandra to Cloud Bigtable". "Energyworx ... using Cloud Bigtable to store smart meter data." https://cloud.google.com/blog/products/gcp/google-cloud-bigtable-is-generally-available-for-petabyte-scale-nosql-workloads
O8. Dataproc, general availability on February 22, 2016: "Today Google Cloud Dataproc, our managed Apache Hadoop and Apache Spark service, says goodbye to its beta label and is now generally available." Problem: "clusters do not take 10, 15, or more minutes to start or stop." "start and stop operations take 90 seconds or less." No customer named on the page (partners only). https://cloud.google.com/blog/products/gcp/google-cloud-dataproc-managed-spark-and-hadoop-service-now-ga/
O9. Firestore, general availability (post of January 31, 2019 per release notes): "we're pleased to announce the general availability of Cloud Firestore, our serverless, NoSQL document database." "As the next generation of Cloud Datastore, Cloud Firestore is compatible with all Cloud Datastore APIs and client libraries." SLA: "99.999% availability for multi-region instances and 99.99% availability for regional instances." Cases: The Telegraph built "a real-time personalized news feed" and Skip shipped fast ("ship at the clock-speed of a startup"). https://cloud.google.com/blog/products/databases/announcing-cloud-firestore-general-availability-and-updates
O10. Sensitive Data Protection (Cloud DLP). Origin year not verified (section 9). Current name: "Cloud Data Loss Prevention (Cloud DLP) is now part of Sensitive Data Protection". https://cloud.google.com/security/products/dlp

Gaps with no verified origin or case (go to section 9): Cloud SQL, App Engine, Cloud Monitoring (Stackdriver), IAP, VPC firewall rules, Cloud Interconnect. For these use only the concept facts of section 4 and a concept slide, no origin slide.

## 4. Core concepts at beginner level

Spanner (new, needed by Q48, Q83, Q186)
- K1. "Spanner guarantees strong transactional consistency, meaning every read reflects the most recent updates, regardless of the size or distribution of your data." https://cloud.google.com/spanner/
- K2. "It is a highly scalable database that combines unlimited scalability with relational semantics." https://cloud.google.com/spanner/
- K3. "Spanner delivers up to 99.999% availability with automated maintenance and flexible deployment options." https://cloud.google.com/spanner/
- K3b. "A distributed clock called TrueTime guarantees transactions are strongly consistent even across regions." Same URL. Taught in 01-foundations #40 (see section 6): the Spanner slide exists, this deck only needs to apply it to the case.

Cloud SQL high availability (Q50, Q167)
- K4. HA is a regional setup: "a primary and secondary zone within the configured region". Cloud SQL "automatically switches to serving data from the standby instance" if the primary stops responding (paraphrase of the page text, short quote: "configure a new instance for HA, or to enable HA on an existing instance"). You must turn HA on. https://docs.cloud.google.com/sql/docs/mysql/high-availability
- K5. Read replicas are not HA by default: "you can enable HA on the replicas". The standby cannot serve read queries. Same URL.
- K6. "As of January 13, 2025, the legacy configuration for high availability (HA) is deprecated for all instances." Teach the current regional HA only. Same URL.
- K7. A replica outside Cloud SQL exists: "configure a Cloud SQL instance that replicates to one or more replicas external to Cloud SQL." This is the opposite direction of Q50 option B (Compute Engine primary replicating into Cloud SQL), so do not use it to justify B. https://docs.cloud.google.com/sql/docs/mysql/replication/configure-external-replica

BigQuery (Q80)
- K8. "BigQuery is a fully managed, AI-ready data platform that helps you manage and analyze your data." "BigQuery combines a cloud-based data warehouse and powerful analytic tools." https://docs.cloud.google.com/bigquery/docs/introduction
- K9. "query terabytes in seconds and petabytes in minutes". "stream both structured and unstructured data in real-time". Same URL.

Bigtable (Q186, Q189 distractor)
- K10. "Bigtable stores data in massively scalable tables, each of which is a sorted key-value map." "Bigtable isn't a traditional relational database." https://docs.cloud.google.com/bigtable/docs/overview
- K11. "Bigtable is ideal for storing large amounts of single-keyed data with low latency." Use cases: time-series, IoT, analytics. Same URL.

Firestore (Q186, Q189)
- K12. "an enterprise-grade NoSQL document database". Features: "A collection and document data model" and "Mobile and web client libraries". https://docs.cloud.google.com/firestore/native/docs/firestore-or-datastore
- K13. "Datastore compatibility" is "a database level setting for backwards compatibility that disables access to new Firestore capabilities." Same URL.
- K14. Emulator: "The Google Cloud CLI provides a local, in-memory emulator for Firestore that you can use to test your application." Command: `gcloud emulators firestore start`. "You should use the emulator only for local testing." https://docs.cloud.google.com/firestore/native/docs/emulator

Dataproc (Q45 context only)
- K15. Docs name today: "Managed Service for Apache Spark on clusters lets you take advantage of open source data tools". "Use Spark and Hadoop clusters without the assistance of an administrator or special software." Start time "90 seconds or less, on average". https://docs.cloud.google.com/dataproc/docs/concepts/overview (the page redirects to the new product naming, see E2). Data is kept off the cluster: the service "is integrated with Cloud Storage, BigQuery, and Bigtable".

VPC subnets and hybrid connectivity (Q45)
- K16. "These automatically created subnets use a set of predefined IPv4 ranges that fit within the 10.128.0.0/9 CIDR block." "networks outside of Google Cloud might use an overlapping CIDR range." https://docs.cloud.google.com/vpc/docs/vpc
- K17. "you can't connect auto mode VPC networks to one another by using VPC Network Peering or Cloud VPN." "We recommend that you use custom mode VPC networks in production." Same URL. Note: the bank says "manual subnets", Google says "custom mode". Teach both words.
- K18. "Provides connectivity between your on-premises and VPC networks through a direct physical connection". "Traffic between your networks doesn't traverse the public internet". "Your VPC network's internal IP addresses are directly accessible from your on-premises network." https://docs.cloud.google.com/network-connectivity/docs/interconnect/concepts/overview

Firewall rules (Q81)
- K19. Targets can be "Instances by target network tags" or "Instances by target service accounts". "A network tag is an arbitrary attribute." https://docs.cloud.google.com/vpc/docs/firewalls
- K20. "VM 2 has no specified ingress firewall rule, so the implied deny ingress rule blocks all incoming traffic." Best practice: "Implement least-privilege principles. Block all traffic by default and only allow the specific traffic you need." Same URL. 01-foundations #640 and 03-functions #183 already show firewall rules in other contexts (section 6).

Identity-Aware Proxy (Q46)
- K21. "Identity-Aware Proxy (IAP) lets you establish a central authorization layer for applications accessed by HTTPS so you can use an application-level access control model instead of relying on network-level firewalls." https://docs.cloud.google.com/iap/docs/concepts-overview
- K22. IAP secures "Cloud Run, App Engine, Cloud Load Balancing (HTTPS), and internal HTTP load balancing", users reach resources "without requiring a VPN". Same URL.

Sensitive Data Protection (Q82)
- K23. "De-identification is the process of removing identifying information from data." Techniques: masking ("partially or fully replacing characters with a symbol"), tokenization ("Replacing each instance of sensitive data with a token, or surrogate, string"), redaction ("redacts a given value by removing it completely"), encryption. https://docs.cloud.google.com/sensitive-data-protection/docs/deidentify-sensitive-data
- K24. "Sensitive Data Protection includes data discovery, inspection, de-identification, data risk analysis, and the DLP API." https://cloud.google.com/security/products/dlp
- K24b. Redaction is one technique inside de-identification (K23). Natural Language API is taught as an ML API at 01-foundations #394 (analyses sentiment and entities, no data protection role).

Cloud Endpoints (Q49)
- K25. "Endpoints is a distributed API management system." "Endpoints lets you configure your API to require an API key for any call and validates the API key." "ESPv2 is an Envoy-based high-performance, scalable proxy that runs in front of an OpenAPI or gRPC API backend." https://docs.cloud.google.com/endpoints/docs/openapi/about-cloud-endpoints
- K26. "Endpoints uses Service Infrastructure to manage APIs and report logs and metrics." Same URL.

App Engine and serverless scaling (Q43, Q47, Q168)
- K27. App Engine environments: standard runs in a "sandbox", flexible instances run "within Docker containers on Compute Engine virtual machines (VM)". Standard "can scale to 0 instances when there is no traffic", flexible is "No, minimum 1 instance". https://docs.cloud.google.com/appengine/docs/the-appengine-environments
- K28. .NET on App Engine flexible: "To use a supported .NET version, you must:" follow the runtime settings. "By default, App Engine uses the latest available LTS .NET version if the runtime_version setting is not specified." https://docs.cloud.google.com/appengine/docs/flexible/dotnet . The pages do not say standard lacks .NET (section 9).
- K29. Traffic splitting on App Engine: "You can use traffic splitting to specify a percentage distribution of traffic". It "provides control over the pace when rolling out features." https://docs.cloud.google.com/appengine/docs/standard/splitting-traffic
- K30. GKE autoscaling: "Each horizontal Pod autoscaler periodically checks a given workload's metrics against the target thresholds you configure". "Horizontal Pod autoscaling doesn't change the number of nodes in a GKE cluster." https://docs.cloud.google.com/kubernetes-engine/docs/concepts/horizontalpodautoscaler
- K31. Cloud Run: "Cloud Run rapidly scales out to handle all incoming requests". "This behavior is commonly referred to as scale to zero." "Cloud Run functions can respond to asynchronous events, such as a message on a Pub/Sub topic." https://docs.cloud.google.com/run/docs/overview/what-is-cloud-run . The page does not mention Knative. Knative appears in the Cloud Run YAML as `apiVersion: serving.knative.dev/v1` (https://docs.cloud.google.com/run/docs/deploying).

Observability (Q44, Q187)
- K32. "As of September 28, 2026, the legacy Logging agent has reached its end of support." https://docs.cloud.google.com/logging/docs/agent/logging
- K33. "The Ops Agent is the primary agent for collecting telemetry from your Compute Engine instances." "Combining the collection of logs, metrics, and traces into a single process." https://docs.cloud.google.com/stackdriver/docs/solutions/agents/ops-agent
- K34. "An SLI describes the performance of some aspect of your service." "An SLO is a target value for an SLI, measured over a period of time." "You can create alerting policies to warn you that your error budget is being consumed at a faster than desired rate." https://docs.cloud.google.com/monitoring/service-monitoring

Authentication (Q169)
- K35. "Service account keys can become a security risk if not managed carefully." "it's best to consider the use of service account keys as an exception rather than the norm." https://docs.cloud.google.com/iam/docs/best-practices-for-managing-service-account-keys
- K36. "For production environments, you set up ADC by attaching a service account". The client library "automatically checks for and uses the credentials you have provided to ADC". "You can use an API keys only with client libraries for APIs that accept API keys." https://docs.cloud.google.com/docs/authentication/client-libraries

Name changes (errata)
- E1. Cloud DLP name: the product page says "Cloud Data Loss Prevention (Cloud DLP) is now part of Sensitive Data Protection". The bank says "Cloud Data Loss Prevention API". The API keeps its name (a search of the REST reference said so, section 9 for the exact quote). In slides write "Sensitive Data Protection (antes Cloud DLP)".
- E2. Dataproc: docs say "Managed Service for Apache Spark". The cluster deployment is the former "Managed Service for Apache Spark on Compute Engine" per the new overview (paraphrase). Teach "Dataproc (hoy Managed Service for Apache Spark on clusters)" once, the question text does not use it except as context for Q45.
- E3. Logging agent end of support (K32). Q44 option B text "Cloud Logging agent" is the legacy name. Teach Ops Agent (01-foundations #750).
- E4. Cloud Functions is now Cloud Run functions (recall 03-functions #8). Q43 option B and Q47 option B use the old name.
- E5. Cloud SQL HA legacy configuration deprecated (K6).

## 5. Bank questions

Verdict key: OK = bank letter supported. NOTE = keep with a visible note. AMBIGUOUS or RETIRE = owner decides.

### Q43 [bank A] .NET auth service fails under intermittent load
- Verified answer: A. App Engine scales automatically (K27 table lists automatic scaling for both environments) and flexible runs .NET (K28).
- Case requirement: C8 (APIs on VMs), C15 and C26 (scale), C19 (less management).
- Wrong: B "Funciones son para eventos cortos". C "Clúster de VMs: escalado manual". D "Una sola VM: no escala".
- Typos: none. Option B says "Cloud Functions", today Cloud Run functions (E4).
- Obsolete? Partly. 01-foundations #657 says new services should use Cloud Run, and Cloud Run is not an option here. Recommend KEEP with a visible note: "Hoy elegirías Cloud Run".
- Pair: Q47, Q167 (same idea: automatic scaling).

### Q44 [bank B] Collect application information for failures
- Verified answer: B concept holds (logs hold the error detail), name changed. K32 and K33.
- Case requirement: C11 "no consistent logging" and C25 "debugging information and alerts".
- Wrong: A "Snapshots no dicen qué falló". C "Agente de Monitoring: solo métricas". D "Trace mide latencia, no fallos".
- Typos: none.
- Obsolete? The "Logging agent" is the legacy agent, end of support 2026-09-28 (K32). Recommend KEEP with note "hoy es el Ops Agent" (taught at 01-foundations #750).
- Pair: Q187 (observability).

### Q45 [bank A] IP strategy with Cloud Interconnect to Hadoop
- Verified answer: A (manual subnets = custom mode, K16, K17).
- Case requirement: C21 "secure communications between the on-premises data center and cloud".
- Wrong: B "Auto mode puede chocar con rangos locales". C "Peering no ordena tus rangos". D "Interconnect no necesita NAT" (K18: addresses are directly accessible).
- Typos: stem "to query data stored on persistent disks" is odd but readable. Option A is called "manual subnets", Google calls it "custom mode".
- Obsolete? No. HipLocal never mentions Hadoop in the case PDF (C0 has no Hadoop). The question adds it, say so in a note.

### Q46 [bank D] Access to internal apps
- Verified answer: D (K21, K22).
- Case requirement: C23 "APIs require authentication and authorization" and C21.
- Wrong: A "VPN abre la red, no la aplicación". B "Armor frena ataques, no identifica personas". C "VPC es la red, no el acceso".
- Typos: none. Not obsolete. IAP taught at 01-foundations #275 and 03-functions c03-iap-direct.

### Q47 [bank C, D] Fewer on-call engineers, no manual scaling (choose two)
- Verified answer: not supported as a unique pair. A App Engine, B Cloud Run functions, C Knative and D GKE all scale automatically today (K27, K30, K31). The Knative option has no current product name ("Cloud Run for Anthos" not verified, section 9).
- Case requirement: C19 and C26. "On-call" is not in the PDF.
- Wrong (if the bank pair is kept): A and B "Sí escalan solos, no hay razón para descartar". E "VMs grandes: escalado manual".
- Typos: "Google App Engine", "Google Cloud Functions" are old names.
- Recommendation: AMBIGUOUS. RETIRE from the active quiz. If the owner wants it: keep with the note "Hoy A, B y C también escalan solos. El banco acepta C y D".
- Pair: Q43.

### Q48 [bank C] Store application state to meet business requirements
- Verified answer: C. Strong consistency across regions (K1, K3b) fits C16 "consistent experience ... when they travel".
- Wrong: A "SSD local: se pierde y es de una VM". B "Caché no guarda el estado". D "Cloud SQL es regional, no global".
- Typos: none. Not obsolete.
- Pair: Q83 and Q186 test the same decision (Spanner for global state). Spread them across the chapter.

### Q49 [bank C] Public APIs
- Verified answer: C (K25). Case requirement C23.
- Wrong: A "Armor protege, no administra APIs". B "Funciones ejecutan código, no gestionan APIs". D "VM protegida no es un gateway".
- Obsolete? Mostly current. The new exam guide names "Apigee, Cloud API Gateway" and not Endpoints (X5). 09-apis already says Google steers high-value APIs to Apigee. Recommend KEEP with note "Hoy también Apigee o API Gateway".

### Q50 [bank C] More resilient MySQL
- Verified answer: C (K4). Case requirement: C9 and C19.
- Wrong: A "Sigues administrando MySQL en VMs". B "La réplica no arregla la VM original". D "La alta disponibilidad se activa tú" (K4: "configure ... enable HA").
- Typos: "external master" is old wording, today "external server replication" (K7). Not obsolete. Teach regional HA only (K6).
- Pair: Q167 (Cloud SQL as managed state).

### Q80 [bank A] Where to store user activity
- Verified answer: A (K8, K9, O4, O6). Case requirement C17.
- Wrong: B "Cloud SQL no está hecho para analítica masiva". C "Spanner es transaccional, caro para analizar". D "Datastore sirve datos de la app".
- Typos: none. Not obsolete (Cloud Datastore is now Firestore in Datastore mode, O9).

### Q81 [bank C] Firewall configuration
- Verified answer: C (K19, K20). Case requirement C21 and C23.
- Wrong: A "Bloquear 443 apaga HTTPS". B "Todo el tráfico: sin control". D "443 a toda la red, no a las etiquetadas".
- Typos: none. Not obsolete. Firewall rules are only recalled (03-functions #183, 01-foundations #640).
- Pair: Q46 (access control) but different layer.

### Q82 [bank B] Prepare reviews for data science
- Verified answer: B holds (K23, K24), but A is also correct as a technique (redaction is inside de-identification, K23).
- Case requirement: C18 compliance (GDPR) and C17.
- Wrong: A "Redacción es solo una técnica". C and D "Natural Language analiza texto, no protege datos".
- Typos: none. Name: Sensitive Data Protection (E1). Recommend KEEP with note. Not a retired product.

### Q83 [bank A] Application state, business requirements
- Verified answer: A (K1 to K3). Wrong: B "Datastore no da SQL relacional global". C "Memorystore es caché, no almacén". D "Muchos clústeres: más trabajo, sin consistencia global".
- Typos: none. Not obsolete (Datastore is now Firestore in Datastore mode, O9).
- Pair: Q48, Q186.

### Q167 [bank C] Architecture that scales to many users
- Verified answer: C (Memorystore for sessions, Cloud SQL for state, load balancer, managed instance groups). Current Google options also include Cloud Run (not offered).
- Case requirement: C15, C26, C19.
- Wrong: A "MySQL en un nodo: punto único de falla". B "MySQL en VMs: más trabajo, no escala". D "Cloud Storage no guarda estado de usuario".
- Typos: "CloudSQL" should read "Cloud SQL". "Memorystore" taught in module 03 chapter 4. KEEP with note (C is correct, a modern answer would also use Cloud Run).
- Pair: Q43, Q50.

### Q168 [bank A] Speed up API development while QA stays stable
- Verified answer: A. Case requirement: C10 "development freezes to allow for QA testing" and C24 "faster and more accurate validation of new features".
- Wrong: B "Pruebas de rendimiento son otra etapa". C "Chequeos de salud no prueban funciones". D "Obliga a mover las APIs a App Engine".
- Support: unit tests as the first pipeline filter is taught at 01-foundations #486 `c06-pipeline-tests`. Traffic splitting is real (K29) so D is not false, it just changes platform. KEEP.
- Typos: none.

### Q169 [bank C] Least privilege with Cloud Client Libraries
- Verified answer: none of the four is the current practice. Google says keys are "an exception rather than the norm" (K35) and production ADC uses "attaching a service account" (K36). C is the least bad option (a dedicated service account), but it exports a private key.
- Case requirement: C23.
- Wrong: A "Una API key no identifica quién eres". B "La cuenta predeterminada tiene demasiado acceso" (default compute account scope, section 9). D "Una cuenta por API: no tiene sentido".
- Typos: none.
- Recommendation: KEEP only with a visible note "Hoy no exportarías la llave: adjuntas la cuenta de servicio". Otherwise RETIRE. Recall 01-foundations #255 `c04-sa-key-risks`, #261 `c04-attached-sa`.

### Q186 [bank B] Reduce latency further, least effort
- Verified answer: B (relational like MySQL, K1, K2). Case requirement C16.
- Wrong: A "Bigtable no es relacional, hay que reescribir" (K10). C "Firestore es NoSQL, cambia el esquema" (K12). D "Kubernetes escala la app, no la base".
- Typos: none. The phrase "least amount of effort" is debatable (migrating MySQL to Spanner is work). Keep, add the note in the explanation.
- Pair: Q48, Q83.

### Q187 [bank B] SLIs and SLOs
- Verified answer: B (K34). Case requirement: C20(b).
- Wrong: A "Profiler mide CPU de funciones". C "Trace mide el tiempo por petición". D "Logging guarda eventos, no metas".
- Typos: stem has the OCR character "HipLocal�s" (fix to "HipLocal's"). Not obsolete. Taught at 01-foundations #769 `c08-slo`.

### Q189 [bank D] New country, schema changes and no test environments
- Verified answer: D is supported by K14 (Firestore emulator) and K12 (document model). The claim "constant schema changes" favoring Firestore is not stated on a Google page I read (section 9). Spanner is also a possible answer to schema work, but is not offered.
- Case requirement: C14, C18 (GDPR, Europe), C24.
- Wrong: A "Sigue el esquema rígido de MySQL". B "Bigtable no encaja datos de la app". C "MySQL en VMs: más trabajo, no menos".
- Typos: none. Note: "Firestore in Native mode" and the emulator exist today. KEEP with a note: the "schema flexibility" argument is a reading of the case, not an official limit.

Letter balance in the bank: A: Q43 Q45 Q80 Q83 Q168. B: Q44 Q82 Q186 Q187. C: Q48 Q49 Q50 Q81 Q167 Q169. D: Q46 Q189. C+D: Q47. The plan in section 10 avoids runs of 3.

Pairs that test the same thing: Q48 + Q83 + Q186 (Spanner for state). Q43 + Q47 (auto scaling). Q44 + Q187 (observability). Q50 + Q167 (Cloud SQL as managed state). Q46 + Q81 (access control, different layer).

## 6. Overlap with earlier decks

Slide numbers from `inspect_deck.py --index` today.

| Concept | Deck, slide id, number | Recall in one line |
|---|---|---|
| Choose a store by data type | 01-foundations `c03-data-overview` #9, `c03-decision-structured` #49, `c03-decision-other` #50 | One table: Cloud SQL, AlloyDB, Spanner, Firestore, and Bigtable, BigQuery, Memorystore for other jobs. |
| Spanner | 01-foundations `c03-spanner-intro` #40 | Spanner joins strong consistency with horizontal scale and 99.999 %. |
| Cloud SQL, HA | 01-foundations `c03-cloudsql-intro` #34, `c03-cloudsql-ha` #38 | HA, read replicas and editions solve different problems. |
| Firestore modes | 01-foundations `c03-firestore-modes` #23 | Native for apps, Datastore mode for servers. |
| Bigtable | 01-foundations `c03-bigtable-intro` #29 | Reads and writes by key, under 10 ms. |
| BigQuery | 01-foundations `c03-bigquery-intro` #46 | SQL over petabytes with no servers. |
| Dataproc, Hadoop | 01-foundations `c03-decision-other` #50 (mention only) | Only named in the decision table. |
| Memorystore | 01-foundations `c03-memorystore` #48. Module 03 chapter 4 holds Q188 | Cache for sessions. |
| IAP | 01-foundations `c04-iap-web` #275, `c04-iap-tcp` #278. 03-functions `c03-iap-direct` | IAP checks identity before the request reaches the app. |
| Service account keys, ADC, API keys | 01-foundations `c04-sa-key-risks` #255, `c04-adc-order` #257, `c04-attached-sa` #261, `c04-api-keys` #273, `c05-client-library-setup` #403. 06-gemini `c02-adc-how-it-works` | A downloaded key is a risk, attach the account instead. |
| Least privilege | 01-foundations `c04-least-privilege` #247 | Grant the smallest role that works. |
| Firewall rules | 03-functions `c02-firewall` #183. 01-foundations `c07-lb-health-check-firewall` #640 | Rules allow or block a port for targets. Network tags are not taught: new here (K19). |
| Cloud Endpoints, API gateway | 09-apis `c01-light-gateways` #30, `c01-endpoints-espv2` #31, `c01-gateway-tools-recall` #32 | Endpoints puts ESPv2 in front of your backend. |
| Cloud Armor | 09-apis `c04-cloud-armor` #210 | It stops attacks at the edge, it does not manage APIs. |
| App Engine | 01-foundations `c07-app-engine` #657 | Standard scales to zero, new services go to Cloud Run. |
| Cloud Run, Knative | 01-foundations `c07-cloud-run-scaling` #654. 08-serverless `c06-hybrid-run` #226 | Knative serving runs in your cluster, Cloud Run is managed. |
| Traffic splitting | 01-foundations `c06-traffic-splitting` #482. 05-cloud-run `c03-traffic-split` #157. 08-serverless `c06-split-options` #225 | Weights spread a new version, mirroring copies traffic. |
| Unit tests in the pipeline | 01-foundations `c06-pipeline-tests` #486, `c06-review-release` #488 | Unit, integration and performance tests filter faults before production. |
| Emulators | 01-foundations `c06-ephemeral-environments` #487 | Terraform builds a throwaway test environment. The Firestore emulator itself is new (K14). |
| Cloud Logging, Ops Agent | 01-foundations `c08-log-sources` #748, `c08-ops-agent` #750 | The Ops Agent replaces the two old agents. |
| Monitoring, SLO, alerts | 01-foundations `c08-monitoring-metrics` #765, `c08-alerting` #767, `c08-slo` #769 | An SLO sets the goal, its error budget says how much you can fail. |
| Trace, Profiler, Error Reporting | 01-foundations `c08-error-reporting` #774, `c08-trace` #775, `c08-profiler` #777 | Trace shows where time goes, Profiler shows which function. |
| Natural Language API | 01-foundations `c05-ml-apis-table` #394 | Vision, Natural Language and Video Intelligence analyze what they receive. |
| Cloud Interconnect, VPN | 07-kubernetes `c05-latency-options` #467 (mention). 01-foundations `c04-review-end` #290 (mention) | Only named. Interconnect is new here (K18). |
| PII perimeter | 01-foundations `c09-pii-perimeter` #914 | Personal data stays inside a perimeter. Sensitive Data Protection is NOT taught anywhere (grep found none). |
| Managed instance groups, load balancer | 01-foundations `c03-gcs-locations` #12 area, `c07-lb-health-check-firewall` #640 | Only partial. A short recall slide is enough, no new teaching. |

New and not taught before (this deck must teach them with a bridge slide first): VPC auto mode versus custom mode, Cloud Interconnect, network tags in firewall rules, Sensitive Data Protection and de-identification, the Firestore emulator, and the case study itself.

## 7. Proposed analogies and term ownership

World: HipLocal, a local community app connecting neighbors with nearby events. Earlier decks use a copy shop, a stadium, a thermostat, a hotel, a parking garage guard (Cloud Armor at 09-apis #210, parking). Avoid those.

| New concept | Everyday image |
|---|---|
| Case study as a brief | The brief of a neighborhood festival: the organizer lists what must happen, you choose the tools. |
| Spanner (global consistency) | One shared notebook at every neighborhood hall, always showing the same page, even if you move. |
| Cloud SQL HA | A twin cashier at the festival ticket desk who takes over if the first one faints. HA is the twin, you must hire it. |
| BigQuery | The archive room with a super-fast clerk who counts which events were attended most. |
| Bigtable | A huge wall of lockers, you open one by its number, very fast. |
| Firestore | A box of index cards, each event is a card, cards can have different fields. |
| Memorystore | A whiteboard at the entrance with the guest list of the day, quick to read. |
| VPC custom mode | You draw your own street map instead of getting a pre-printed one that may clash with the city map. |
| Cloud Interconnect | A private bridge between the old town hall and the new hall, no public road. |
| Firewall with network tags | A door rule: "only people with a blue wristband enter the hall on door 443". |
| IAP | A guard at the clubhouse door who checks your name on a list, no key to the whole building. |
| Sensitive Data Protection, de-identification | Black marker over names in photocopied guest reviews before sharing them with the research team. |
| Cloud Endpoints | The ticket window of the festival: it checks tickets and counts visitors before they reach the show. |
| Unit tests as gate | Checking each stand's lights one by one before the inspection day. |
| Ops Agent and logs | A notebook where every stall writes what happened. |
| SLI, SLO | A promise "the tents open on time 99 times out of 100". |
| Service account without key | A badge pinned to the staff shirt, no key copied. |
| Firestore emulator | A cardboard model of the hall for rehearsing. |

Term ownership: this deck owns "caso de estudio HipLocal", "VPC modo personalizado y automático", "etiqueta de red", "Cloud Interconnect", "Sensitive Data Protection", "desidentificación", "emulador de Firestore". All other terms (Spanner, Cloud SQL, BigQuery, IAP, ADC, SLO, Ops Agent, Endpoints) are owned by the decks of section 6: recall with slide links, do not redefine.

## 8. Candidate images

Rule of the repo: network, IAM and data flows use native diagrams (visual.flujo, comparador), so no stock photos are needed. Photos and images are optional.
- Diagrams on Google Cloud docs pages are covered by the site policy: "Except as otherwise noted, the content of this page is licensed under the Creative Commons Attribution 4.0 License". https://developers.google.com/site-policies . I did not verify that every diagram of a page carries no exception, so check each image caption before use. Candidates: the HA diagram on https://docs.cloud.google.com/sql/docs/mysql/high-availability and the VPC diagrams on https://docs.cloud.google.com/vpc/docs/vpc. Author: Google LLC. License: CC BY 4.0 (attribution required).
- Wikimedia Commons search for neighborhood images returned FEMA community canvass photos only (disaster context, not fitting). No usable open image was found. Do not use them.
- Recommendation: no photo. Use native objects.

## 9. UNVERIFIED items

Not confirmed on an official page and therefore not used as facts:
1. Spanner public beta on February 14, 2017, and the original Spanner research paper year (2012). Only seen in search summaries.
2. Bigtable beta in May 2015 and the Bigtable paper year (2006). The 2015 post URL: https://cloudplatform.googleblog.com/2015/05/introducing-Google-Cloud-Bigtable.html (not read).
3. Dataproc beta in September 2015.
4. BigQuery launch date. Sources disagree (2011 versus 2012). The "BigQuery turns 10" post only links to a November 14, 2011 article. The Dremel paper year 2010 is not stated by the pages I read.
5. Origin year and cases of Sensitive Data Protection (Cloud DLP), Cloud SQL, App Engine, IAP, Cloud Monitoring (Stackdriver), VPC firewall rules, Cloud Interconnect.
6. That the DLP API itself kept its name. A search summary said the REST reference states it. The page quote I read says "Cloud Data Loss Prevention (Cloud DLP) is now part of Sensitive Data Protection".
7. When the rename of Dataproc to Managed Service for Apache Spark happened. Only that the docs use it today.
8. Whether App Engine standard supports .NET. The environments page did not list runtimes (the page text I received had an empty list).
9. That Cloud Run for Anthos or Knative serving names are retired. The Cloud Run docs I read do not mention it. Slide 08-serverless #226 already says Knative serving runs on GKE Enterprise.
10. Default Compute Engine service account over-privilege (Q169 option B). Not checked on an official page today.
11. That Firestore handles constant schema changes better than relational databases (Q189). Firestore's own page calls it a "collection and document data model", it does not talk about schema evolution.
12. Bigtable emulator claim (Q189 option B). Not checked.
13. Whether the exam still asks case study questions. The guides are silent (X2, X3). Third-party search results say case studies were retired. No Google page confirms it.
14. The date on the case study PDF. It has none.
15. The year of the new exam guide (April 24). The page says "April 24" without a year.

## 10. Proposed chapter plan

Deck `10-hiplocal`. Six chapters. Two reading passes: Pasada 1 is the essential idea, Pasada 2 is exam depth. Answer letters in order across the deck: A, CD, A, C, B, C, A, A, C, D, C, B, C, B, A, B, D, C. No three consecutive questions share a letter.

Chapter 1. Read the case (no questions)
- Pasada 1: HipLocal story and analogy (C1 to C6), six facts about today's environment (C7 to C13), a "what hurts" slide mapping each fact to a pain.
- Pasada 1: seven business requirements and six technical requirements as two clean slides (C14 to C26, mind the count trap).
- Pasada 2: how to read a case question: underline the requirement that decides (a table of requirement to question type). Exam status slide (X1 to X5) and the framing sentence.
- Slides: about 8 to 10. Bridge terms: "caso de estudio", "requisito de negocio".

Chapter 2. Compute that scales and saves on-call
- Pasada 1: recall App Engine (01 #657), Cloud Run and Knative (01 #654, 08 #226), GKE autoscaling (K30), why manual scaling hurts (C12, C15).
- Pasada 2: why Knative option is ambiguous today (the note for Q47).
- Questions: Q43 (A), Q47 (C,D, with the AMBIGUOUS note or retired).
- Slides: about 5 to 6.

Chapter 3. State and data
- Pasada 1: origin slides for Spanner, BigQuery, Bigtable, Firestore, Dataproc (O1 to O9). Concept slides K1 to K13 with analogies. Recall 01 #40, #38, #23, #29, #46, #48.
- Pasada 2: Cloud SQL HA detail (K4 to K6), read replicas, Spanner versus Cloud SQL versus Firestore decision.
- Questions in order: Q83 (A), Q50 (C), Q186 (B), Q48 (C), Q80 (A). Keep Q48 away from Q83 by one question.
- Slides: about 14 to 16. This is the largest chapter.

Chapter 4. Network, access and data protection
- Pasada 1: VPC custom and auto mode (new), Cloud Interconnect (new, K16 to K18), network tags in firewall rules (new, K19, K20), IAP (recall 01 #275), Cloud Endpoints (recall 09 #31), Sensitive Data Protection (new, K23, K24), service accounts without keys (recall 01 #255, #261).
- Pasada 2: why Q169 is now outdated (the visible note), de-identification techniques, Endpoints versus Apigee versus API Gateway.
- Questions in order: Q45 (A), Q81 (C), Q46 (D), Q169 (C, note), Q82 (B), Q49 (C).
- Slides: about 12 to 14.

Chapter 5. Release, logs and promises
- Pasada 1: unit tests as gate (recall 01 #486), traffic splitting (K29, recall 05 #157), Ops Agent and logs (K32, K33, recall 01 #750), SLI and SLO (K34, recall 01 #769).
- Pasada 2: why legacy Logging agent changed (E3).
- Questions in order: Q44 (B), Q168 (A), Q187 (B).
- Slides: about 6 to 8.

Chapter 6. Integrator exam review
- Pasada 2: one slide per business and technical requirement mapped to the services chosen in chapters 2 to 5 (a closing table drawn as native cards, not a text table, per rule 3 lint). Two integrator questions that combine several requirements: Q189 (D, schema, Europe, test environments) and Q167 (C, scaling architecture).
- Then a rapid recall of the five question pairs of section 5.
- Slides: about 5 to 6.

## 11. Commands checked on 2026-12-15

Only these commands may appear on slides. Names in lowercase are example values, `NETWORK` style words are placeholders.

- G1. Custom mode network, from "Create a custom mode VPC network with IPv4-only subnets" (https://docs.cloud.google.com/vpc/docs/create-modify-vpc-networks): "For custom mode VPC networks, create a network, then create the subnets that you want within a region." The page block also sets `--bgp-routing-mode` and `--mtu`, both with defaults, so a slide may leave them out and say so in notes.

  ```
  gcloud compute networks create hiplocal-net \
      --subnet-mode=custom
  ```

- G2. Firewall rule, from the synopsis under "Create VPC firewall rules" (https://docs.cloud.google.com/firewall/docs/using-firewalls). The page documents `--action` with `--rules` ("Must be used with the `--rules` flag"), not `--allow`. `--direction` defaults to ingress.

  ```
  gcloud compute firewall-rules create allow-https-web \
      --network=hiplocal-net \
      --direction=ingress \
      --action=allow \
      --rules=tcp:443 \
      --target-tags=web \
      --source-ranges=0.0.0.0/0
  ```

- G3. Firestore emulator (https://docs.cloud.google.com/firestore/native/docs/emulator): "When this environment variable is set, the server client libraries automatically connect to the emulator." The default address is 127.0.0.1:8080.

  ```
  gcloud emulators firestore start --host-port=HOST:PORT
  export FIRESTORE_EMULATOR_HOST="HOST:PORT"
  ```

- Not checked word for word: `gcloud compute networks subnets create`. Do not put it on a slide.

Notes for the writer: chapter 1 and 6 should reuse the same HipLocal analogy slide (the neighborhood festival). Q188 stays in module 03. Question links "Repasa lámina X" must point to slides in earlier decks by id as in section 6 (rule 4 of AGENTS.md).
