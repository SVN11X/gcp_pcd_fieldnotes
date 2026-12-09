# Module 07 brief: Deploy Kubernetes Applications on Google Cloud

Course: `course_templates/663` of path 82, a skill badge with four labs and no videos or course quizzes. Source text: `google_skills_pde_extractor/certifications/pcd_path_82/ai_library/by_path/path_82/07_deploy-kubernetes-applications-on-google-cloud/`.

## Owner decisions (2026-12-09)

- Depth: the labs plus everything the GKE questions of the bank need, marked "más allá del curso". Every GKE question of the bank is covered.
- One deck for the module, `decks/07-kubernetes.pptx`, even at 400 to 600 slides.
- Teach only the current way per official docs, even when the lab commands differ. The course version goes in one line of notes, and the errata goes to an `ERRATA.md` next to the module in the extractor.
- Chapter 1 opens with two recall slides that point to module 04 slide numbers, then only new Docker content and the lab.
- Running case: LigaBarrio, an amateur football league app (see below).
- Delivery: pilot first (the five new slide types in gcp-pptx-template plus chapter 2), then the owner reviews before the rest.

## Chapters

| # | File | Course part | New slide type |
|---|---|---|---|
| 1 | `01-docker.json` | Lab GSP055 Introduction to Docker | `detective_sintomas` |
| 2 | `02-first-cluster.json` | Lab GSP100 Deploy an Application to GKE | `bucle_reconciliacion` |
| 3 | `03-pods-services.json` | Lab GSP021 Orchestrating the Cloud with Kubernetes | `selector_etiquetas` |
| 4 | `04-challenge.json` | Lab GSP318 challenge lab | `reto_pistas` |
| 5 | `05-exam-gke.json` | Beyond the course, for the exam | `rollout_en_vivo` |
| 6 | `06-module-review.json` | Own integrating review | none |

Chapters not written yet carry `"pendiente": true` in `deck.json`: the agenda lists them and the build skips them.

## Question placement plan

Bank answers are verified per chapter before writing it. Chapter 2 answers are verified below.

- Chapter 1: no bank question fits. Own exam-style questions.
- Chapter 2: Q209, Q372, Q265, Q362, Q376 (letters B, C, A, D, A).
- Chapter 3: Q14, Q194, Q291.
- Chapter 4: own questions that combine chapters 1 to 3.
- Chapter 5, by block: probes and lifecycle Q12, Q85, Q211, Q222. Scaling Q106, Q146, Q198, Q203. Rollouts and disruptions Q20, Q224, Q239, Q324. Workloads and storage Q40, Q116, Q166, Q175, Q280. Teams and security Q97, Q113, Q171, Q207, Q240. Exposure Q70, Q143, Q180. Service mesh Q111, Q131, Q177, Q178, Q192, Q328.
- Chapter 6: Q258 (near duplicate of Q372, its OCR typos fixed), Q246 and Q277 (near duplicates of Q328), as spaced review.
- Other decks: HipLocal questions 43 to 50, 80 to 83, 167 to 169, 186, 187, 189 go to the cross-module deck. Apigee and API management 107, 236, 281, 294, 305, 307, 317, 336, 347, 375 go to module 09. 153, 155, 157, 225, 331 stay reserved for module 08. 261 is an OCR duplicate of 275.

## Running case: LigaBarrio

An amateur football league with several clubs. Three services in containers: the live score API (`marcador`), the login of club delegates (`auth`) and the web frontend (`frontend`). Traffic peaks on Sundays from 16:00 to 20:00, when matches are played, and is close to zero the rest of the week. Later each club gets its own namespace. Images live in Artifact Registry at `us-central1-docker.pkg.dev/PROJECT_ID/liga/`, the cluster runs in `us-central1`. The case slide is in `deck.json` (`inicio`), so chapters do not repeat it.

## Chapter 2 analogies and term ownership

One image per concept, used the same way everywhere:

- Kubernetes as a whole: the helmsman (the meaning of its Greek name).
- Reconciliation loop: the thermostat (the official analogy of kubernetes.io).
- Autopilot versus Standard: a club with its own full squad paid all month (Standard nodes) versus paying each player only for the minutes on the field (Autopilot Pod requests).
- Lab walkthrough: the match day checklist.
- Control plane endpoints and authorized networks: stadium gates with an accredited list.
- kubeconfig contexts: a key ring with one key per stadium, `use-context` picks the key.

Chapter 2 owns the definitions of: cluster, control plane, node, node pool, kubectl, kubeconfig, context, Autopilot, Standard, release channel, compute class, Spot Pod, authorized networks. It recalls Pod, Deployment and Service from modules 01 and 04 in one line each, and leaves labels, selectors, manifests and probes to chapters 3 and 5.

## Chapter 2 verified facts (GSP100)

Research for the writer brief of module 07, chapter 2. Facts only, no deck content. Researched on 2026-12-09 against the live official pages. Every quote has at most 25 words. Anything not confirmed in an official page is marked UNVERIFIED.

- Course source: `07_deploy-kubernetes-applications-on-google-cloud/02_lab_592457_deploy-an-application-to-google-kubernetes-e.md` (GSP100, "Manual Last Updated December 11, 2024"). Tasks: 1 set default zone, 2 create cluster, 3 get credentials, 4 deploy `hello-server` and expose it, 5 delete the cluster. Four checkpoints: create cluster, Deployment `hello-server`, Service, delete cluster.
- Neighbours in the course: chapter 1 is the "Introduction to Docker" lab, chapter 3 is "Orchestrating the Cloud with Kubernetes" (Pods, Services, Deployments in depth), chapter 4 is the challenge lab. Chapter 2 should introduce GKE and the core objects at beginner level and leave depth (labels, selectors, probes, rollouts) to chapter 3.
- Owner rule: teach only the current way per official docs. The lab commands go in one line of notes as the course version.
- Domain note: `cloud.google.com/kubernetes-engine/docs/...` now redirects (301) to `docs.cloud.google.com/kubernetes-engine/docs/...`. Cite the `docs.cloud.google.com` URLs below.

### 1. Origin facts

O1. First commit on June 6, 2014. "on June 6th, 2014, the first commit of Kubernetes was pushed to GitHub." https://kubernetes.io/blog/2024/06/06/10-years-of-kubernetes/

O2. Announced on June 10, 2014 by Eric Brewer at DockerCon. "the subsequent announcement of the project in a June 10th keynote by Google engineer Eric Brewer at DockerCon 2014" Same URL.

O3. Founding team. "That team included Joe Beda, Brendan Burns, Craig McLuckie, Ville Aikas, Tim Hockin, Dawn Chen, Brian Grant, and Daniel Smith." Same URL.

O4. Relation to Borg. Kubernetes drew on "everything we had learned about container management at Google through the design and deployment of Borg and its successor, Omega." Borg: "We built a cluster management system called Borg, which runs hundreds of thousands of jobs." Craig McLuckie, July 22, 2016. https://cloud.google.com/blog/products/containers-kubernetes/from-google-to-the-world-the-kubernetes-origin-story
- Same post, a fun detail: "In keeping with the Borg theme, we named it Project Seven of Nine." and "this is also why the Kubernetes logo has seven sides."

O5. Version 1.0 and CNCF. "culminating in a version 1.0 release on July 21st, 2015." and "Alongside 1.0, Google announced that Kubernetes would be donated to a newly formed branch of the Linux Foundation called the Cloud Native Computing Foundation (CNCF)." https://kubernetes.io/blog/2024/06/06/10-years-of-kubernetes/

O6. Name and definition. "The name Kubernetes originates from Greek, meaning helmsman or pilot." and "Google open sourced the Kubernetes project in 2014." and "Kubernetes combines over 15 years of Google's experience running production workloads at scale" https://kubernetes.io/docs/concepts/overview/
- Definition for the first slide: "Kubernetes is a portable, extensible, open source platform for managing containerized workloads and services that facilitate both declarative configuration and automation." Same URL.
- K8s: "K8s as an abbreviation results from counting the eight letters between the "K" and the "s"." Same URL.

O7. GKE launched as Google Container Engine. Release notes archive, https://docs.cloud.google.com/kubernetes-engine/docs/release-notes-archive
- November 4, 2014 (alpha): "Google Container Engine is a new service that creates and manages Kubernetes clusters for Google Cloud users." and "Container Engine is currently in Alpha state"
- June 22, 2015 (beta): "Google Container Engine is now in Beta." and "Kubernetes master VMs are no longer created for new clusters. They are now run as a hosted service."
- August 26, 2015 (GA): "Google Container Engine is out of beta." The blog post of the same day is titled "Google Container Engine is Generally Available": https://cloudplatform.googleblog.com/2015/08/Google-Container-Engine-is-Generally-Available.html

O8. Renamed on November 13, 2017. "With that, we're taking this opportunity to rename Container Engine to Kubernetes Engine." William Denniss. https://cloud.google.com/blog/products/gcp/introducing-certified-kubernetes-and-google-kubernetes-engine

O9. Autopilot launched on February 24, 2021 (Drew Bradstock). "With Autopilot, you pay only for the pods you use and you're billed per second for vCPU, memory and disk resource requests." https://cloud.google.com/blog/products/containers-kubernetes/introducing-gke-autopilot (the post calls it "revolutionary": do not repeat that word).

Real cases (Google Cloud customer pages only). They are self-reported figures, say so in notes.

C1. Ticketbox (Vietnam, ticketing, fits LigaBarrio's peaks). "80,000 RPS peak traffic sustained using Google Kubernetes Engine (GKE)" and "30,000 tickets processed in the first five minutes of a major on-sale" and "40% infrastructure cost reduction achieved across Compute Engine and GKE". Architecture: "replaced the monolith with agile Go microservices running on Google Kubernetes Engine (GKE)". https://cloud.google.com/customers/ticketbox

C2. Signify, Philips Hue (IoT). "the Philips Hue Platform has scaled its infrastructure to support a 1,150% increase in transactions and commands over the past decade" and "Philips Hue was an early adopter of Kubernetes, experimenting with it just one year after its open source release in 2014." https://cloud.google.com/customers/signify-data (UNVERIFIED by me: "seven GKE clusters" and "3.5 billion transactions daily", seen only in a search summary).

C3. kloeckner.i (Germany, steel distribution). "Deploys up to eight times a day, up from two-three times a week" and "We tried hosting Kubernetes clusters ourselves for a couple of days and nobody wanted to do that." https://cloud.google.com/customers/kloeckner-i

### 2. Core concepts at beginner level

K1. Cluster. "A GKE cluster consists of a control plane and worker machines called nodes." https://docs.cloud.google.com/kubernetes-engine/docs/concepts/cluster-architecture

K2. Control plane, managed by GKE in both modes. "GKE manages the control plane lifecycle from cluster creation to deletion." and "The control plane is the unified endpoint for your cluster." Diagram caption on the same page: "Control plane: managed by GKE. Runs the Kubernetes API server, workload controllers, Kubernetes scheduler, and cluster state storage." Same URL.

K3. Nodes. "The individual machines are Compute Engine virtual machines (VMs) that GKE creates." Caption: "Nodes: managed by GKE in Autopilot mode, and managed by customers in Standard mode. All of your Pods run in nodes." Same URL. Autopilot has "No direct connection to the underlying VMs", Standard can "Connect to underlying VMs using SSH." Same URL.

K4. Node pools. "A node pool is a group of nodes within a cluster that all have the same configuration." Default pool: "By default, this first node pool (known as the default node pool or default-pool) consists of three nodes". Autopilot: "you don't need to configure node pools: GKE manages the nodes for you." https://docs.cloud.google.com/kubernetes-engine/docs/concepts/node-pools

K5. Pod. "Pods are the smallest deployable units of computing that you can create and manage in Kubernetes." A Pod "is a group of one or more containers, with shared storage and network resources". "Usually you don't need to create Pods directly, even singleton Pods." https://kubernetes.io/docs/concepts/workloads/pods/

K6. Deployment and ReplicaSet. "A Deployment manages a set of Pods to run an application workload, usually one that doesn't maintain state." "You describe a desired state in a Deployment, and the Deployment Controller changes the actual state to the desired state at a controlled rate." https://kubernetes.io/docs/concepts/workloads/controllers/deployment/
- ReplicaSet: "A ReplicaSet's purpose is to maintain a stable set of replica Pods running at any given time." It acts "by creating and deleting Pods as needed to reach the desired number." "a ReplicaSet replaces Pods that are deleted or terminated for any reason". Extra matching bare Pods "will be acquired by the ReplicaSet, and then immediately terminated as the ReplicaSet would be over its desired count." https://kubernetes.io/docs/concepts/workloads/controllers/replicaset/

K7. Service. "In Kubernetes, a Service is a method for exposing a network application that is running as one or more Pods in your cluster." Default type is ClusterIP ("with the default ClusterIP service type"). "By default and for convenience, the targetPort is set to the same value as the port field." https://kubernetes.io/docs/concepts/services-networking/service/
- In GKE: "External LoadBalancer Services are implemented by using regional external passthrough Network Load Balancers." https://docs.cloud.google.com/kubernetes-engine/docs/concepts/service-load-balancer

K8. kubectl. "Kubernetes provides a command line tool for communicating with a Kubernetes cluster's control plane, using the Kubernetes API." https://kubernetes.io/docs/reference/kubectl/

K9. kubeconfig. "A file that is used to configure access to clusters is called a kubeconfig file." "By default, kubectl looks for a file named config in the $HOME/.kube directory." Context: "Each context has three parameters: cluster, namespace, and user." https://kubernetes.io/docs/concepts/configuration/organize-cluster-access-kubeconfig/

K10. Controllers and reconciliation (for the `bucle_reconciliacion` slide). https://kubernetes.io/docs/concepts/architecture/controller/
- Official analogy, the thermostat: "When you set the temperature, that's telling the thermostat about your desired state." "The actual room temperature is the current state." "The thermostat acts to bring the current state closer to the desired state, by turning equipment on or off."
- "In Kubernetes, controllers are control loops that watch the state of your cluster, then make or request changes where needed."
- "Each controller tries to move the current cluster state closer to the desired state."
- "The Job controller does not run any Pods or containers itself." "Instead, the Job controller tells the API server to create or remove Pods."
- "Your cluster could be changing at any point as work happens and control loops automatically fix failures."
- Wording note: the page says "current state", the Deployment page says "actual state". Both are official. The slide type uses "Estado real".

K11. Imperative versus declarative. "When using imperative commands, a user operates directly on live objects in a cluster." Trade-off: "Commands do not provide an audit trail associated with changes." The techniques table recommends imperative commands for development projects and object configuration for production projects. Declarative example: `kubectl diff -f configs/` then `kubectl apply -f configs/`. https://kubernetes.io/docs/concepts/overview/working-with-objects/object-management/ (The lab uses imperative `kubectl create deployment` and `kubectl expose`. Say it once and point to chapter 3 for YAML.)

K12. Namespaces (LigaBarrio, one per club, "más allá"). "In Kubernetes, namespaces provide a mechanism for isolating groups of resources within a single cluster." "Namespaces are intended for use in environments with many users spread across multiple teams, or projects." Initial namespaces: `default`, `kube-node-lease`, `kube-public`, `kube-system`. https://kubernetes.io/docs/concepts/overview/working-with-objects/namespaces/

### 3. Autopilot versus Standard

A1. Recommendation. The page labels the mode "Autopilot (recommended)" and says "Use Autopilot for most workloads." https://docs.cloud.google.com/kubernetes-engine/docs/concepts/choose-cluster-mode
- Autopilot: "GKE manages the cluster infrastructure, including nodes and scaling." Standard: "You control the cluster infrastructure and can change most settings." Same URL.

A2. Feature comparison. Autopilot nodes: "GKE manages the nodes, including node configuration, autoscaling, and security constraints." Standard: "You create and manage nodes in node pools." Availability: Autopilot "Regional", Standard "Regional or zonal". Versions: both "Default : Regular release channel". Autopilot node upgrades pre-configured: node auto-repair, node auto-upgrade, surge upgrades. https://docs.cloud.google.com/kubernetes-engine/docs/resources/autopilot-standard-feature-comparison

A3. Autopilot cannot be zonal. "GKE Autopilot clusters are always regional." https://docs.cloud.google.com/kubernetes-engine/docs/concepts/regional-clusters and "New Autopilot clusters are regional clusters that have a publicly accessible IP address." https://docs.cloud.google.com/kubernetes-engine/docs/concepts/autopilot-overview
- Trap: the `gcloud container clusters create-auto` synopsis still lists `--zone` because the location flag group is shared. Do not read that as zonal Autopilot.
- Regional value: "In regional clusters, including Autopilot clusters, the control plane is replicated across multiple zones of a region." and "you can access your control plane even during upgrades." regional-clusters URL. Production advice: "Use regional clusters to run your production workloads as they offer higher availability than zonal clusters." https://docs.cloud.google.com/kubernetes-engine/docs/how-to/creating-a-zonal-cluster

A4. Pricing. https://cloud.google.com/kubernetes-engine/pricing (the page is too large for WebFetch, read with curl)
- Fee: "A flat cluster management fee of $0.10 per cluster per hour (charged in 1 second increments) applies to all GKE clusters" (continues "irrespective of the mode of operation, cluster size, or topology").
- Free tier: "The GKE free tier provides $74.40 in monthly credits per billing account, which is equivalent to one free Autopilot or zonal Standard cluster per month." and "Free tier credits are only applied to zonal and Autopilot clusters". Not for regional Standard clusters. "Unused free tier credits are not rolled over."
- Autopilot general-purpose Pods (default platform, Balanced, Scale-Out) use the Pod-based model: "you are charged in one-second increments for the CPU, memory, and ephemeral storage resources that your running Pods request". "With the Pod-based billing model, the underlying node size or quantity doesn't matter for billing." "Pods that are waiting to be scheduled or have successfully terminated are not billed."
- Autopilot Pods that select specific hardware (accelerators, machine series): "These workloads use a node-based billing model, in which you're charged based on Compute Engine pricing plus an Autopilot management premium."
- Standard: "you're billed for the nodes' underlying Compute Engine instances according to Compute Engine's pricing, until the nodes are deleted."
- SLA: "99.95% for the control plane of Autopilot clusters and regional Standard clusters. 99.5% for the control plane of zonal Standard clusters."
- Extended channel: extra fee in the extended support period, "Priced at $0.50 per cluster per hour", total $0.60 with the base fee.
- Per-vCPU-hour list prices in the first column of the static page (region of that column UNVERIFIED, likely us-central1): general-purpose $0.0445, Balanced $0.0645, Spot general-purpose $0.0133. Use only to show "Balanced costs more, Spot costs less", never as exact prices on a slide.

A5. Beyond the course: Autopilot workloads inside Standard clusters. "This document shows you how to use ComputeClasses to deploy an Autopilot workload in a Standard cluster." Requires "1.34.1-gke.1829001 or later." https://docs.cloud.google.com/kubernetes-engine/docs/how-to/autopilot-classes-standard-clusters

### 4. Release channels and notifications

R1. Channels: Rapid, Regular (default), Stable, Extended. https://docs.cloud.google.com/kubernetes-engine/docs/concepts/release-channels
- Rapid: "Get the latest Kubernetes release as early as possible." Regular: "Offers a balance of feature availability and release stability, and is what we recommend for most users." Stable: "Prioritize stability over new features." Extended: "Use this channel to get long-term support".
- "No channel (deprecated)": "This configuration option is deprecated and will be removed on June 14, 2027." Same URL.
- "Autopilot clusters can only be enrolled in a release channel." Same URL.
- "By default, GKE enrolls new Autopilot clusters in the Regular release channel" and "Unless you require a specific GKE version, we recommend that you keep the default release channel setting." https://docs.cloud.google.com/kubernetes-engine/docs/how-to/creating-an-autopilot-cluster
- gcloud: "if no release channel and no version is specified, the cluster is enrolled in the REGULAR channel" https://docs.cloud.google.com/sdk/gcloud/reference/container/clusters/create

R2. Cluster notifications to Pub/Sub. "GKE also publishes notifications about those events as messages to Pub/Sub topics that you configure." Types: `SecurityBulletinEvent`, `UpgradeAvailableEvent`, `UpgradeEvent`, `UpgradeInfoEvent`. Filtered-out types are never sent to Pub/Sub. https://docs.cloud.google.com/kubernetes-engine/docs/concepts/cluster-notifications
- Command, from https://docs.cloud.google.com/kubernetes-engine/docs/how-to/cluster-notifications:
  ```
  gcloud container clusters update CLUSTER_NAME \
      --location=CONTROL_PLANE_LOCATION \
      --notification-config=pubsub=ENABLED,pubsub-topic=projects/TOPIC_PROJECT_ID/topics/TOPIC_NAME,filter=NOTIFICATION_TYPE
  ```
  Filter example: `filter="UpgradeEvent|SecurityBulletinEvent"`.
- Conflict to keep off the slides: the how-to says "You can create a topic in your cluster's project, or a different project in your organization." The gcloud reference still says "The project of the Pub/Sub topic must be the same one as the cluster." Prefer the how-to, or avoid the detail.

R3. Release notes alternatives (distractors of Q265). The GKE release notes page says: "browse and filter all release notes in the Google Cloud console, or programmatically access release notes in BigQuery" and "add the URL of this page to your feed reader". https://docs.cloud.google.com/kubernetes-engine/docs/release-notes. These are product-wide, not per-cluster events.

### 5. Control plane access

N1. Two endpoint kinds. "The control plane has two kinds of endpoints for cluster access:" DNS-based endpoint and IP-based endpoints. Best practice: "Use only the DNS-based endpoint to access your control plane for simplified configuration and a flexible and policy-based layer of security." https://docs.cloud.google.com/kubernetes-engine/docs/concepts/network-isolation

N2. DNS-based endpoint. "The DNS-based endpoint gives a unique and immutable DNS or fully qualified domain name (FQDN) for each cluster control plane." "To access the control plane endpoint, you need to configure IAM roles and policies, and authentication tokens." Same URL. `get-credentials --dns-endpoint` writes an entry for it. https://docs.cloud.google.com/kubernetes-engine/docs/how-to/cluster-access-for-kubectl

N3. IP-based endpoints (the old "public" and "private" endpoint). Both: "the control plane's external endpoint is accessible from an external IP address, and the internal endpoint is accessible from your cluster's VPC network." Internal only: "clients on the internet cannot connect to the cluster". network-isolation URL. Renamed idea: the docs no longer say "private cluster", they say network isolation and "Enable private nodes".

N4. Authorized networks. "Authorized networks provide an IP-based firewall that controls access to the GKE control plane." network-isolation URL. Flags, from "Customize your network isolation in GKE", https://docs.cloud.google.com/kubernetes-engine/docs/how-to/private-clusters:
- `--enable-master-authorized-networks`: "Specifies that access to the external endpoint is restricted to IP address ranges that you authorize."
- `--master-authorized-networks`: "Lists the CIDR values for the authorized networks."
- `--enable-private-endpoint`: "Specifies that access to the external endpoint is disabled."
- `--no-enable-google-cloud-access`: "Denies access to the control plane from Google Cloud external IP addresses."
- The flag names still say "master" although the docs say "control plane".

N5. Client IP not authorized means a timeout. https://docs.cloud.google.com/kubernetes-engine/docs/troubleshooting/kubectl
- Errors: `Unable to connect to the server: dial tcp IP_ADDRESS: connect: connection timed out` and `... i/o timeout`. "These errors indicate that kubectl is unable to communicate with the cluster control plane."
- Fix: "ensure that its list of existing authorized networks includes the outgoing IP of the machine that you are attempting to connect from."
- Authentication problems are a different error on the same page: "Error: 401 (Unauthorized)".
- UNVERIFIED: the docs do not say "packets are silently dropped". Teach "timeout, no HTTP error", not the mechanism.

N6. Cloud Shell. From https://docs.cloud.google.com/kubernetes-engine/docs/how-to/legacy/network-isolation (legacy page, still live): "If you have enabled a private endpoint, you can't access your GKE control plane with Cloud Shell." and "you must add the external IP address of your Cloud Shell to the cluster's list of authorized networks." Find it with `dig +short myip.opendns.com @resolver1.opendns.com`, then `gcloud container clusters update CLUSTER_NAME --enable-master-authorized-networks --master-authorized-networks EXISTING_AUTH_NETS,SHELL_IP/32` (flag pair confirmed, full line UNVERIFIED as quoted, read it on the page before a `terminal_paso`). UNVERIFIED by me: "the Cloud Shell IP can change after inactivity" (seen only in a search summary of a Cloud Service Mesh tutorial).

N7. VPC firewall scope (for Q209 option D). "VPC firewall rules let you allow or deny connections to or from virtual machine (VM) instances in your VPC network." https://docs.cloud.google.com/firewall/docs/firewalls

### 6. Current commands (quickstart and reference)

Quickstart, https://docs.cloud.google.com/kubernetes-engine/docs/deploy-app-cluster. Prerequisites: "Enable the Artifact Registry and Google Kubernetes Engine APIs", role `roles/container.admin`, and "Cloud Shell comes preinstalled with the Google Cloud CLI and kubectl command-line tool."

```
gcloud config set project PROJECT_ID

gcloud container clusters create-auto hello-cluster \
    --location=us-east4

gcloud container clusters get-credentials hello-cluster \
    --location us-east4

kubectl create deployment hello-server \
    --image=us-docker.pkg.dev/google-samples/containers/gke/hello-app:1.0

kubectl expose deployment hello-server \
    --type LoadBalancer \
    --port 80 \
    --target-port 8080

kubectl get pods
kubectl get service hello-server

kubectl delete service hello-server
gcloud container clusters delete hello-cluster \
    --location us-east4
```

- Ports: "The --port flag initializes public port 80 to the internet and the --target-port flag routes the traffic to port 8080 of the application." Then open `http://EXTERNAL_IP` (port 80, no `:8080`).
- Outputs in the docs: "You should see one hello-server Pod running on your cluster." and "If the application's external IP is <pending>, run kubectl get again." "It might take several minutes to finish creating the cluster." No full table output is documented, so show commands alone or use the lab's trimmed output only where it is still true.
- `--location`: "Prefer using this flag over the --region or --zone flags." It "Overrides the default compute/region or compute/zone value for this command invocation." Both `create` and `create-auto` references: https://docs.cloud.google.com/sdk/gcloud/reference/container/clusters/create-auto and https://docs.cloud.google.com/sdk/gcloud/reference/container/clusters/create
- Autopilot, generic form: `gcloud container clusters create-auto CLUSTER_NAME --location=LOCATION --project=PROJECT_ID`, where LOCATION is "the region for your cluster". https://docs.cloud.google.com/kubernetes-engine/docs/how-to/creating-an-autopilot-cluster
- Standard, zonal example: `gcloud container clusters create example-cluster --location us-east4-a --node-locations us-east4-a,us-east4-b,us-east4-c` https://docs.cloud.google.com/kubernetes-engine/docs/how-to/creating-a-zonal-cluster. Defaults: `--machine-type` "Defaults to e2-medium." `--num-nodes` default 3, "The number of nodes to be created in each of the cluster's zones." (create reference).
- Delete: "we recommend that you delete the Services before deleting your cluster." and "GKE retains persistent disk volumes during cluster deletion." https://docs.cloud.google.com/kubernetes-engine/docs/how-to/deleting-a-cluster
- create-auto already writes kubeconfig: "an entry is automatically added to the kubeconfig file in your environment, and the current context changes to that cluster." Documented output: `Fetching cluster endpoint and auth data.` / `kubeconfig entry generated for my-cluster`. Console-created clusters, or clusters created from another computer, do not update your kubeconfig, so you run get-credentials. https://docs.cloud.google.com/kubernetes-engine/docs/how-to/cluster-access-for-kubectl
- gke-gcloud-auth-plugin, same page: "kubectl and other Kubernetes clients require an authentication plugin, gke-gcloud-auth-plugin". Check with `gke-gcloud-auth-plugin --version`, install with `gcloud components install gke-gcloud-auth-plugin` or `apt-get install google-cloud-cli-gke-gcloud-auth-plugin`. Required since Kubernetes 1.26: "Before Kubernetes version 1.26 is released, gcloud CLI will start to require that the gke-gcloud-auth-plugin binary is installed." Missing plugin error: `executable gke-gcloud-auth-plugin not found` (troubleshooting/kubectl). UNVERIFIED: that Cloud Shell ships the plugin preinstalled (the lab works there, but no doc sentence found).

### 7. kubeconfig contexts and several clusters

KC1. get-credentials writes the entry and switches: "Running gcloud container clusters get-credentials also changes the current context for kubectl to that cluster." Default file `$HOME/.kube/config`. "The kubectl configuration is required if you run multiple clusters in Google Cloud." One command against another cluster: "You can run individual kubectl commands against a specific cluster by using --cluster=CLUSTER_NAME." https://docs.cloud.google.com/kubernetes-engine/docs/how-to/cluster-access-for-kubectl

KC2. Context commands, from https://kubernetes.io/docs/reference/kubectl/quick-reference/:
```
kubectl config get-contexts                          # display list of contexts
kubectl config current-context                       # display the current-context
kubectl config use-context my-cluster-name           # set the default context to my-cluster-name
kubectl config set-context --current --namespace=ggckad-s2
```
and `KUBECONFIG=~/.kube/config:~/.kube/kubconfig2` to merge files (the "kubconfig2" typo is in the original).

KC3. GKE context names follow `gke_PROJECT_ID_LOCATION_CLUSTER`, shown by the rename example `kubectl config rename-context gke_PROJECT_ID_us-west1-a_gke-west-1 gke-west-1`, "This makes it easier to switch between clusters when deploying resources across several clusters." Then `kubectl config use-context gke-west-1`. https://docs.cloud.google.com/kubernetes-engine/docs/how-to/prepare-environment-multi-cluster-gateways (no page states the format as a rule, so present it as "looks like").

KC4. Recommended practice for several clusters: install the gcloud CLI where the developer works, run get-credentials once per cluster (one context each), then switch with get-credentials again or `kubectl config use-context`. No credentials are copied by hand or shared by email. This is the answer of Q258 and Q372.

### 8. Compute classes, Arm, Spot Pods, default requests

CC1. Built-in Autopilot ComputeClasses. https://docs.cloud.google.com/kubernetes-engine/docs/concepts/about-built-in-compute-classes
- `autopilot`: "Create on-demand x86 nodes that use the Autopilot container-optimized compute platform." "This ComputeClass is the default for Autopilot clusters in any GKE version".
- `autopilot-spot`: "Create Spot VMs that use the Autopilot container-optimized compute platform."
- `autopilot-arm`: "Create on-demand Arm nodes that use the Autopilot container-optimized compute platform." "Using the autopilot-arm ComputeClass is recommended for general-purpose Arm workloads." Needs GKE 1.35.3-gke.1389000 or later.
- `autopilot-arm-spot`: "recommended for fault-tolerant or batch Arm workloads to optimize costs." Needs 1.36.0-gke.3302001 or later.

CC2. Balanced and Scale-Out (not called legacy). Balanced "provides higher maximum CPU and memory capacity than the container-optimized compute platform." Scale-Out "disables simultaneous multi-threading (SMT) and is optimized for scaling out." Scale-Out: "Available architecture : arm64 or amd64", "Machine series : T2A (Arm) or T2D (x86)". Default platform: "This platform is ideal for general-purpose workloads such as web servers and medium-intensity batch jobs." https://docs.cloud.google.com/kubernetes-engine/docs/concepts/balanced-scale-out-autopilot. Selector: `cloud.google.com/compute-class: COMPUTE_CLASS` in `nodeSelector`. https://docs.cloud.google.com/kubernetes-engine/docs/concepts/autopilot-compute-classes

CC3. Arm in Autopilot. https://docs.cloud.google.com/kubernetes-engine/docs/how-to/autopilot-arm-workloads
- Simplest: only `kubernetes.io/arch: arm64` in `nodeSelector` ("this selects the general-purpose Arm platform"). Or `cloud.google.com/compute-class: autopilot-arm`. Also: "Or, you can use the Scale-Out label with the arm64 label to request T2A." Arm series: "C4A, N4A, or T2A".
- What Autopilot does on deploy: "Automatically provisions Arm nodes to run your Pods." "Automatically taints the new nodes to prevent non-Arm Pods from being scheduled on those nodes." "Automatically adds a toleration to your Arm Pods to allow scheduling on the new nodes."
- A `Performance` compute class also exists: it requests "a dedicated node for each Pod". Pasada 2 at most.
- "Ensure that you have a Pod with a container image that's built for Arm architecture." "Build and use multi-arch images as part of your pipeline."
- Minimal YAML for a `codigo_paso` (docs example is a Deployment `nginx-arm`, 3 replicas, 2000m CPU, 2Gi):
  ```
  spec:
    nodeSelector:
      kubernetes.io/arch: arm64
  ```

CC4. Spot Pods in Autopilot. https://docs.cloud.google.com/kubernetes-engine/docs/how-to/autopilot-spot-pods
- "In GKE Autopilot clusters, Spot Pods are Pods that run on nodes backed by Compute Engine Spot VMs."
- "Spot Pods are priced lower than standard Autopilot Pods, but can be evicted by GKE whenever compute resources are required to run standard Pods."
- "Spot Pods are ideal for running stateless, batch, or fault-tolerant workloads". "Do not use Spot Pods to run critical workloads". "Spot Pods are excluded from the Autopilot Service Level Agreement."
- Request: `nodeSelector` with `cloud.google.com/gke-spot: "true"` (node affinity also works). Grace period: "The maximum grace period given to Spot Pods during preemption is 15 seconds." Tolerations: "Your deployments that do use Spot Pods are automatically updated with a corresponding toleration."
- Price: "Spot prices are dynamic and can change up to once every 30 days, but always provide discounts of 60-91% off of the corresponding regular price" (pricing page).

CC5. Default requests when a Pod has none. "If you don't specify resource requests for some containers in a Pod, Autopilot applies default values." General-purpose (`autopilot`, `autopilot-arm`), Balanced and Scale-Out: 0.5 vCPU and 2 GiB memory, ephemeral storage 1 GiB. DaemonSet containers: 50 mCPU, 100 MiB memory, 100 MiB ephemeral storage. Without bursting support, "Autopilot rounds up your CPU requests to the nearest 0.25 vCPU." UNVERIFIED: the exact minimum CPU and memory per Pod (a WebFetch summary gave 50m and 52 MiB with bursting, I could not see the table text). https://docs.cloud.google.com/kubernetes-engine/docs/concepts/autopilot-resource-requests. Pricing page: "Autopilot sets a default value if no resource request was defined in the Pod".

### 9. Errata for GSP100 (course says, current fact, URL)

| # | Course says | Current fact | URL |
|---|---|---|---|
| E1 | Task 1 sets `gcloud config set compute/region` and `compute/zone` | The quickstart passes `--location` on each command. "Prefer using this flag over the --region or --zone flags." The config properties still work as defaults | gcloud create-auto reference |
| E2 | Task 2 `gcloud container clusters create --machine-type=e2-medium --zone=ZONE lab-cluster` (zonal Standard, 3 nodes) | Quickstart: `gcloud container clusters create-auto hello-cluster --location=us-east4` (Autopilot, always regional). "Use Autopilot for most workloads." e2-medium and 3 nodes per zone are still the Standard defaults | deploy-app-cluster, choose-cluster-mode, create reference |
| E3 | "at least one cluster master machine" | Control plane "managed by GKE". Master VMs stopped being created on June 22, 2015, "They are now run as a hosted service." | cluster-architecture, release-notes-archive |
| E4 | Expected output `MASTER_VERSION: 1.22.8-gke.202` | Old version. The release notes of December 8, 2026 mention GKE 1.37.2-gke.1325000. Do not show the 1.22 output | release-notes |
| E5 | Task 3 `get-credentials lab-cluster` with no location | Add `--location`. With gcloud, create-auto already writes the kubeconfig entry. Clients need gke-gcloud-auth-plugin | cluster-access-for-kubectl |
| E6 | Expected output "kubeconfig entry generated for my-cluster" | The lab cluster is `lab-cluster`, so the output text is a copy error. Show the documented output with the right name or none | lab text, cluster-access-for-kubectl |
| E7 | `--image=gcr.io/google-samples/hello-app:1.0`, pulled "from a Container Registry bucket" | "Container Registry is shut down as of March 18, 2025." Current image: `us-docker.pkg.dev/google-samples/containers/gke/hello-app:1.0` (Artifact Registry). Google-owned gcr.io images are now served from Artifact Registry gcr.io repositories, so the old path may still pull | deploy-app-cluster, https://docs.cloud.google.com/container-registry/docs/deprecations/container-registry-deprecation |
| E8 | "If you don't specify a version, GKE uses the latest version." | "If you don't specify a tag, Kubernetes assumes you mean the tag latest." and "You should avoid using the :latest tag when deploying containers in production" | https://kubernetes.io/docs/concepts/containers/images/ |
| E9 | `kubectl expose ... --port 8080`, browse `http://[EXTERNAL-IP]:8080` | `--port 80 --target-port 8080`, browse `http://EXTERNAL_IP` | deploy-app-cluster |
| E10 | `type="LoadBalancer"` "creates a Compute Engine load balancer" | Still said by the quickstart, more precisely "regional external passthrough Network Load Balancers" | service-load-balancer |
| E11 | Output `hello-server loadBalancer ...` and `kubernetes ClusterIP 10.39.240.1 433/TCP` | Type is spelled `LoadBalancer`. `433/TCP` looks like a typo for 443 (UNVERIFIED, no doc quote found). Do not reuse this output | lab text |
| E12 | Task 5 `gcloud container clusters delete lab-cluster` only | Delete the Service first, then the cluster with `--location`. "we recommend that you delete the Services before deleting your cluster." | deleting-a-cluster, deploy-app-cluster |
| E13 | "Google's 10+ years of experience" | kubernetes.io now says "over 15 years of Google's experience" | https://kubernetes.io/docs/concepts/overview/ |
| E14 | Cluster name rule "cannot be longer than 40 characters" | UNVERIFIED, no current doc sentence found. Leave it out | lab text |

Renamed or deprecated, one line each for a names translator slide: Google Container Engine to Google Kubernetes Engine (2017). Cluster master to control plane. Container Registry `gcr.io` to Artifact Registry `pkg.dev` (shut down 2025). `--zone` and `--region` to `--location` (preferred). "Private cluster" to network isolation with DNS-based or IP-based endpoints and private nodes. "Master authorized networks" to authorized networks (flags keep "master"). "No channel" deprecated, removed on June 14, 2027. gke-gcloud-auth-plugin required since Kubernetes 1.26.

### 10. Bank questions

#### Q209 (bank B, verified B, agree)

Stem: kubectl from Cloud Shell to a cluster with a public endpoint, commands time out with no error. Image file: `content/question-bank/imagenes/5b2977f8b12e60559402.png` (source `img_image6.png`, index `content/question-bank/para_ia/imagenes.json`). I opened it. It shows two lines of monospace text:
```
gcloud container clusters get-credentials <cluster-name> \
  --zone <zone> --project <project-name> \
```
It ends with a stray `\` on the last line (forbidden by the deck rules, fix it if shown) and uses `--zone` (today prefer `--location`).
- A (no privileges): wrong. Missing permissions return an HTTP auth error such as "Error: 401 (Unauthorized)", listed apart from timeouts in troubleshooting/kubectl.
- B (Cloud Shell IP not in authorized networks): right. The fix is to include "the outgoing IP of the machine that you are attempting to connect from." (N5, N6)
- C (Cloud Shell not in the same VPC): wrong. "the control plane's external endpoint is accessible from an external IP address" (N3). Only the internal endpoint needs the VPC.
- D (VPC firewall blocks the endpoint): wrong. "VPC firewall rules let you allow or deny connections to or from virtual machine (VM) instances in your VPC network." (N7). The filter in front of the control plane is authorized networks, "an IP-based firewall" (N4).
- Teach first: Cloud Shell, kubectl, get-credentials, control plane endpoint (external and internal), authorized networks, CIDR, VPC, firewall rule, timeout versus HTTP error.

#### Q258 and Q372 (bank C, verified C, agree)

- Answer: install the gcloud CLI on the workstation and use `gcloud container clusters get-credentials` (KC1, KC4). Quote: "Running gcloud container clusters get-credentials also changes the current context for kubectl to that cluster."
- A (Cloud Shell): wrong, it moves developers away from their own workstation and tools, which both stems require.
- Hand-built config file shared with developers (Q258 B, Q372 D): wrong, manual and it spreads credentials. get-credentials writes the user's own credentials ("Your credentials as shown in gcloud auth list").
- Three terminals with `kubectl config` (Q258 D, Q372 B): wrong, manual setup with no benefit, one kubeconfig already holds several contexts (KC2).
- How they differ. Q258 stresses "without losing access to their preferred development tools" and has OCR damage ("kubect1 contig", "get-credential" without the final s in A). Q372 says "on the same workstation", asks for "individual access ... securely", and its file option adds "Email the file", which makes the security flaw explicit. The B and D letters swap between them. Use only one of them in this chapter (REGLA 8 forbids duplicates in a chapter). Prefer Q372, it has no OCR typos. Fix the typos of Q258 if it is ever used.
- Teach first: kubeconfig, context, `kubectl config use-context`, get-credentials, gcloud CLI on a workstation versus Cloud Shell.

#### Q265 (bank A, verified A, agree)

- A (cluster notifications to a Pub/Sub topic): right. "GKE also publishes notifications about those events as messages to Pub/Sub topics that you configure." Types include `UpgradeAvailableEvent` and `SecurityBulletinEvent` (R2).
- B (scheduled query on the BigQuery release notes dataset): wrong, release notes are product-wide, not events of your clusters, and a scheduled query is polling (R3).
- C (query the GKE API for versions): wrong, it only lists versions, no security bulletins, and it is polling.
- D (RSS of release notes): wrong, product-wide text in a feed reader, not per-cluster events (R3).
- Teach first: release channel, upgrade, security bulletin, Pub/Sub topic and subscription, cluster notifications. Module 02 slides about Pub/Sub can be recalled.

#### Q362 (bank D, verified D, agree with a note)

- D (Scale-Out compute class plus arm64): right, still valid. "you can use the Scale-Out label with the arm64 label to request T2A." (CC3). Note for the explanation: today the simplest request is only `kubernetes.io/arch: arm64` or `cloud.google.com/compute-class: autopilot-arm`, which "is recommended for general-purpose Arm workloads." Neither is among the options, so D stays correct.
- A (tolerations): wrong, "Tolerations allow scheduling but don't guarantee scheduling" https://kubernetes.io/docs/concepts/scheduling-eviction/taint-and-toleration/. A toleration never pulls a Pod to Arm nodes, and Autopilot already "Automatically adds a toleration to your Arm Pods" (CC3).
- B (taints on node pools): wrong, in Autopilot "you don't need to configure node pools: GKE manages the nodes for you." (K4). Taints "allow a node to repel a set of pods", they do not create Arm nodes.
- C (new Standard cluster with an Arm node pool): works technically but adds a cluster and node pools to operate, against "minimize cluster operations".
- Teach first: Autopilot, node, node pool, compute class, Scale-Out, Arm and arm64, `nodeSelector`, multi-arch image. Taint and toleration need one line each before the quiz (or a glossary entry).

#### Q376 (bank A, verified A, agree)

- A (Spot Pods with `cloud.google.com/gke-spot=true`): right. Stateless, fault-tolerant and cost-driven matches "ideal for running stateless, batch, or fault-tolerant workloads" and Spot discounts of 60 to 91 percent (CC4). In YAML it is a `nodeSelector` entry `cloud.google.com/gke-spot: "true"`, the option calls it a label.
- B (Balanced compute class): wrong, Balanced gives "higher maximum CPU and memory capacity" and its list price per vCPU is higher than the default platform (A4), so it costs more.
- C (set maximum CPU to 5 vCPU): wrong, Autopilot bills Pod requests, a cap does not reduce the bill and nothing needs 5 vCPU. With no requests, Autopilot already applies 0.5 vCPU and 2 GiB (CC5).
- D (Cloud Trace and Cloud Monitoring, 30 days of memory, then set requests): wrong for "as quickly as possible", it takes 30 days, and Cloud Trace measures latency, not memory. Right-sizing is good practice later.
- Teach first: resource request, Pod-based billing, default requests, Spot VM and Spot Pod, eviction, compute class Balanced, stateless and fault-tolerant.

### 11. Candidate images (do not download yet)

Google Cloud docs pages: "Except as otherwise noted, the content of this page is licensed under the Creative Commons Attribution 4.0 License" (page footer). kubernetes.io: "Documentation Distributed under CC BY 4.0", author "The Kubernetes Authors".

1. GKE architecture diagram. https://docs.cloud.google.com/static/kubernetes-engine/images/gke-architecture.svg on https://docs.cloud.google.com/kubernetes-engine/docs/concepts/cluster-architecture. CC BY 4.0, Google LLC. Shows the control plane managed by GKE, the nodes with Pods, and other Google Cloud services. Its caption also states who manages nodes in Autopilot versus Standard, so it serves both the anatomy slide and the modes slide.
2. Kubernetes components. https://kubernetes.io/images/docs/components-of-kubernetes.svg on https://kubernetes.io/docs/concepts/overview/components/. CC BY 4.0, The Kubernetes Authors. Control plane components and worker nodes. Caption "The components of a Kubernetes cluster".
3. Kubernetes cluster architecture. https://kubernetes.io/images/docs/kubernetes-cluster-architecture.svg on https://kubernetes.io/docs/concepts/architecture/. CC BY 4.0, The Kubernetes Authors. Alt: "The control plane (kube-apiserver, etcd, kube-controller-manager, kube-scheduler) and several nodes. Each node is running a kubelet and kube-proxy." Too detailed for Pasada 1, fits a Pasada 2 slide.
4. Release channel adoption cycle. https://docs.cloud.google.com/static/kubernetes-engine/images/release-channel-adoption-cycle.svg on the release-channels page. CC BY 4.0, Google LLC. Shows Rapid as early adopters, Regular as early majority, Stable as majority.
5. Eric Brewer (origin of the announcement). <https://commons.wikimedia.org/wiki/File:TNW_Con_EU15_-_Eric_Brewer_%28scientist%29-1.jpg>, CC BY-SA 4.0, Vera de Kok, TNW Conference, April 23, 2015. The photo is not from DockerCon 2014, the caption must say TNW 2015. Search results on Commons also return an ice hockey player with the same name, take only the "(scientist)" files.
6. Google data center, Council Bluffs, Iowa (Borg ran Google's own fleet). Already registered in the template as `assets/photos/collected/wikimedia-google-data-center-council-bluffs-iowa-49062863796.jpg`, CC BY 2.0, Chad Davis, 2017. Aerial view of the data center.

Alternates: a ship's wheel for "helmsman" (O6), https://commons.wikimedia.org/wiki/File:Ship_steering_wheel-1-samudrika_museum-andaman-India.jpg, CC BY-SA 4.0, Yercaud-elango. A 2017 Kubernetes talk photo, https://commons.wikimedia.org/wiki/File:Kubernetes_talk_at_Google_Cloud_Summit.jpg, CC0, Raysonho. No official Autopilot versus Standard diagram exists on the current autopilot-overview, choose-cluster-mode or feature comparison pages: draw it with native shapes (`antes_despues` with `etiqueta_actual` and `etiqueta_propuesta`, or `matriz_capas`). The Kubernetes logo is on Commons but is a logo, do not use it as decoration.

### 12. Overlap with modules 01 and 04 (recall, do not repeat)

Module 01, chapter 7 (`content/01-foundations/07-compute.json`, own deck `decks/01-foundations/01-07-compute.pptx`). Numbers as printed by `inspect_deck.py --deck 01-foundations --chapter 7 --index`, module-wide numbers in brackets.
- `c07-responsibility-matrix` #6 [#493]: who manages what from Compute Engine to GKE Standard, GKE Autopilot and Cloud Run.
- `c07-gke-basics` #27 [#514]: Kubernetes puts containers on nodes, GKE manages it. Control plane, nodes, Pods.
- `c07-gke-layers` #28 [#515]: four layers, Pods, Deployment, nodes and node pools, control plane managed by Google.
- `c07-pred-3` #29 [#516]: prediction, GKE without managing nodes or node pools means Autopilot.
- `c07-autopilot-standard` #31 [#518]: Autopilot manages nodes, hardening and accelerators, Standard leaves node pools to you.
- `c07-gke-regional-quota` #32 [#519]: regional cluster survives a zone outage, GKE uses Compute Engine CPU quota.
- `c07-gke-kubectl` #33 [#520]: `create-auto demo --region=us-central1`, `kubectl apply -f deployment.yaml`, `kubectl get pods`. Note: uses `--region`, current docs prefer `--location`.
- `c07-pred-4` #38 [#525], `c07-decision-table` #41, `c07-decision-billing` #42, `c07-decision-tree` #43, `c07-review-compute-2` #44 [#528 to #531]: choosing Compute Engine, GKE or Cloud Run, GKE Standard nodes billed while idle.

Module 04, chapter 2 (`content/04-containers/02-platforms/04-gke-intro.json` and `05-cos-and-comparison.json`, deck `04-containers.pptx`, deck numbers):
- `c02-gke-origin` #124: origin slide, Google created Kubernetes in 2014 and donated it to the CNCF. Error to flag to the owner: its case line "Google diseñó Kubernetes en 2014 para la CNCF" is wrong, the CNCF was created alongside 1.0 in July 2015 (O5). Chapter 2 must not repeat it.
- `c02-gke-architecture` #125: control plane, worker nodes with kubelet, ephemeral Pods (port cranes photo).
- `c02-k8s-layers-map` #126: nested boxes, container in Pod, Deployment, Service, nodes and control plane.
- `c02-k8s-deployment` #127: Deployment YAML with `replicas: 4` and ReplicaSet with selector (FotoLab case).
- `c02-k8s-network-storage` #128: Service gives a stable IP, ClusterIP, NodePort, LoadBalancer, Volume and PersistentVolume.
- `c02-gke-workflow` #129: Cloud Code, Cloud Build, Artifact Registry, Cloud Deploy, kubectl to GKE.
- `c02-predict-k8s-service` #130 and #131: a Pod dies and changes IP, the Service keeps connections working.
- `c02-platform-table` #134, `c02-duel-stateless-api` #135, `c02-duel-stateful-control` #136, `c02-platform-tree` #137: Cloud Run versus GKE versus Container-Optimized OS.
- `c02-review-cards` #142: review, Pod groups containers, Service gives a fixed IP.

What is new in chapter 2: who manages what in GKE precisely (K2, K3), the reconciliation loop (K10), Autopilot pricing and free tier (A4), always-regional Autopilot (A3), release channels and notifications (R1, R2), endpoints and authorized networks (N1 to N6), kubeconfig contexts (KC1 to KC4), compute classes, Arm, Spot and default requests (CC1 to CC5), and the lab itself.

### UNVERIFIED items (do not put on slides)

- Signify "seven GKE clusters" and "3.5 billion transactions daily".
- Cloud Shell IP changes after inactivity.
- gke-gcloud-auth-plugin preinstalled in Cloud Shell.
- "Packets from unauthorized IPs are silently dropped" (the bank explanation's mechanism).
- `433/TCP` being a typo for 443 in the lab output.
- The 40-character cluster name limit.
- The region of the price column used in A4.
- Minimum CPU and memory requests per Pod in Autopilot (CC5).
- The full `gcloud container clusters update ... --master-authorized-networks EXISTING_AUTH_NETS,SHELL_IP/32` line of N6 as written (flags confirmed, read the page before quoting it on a slide).

### Proposed block plan for chapter 2

Slide ids use the prefix `c02-`. A `prediccion` at most every 6 slides. Concrete before abstract (REGLA 6). Analogies proposed per block, one owner each: helmsman (block 1), thermostat (block 2, it is the official analogy), a football club with a full squad versus renting players per match (block 3), the match day checklist (block 4), stadium gates and accredited lists (block 5).

#### Block 1. Origen y caso (Pasada 1)
Goal: place Kubernetes and GKE in time before any jargon. LigaBarrio is introduced in the deck opening.
- `c02-k8s-origin` (origen): 2014, Google, Borg, Eric Brewer at DockerCon, open source, 1.0 and CNCF in 2015. Photo 5 or 6. Facts O1 to O6.
- `c02-gke-origin` (origen): Google Container Engine, alpha 2014, GA August 26, 2015, renamed 2017, Autopilot 2021. Cases Ticketbox, Signify, kloeckner.i. Facts O7 to O9, C1 to C3.
- `c02-names-translator`: the renamed list of section 9 (Container Engine, master, gcr.io, `--zone`, private cluster).
- `c02-recall-k8s`: short recall pointing to module 04 #124 to #131 and module 01 chapter 7 #27 to #33.
- `c02-pred-who-manages` (prediccion): in GKE, who runs the control plane? Answer K2.

#### Block 2. Anatomía y estado deseado (Pasada 1)
Goal: understand control plane, nodes, node pools and the loop that keeps the desired state.
- `c02-cluster-anatomy`: image 1 with K1 to K3.
- `c02-node-pools`: K4, default pool of 3 nodes in Standard, none to manage in Autopilot.
- `c02-objects-recall`: Pod, Deployment, Service in one line each (K5 to K7), recall module 04 #126.
- `c02-pred-pod-deleted` (prediccion before the loop): you delete one of 3 LigaBarrio API Pods, what happens?
- `c02-reconcile-loop` (`bucle_reconciliacion`): `objeto` "Pod", `deseado` `replicas: 3`. Events: 1) `kubectl delete pod` on one API Pod, real 2, the ReplicaSet creates a new Pod, final 3. 2) a node with 2 Pods goes down, real 1, 2 new Pods on other nodes, final 3. 3) someone creates a bare Pod with the same labels, real 4, the ReplicaSet terminates it, final 3. Facts K6 (ReplicaSet quotes) and K10. Thermostat analogy in notes. This is its best place: right after the objects and before the lab, so the lab's `kubectl get pods` reads as "desired state reached".
- `c02-imperative-declarative`: K11, the lab uses imperative commands, chapter 3 uses YAML.
- `c02-kubectl-kubeconfig`: K8, K9, kubectl talks to the control plane, kubeconfig says which cluster.

#### Block 3. Autopilot o Standard (Pasada 1 essentials, Pasada 2 compute classes)
Goal: choose the mode and understand what you pay for.
- `c02-pred-mode` (prediccion): LigaBarrio has no ops team and peaks on Sundays, which mode?
- `c02-modes-compare` (`antes_despues` with explicit labels, or image 1): A1, A2.
- `c02-regional-only`: Autopilot always regional, Standard zonal or regional, SLA figures. A3, A4 SLA.
- `c02-pricing-models`: fee $0.10 per hour, free tier $74.40 for one Autopilot or zonal cluster, Pod-based versus node-based. A4.
- `c02-default-requests` (`caza_error` candidate, "más allá"): a Deployment without requests gets 0.5 vCPU and 2 GiB per container. CC5.
- `c02-compute-classes`: autopilot, autopilot-spot, autopilot-arm, Balanced, Scale-Out. CC1, CC2.
- `c02-arm-spot` (`codigo_paso`): `nodeSelector` for arm64 and for `cloud.google.com/gke-spot: "true"`, LigaBarrio's weekly stats job on Spot. CC3, CC4.

#### Block 4. Laboratorio GSP100 con comandos actuales (Pasada 1)
Goal: do the lab the current way, step by step.
- `c02-lab-map`: the 5 tasks and 4 checkpoints, course version in notes (E1, E2).
- `c02-lab-create` (`terminal_paso`): `create-auto ... --location`. Section 6, E2, E3.
- `c02-lab-credentials` (`terminal_paso`): get-credentials, documented output, auth plugin. Section 6, E5, E6.
- `c02-lab-deploy` (`terminal_paso`): `kubectl create deployment` with the `us-docker.pkg.dev` image. E7, E8.
- `c02-pred-port` (prediccion): which URL opens the app after `--port 80 --target-port 8080`?
- `c02-lab-expose` (`terminal_paso`): expose, `kubectl get service hello-server`, `<pending>` then the IP. E9, E10.
- `c02-lab-cleanup` (`terminal_paso`): delete Service, then cluster with `--location`. E12.
- `c02-lab-checklist`: "hazlo tú" for the real lab in Google Skills, the 4 checkpoints, and that the lab still uses its own commands.

#### Block 5. Acceso, contextos y canales (Pasada 2, exam)
Goal: reach the cluster safely, switch clusters, and keep it updated.
- `c02-kube-contexts` (`terminal_paso`): get-contexts, use-context, rename-context, set-context namespace per club. KC1 to KC3.
- `c02-anatomy-multicluster` (`anatomia_pregunta`, "Práctica propia"): developers on their own workstation, three clusters. KC4. Keeps Q372 for the quiz.
- `c02-endpoints`: DNS-based versus IP-based, external and internal. N1 to N3.
- `c02-authorized-networks`: IP firewall, the flags, Cloud Shell IP. N4, N6.
- `c02-timeout-error` (`caza_error` or a short diagnosis slide): timeout means network path (authorized networks), 401 means identity. N5, N7. Leaves Q209 as a surprise.
- `c02-release-channels`: image 4, Rapid, Regular default, Stable, Extended, Autopilot always in a channel, "No channel" removed in 2027. R1.
- `c02-cluster-notifications`: Pub/Sub topic, event types, `--notification-config`. R2, R3. Recall module 02 Pub/Sub origin.

#### Block 6. Repaso
Written by the coordinator: `repaso`, one prediction, and the chapter quiz with Q209, Q372 (not Q258, duplicate), Q265, Q362 and Q376. Check REGLA 8 letter runs: bank letters are B, C, A, D, A in that order, no run of 3.
