# Module 07, chapter 3 verified facts (GSP021 Orchestrating the Cloud with Kubernetes)

Research for the writer brief of chapter 3 "Pods, Services y Deployments". Facts only, no deck content. Researched on 2026-12-10 against live official pages. Every quote has at most 25 words. Anything not confirmed in an official page is in the UNVERIFIED list.

- Course source: `07_deploy-kubernetes-applications-on-google-cloud/03_lab_592458_orchestrating-the-cloud-with-kubernetes.md` ("Manual Last Updated August 11, 2025", "Lab Last Tested August 11, 2025"). Tasks: setup (zone, cluster `io`), 1 sample code, 2 quick demo (nginx Deployment + LoadBalancer), 3 about Pods, 4 create Pods, 5 interact with Pods, 6 about Services, 7 create a Service (NodePort + firewall), 8 add labels, 9 about Deployments, 10 create Deployments. Five checkpoints (25, 25, 5, 20, 25).
- The lab text does not print `pods/secure-fortune.yaml` or the Deployment `frontend.yaml`. I read the real sample files from the public lab bucket (`https://storage.googleapis.com/spls/gsp021/orchestrate-with-kubernetes/kubernetes/...`, objects updated 2025-08-13). They are quoted in section 3 as "lab file".
- Big finding: the current lab version (fortune-app) has NO liveness or readiness probes in any manifest. The older version (monolith, `kelseyhightower/monolith:1.0.0`, `nginx:1.9.14`, files on github.com/googlecodelabs/orchestrate-with-kubernetes) had them on port 81. The lab text still mentions "liveness or readiness checks" and "health checks" as leftovers. So probes get only a first-look line here (H1) and stay with chapter 5.
- Domain note (same as chapter 2): cite `docs.cloud.google.com` URLs.

## 1. Origin facts

O1. Kubernetes and GKE origin: covered. Deck 07 #6 `c02-k8s-origin`, #7 `c02-gke-timeline`, #8 `c02-gke-origin` (cases Ticketbox, Signify, kloeckner.i). Deck 04 #133 `c02-gke-origin`. Skip. For the lab story "break the monolith into microservices", recall Ticketbox on #8: "replaced the monolith with agile Go microservices running on Google Kubernetes Engine (GKE)" (verified in chapter 2, https://cloud.google.com/customers/ticketbox).

O2. Pods, labels, selectors and Services come from Borg lessons. Blog "Borg: The Predecessor to Kubernetes", April 23, 2015. https://kubernetes.io/blog/2015/04/borg-predecessor-to-kubernetes/
- "A pod is the unit of scheduling in Kubernetes." and "Borg has a similar abstraction, called an alloc (short for “resource allocation”)."
- Labels: "Kubernetes supports more flexible collections than Borg by organizing pods using labels, which are arbitrary key/value pairs that users attach to pods"
- Selector: "A label query (called a “label selector”) is used to select which set of pods an operation should be applied to."
- Services: "a service has a name and maps to a dynamic set of pods defined by a label selector"
- IP per Pod: "In Borg, all tasks on a machine use the IP address of that host, and thus share the host’s port space." Kubernetes "is able to give every pod and service its own IP address."

O3. ConfigMap and Deployments arrive in Kubernetes 1.2. Post by David Aronchick (Google), March 17, 2016. https://kubernetes.io/blog/2016/03/kubernetes-1-2-even-more-performance-upgrades-plus-easier-application-deployment-and-management/
- "Dynamic Configuration (via the ConfigMap API) enables applications to pull their configuration when they run rather than packaging it in at build time."
- "Turnkey Deployments (via the Beta Deployment API) let you declare your application and Kubernetes will do the rest."

O4. `apps/v1` (the `apiVersion` of Deployment) is GA since Kubernetes 1.9, December 15, 2017. "We’re excited to announce General Availability (GA) of the apps/v1 Workloads API, which is now enabled by default." It groups "the DaemonSet, Deployment, ReplicaSet, and StatefulSet APIs". https://kubernetes.io/blog/2017/12/kubernetes-19-workloads-expanded-ecosystem/ (do not repeat "excited" on a slide).

O5. EndpointSlices replace Endpoints. Dan Winship (Red Hat), April 24, 2025. https://kubernetes.io/blog/2025/04/24/endpoints-deprecation/
- "Since the addition of EndpointSlices (KEP-752) as alpha in v1.15 and later GA in v1.21, the Endpoints API in Kubernetes has been gathering dust."
- "As of Kubernetes 1.33, the Endpoints API is now officially deprecated"

O6. Glossary only, no origin slide: JWT (the lab's login token). "JSON Web Token (JWT) is a compact, URL-safe means of representing claims to be transferred between two parties." RFC 7519, May 2015. https://datatracker.ietf.org/doc/html/rfc7519

## 2. Core concepts at beginner level

### Manifests and objects

M1. Objects. "Kubernetes objects are persistent entities in the Kubernetes system." The `spec` is "its desired state". "The status describes the current state of the object, supplied and updated by the Kubernetes system and its components." https://kubernetes.io/docs/concepts/overview/working-with-objects/

M2. Manifest. "Most often, you provide the information to kubectl in a file known as a manifest. By convention, manifests are YAML" Same URL.
- Required fields, exact descriptions: `apiVersion` "Which version of the Kubernetes API you're using to create this object". `kind` "What kind of object you want to create". `metadata` "Data that helps uniquely identify the object, including a name string, UID, and optional namespace". `spec` "What state you desire for the object". Same URL.
- "The precise format of the object spec is different for every Kubernetes object" Same URL.
- `apiVersion` values in the lab: Pod `v1`, Service `v1`, Deployment `apps/v1`. All current (O4, and the official examples in M2, P1, D1 use the same).

M3. `kubectl create -f` versus `kubectl apply -f`. https://kubernetes.io/docs/concepts/overview/working-with-objects/object-management/
- Imperative object configuration: "the kubectl command specifies the operation (create, replace, etc.), optional flags and at least one file name." Example `kubectl create -f nginx.yaml`.
- Declarative: "Create, update, and delete operations are automatically detected per-object by kubectl." Example `kubectl diff -f configs/` then `kubectl apply -f configs/`.
- Trade-off of `create -f`: "Updates to live objects must be reflected in configuration files, or they will be lost during the next replacement."
- "A Kubernetes object should be managed using only one technique. Mixing and matching techniques for the same object results in undefined behavior."
- `kubectl create`: "Create a resource from a file or from stdin." https://kubernetes.io/docs/reference/kubectl/generated/kubectl_create/
- Link: chapter 2 slide #22 promised "Declarativo (capítulo 3)" with `kubectl apply -f`. The lab uses `kubectl create -f` everywhere.

### Pods

P1. One or several containers. https://kubernetes.io/docs/concepts/workloads/pods/
- "The "one-container-per-Pod" model is the most common Kubernetes use case"
- "A Pod can encapsulate an application composed of multiple co-located containers that are tightly coupled and need to share resources."
- "The containers in a Pod are automatically co-located and co-scheduled on the same physical or virtual machine in the cluster."
- Official minimal example: `apiVersion: v1`, `kind: Pod`, `metadata.name: nginx`, one container `nginx:1.14.2`, `containerPort: 80`.

P2. Shared network. Same URL.
- "Each Pod is assigned a unique IP address for each address family."
- "Every container in a Pod shares the network namespace, including the IP address and network ports."
- "Inside a Pod (and only then), the containers that belong to the Pod can communicate with one another using localhost."
- Lab link: in `secure-fortune`, nginx proxies to `http://127.0.0.1:8080`, the fortune-app container in the same Pod (lab file `nginx/proxy.conf`).

P3. Shared storage and volume lifetime.
- "A Pod can specify a set of shared storage volumes. All containers in the Pod can access the shared volumes" https://kubernetes.io/docs/concepts/workloads/pods/
- "Ephemeral volume types have a lifetime linked to a specific Pod, but persistent volumes exist beyond the lifetime of any individual Pod." https://kubernetes.io/docs/concepts/storage/volumes/

P4. Pods are disposable. "Pods are designed as relatively ephemeral, disposable entities." "Usually you don't need to create Pods directly, even singleton Pods." A Pod stays on its node "until the Pod finishes execution, the Pod object is deleted, the Pod is evicted for lack of resources, or the node fails." https://kubernetes.io/docs/concepts/workloads/pods/

P5. Pasada 2, native sidecars (the lab's nginx is NOT one, it is a plain second container). "Setting the Always restart policy ensures that the containers where you set it are treated as sidecars" (it applies to init containers). Same URL.

P6. Pasada 2, Pod IPs in GKE. "VPC-native is the default network mode for all new clusters". "Pod IP addresses are natively routable within the cluster's VPC network and other VPC networks connected to it" https://docs.cloud.google.com/kubernetes-engine/docs/concepts/alias-ips

### ConfigMap and Secret (as the lab uses them)

C1. ConfigMap. https://kubernetes.io/docs/concepts/configuration/configmap/
- "A ConfigMap is an API object used to store non-confidential data in key-value pairs."
- "ConfigMap does not provide secrecy or encryption."
- "The data stored in a ConfigMap cannot exceed 1 MiB."
- "The Pod and the ConfigMap must be in the same namespace."
- Ways to use it include "Add a file in read-only volume, for the application to read" (the lab's way) and "Environment variables for a container".

C2. Secret. https://kubernetes.io/docs/concepts/configuration/secret/
- "A Secret is an object that contains a small amount of sensitive data such as a password, a token, or a key."
- "Kubernetes Secrets are, by default, stored unencrypted in the API server's underlying data store (etcd)."
- Recommended steps include "Restrict Secret access to specific containers."
- "Individual Secrets are limited to 1MiB in size." "Opaque is the default Secret type". The `kubernetes.io/tls` type "is for storing a certificate and its associated key that are typically used for TLS."
- Base64 is encoding, not a lock: "The values for all keys in the data field have to be base64-encoded strings."

C3. Secrets in GKE (Pasada 2). "By default, Google Kubernetes Engine (GKE) encrypts customer content stored at rest, including Secrets." With application-layer encryption "you use a key managed with Cloud KMS to encrypt this data at the application layer." https://docs.cloud.google.com/kubernetes-engine/docs/how-to/encrypting-secrets
- Google recommends Secret Manager when possible: "Whenever possible, we recommend that you programmatically access secrets through the Secret Manager API." "If you need to mount your sensitive data to your Pods, use the Secret Manager add-on for GKE." https://docs.cloud.google.com/kubernetes-engine/docs/concepts/secret

C4. Volumes from a ConfigMap and a Secret. https://kubernetes.io/docs/reference/storage/volume-types/
- "A ConfigMap provides a way to inject configuration data into Pods." "You must create a ConfigMap before you can use it."
- "secret volumes are backed by tmpfs (a RAM-backed filesystem), so they are never written to non-volatile storage." "You must create a Secret in the Kubernetes API before you can use it."
- Both mount "in a read-only directory" (https://kubernetes.io/docs/concepts/storage/volumes/).
- subPath (the lab uses it for nginx's `default.conf`): "A container using a ConfigMap as a subPath volume mount will not receive updates when the ConfigMap changes." Same for Secrets: "will not receive Secret updates."
- "Mounted ConfigMaps are updated automatically": "When a ConfigMap currently consumed in a volume is updated, projected keys are eventually updated as well." (configmap URL)

C5. Keys from files. "When creating a config map based on a file, the key will default to the basename of the file, and the value will default to the file content." https://kubernetes.io/docs/reference/kubectl/generated/kubectl_create/kubectl_create_configmap/ Same rule for `kubectl create secret generic`, and for a directory "each file whose basename is a valid key in the directory will be packaged into the secret." https://kubernetes.io/docs/reference/kubectl/generated/kubectl_create/kubectl_create_secret_generic/
- Lab result: ConfigMap `nginx-proxy-conf` has key `proxy.conf`. Secret `tls-certs` gets one key per file in `tls/`: `ca-key.pem`, `ca.pem`, `cert.pem`, `key.pem` (file list from the public bucket).

### Labels and selectors (data for `selector_etiquetas`)

L1. Labels. "Labels are key/value pairs that are attached to objects such as Pods." They "can be attached to objects at creation time and subsequently added and modified at any time." "Each Key must be unique for a given object." "Unlike names and UIDs, labels do not provide uniqueness." https://kubernetes.io/docs/concepts/overview/working-with-objects/labels/ (all L1 to L6 from this URL unless noted)

L2. Syntax rules.
- Key: "an optional prefix and name, separated by a slash (/)". Name "must be 63 characters or less, beginning and ending with an alphanumeric character ([a-z0-9A-Z])" with "dashes (-), underscores (_), dots (.), and alphanumerics between."
- Prefix: "a DNS subdomain", "not longer than 253 characters in total, followed by a slash (/)". "The kubernetes.io/ and k8s.io/ prefixes are reserved for Kubernetes core components."
- Value: "must be 63 characters or less (can be empty)", "unless empty, must begin and end with an alphanumeric character".
- Non-identifying data: "Non-identifying information should be recorded using annotations."

L3. Selectors in general. "The label selector is the core grouping primitive in Kubernetes." Several requirements: "the comma separator acts as a logical AND (&&) operator." Caution: "For both equality-based and set-based conditions there is no logical OR (||) operator."

L4. Equality-based. "Three kinds of operators are admitted =,==,!=." Matching objects "may have additional labels as well." Trap: `tier != frontend` selects "all resources with key equal to tier and value distinct from frontend, and all resources with no labels with the tier key."

L5. Set-based. "Three kinds of operators are supported: in,notin and exists (only the key identifier)." Examples `environment in (production, qa)`, `tier notin (frontend, backend)`, `partition`, `!partition`. "environment=production is equivalent to environment in (production)". Mixing is allowed: `partition in (customerA, customerB),environment!=qa`.

L6. Who supports what.
- Service: "The set of pods that a service targets is defined with a label selector." For Services and ReplicationControllers "only equality-based requirement selectors are supported".
- "Newer resources, such as Job, Deployment, ReplicaSet, and DaemonSet, support set-based requirements as well."
- "matchLabels is a map of {key,value} pairs." One entry equals a `matchExpressions` element with operator "In". "Valid operators include In, NotIn, Exists, and DoesNotExist." "All of the requirements, from both matchLabels and matchExpressions are ANDed together"
- Bridge to chapter 2 slide #36: `nodeSelector` is the same equality idea applied to node labels (the labels page uses `nodeSelector: accelerator: nvidia-tesla-p100` as its example).

L7. GKE wording for the slide. "A Service identifies its member Pods with a selector." "For a Pod to be a member of the Service, the Pod must have all of the labels specified in the selector." https://docs.cloud.google.com/kubernetes-engine/docs/concepts/service

L8. Who creates the labels for you.
- "The label "app" is automatically set by kubectl create deployment to the name of the Deployment." https://kubernetes.io/docs/tasks/debug/debug-application/debug-service/
- `kubectl expose` "uses the selector for that resource as the selector for a new service". A Deployment is exposed only "when the selector contains only the matchLabels component." https://kubernetes.io/docs/reference/kubectl/generated/kubectl_expose/

L9. Overlap warnings. "For some API types, such as ReplicaSets, the label selectors of two instances must not overlap within a namespace" (labels URL). "Do not overlap labels or selectors with other controllers (including other Deployments and StatefulSets)." (deployment URL, D1)
- Chapter 2 link: slide #20 shows a bare Pod with the same labels being terminated by the ReplicaSet. The labels diagram in section 8 (image 2) shows a Service selecting a bare Pod outside the Deployment: a Service does not care who created the Pod.

L10. Pasada 2, recommended labels. "These are recommended labels. They make it easier to manage applications but aren't required for any core tooling." Shared prefix `app.kubernetes.io`, keys `name`, `instance`, `version`, `component`, `part-of`, `managed-by`. https://kubernetes.io/docs/concepts/overview/working-with-objects/common-labels/

### Services and how traffic reaches Pods

S1. Why. "The idea of a Service is to group a set of Pod endpoints into a single resource." "But the Pods in a Deployment come and go, and their IP addresses change." "With a Service, you get a stable IP address that lasts for the life of the Service" https://docs.cloud.google.com/kubernetes-engine/docs/concepts/service

S2. Types. https://kubernetes.io/docs/concepts/services-networking/service/
- ClusterIP: "Exposes the Service on a cluster-internal IP. Choosing this value makes the Service only reachable from within the cluster." It is "the default that is used if you don't explicitly specify a type".
- NodePort: "Exposes the Service on each Node's IP at a static port (the NodePort)." It also "sets up a cluster IP address, the same as if you had requested a Service of type: ClusterIP."
- LoadBalancer: "Exposes the Service externally using an external load balancer." In GKE: "External LoadBalancer Services are implemented by using regional external passthrough Network Load Balancers." (chapter 2 K7, https://docs.cloud.google.com/kubernetes-engine/docs/concepts/service-load-balancer)
- ExternalName: "Maps the Service to the contents of the externalName field". "No proxying of any kind is set up."
- GKE counts five: "There are five types of Services:" ClusterIP, NodePort, LoadBalancer, ExternalName, Headless. https://docs.cloud.google.com/kubernetes-engine/docs/how-to/exposing-apps. Headless: "explicitly specifying "None" for the cluster IP address (.spec.clusterIP)" (k8s URL).

S3. NodePort details.
- Range: "allocates a port from a range specified by --service-node-port-range flag (default: 30000-32767)." (k8s URL)
- Own port: "you can specify a value in the nodePort field." "you need to take care of possible port collisions yourself." (k8s URL). The lab picks `nodePort: 31000`.
- GKE path: "External clients call the Service by using the external IP address of a node along with the TCP port specified by nodePort." "The request is forwarded to one of the member Pods on the TCP port specified by the targetPort field." (GKE service URL)

S4. Ports. "The value of the port field in a Service manifest is arbitrary. However, the value of targetPort is not arbitrary." (GKE service URL). "By default and for convenience, the targetPort is set to the same value as the port field." (k8s URL). Lab: Service `auth` port 80 to targetPort 8080. Chapter 2 #42 and #43 already taught port versus targetPort.

S5. EndpointSlices, the list of Pods behind a Service. https://kubernetes.io/docs/concepts/services-networking/endpoint-slices/
- "EndpointSlices track the IP addresses of backend endpoints."
- "The control plane automatically creates EndpointSlices for any Kubernetes Service that has a selector specified." and "These EndpointSlices include references to all the Pods that match the Service selector."
- "By default, the control plane creates and manages EndpointSlices to have no more than 100 endpoints each."
- Owner label: "a kubernetes.io/service-name label that enables simple lookups of all EndpointSlices belonging to a Service."
- Live updates: "The controller for that Service continuously scans for Pods that match its selector, and then makes any necessary updates to the set of EndpointSlices" (k8s service URL).
- No selector: "Because this Service has no selector, the corresponding EndpointSlice objects are not created automatically." (k8s service URL)

S6. Endpoints is deprecated (lab errata). Reading it prints `Warning: v1 Endpoints is deprecated in v1.33+; use discovery.k8s.io/v1 EndpointSlice`. Replacement: `kubectl get endpointslice -l kubernetes.io/service-name=myservice`. "the Endpoints type itself will probably never completely go away" https://kubernetes.io/blog/2025/04/24/endpoints-deprecation/
- Debug guide: "If the ENDPOINTS column is <none>, you should check that the spec.selector field of your Service actually selects for metadata.labels values on your Pods." https://kubernetes.io/docs/tasks/debug/debug-application/debug-service/ (this is the lab's Task 7 to 8 story).

S7. Service DNS (core of Q14 and Q194).
- "A cluster-aware DNS server, such as CoreDNS, watches the Kubernetes API for new Services and creates a set of DNS records for each one." (k8s service URL)
- "Pods in the my-ns namespace should be able to find the service by doing a name lookup for my-service" "Pods in other namespaces must qualify the name as my-service.my-ns." "These names will resolve to the cluster IP assigned for the Service." (k8s service URL)
- GKE: "When you create a Service, Kubernetes creates a DNS name that internal clients can use to call the Service." Full form example `my-xn-service.default.svc.cluster.local`. (GKE service URL)
- Lab link: the frontend nginx config calls `fortune.default.svc.cluster.local` and `auth.default.svc.cluster.local` (lab file `nginx/frontend.conf`).

S8. DNS provider in GKE.
- Autopilot: "New Autopilot clusters in versions 1.25.9-gke.400, 1.26.4-gke.500, or later default to Cloud DNS cluster scope." https://docs.cloud.google.com/kubernetes-engine/docs/how-to/cloud-dns
- "Cloud DNS automatically manages the DNS records for your Kubernetes Services." "By default, these records are accessible only from within your cluster (cluster scope)." Same URL.
- Standard: "kube-dns is the default DNS provider for Standard clusters" https://docs.cloud.google.com/kubernetes-engine/docs/concepts/service-discovery

S9. Environment variables (Q14 option C). "the kubelet adds a set of environment variables for each active Service." Names `{SVCNAME}_SERVICE_HOST` and `{SVCNAME}_SERVICE_PORT`. Order trap: "you must create the Service before the client Pods come into existence." And "You can (and almost always should) set up a DNS service for your Kubernetes cluster using an add-on." (k8s service URL)

S10. Pasada 2, who moves the packets in GKE.
- Autopilot: "GKE Dataplane V2 is enabled by default for all new Autopilot clusters." "GKE Dataplane V2 uses cilium instead of kube-proxy to implement Kubernetes Services." "GKE Dataplane V2 is implemented using eBPF." https://docs.cloud.google.com/kubernetes-engine/docs/concepts/dataplane-v2
- Generic GKE wording: "Part of the abstraction is implemented in the iptables rules of the cluster nodes." (GKE service URL)
- LoadBalancer with GKE subsetting: "GKE creates one GCE_VM_IP NEG for each Service. Endpoints in each NEG are the nodes with the serving Pods for the respective Service." https://docs.cloud.google.com/kubernetes-engine/docs/concepts/service-load-balancer

S11. Ingress (Q194 distractors, depth belongs to chapter 5 exposure block). "Ingress exposes HTTP and HTTPS routes from outside the cluster to services within the cluster." "The Kubernetes project recommends using Gateway instead of Ingress. The Ingress API has been frozen." https://kubernetes.io/docs/concepts/services-networking/ingress/

### Firewall rule for NodePort (is it still needed?)

F1. Yes, for external access to a NodePort through a node IP. GKE creates rules automatically for clusters, LoadBalancer Services ("k8s-fw-[loadbalancer-hash]", "Permits ingress traffic to reach a Service.") and Ingress, but the page lists no rule for NodePort Services. https://docs.cloud.google.com/kubernetes-engine/docs/concepts/firewall-rules
- The current GKE how-to still does it by hand: "Create a firewall rule to allow TCP traffic on your node port:" then `gcloud compute firewall-rules create test-node-port --allow tcp:NODE_PORT`, and cleanup `gcloud compute firewall-rules delete test-node-port`. https://docs.cloud.google.com/kubernetes-engine/docs/how-to/exposing-apps
- Nodes need external IPs: "Not all clusters have external IP addresses for nodes." With private nodes "the nodes won't have external IP addresses." "Autopilot clusters are public by default." Same URL. The how-to finds the IP with `kubectl get nodes --output wide` and works on "an existing Autopilot or Standard cluster".

F2. What the lab's rule really opens (gcloud defaults). https://docs.cloud.google.com/sdk/gcloud/reference/compute/firewall-rules/create
- Network: "If omitted, the rule is attached to the default network."
- Source: "If neither --source-ranges nor --source-tags are specified, --source-ranges defaults to 0.0.0.0/0," "which means that the rule applies to all incoming IPv4 connections from inside or outside the network."
- Targets: "If both target tags and target service account are omitted," "all instances on the network can receive connections that match the rule."
- So `--allow tcp:31000` alone opens port 31000 on every VM of the default network to the whole internet. The lab never deletes it.

### Deployments and ReplicaSets

D1. Selector rules. https://kubernetes.io/docs/concepts/workloads/controllers/deployment/
- ".spec.selector must match .spec.template.metadata.labels, or it will be rejected by the API."
- "In API version apps/v1, .spec.selector and .metadata.labels do not default to .spec.template.metadata.labels if not set."
- "A Deployment's label selector is immutable after creation; it cannot be updated via kubectl patch, kubectl edit, kubectl apply"
- Official example (also on the objects page): `apiVersion: apps/v1`, `kind: Deployment`, `spec.selector.matchLabels.app: nginx`, `replicas: 2`, `template.metadata.labels.app: nginx`, image `nginx:1.14.2`.

D2. ReplicaSet names and the hash label. Same URL.
- "the name of the ReplicaSet is always formatted as [DEPLOYMENT-NAME]-[HASH]. This name will become the basis for the Pods which are created."
- "The pod-template-hash label is added by the Deployment controller to every ReplicaSet that a Deployment creates or adopts." "Do not change this label."

D3. Replicas and scaling. ".spec.replicas is an optional field that specifies the number of desired Pods. It defaults to 1." `kubectl scale deployment/nginx-deployment --replicas=10` prints `deployment.apps/nginx-deployment scaled`. Same URL. Autoscaling belongs to chapter 5.

D4. Use Deployments, not bare ReplicaSets. "a Deployment is a higher-level concept that manages ReplicaSets and provides declarative updates to Pods". "we recommend using Deployments instead of directly using ReplicaSets" "A ReplicaSet identifies new Pods to acquire by using its selector." https://kubernetes.io/docs/concepts/workloads/controllers/replicaset/

D5. Reading `kubectl get deployments`: columns `NAME READY UP-TO-DATE AVAILABLE AGE`. "READY displays how many replicas of the application are available to your users. It follows the pattern ready/desired." "UP-TO-DATE displays the number of replicas that have been updated to achieve the desired state." (deployment URL)

### Tools to talk to a Pod

T1. port-forward. "Forward one or more local ports to a pod." "Resource type defaults to 'pod' if omitted." "The forwarding session ends when the selected pod terminates, and a rerun of the command is needed to resume forwarding." `--address` default "localhost". Examples `kubectl port-forward pod/mypod 8888:5000`, `kubectl port-forward deployment/mydeployment 5000 6000`, `kubectl port-forward service/myservice 8443:https`. https://kubernetes.io/docs/reference/kubectl/generated/kubectl_port-forward/

T2. logs. "Print the logs for a container in a pod or specified resource. If the pod has only one container, the container name is optional." `-f`: "Specify if the logs should be streamed." `-p, --previous`: "If true, print the logs for the previous instance of the container in a pod if it exists." `-c`: "Print the logs of this container". Example `kubectl logs --tail=20 nginx`. https://kubernetes.io/docs/reference/kubectl/generated/kubectl_logs/
- Recall module 01 #757: `kubectl logs` reads one Pod, Cloud Logging queries all.

T3. exec. "Execute a command in a container." Usage `kubectl exec (POD | TYPE/NAME) [-c CONTAINER] [flags] -- COMMAND [args...]`. `-c`: if omitted, "the first container in the pod will be chosen". `-i` "Pass stdin to the container", `-t` "Stdin is a TTY". Example `kubectl exec mypod -c ruby-container -i -t -- bash -il`. https://kubernetes.io/docs/reference/kubectl/generated/kubectl_exec/

T4. describe. "Print a detailed description of the selected resources, including related resources such as events or controllers." Examples `kubectl describe pods/nginx`, `kubectl describe pods -l name=myLabel`. https://kubernetes.io/docs/reference/kubectl/generated/kubectl_describe/

T5. get flags. `--show-labels`: "When printing, show all labels as the last column (default hide labels column)". `-l, --selector`: "supports '=', '==', '!=', 'in', 'notin'." "Matching objects must satisfy all of the specified label constraints." `-L`: labels "presented as columns". https://kubernetes.io/docs/reference/kubectl/generated/kubectl_get/ Label docs examples: `kubectl get pods -l environment=production,tier=frontend`, `kubectl get pods -l 'environment in (production, qa)'`, `kubectl get pods -l app=nginx -L tier`.

T6. label. "If --overwrite is true, then existing labels can be overwritten, otherwise attempting to overwrite a label will result in an error." Examples `kubectl label pods foo unhealthy=true`, `kubectl label --overwrite pods foo status=unhealthy`, remove with `kubectl label pods foo bar-`. https://kubernetes.io/docs/reference/kubectl/generated/kubectl_label/

T7. CrashLoopBackOff (Q291). Page "Troubleshoot CrashLoopBackOff events" (title UNVERIFIED, see section 9), https://docs.cloud.google.com/kubernetes-engine/docs/troubleshooting/crashloopbackoff-events
- "it means that one or more containers are repeatedly starting and then exiting." Back-off "increases exponentially (for example, 10s, 20s, 40s), up to a maximum of five minutes".
- "To learn more about why the Pod failed, view its app logs:" `kubectl logs POD_NAME --previous`. "The --previous flag retrieves logs from the prior, terminated container," "The current container might be too new to have recorded any logs."
- Also `kubectl describe pod POD_NAME -n NAMESPACE_NAME`. Cause groups: "Resource exhaustion (OOMKilled)", "Liveness probe failure", "Misconfigured app".
- kubernetes.io form: `kubectl logs ${POD_NAME} -c ${CONTAINER_NAME} --previous`. When exec is not enough: "when kubectl exec is insufficient because a container has crashed or a container image doesn't include debugging utilities" https://kubernetes.io/docs/tasks/debug/debug-application/debug-running-pod/

T8. ImagePullBackOff is a different status (Q291 options B and D). https://docs.cloud.google.com/kubernetes-engine/docs/troubleshooting/image-pulls
- ImagePullBackOff: "the kubelet failed to pull the image, but it will keep retrying with an increasing delay" "of up to five minutes."
- Permission fix: "the node pool's service account needs permission." Role "Artifact Registry Reader (roles/artifactregistry.reader)".
- Network: "Nodes without external IP addresses need Private Google Access to reach the external IP addresses"

### Health checks, first look only (chapter 5 owns probes)

H1. "A probe is a diagnostic performed periodically by the kubelet on a container." "Liveness probes determine when to restart a container." "Readiness probes determine when a container is ready to accept traffic." Failing readiness: "the EndpointSlice controller removes the Pod's IP address from the EndpointSlices of all Services that match the Pod." https://kubernetes.io/docs/concepts/configuration/liveness-readiness-startup-probes/
- That last quote is the bridge to S5: readiness decides whether a Pod is lit in the Service list. Everything else (fields, timings, startup probes, Q12, Q85, Q211, Q222) goes to chapter 5.
- Recall: module 05 #40 `c01-startup-probes` already showed probes in Cloud Run YAML.

### Autopilot specifics that change the lab

A1. Requests from limits. The fortune-app Pod sets only `limits` (cpu 0.2, memory 20Mi). "requests not set, limits set": "Autopilot sets requests to the value of limits, which is the default Kubernetes behavior." https://docs.cloud.google.com/kubernetes-engine/docs/concepts/autopilot-resource-requests
- "If your requests are less than the minimum, Autopilot automatically modifies your workload configuration to bring your requests within the allowed range." Same URL.
- General-purpose minimums (this resolves chapter 2 UNVERIFIED item CC5): CPU "50m CPU" with bursting, "250m CPU" without. Memory "52 MiB" with bursting, "512 MiB" without. CPU:memory ratio "Between 1:1 and 1:6.5". "If your CPU:memory ratio is outside the allowed range, Autopilot automatically increases the smaller resource." Same URL.
- So 20Mi is below every minimum and Autopilot raises it. The exact final values are UNVERIFIED (section 9).

A2. Security limits that touch the lab. https://docs.cloud.google.com/kubernetes-engine/docs/concepts/autopilot-security
- "Autopilot drops the CAP_NET_RAW Linux capability for all containers." "The ping command might fail inside your containers because this capability is dropped." (the lab runs `ping -c 3 google.com`)
- exec still works: "You can still connect remotely to your running containers using the Kubernetes exec functionality"
- "Autopilot blocks privileged containers by default." "Setting specific host ports is disallowed" (hostPort, not NodePort Services).

A3. Lab images are private to Google Skills. On 2026-12-10 an anonymous token request for `us-central1-docker.pkg.dev/qwiklabs-resources/spl-lab-apps/fortune-app` returned `DENIED` ("Unauthenticated requests do not have permission"), while the GKE docs sample `us-docker.pkg.dev/google-samples/containers/gke/hello-app` listed tags `1.0` and `2.0` publicly. This is my own observation, not a doc sentence. Practical meaning: outside the lab project, use `hello-app:2.0`, which the exposing-apps how-to uses for all three Service types.

## 3. Current commands and manifests

### 3.1 Lab files as they are today (public bucket, 2025-08-13)

`pods/fortune-app.yaml` (lab text matches):
```
apiVersion: v1
kind: Pod
metadata:
  name: fortune-app
  labels:
    app: fortune-app
spec:
  containers:
    - name: fortune-app
      image: "us-central1-docker.pkg.dev/qwiklabs-resources/spl-lab-apps/fortune-app:1.0.0"
      ports:
        - name: http
          containerPort: 8080
      resources:
        limits:
          cpu: 0.2
          memory: "20Mi"
```

`pods/secure-fortune.yaml` (not printed in the lab text, two containers, Secret and ConfigMap volumes):
```
apiVersion: v1
kind: Pod
metadata:
  name: "secure-fortune"
  labels:
    app: fortune-app
spec:
  containers:
    - name: fortune-app
      image: "us-central1-docker.pkg.dev/qwiklabs-resources/spl-lab-apps/fortune-app:1.0.0"
      ports:
        - name: http
          containerPort: 8080
    - name: nginx
      image: "nginx:1.27.0"
      ports:
        - name: https
          containerPort: 443
      volumeMounts:
        - name: "tls-certs"
          mountPath: "/etc/nginx/certs"
          readOnly: true
        - name: "nginx-proxy-conf"
          mountPath: "/etc/nginx/conf.d/default.conf"
          subPath: "proxy.conf"
          readOnly: true
  volumes:
    - name: "tls-certs"
      secret:
        secretName: "tls-certs"
    - name: "nginx-proxy-conf"
      configMap:
        name: "nginx-proxy-conf"
```
`nginx/proxy.conf`: `listen 443 ssl;`, certs from `/etc/nginx/certs/cert.pem` and `key.pem`, `proxy_pass http://127.0.0.1:8080;`.

`services/fortune-app.yaml` (NodePort, two-label selector):
```
kind: Service
apiVersion: v1
metadata:
  name: "fortune-app"
spec:
  selector:
    app: "fortune-app"
    secure: "enabled"
  ports:
    - protocol: "TCP"
      port: 443
      targetPort: 443
      nodePort: 31000
  type: NodePort
```

`deployments/auth.yaml` (lab text matches): `apiVersion: apps/v1`, `kind: Deployment`, `name: auth`, `selector.matchLabels.app: auth`, `replicas: 1`, template label `app: auth`, image `us-central1-docker.pkg.dev/qwiklabs-resources/spl-lab-apps/auth-service:1.0.0`, `containerPort: 8080`. `deployments/fortune-service.yaml` is the same shape with `name: fortune`, label `app: fortune`, image `.../fortune-service:1.0.0`.

`services/auth.yaml` and `services/fortune-service.yaml`: no `type` (so ClusterIP), selector `app: "auth"` or `app: "fortune"`, `port: 80`, `targetPort: 8080`. The second Service is named `fortune`.

`deployments/frontend.yaml`: one `nginx:1.27.0` container on 443, Secret `tls-certs` at `/etc/nginx/certs`, ConfigMap `nginx-frontend-conf` with `items: key frontend.conf, path frontend.conf`, mounted by `subPath` at `/etc/nginx/conf.d/default.conf`. `services/frontend.yaml`: `type: LoadBalancer`, port 443 to 443, selector `app: "frontend"`.

`nginx/frontend.conf`: `upstream fortune { server fortune.default.svc.cluster.local; }`, `upstream auth { server auth.default.svc.cluster.local; }`, `location /` to fortune, `location /login` to auth.

`cleanup.sh` (in the bucket, the lab text never runs it): deletes Pods `fortune-app secure-fortune`, Services `fortune-app auth frontend fortune`, Deployments `auth frontend fortune`, Secret `tls-certs`, ConfigMaps `nginx-proxy-conf nginx-frontend-conf`, all with `--ignore-not-found`.

`services/monolith.yaml` is a leftover: same content as `services/fortune-app.yaml`.

### 3.2 The lab today on an Autopilot cluster (Cloud Shell)

Each line gives its source. Names from the lab, syntax from the docs.

```
gcloud container clusters create-auto io \
    --location=us-central1
```
Source: chapter 2 section 6 (`create-auto ... --location`). create-auto already writes the kubeconfig entry. If Cloud Shell reconnects:
```
gcloud container clusters get-credentials io \
    --location=us-central1
```

```
gcloud storage cp -r gs://spls/gsp021/* .
cd orchestrate-with-kubernetes/kubernetes
```
Source: lab (already current, `gcloud storage`).

Task 2, quick demo (lab commands, current except the tag, see errata E5):
```
kubectl create deployment nginx --image=nginx:1.27.0
kubectl get pods
kubectl expose deployment nginx --port 80 --type LoadBalancer
kubectl get services
```

Task 4, Pod from a manifest. Lab: `kubectl create -f pods/fortune-app.yaml`. Declarative form (M3): `kubectl apply -f pods/fortune-app.yaml`. Then:
```
kubectl get pods
kubectl describe pods fortune-app
```

Task 5, talk to the Pod (T1 to T3). Terminal 2:
```
kubectl port-forward pod/fortune-app 10080:8080
```
(the lab's `kubectl port-forward fortune-app 10080:8080` is also valid, "Resource type defaults to 'pod' if omitted.") Terminal 1:
```
curl http://127.0.0.1:10080
curl http://127.0.0.1:10080/secure
TOKEN=$(curl -u user http://127.0.0.1:10080/login | jq -r '.token')
curl -H "Authorization: Bearer $TOKEN" http://127.0.0.1:10080/secure
kubectl logs fortune-app
kubectl logs -f fortune-app
kubectl exec fortune-app --stdin --tty -c fortune-app -- /bin/sh
```
Inside the shell the lab runs `ping -c 3 google.com`, which "might fail" on Autopilot (A2). Exit with `exit`. For a crash: `kubectl logs POD_NAME --previous` (T7). For one container of a two-container Pod: `kubectl logs secure-fortune -c nginx` (T2 `-c`, lab names).

Task 7, Secret, ConfigMap, Pod, Service (lab commands):
```
kubectl create secret generic tls-certs --from-file tls/
kubectl create configmap nginx-proxy-conf --from-file nginx/proxy.conf
kubectl create -f pods/secure-fortune.yaml
kubectl create -f services/fortune-app.yaml
```
Docs alternative for a certificate plus key only (C2):
```
kubectl create secret tls my-tls-secret \
  --cert=path/to/cert/file \
  --key=path/to/key/file
```

Firewall for the NodePort (lab name, docs syntax from F1):
```
gcloud compute firewall-rules create allow-fortune-nodeport \
    --allow tcp:31000
kubectl get nodes --output wide
curl -k https://EXTERNAL_IP:31000
```
`kubectl get nodes --output wide` replaces the lab's `gcloud compute instances list` (F1). The curl times out until Task 8.

Task 8, labels (lab commands plus the current EndpointSlice check, S6):
```
kubectl get pods -l "app=fortune-app"
kubectl get pods -l "app=fortune-app,secure=enabled"
kubectl label pods secure-fortune 'secure=enabled'
kubectl get pods secure-fortune --show-labels
kubectl get endpointslices -l kubernetes.io/service-name=fortune-app
curl -k https://EXTERNAL_IP:31000
```

Task 10, Deployments (lab commands, `create -f` can become `apply -f`):
```
kubectl create -f deployments/auth.yaml
kubectl create -f services/auth.yaml
kubectl create -f deployments/fortune-service.yaml
kubectl create -f services/fortune-service.yaml
kubectl create configmap nginx-frontend-conf --from-file=nginx/frontend.conf
kubectl create -f deployments/frontend.yaml
kubectl create -f services/frontend.yaml
kubectl get services frontend
curl -k https://EXTERNAL_IP
```
Scaling, beyond the lab text (D3 syntax, lab name):
```
kubectl get deployments
kubectl scale deployment/auth --replicas=3
kubectl get pods -l app=auth
```

Cleanup (F1, chapter 2 E12, lab file list):
```
gcloud compute firewall-rules delete allow-fortune-nodeport
gcloud container clusters delete io \
    --location=us-central1
```
Delete the LoadBalancer Services before the cluster, as in chapter 2 ("we recommend that you delete the Services before deleting your cluster."). The `kubectl delete` lines are in `cleanup.sh`.

Outside Google Skills: the `spl-lab-apps` images do not pull (A3). Use the exposing-apps how-to, image `us-docker.pkg.dev/google-samples/containers/gke/hello-app:2.0`, Service ports ClusterIP `80` to `8080`, NodePort `80` to `50000` (env `PORT=50000`), LoadBalancer `60000` to `50001`.

## 4. Errata for GSP021 (course says, current fact, URL)

| # | Course says | Current fact | URL |
|---|---|---|---|
| E1 | `gcloud config set compute/zone` and `gcloud container clusters create io --zone ZONE` (zonal Standard) | `gcloud container clusters create-auto io --location=us-central1`. Autopilot is recommended and always regional. Same as GSP100 E1, E2 | https://docs.cloud.google.com/kubernetes-engine/docs/deploy-app-cluster |
| E2 | "run the gcloud container clusters get-credentials io command" (no location) | Add `--location`. Same as GSP100 E5 | https://docs.cloud.google.com/kubernetes-engine/docs/how-to/cluster-access-for-kubectl |
| E3 | Checkpoints "Create Monolith pods and service" and "Allow traffic to the monolith service on the exposed nodeport" | The lab now uses `fortune-app` and `secure-fortune`. `services/monolith.yaml` is a leftover copy of `services/fortune-app.yaml` | lab text, lab bucket |
| E4 | "an easy to use workflow out of the box using the kubectl run and expose commands" | The lab used `kubectl create deployment`. `kubectl run` "Create and run a particular image in a pod." Deployments via `kubectl run` ended before 1.18 | https://kubernetes.io/docs/reference/kubectl/generated/kubectl_run/, https://kubernetes.io/docs/tasks/debug/debug-application/debug-service/ |
| E5 | `nginx:1.27.0` (Task 2, `secure-fortune`, `frontend`) | 1.27 is a 2024 mainline branch. nginx.org lists stable 1.30.9 and mainline 1.31.11 today. Docker Hub tags `1.30` and `stable` exist (checked 2026-12-10) | https://nginx.org/en/download.html |
| E6 | "Volumes are data disks that live as long as the Pods live" | Only ephemeral volume types. "persistent volumes exist beyond the lifetime of any individual Pod." | https://kubernetes.io/docs/concepts/storage/volumes/ |
| E7 | "there is one IP Address per Pod" | "Each Pod is assigned a unique IP address for each address family." (one IPv4 and one IPv6 in dual-stack) | https://kubernetes.io/docs/concepts/workloads/pods/ |
| E8 | "Pods are allocated a private IP address and cannot be reached outside the cluster" | In VPC-native clusters (the default) Pod IPs "are natively routable within the cluster's VPC network". Not from the internet | https://docs.cloud.google.com/kubernetes-engine/docs/concepts/alias-ips |
| E9 | "Explore the secure fortune-app service configuration file" then `cat pods/secure-fortune.yaml` | It is a Pod manifest with two containers and Secret and ConfigMap volumes, not a Service | lab bucket |
| E10 | "Pods ... can be stopped or started for many reasons, like failed liveness or readiness checks" | Liveness restarts the container. A failing readiness probe removes the Pod's IP from the Service EndpointSlices, it does not stop the Pod | https://kubernetes.io/docs/concepts/configuration/liveness-readiness-startup-probes/ |
| E11 | "Currently there are three types" of Service | Four `type` values (ClusterIP, NodePort, LoadBalancer, ExternalName). GKE docs: "There are five types of Services" (adds Headless) | https://kubernetes.io/docs/concepts/services-networking/service/, https://docs.cloud.google.com/kubernetes-engine/docs/how-to/exposing-apps |
| E12 | "NodePort gives each node in the cluster an externally accessible IP" | NodePort "Exposes the Service on each Node's IP at a static port". It assigns no IP. Private nodes have no external IP | k8s service URL, exposing-apps |
| E13 | LoadBalancer "forwards traffic from the Service to Nodes within it" | In GKE it is a regional external passthrough Network Load Balancer. In Autopilot, Dataplane V2 (Cilium) then delivers to Pods | https://docs.cloud.google.com/kubernetes-engine/docs/concepts/service-load-balancer, https://docs.cloud.google.com/kubernetes-engine/docs/concepts/dataplane-v2 |
| E14 | "you choose a port so that health checks are easier to configure later on" | No health check is configured later in this version. The probes of the old monolith version were removed | lab bucket, github.com/googlecodelabs/orchestrate-with-kubernetes |
| E15 | `gcloud compute firewall-rules create allow-fortune-nodeport --allow tcp:31000`, never deleted | Still needed (GKE creates no rule for NodePort). Defaults open it from `0.0.0.0/0` to all instances of the `default` network. Delete it with `gcloud compute firewall-rules delete` | https://docs.cloud.google.com/kubernetes-engine/docs/concepts/firewall-rules, https://docs.cloud.google.com/sdk/gcloud/reference/compute/firewall-rules/create |
| E16 | `gcloud compute instances list` to get a node IP | GKE how-to: `kubectl get nodes --output wide`, works for "an existing Autopilot or Standard cluster" | exposing-apps |
| E17 | `kubectl describe services fortune-app \| grep Endpoints` | "the Endpoints API is now officially deprecated" (1.33). Check `kubectl get endpointslices -l kubernetes.io/service-name=fortune-app` | https://kubernetes.io/blog/2025/04/24/endpoints-deprecation/, https://kubernetes.io/docs/tasks/debug/debug-application/debug-service/ |
| E18 | `kubectl get pods -l "app=fortune-app"`: "you have a Pod running with the fortune-app label" | Two Pods match, `fortune-app` and `secure-fortune` both carry `app: fortune-app` | lab bucket |
| E19 | `ping -c 3 google.com` inside the container | On Autopilot "Autopilot drops the CAP_NET_RAW Linux capability for all containers." "The ping command might fail" | https://docs.cloud.google.com/kubernetes-engine/docs/concepts/autopilot-security |
| E20 | `kubectl create -f` for every object | Imperative object configuration. Production uses `kubectl apply -f` (declarative). Chapter 2 slide #22 promised it here | https://kubernetes.io/docs/concepts/overview/working-with-objects/object-management/ |
| E21 | fortune-app Pod with only `limits` cpu 0.2, memory 20Mi | Autopilot copies limits into requests, then raises requests below the minimum (52 MiB or 512 MiB memory) and fixes the CPU:memory ratio | https://docs.cloud.google.com/kubernetes-engine/docs/concepts/autopilot-resource-requests |
| E22 | `kubectl create secret generic tls-certs --from-file tls/` mounts all four files, including `ca-key.pem`, into nginx | Lab-only shortcut. Docs: "Restrict Secret access to specific containers." A cert plus key fits the `kubernetes.io/tls` type (`kubectl create secret tls`) | https://kubernetes.io/docs/concepts/configuration/secret/ |
| E23 | Link "Kubernetes Engine" to `cloud.google.com/container-engine` | Old product name, renamed in 2017 (chapter 2 O8) | chapter 2 brief |
| E24 | "Replica Sets" | ReplicaSet, one word, as the API kind | https://kubernetes.io/docs/concepts/workloads/controllers/replicaset/ |

Names translator additions for chapter 3: Endpoints to EndpointSlice (1.33). `kubectl run` for Deployments to `kubectl create deployment`. `kubectl create -f` to `kubectl apply -f` in production. Monolith to fortune-app in the lab.

## 5. Bank questions

### Q14 (bank B, verified B, agree)

- Answer: define a Service and call it by name. "When you create a Service, Kubernetes creates a DNS name that internal clients can use to call the Service." (S7). Pods "should be able to find the service by doing a name lookup for my-service", and "These names will resolve to the cluster IP assigned for the Service." (S7). The stem wants the IP: DNS turns the name into the cluster IP.
- A (A record in Cloud DNS): wrong. "El cliente usa el nombre, no registros." Standard uses kube-dns by default. Autopilot uses Cloud DNS, which "automatically manages the DNS records" (S8), so clients still just use the Service name.
- C (GKE Endpoint plus environment variable): wrong. "Endpoints lista Pods y está obsoleto." Variables exist only for Services and need the Service created first (S6, S9).
- D (GKE Endpoint in Cloud DNS): wrong. "Endpoints no es un nombre que se resuelva." Clients resolve the Service, not its EndpointSlices (S5).
- OCR typos: none. "GKE Endpoint" is the exam's own distractor wording (no such product).
- Teach first: Service, ClusterIP, cluster DNS (kube-dns, Cloud DNS for GKE), name format `svc.cluster.local`, namespace, EndpointSlice, environment variable.
- Note for the explanation: in Autopilot the DNS provider is Cloud DNS and still nobody manages records by hand.

### Q194 (bank A, verified A, agree)

- Answer: a Deployment per microservice for replicas, a Service per Deployment, the Service DNS name for calls. Deployment: "You describe a desired state in a Deployment" (chapter 2 K6), `.spec.replicas` "specifies the number of desired Pods" (D3). Service gives "a stable IP address that lasts for the life of the Service" (S1) and a DNS name (S7). The lab is this exact design: nginx calls `auth.default.svc.cluster.local` and `fortune.default.svc.cluster.local`.
- B (Deployment plus Ingress IP): wrong. "Ingress es para HTTP desde fuera del clúster." "Ingress exposes HTTP and HTTPS routes from outside the cluster to services within the cluster." (S11)
- C (bare Pod plus Service): wrong. "Un Pod suelto no mantiene réplicas." "Usually you don't need to create Pods directly" (P4), a ReplicaSet keeps the count (D4).
- D (bare Pod plus Ingress): wrong. "Pod suelto e Ingress externo, dos errores." Combines C and B.
- OCR typos: none.
- Teach first: Deployment, replicas, Service, ClusterIP, Service DNS name, Ingress (one line, depth in chapter 5 exposure block with Q70, Q143, Q180).

### Q291 (bank C, verified C, agree with a note)

- Answer: read the logs of the previous, crashed container. "To learn more about why the Pod failed, view its app logs:" `kubectl logs POD_NAME --previous`. "The --previous flag retrieves logs from the prior, terminated container," (T7). CrashLoopBackOff means "one or more containers are repeatedly starting and then exiting."
- Note: option C prints `kubectl logs POD_NAME` without `--previous` but says "logs of the Pod from previous runs". Plain `kubectl logs` may show nothing: "The current container might be too new to have recorded any logs." The explanation must show `--previous` (`-p`). Whether to add the flag to the option text is the owner's call.
- A (exec into the Pod, read `/var/log/messages`): wrong. "Contenedor caído: exec falla y faltan herramientas." Docs: exec is "insufficient because a container has crashed or a container image doesn't include debugging utilities" (T7). `/var/log/messages` is a host OS log, not the app's stdout (my reading, no doc quote, see UNVERIFIED).
- B (check `roles/artifactregistry.reader`): wrong. "Permisos de registro causan ImagePullBackOff, no crash." A missing Artifact Registry Reader role breaks the image pull (T8). A crash loop means the image already pulled and the container started.
- D (Cloud Logging filter for denied egress to Private Google Access): wrong. "Sin salida a Google falla la descarga." Nodes without external IPs "need Private Google Access" to pull, again an image pull problem (T8).
- OCR typos to fix: "CrashLoopBackoff" to "CrashLoopBackOff". Option A "kubectl exec -it POD_NAME - /bin/bash" to "kubectl exec -it POD_NAME -- /bin/bash" (T3 usage has `--`). Option B "node pool s service account" to "node pool's service account". Option D "cluster�s VPC" to "cluster's VPC".
- Teach first: CrashLoopBackOff, back-off (10 s, 20 s, 40 s, up to 5 min), `kubectl logs` and `--previous`, `kubectl describe` events, `kubectl exec`, ImagePullBackOff, node service account, Artifact Registry Reader, Private Google Access.
- Letters in chapter order Q291, Q14, Q194 give C, B, A. Bank order Q14, Q194, Q291 gives B, A, C. No run of 3 either way.

## 6. Overlap with earlier decks (recall, do not repeat)

Slide numbers as printed today by `inspect_deck.py --index` (module 04 numbers moved since the chapter 2 brief).

Deck 07-kubernetes (chapter 2):
- #10 `c02-recall-k8s`: recall of Deployment, Service, ReplicaSet from modules 01 and 04.
- #16 `c02-objects-recall`: Pod, Deployment, Service in one line each. Notes call the Service "el número de teléfono fijo del marcador" and promise labels, selectors and manifests for chapter 3.
- #19, #20 `c02-reconcile-loop`, `c02-reconcile-extra`: the ReplicaSet replaces a deleted Pod and terminates a bare Pod with the same labels. Recall when teaching selectors (L9).
- #22 `c02-imperative-declarative`: imperative versus declarative, "Declarativo (capítulo 3)", `kubectl apply -f`. Chapter 3 must keep that promise (M3, E20).
- #36 `c02-arm-spot`: `nodeSelector` lines. Same equality-selector idea on nodes (L6).
- #41 `c02-lab-deploy`, #44 `c02-lab-expose`: `kubectl create deployment`, LoadBalancer Service, passthrough NLB. Do not re-teach LoadBalancer basics.
- #42, #43 `c02-pred-port`: port versus targetPort (S4).
- #55 `c02-endpoints`: glossary term "endpoint / endpoints" means control plane endpoints. Chapter 3 needs a different glossary entry (EndpointSlice, "lista de Pods detrás de un Service") and one sentence that says the two are unrelated.

Deck 04-containers (chapter 2):
- #133 `c02-gke-origin`, #134 `c02-gke-architecture`, #135 `c02-k8s-layers-map` (container in Pod in Deployment, Service).
- #136 `c02-k8s-deployment`: FotoLab Deployment YAML with `replicas: 4`. Error to flag to the owner: it writes `selector:` then `role: web` with no `matchLabels`, and the template has no `metadata.labels`, so `apps/v1` would reject it (D1: selector "must match .spec.template.metadata.labels, or it will be rejected"). Chapter 3 should show a valid selector and may point at the fix.
- #137 `c02-k8s-network-storage`: three Service types, Volume, PersistentVolume. Its card "ConfigMaps y Secrets viven mientras el Pod existe" is misleading: ConfigMaps and Secrets are API objects that exist on their own (C1, C2, they must exist before the Pod uses them, C4). Only the mounted volume is tied to the Pod. Flag to the owner.
- #139, #140 `c02-predict-k8s-service`: a Pod dies and changes IP, the Service keeps connections working.

Deck 01-foundations (module-wide numbers):
- #650 `c07-gke-kubectl`: `kubectl apply -f deployment.yaml`, `kubectl get pods`.
- #757 `c08-logging-query`: `kubectl logs` reads one Pod, Cloud Logging queries all. #791 `c08-review-performance`: review with `kubectl logs` and `kubectl exec`.

Deck 05-cloud-run:
- #40 `c01-startup-probes`: probes in Cloud Run YAML (liveness restarts). Recall in one line where H1 appears.

New in chapter 3: manifest anatomy (M1, M2), create versus apply (M3), multi-container Pods and localhost (P1, P2), Secret and ConfigMap volumes (C1 to C5), labels and selectors in depth (L1 to L10), Service types in depth, EndpointSlices, Service DNS (S2 to S10), NodePort firewall (F1, F2), Deployment selector rules and scaling (D1 to D5), port-forward, logs, exec, describe (T1 to T6), CrashLoopBackOff (T7, T8), Autopilot changes to the lab (A1 to A3).

## 7. Proposed analogies and term ownership

One image per concept, all new (none of: helmsman, thermostat, squad versus paying per minute, match day checklist, stadium gates and accredited list, key ring). Chapter 2 notes also used: phone and contacts for kubectl and kubeconfig, a fixed phone number for Service, stadium door versus locker room door for port and targetPort, locker room for node pool, ball types for compute classes, pizza order versus recipe for imperative versus declarative. Avoid reusing those for other concepts.

- Manifest: the league registration form (ficha de inscripción) with four fixed boxes. `apiVersion` is the form version, `kind` the form type (jugador, club), `metadata` the name and stickers, `spec` what you ask for. `status` is what the league writes back.
- Pod with several containers: the radio booth at the field (cabina de transmisión). Narrator and commentator share one booth, one phone line (one IP) and talk without leaving it (localhost). In `secure-fortune`, nginx is the booth assistant who checks credentials (TLS) and passes questions to the narrator.
- Volume from a ConfigMap: the tactics sheet pinned on the booth wall, anyone can read it. Volume from a Secret: a sealed envelope only the booth opens. Base64 is like writing the password backwards, not a lock (C2).
- Labels: training bibs (petos) with written tags, `club=halcones`, `categoria=sub17`. A player can wear several bibs, many players share the same one (L1).
- Selector (`selector_etiquetas`): the coach shouts "peto amarillo Y sub17 al centro". Only players with both tags step forward (AND, no OR, L3). Equality versus set: "categoria in (sub15, sub17)" is "the under-15 or under-17 players", allowed for a Deployment, not for a Service (L6).
- Service: keep the chapter 2 image, the club's fixed phone number. ClusterIP is an internal extension (only from inside the club). NodePort is the same extension number dialable from the office phone of every field. LoadBalancer is the public line with a receptionist. Note: chapter 2 also used a phone for kubectl. If that feels crowded, the alternative is the ticket window (ventanilla) with a fixed number and changing staff.
- EndpointSlice: the switchboard's list of who answers today. When a player is subbed out (Pod gone or not ready), his name leaves the list (S5, H1).
- Firewall rule for NodePort: cutting a numbered gap in the fence (alambrado) of every field for port 31000, open to anyone unless you limit who passes (F2). Close to the stadium gates image: use only if the writer keeps it clearly different.
- port-forward: a walkie-talkie to one player that works only while you hold the button (terminal open, T1).
- logs: the match report (acta). `-f` is the live commentary. `--previous` is the report of the player who was taken off (the crashed container).
- exec: walking into the booth to talk face to face.
- describe: the player's file card with its history of events.
- CrashLoopBackOff: a player who goes in, falls, goes out. The referee waits longer each time before letting him back (10 s, 20 s, 40 s, up to 5 min).
- Deployment and ReplicaSet: extra ticket windows on Sunday. The Deployment is the club's order "keep 3 windows open". The ReplicaSet is the shift supervisor who counts open windows. `kubectl scale` changes the order to 5 for the 16:00 to 20:00 peak.
- Readiness, first look (chapter 5 can reuse it): a player still warming up does not get passes yet. Liveness: the medic checks he is conscious, if not he is replaced.

Term ownership. Chapter 3 owns: manifest, `apiVersion`, `kind`, `metadata`, `spec`, `status`, `kubectl create -f` versus `kubectl apply -f`, Pod in depth, multi-container Pod, sidecar (one line), volume, ConfigMap, Secret, label, label selector, equality-based and set-based selectors, `matchLabels`, `matchExpressions`, annotation (one line), Service in depth, ClusterIP, NodePort, LoadBalancer (recall), ExternalName and headless (one line each), EndpointSlice, Endpoints (deprecated), cluster DNS name of a Service, kube-dns, Cloud DNS for GKE, firewall rule for NodePort, Deployment in depth, ReplicaSet, `replicas`, `pod-template-hash`, `kubectl scale`, port-forward, `kubectl logs`, `kubectl exec`, `kubectl describe`, `kubectl label`, CrashLoopBackOff, ImagePullBackOff (one line), JWT (glossary only).
Recalls from chapter 2: cluster, node, kubectl, kubeconfig, Autopilot, default requests, LoadBalancer basics, port versus targetPort, `nodeSelector`, ReplicaSet reconciliation.
Leaves to chapter 5: probes in depth, rolling updates and rollouts, autoscaling, Ingress and Gateway, PodDisruptionBudget, StatefulSet and storage, Secret Manager add-on in depth.

## 8. Candidate images (do not download yet)

kubernetes.io: "Documentation Distributed under CC BY 4.0", author "The Kubernetes Authors" (confirmed in chapter 2). Google Cloud docs: CC BY 4.0, Google LLC. I rendered each SVG once to check its content.

1. Labels, selector, Service and Deployment. https://kubernetes.io/docs/tutorials/kubernetes-basics/public/images/module_04_labels.svg on https://kubernetes.io/docs/tutorials/kubernetes-basics/expose/expose-intro/. A Service with selector `app=A` routes to three Pods labeled `app: A` inside a Deployment and ReplicaSet, and to one bare Pod `app: A` outside it. A Pod `app: B` is not selected. Best reference for the `selector_etiquetas` slide and for L9. The Service IP in it is `1.1.1.1` (a public address), redraw natively if that distracts.
2. Pod with two containers and a shared volume. https://kubernetes.io/images/docs/pod.svg (alt "Pod creation diagram") on https://kubernetes.io/docs/concepts/workloads/pods/. A File Puller and a Web Server share a Volume inside one Pod, with Content Manager and Consumers outside. Matches P1 to P3.
3. Pods of different shapes. https://kubernetes.io/docs/tutorials/kubernetes-basics/public/images/module_03_pods.svg on https://kubernetes.io/docs/tutorials/kubernetes-basics/explore/explore-intro/. Four Pods, each with its own IP, from one app container to several containers and volumes.
4. Scaling behind a Service. https://kubernetes.io/docs/tutorials/kubernetes-basics/public/images/module_05_scaling2.svg on https://kubernetes.io/docs/tutorials/kubernetes-basics/scale/scale-intro/. "Service A 10.3.250.236" spans four Pods on three nodes, with the Deployment in the middle (`module_05_scaling1.svg` is the before view). Fits D3.
5. Pasada 2 only. GKE subsetting, https://docs.cloud.google.com/static/kubernetes-engine/images/gke-subsetting.svg on https://docs.cloud.google.com/kubernetes-engine/docs/concepts/service-load-balancer. Two internal LoadBalancer Services (`llb-svc-a`, `llb-svc-b`), one NEG each, three nodes, Pods behind node IPs. Shows that the load balancer reaches nodes, then Pods (S10). It is about internal LBs, say so in the caption.

No official diagram exists for ClusterIP versus NodePort versus LoadBalancer on the GKE Service pages I checked (service, exposing-apps). Draw it with native shapes (`flujo` or `comparador`).

## 9. UNVERIFIED items (do not put on slides)

- Whether `kubectl describe service` in kubectl 1.33 or later still prints an `Endpoints:` line. No doc found. Teach `kubectl get endpointslices` instead.
- Whether Autopilot node VMs appear in `gcloud compute instances list`. The docs use `kubectl get nodes --output wide`.
- The exact final requests and limits Autopilot gives the fortune-app Pod (cpu 0.2, memory 20Mi limits only), and the exact warning text it prints.
- Whether the `fortune-app` image contains `ping` or `/bin/sh` at all (the lab says it does, I cannot pull the image).
- That nginx fails at startup with "host not found in upstream" if the `auth` or `fortune` Services do not exist yet, which would make the frontend crash-loop. Plausible `caza_error` for Q291, but no official nginx or Kubernetes sentence found. Test it before using.
- `/var/log/messages` being a host OS log not written by containers (Q291 option A). Use the doc quote about exec being insufficient instead.
- The title of the GKE CrashLoopBackOff page (the fetch did not return the title).
- Node external IPs changing when Autopilot recreates nodes, which would break a NodePort URL. Seen only in a community forum thread.
- The images in the lab bucket working inside the current lab project (only tested from outside, where they are denied).

## 10. Proposed block plan for chapter 3

Slide ids use `c03-`. A `prediccion` at most every 6 slides. Concrete before abstract (REGLA 6). LigaBarrio examples: `marcador`, `auth`, `frontend`, as in the brief. Lab tasks map to the blocks in order.

### Block 1. Del clúster a los manifiestos (Pasada 1)
Goal: read and write a manifest. Lab setup and Tasks 1, 2, 4 (first half).
- `c03-recall`: chapter 2 #16 and #22 in one slide, the promise "declarativo en el capítulo 3".
- `c03-lab-setup` (`terminal_paso`): create-auto `io`, copy files, the nginx quick demo. E1, E2, E5.
- `c03-manifest-anatomy` (`codigo_paso`): `pods/fortune-app.yaml` with focos on `apiVersion`, `kind`, `metadata` (name and labels), `spec`. M1, M2, analogy registration form.
- `c03-pred-status` (prediccion): "who writes `status`?" Answer M1.
- `c03-create-apply` (`antes_despues`): `kubectl create -f` versus `kubectl apply -f`, mixing warning. M3, E20.

### Block 2. Pods por dentro (Pasada 1, Pasada 2 for sidecars and VPC-native)
Goal: one Pod, one IP, several containers, config from outside the image. Lab Tasks 3, 4 and Task 7 first half.
- `c03-pod-shapes`: image 3 or 2. P1, P4, E6.
- `c03-pod-network`: one IP, localhost inside the Pod, nginx to 127.0.0.1:8080. P2, E7, radio booth analogy.
- `c03-configmap-secret` (`tarjetas` or `antes_despues`): ConfigMap versus Secret, 1 MiB, base64 is not encryption, GKE encrypts at rest. C1, C2, C3.
- `c03-secure-pod` (`codigo_paso`): `secure-fortune.yaml`, focos on the two containers, `volumeMounts`, `subPath`, `volumes` with `secret` and `configMap`. C4, C5, E9, E22.
- `c03-pred-subpath` (prediccion): "you edit the ConfigMap, does nginx see it?" Answer C4 (not with subPath).
- `c03-autopilot-adjusts` (Pasada 2, `caza_error`): limits only plus Autopilot minimums. A1, E21.

### Block 3. Hablar con un Pod (Pasada 1, CrashLoopBackOff Pasada 2)
Goal: reach and inspect a Pod without exposing it. Lab Task 5.
- `c03-lab-portforward` (`terminal_paso`): port-forward, curl, login with JWT. T1.
- `c03-lab-logs-exec` (`terminal_paso`): logs, logs -f, exec, ping caveat. T2, T3, A2, E19.
- `c03-describe-events`: what describe shows. T4.
- `c03-crashloop` (`detective_sintomas` from chapter 1 or `arbol_decision`): CrashLoopBackOff versus ImagePullBackOff, `--previous`. T7, T8. Keeps Q291 as the quiz.
- `c03-pred-crash` (prediccion): "the Pod restarts every minute, which command first?"

### Block 4. Etiquetas y selectores (Pasada 1, new slide type `selector_etiquetas`)
Goal: understand how Kubernetes picks Pods without names. Lab Tasks 7 second half and 8.
- `c03-labels-rules` (`tarjetas`): key, prefix, value, 63 characters, reserved prefixes, annotations. L1, L2. Bibs analogy.
- `c03-selector-lab` (`selector_etiquetas`): Pods `fortune-app` (`app=fortune-app`), `secure-fortune` (`app=fortune-app`), plus `auth`, `fortune`, `frontend`. Selector `app=fortune-app,secure=enabled`. Event 1: none lit, 0 endpoints, curl times out. Event 2: `kubectl label pods secure-fortune 'secure=enabled'`, one Pod lit. Event 3 (trap): selector `app=fortune-app` alone lights two Pods, one does not listen on 443. L3, L4, L7, E18, S6.
- `c03-selector-sets` (`selector_etiquetas`, LigaBarrio): Pods of `marcador` labeled by `club`. `club in (halcones, leones)` lights some, `club!=halcones` also lights Pods with no `club` label. Note that a Service cannot use `in`. L4, L5, L6.
- `c03-pred-or` (prediccion): "can one selector say A or B?" Answer L3, no OR.
- `c03-lab-labels` (`terminal_paso`): `-l`, `kubectl label`, `--show-labels`, `get endpointslices`. T5, T6, E17.

### Block 5. Services y el camino del tráfico (Pasada 1 types, Pasada 2 path)
Goal: choose a Service type and know how a request reaches a Pod.
- `c03-service-types` (`comparador` or `flujo`, native shapes): ClusterIP, NodePort, LoadBalancer, plus ExternalName and headless in one line. S1, S2, S3, E11, E12, E13. Phone number analogy.
- `c03-endpointslices`: the list behind a Service, 100 per slice, readiness removes Pods. S5, S6, H1. Disambiguate from chapter 2 #55.
- `c03-service-dns` (`codigo_paso`): `nginx/frontend.conf` upstreams with `.default.svc.cluster.local`, kube-dns versus Cloud DNS. S7, S8, S9. Q14 is quizzed at the end.
- `c03-nodeport-firewall` (`terminal_paso`): rule, node IP, curl, delete the rule, what `0.0.0.0/0` means. F1, F2, E15, E16.
- `c03-traffic-path` (Pasada 2): node, Dataplane V2, NEG, image 5. S10.
- `c03-pred-nodeport` (prediccion): "NodePort created, curl times out, two causes?" (no firewall rule, no matching labels). Both fixes must appear (deck rule on two causes).

### Block 6. Deployments y ReplicaSets (Pasada 1)
Goal: run microservices with replicas and call them by name. Lab Tasks 9 and 10.
- `c03-deployment-yaml` (`codigo_paso`): `deployments/auth.yaml`, focos on `selector.matchLabels` and `template.metadata.labels`, they must match and the selector is immutable. D1. Fixes the module 04 #136 shape.
- `c03-replicaset-hash`: `[DEPLOYMENT-NAME]-[HASH]`, `pod-template-hash`, use Deployments not ReplicaSets. D2, D4.
- `c03-lab-microservices` (`terminal_paso`): auth, fortune, frontend Deployments and Services, frontend LoadBalancer, curl. Section 3.2.
- `c03-scale` (`terminal_paso`): `kubectl get deployments` columns, `kubectl scale deployment/auth --replicas=3`, Sunday ticket windows. D3, D5.
- `c03-anatomy-q194` (`anatomia_pregunta`, own practice): "internal", "number of replicas", "uniform way" map to ClusterIP, Deployment, Service DNS. Keeps Q194 for the quiz.
- `c03-lab-cleanup` and `c03-lab-checklist`: cleanup.sh content, firewall delete, cluster delete, five checkpoints with their real names (E3).

### Block 7. Repaso
Written by the coordinator: `repaso`, one prediction, and the chapter quiz with Q14 (B), Q194 (A), Q291 (C). Q291 needs its four OCR fixes and an explanation that shows `--previous`.
