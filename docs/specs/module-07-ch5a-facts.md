# Module 07 chapter 5, first half: verified facts (probes and lifecycle, scaling, rollouts and disruptions)

Research for the writer brief of `05-exam-gke.json`, blocks 1 to 3 of the chapter (the second half, workloads and storage, teams and security, exposure and service mesh, is researched separately). Facts only, no deck content. Checked on 2026-12-10 against the live official pages (downloaded and read as text, not summarized). Every quote has at most 25 words. Anything not confirmed in an official page is in the UNVERIFIED list.

- Course source: chapter 5 has no lab. The course only mentions these topics in passing: GSP100 intro ("liveness probes for application containers, automatic scaling, rolling updates") and GSP021 (a limits-only Pod and "health checks are easier to configure later on"). See the errata section.
- URL moves found today: the probes concept page now lives at `kubernetes.io/docs/concepts/workloads/pods/probes/`, the HPA page at `kubernetes.io/docs/concepts/workloads/autoscaling/horizontal-pod-autoscale/`. GKE "Performing rolling updates" (`how-to/updating-apps`) now 301-redirects to "Node upgrade strategies". The Architecture Center pages "Application deployment and testing strategies" and "Best practices for building containers" now redirect to the `architecture/application-development` landing page (gone).
- Deck 07 already defines these glossary terms (do not redefine): Pod, Deployment, ReplicaSet, Service, namespace, controlador, requests / request, sin estado, Pub/Sub, nodo, node pool, Autopilot, Standard, compute class, Spot Pod, regional, zonal, endpoint, balanceador de carga, VM, vCPU, GiB.

## 1. Origin facts

Already covered elsewhere, recall only:
- Kubernetes, GKE, Borg, Autopilot launch: deck 07-kubernetes #6 to #8 (chapter 2).
- Release strategies rolling, blue-green, canary, traffic splitting: deck 01-foundations chapter 6, #33 to #35.
- Probes in Cloud Run (startup and liveness): 05-cloud-run #40. SIGTERM and PID 1: 04-containers #64, 05-cloud-run #44.
- Autoscaling in Cloud Run: 05-cloud-run #48 to #54. MIG autoscaling: 01-foundations chapter 7, #10 and #13.

New in this chapter (first time in the guide): HPA, cluster autoscaler, Deployment rolling updates in Kubernetes, startup probe, PodDisruptionBudget.

O1. HPA arrived as beta in Kubernetes 1.1, November 9, 2015. "Kubernetes now has support for horizontal pod autoscaling, meaning your pods can scale up and down based on CPU usage." Same post: "Rolling updates now ensure that updated pods are healthy before continuing the update." https://kubernetes.io/blog/2015/11/kubernetes-1-1-performance-upgrades-improved-tooling-and-a-growing-community/

O2. Deployment objects, Kubernetes 1.2, post by Janet Kuo (Google), April 1, 2016. "Deployment objects automate deploying and rolling updating applications." and "Compared with kubectl rolling-update, Deployment API is much faster, is declarative, is implemented server-side". https://kubernetes.io/blog/2016/04/using-deployment-objects-with/

O3. Cluster autoscaler, Kubernetes 1.3, post by Jerzy Szczepkowski and Marcin Wielgus (Google), July 12, 2016. "In Kubernetes 1.3, we are proud to announce that we have a solution: autoscaling." and "The new Cluster Autoscaling feature together with Horizontal Pod Autoscaler can handle this for you automatically." It ran on "Google Container Engine (GKE)". https://kubernetes.io/blog/2016/07/autoscaling-in-kubernetes/

O4. Startup probe history. Feature gate `StartupProbe`: alpha 1.16 to 1.17, beta 1.18 to 1.19, stable from 1.20 (gate removed after 1.23). https://kubernetes.io/docs/reference/command-line-tools-reference/feature-gates-removed/
- Before it existed, Google's 2018 advice was a long initial delay: "I recommend using the p99 startup time as the initialDelaySeconds" (Sandeep Dinesh, May 4, 2018). https://cloud.google.com/blog/products/containers-kubernetes/kubernetes-best-practices-setting-up-health-checks-with-readiness-and-liveness-probes. This explains distractor B of Q222.

O5. PodDisruptionBudget: "Stable since Kubernetes v1.21". https://kubernetes.io/docs/concepts/workloads/pods/disruptions/

O6. The same problem inside Google (context, not lineage). A Google system for Borg, also named Autopilot (EuroSys 2020), adjusts "both the number of concurrent tasks in a job (horizontal scaling) and the CPU/memory limits for individual tasks (vertical scaling)". Result: "Autopiloted jobs have a slack of just 23%, compared with 46% for manually-managed jobs." https://research.google/pubs/autopilot-workload-autoscaling-at-google-scale/
- Warning for the writer: this Borg "Autopilot" is not GKE Autopilot. Never merge them on a slide. That the Kubernetes VPA descends from it is UNVERIFIED.

Real cases (self-reported figures, say so in notes):

C1. Pokémon GO on GKE (Luke Stone, September 29, 2016). "Pokémon GO's popularity quickly surged player traffic to 50X the initial target, ten times the worst-case estimate." "The application logic for the game runs on Google Container Engine (GKE)". On upgrading during traffic: "Akin to swapping out the plane's engine in-flight, careful measures were taken to avoid disrupting existing players". https://cloud.google.com/blog/products/containers-kubernetes/bringing-pokemon-go-to-life-on-google-cloud

C2. Zee 5, FIFA 2026 on GKE Autopilot (fits LigaBarrio's match-time peaks). Headline: "Scaled backend 10x with GKE Autopilot in a 14-day sprint". "since autoscaling alone is not enough for live events, where traffic can increase sharply within minutes, critical GKE Autopilot services were pre-warmed before kick-off". Then "After the match, the infrastructure was scaled down based on demand". https://cloud.google.com/customers/zee5fifa2026

C3. Official guidance that matches C2 (peak events): "due to the velocity of event traffic, autoscaling might not be able to catch up with demand. So pre-warm resources ahead of time". https://docs.cloud.google.com/support/docs/peak-events/optimize-resources

## 2. Core concepts at beginner level

### 2a. Probes

P1. What a probe is. "A probe is a diagnostic performed periodically by the kubelet on a container." "Kubernetes can restart unhealthy containers or stop sending traffic to containers that are not ready." https://kubernetes.io/docs/concepts/workloads/pods/probes/ (all P1 to P8 from this URL unless noted)

P2. Startup probe. "If a startup probe is configured, Kubernetes does not execute liveness or readiness probes until the startup probe succeeds". "This type of probe is only executed at startup". On failure: "the kubelet kills the container, and the container is subjected to its restart policy."
- When: "Startup probes are useful for Pods that have containers that take a long time to come into service." "Rather than set a long liveness interval, you can configure a separate configuration for probing the container as it starts up".

P3. Liveness probe. "Liveness probes determine when to restart a container." Example: "liveness probes could catch a deadlock, where an application is running, but unable to make progress." "Liveness probes do not wait for readiness probes to succeed."
- Caution: "Incorrect implementation of liveness probes can lead to cascading failures."
- When not needed: if the process can crash on its own, "you do not necessarily need a liveness probe; the kubelet will automatically perform the correct action".

P4. Readiness probe. "Readiness probes determine when a container is ready to accept traffic." On failure: "the EndpointSlice controller removes the Pod's IP address from the EndpointSlices of all Services that match the Pod." "Readiness probes run on the container during its whole lifecycle." Failure keeps it running: "the kubelet continues running the container that failed checks, and also continues to run more probes".
- New Pods: "the Pod will start without receiving any traffic and only start receiving traffic after the probe starts succeeding."

P5. Probes and dependencies (doc conflict, matters for Q211).
- kubernetes.io: "The liveness probe passes when the app itself is healthy, but the readiness probe additionally checks that each required back-end service is available."
- Google (stricter): "Never make any probe logic access other services. It can compromise the lifecycle of your Pod if these services don't respond promptly." https://docs.cloud.google.com/architecture/best-practices-for-running-cost-effective-kubernetes-applications-on-gke
- Teach: liveness checks only the app itself. A database check never goes in liveness.

P6. Four mechanisms. "Each probe must define exactly one of these four mechanisms": `exec`, `grpc`, `httpGet`, `tcpSocket`. httpGet success: "status code greater than or equal to 200 and less than 400." exec success: "exits with a status code of 0" (explain "sale en 0" as "terminó sin errores").

P7. Fields and defaults.
- `initialDelaySeconds`: "Defaults to 0 seconds."
- `periodSeconds`: "Default to 10 seconds. The minimum value is 1."
- `timeoutSeconds`: "Defaults to 1 second."
- `successThreshold`: "Defaults to 1. Must be 1 for liveness and startup Probes."
- `failureThreshold`: "After a probe fails failureThreshold times in a row, Kubernetes considers that the overall check has failed". "Defaults to 3."
- Startup budget: set it "with a failureThreshold * periodSeconds long enough to cover the worst case startup time." Example: "the application will have a maximum of 5 minutes (30 * 10 = 300s) to finish its startup." https://kubernetes.io/docs/tasks/configure-pod-container/configure-liveness-readiness-startup-probes/
- Rule of thumb: "If your container usually starts in more than initialDelaySeconds + failureThreshold × periodSeconds, you should specify a startup probe".
- Common pattern: "use the same low-cost HTTP endpoint as for readiness probes, but with a higher failureThreshold."

P8. GKE trap since 1.35. "Starting in GKE version 1.35, Kubernetes enforces timeouts for commands in the exec field of liveness, readiness, and startup probes." Omitted timeout means one second. https://docs.cloud.google.com/kubernetes-engine/docs/deprecations/exec-probe-timeouts

P9. Readiness probe and the GKE load balancer (Q12). "The GKE Ingress controller creates the health check for the Service's backend service based on the readiness probe used by that Service's serving Pods." "This health check is different from a Kubernetes liveness or readiness probe because the health check is implemented outside of the cluster." Best practice: "Use a BackendConfig CRD to have the most control over the load balancer health check settings." https://docs.cloud.google.com/kubernetes-engine/docs/troubleshooting/ingress-health-checks
- Caveats: "the Pods for an Ingress must exist at the time of Ingress creation." "Changes to a Pod's readinessProbe don't affect the Ingress after it is created." https://docs.cloud.google.com/kubernetes-engine/docs/concepts/ingress
- Google summary: "GKE uses readiness probes to determine when to add Pods to or remove Pods from load balancers." and "GKE uses liveness probes to determine when to restart your Pods." (cost-effective GKE URL above)

### 2b. Pod lifecycle, restarts and shutdown

L1. Pod phases. https://kubernetes.io/docs/concepts/workloads/pods/pod-lifecycle/ (L1 to L3)
- Pending: "This includes time a Pod spends waiting to be scheduled as well as the time spent downloading container images".
- Running: "The Pod has been bound to a node, and all of the containers have been created."
- Succeeded: "All containers in the Pod have terminated in success, and will not be restarted."
- Failed: "at least one container has terminated in failure."
- Unknown: "typically occurs due to an error in communicating with the node".
- Trap: "Make sure not to confuse Status, a kubectl display field for user intuition, with the pod's phase." CrashLoopBackOff and Terminating are Status values, not phases.
- Container states: "There are three possible container states: Waiting, Running, and Terminated."

L2. restartPolicy. Values `Always`, `OnFailure`, `Never`, "The default value is Always." "Deployments typically use restartPolicy: Always (the only allowed value)". Jobs use OnFailure or Never.
- Backoff: "exponential backoff delay (10s, 20s, 40s, …), that is capped at 300 seconds (5 minutes)." Reset: "Once a container has executed for 10 minutes without any problems, the kubelet resets the restart backoff timer".

L3. CrashLoopBackOff. "This indicates that the backoff delay mechanism is currently in effect for a given container that is in a crash loop". Causes listed include application errors, configuration errors, resource constraints and "Container liveness probes or startup probes returning a Failure result". First steps: `kubectl logs <name-of-pod>` and `kubectl describe pod <name-of-pod>`.
- GKE: "it means that one or more containers are repeatedly starting and then exiting." "A CrashLoopBackOff event is often caused by an Out of Memory (OOM) issue." Evidence: `Last State: Terminated` / `Reason: OOMKilled`. Exit code reading: "Exit code 0 indicates a successful exit, which is unexpected for a long-running service". Liveness: after "the default number is three" failures "the kubelet restarts the container, potentially causing a CrashLoopBackOff event". https://docs.cloud.google.com/kubernetes-engine/docs/troubleshooting/crashloopbackoff-events

L4. Lifecycle hooks. https://kubernetes.io/docs/concepts/containers/container-lifecycle-hooks/
- PostStart: "It runs concurrently with the container's ENTRYPOINT (main process)". So "it generally doesn't make sense to use an HTTP hook for PostStart". A hanging PostStart "can prevent the container from transitioning to a running state."
- PreStop: "This hook is called immediately before a container is terminated due to an API request or management event such as a liveness/startup probe failure". "the hook must complete before the TERM signal to stop the container can be sent."
- Shared budget: "This grace period applies to the total time it takes for both the PreStop hook to execute and for the Container to stop normally." Example on the page: grace 60, hook 55 s, stop 10 s, so the container is killed.
- Handlers: Exec, HTTP, Sleep. "If either a PostStart or PreStop hook fails, it kills the Container." Delivery "is intended to be at least once".
- Task page on failure use: preStop "is helpful if the Container is being terminated because of a failure." https://kubernetes.io/docs/tasks/configure-pod-container/attach-handler-lifecycle-event/

L5. Termination flow, step by step. https://kubernetes.io/docs/concepts/workloads/pods/pod-termination/
1. `kubectl delete pod` marks the Pod "Terminating" with "the default grace period (30 seconds)".
2. preStop runs if defined. "The default terminationGracePeriodSeconds setting is 30 seconds." If still running at the end, "the kubelet requests a small, one-off grace period extension of 2 seconds."
3. "The kubelet triggers the container runtime to send a TERM signal to process 1 inside each container."
4. In parallel, endpoints leave traffic: "Terminating endpoints always have their ready status as false ... so load balancers will not use it for regular traffic."
5. "When the grace period expires ... The container runtime sends SIGKILL to any processes still running".

L6. Google shutdown practices (Q211 context). "Don't stop accepting new requests right after SIGTERM." "One common strategy is to execute, in the preStop hook, a sleep of a few seconds to postpone the SIGTERM." "we recommend that you set your application's termination period to less than 10 minutes because Cluster Autoscaler honors it for 10 minutes only." With container-native load balancing, "start failing your readiness probe when you receive a SIGTERM." https://docs.cloud.google.com/architecture/best-practices-for-running-cost-effective-kubernetes-applications-on-gke

L7. One application per container (Q85). "A container works best when a single application runs inside it." "do not run PHP and MySQL in the same container: it's harder to debug, Linux signals will not be properly handled". https://cloud.google.com/blog/products/containers-kubernetes/7-best-practices-for-building-containers (Théo Chamley, July 10, 2018). Docker: "Each container should have only one concern." and a web stack "might consist of three separate containers". https://docs.docker.com/build/building/best-practices/

### 2c. Requests, limits and Pod scaling

S1. Requests and limits (recall chapter 2 #31 for requests, define limit here). "the kube-scheduler uses this information to decide which node to place the Pod on." "the kubelet enforces those limits so that the running container is not allowed to use more of that resource than the limit". CPU: "cpu limits are enforced by CPU throttling." Memory: "memory limits are enforced by the kernel with out of memory (OOM) kills." Limit only: "Kubernetes copies the limit you specified and uses it as the requested value". Units: "0.1 is equivalent to the expression 100m". https://kubernetes.io/docs/concepts/configuration/manage-resources-containers/
- Autopilot: with limits and no requests, "Autopilot sets requests to the value of limits, which is the default Kubernetes behavior." "If your requests are less than the minimum, Autopilot automatically modifies your workload configuration". https://docs.cloud.google.com/kubernetes-engine/docs/concepts/autopilot-resource-requests

S2. Horizontal versus vertical. "Horizontal scaling means that the response to increased load is to deploy more Pods." Vertical "would mean assigning more resources (for example: memory or CPU) to the Pods that are already running". https://kubernetes.io/docs/concepts/workloads/autoscaling/horizontal-pod-autoscale/

S3. HPA in GKE. https://docs.cloud.google.com/kubernetes-engine/docs/concepts/horizontalpodautoscaler (S3 to S5)
- Metrics: actual resource usage ("CPU or memory usage exceeds a target threshold"), custom metrics ("any metric reported by a Kubernetes object in a cluster"), external metrics ("a metric from an application or service outside your cluster").
- Pub/Sub example on the page: "when a workload ingests Pub/Sub requests, you can configure a HorizontalPodAutoscaler to add Pods above a queue threshold".
- Nodes untouched: "Horizontal Pod autoscaling doesn't change the number of nodes in a GKE cluster."
- Requests are mandatory for percentages: "Otherwise, the horizontal Pod autoscaler cannot perform the calculations it needs to, and takes no action related to that metric."

S4. HPA rules that decide the number. Formula: `desiredReplicas = ceil[currentReplicas × (currentMetricValue / desiredMetricValue)]`, example "if the current metric value is 200m, and the desired value is 100m, the number of replicas will be doubled". Loop period "the default interval is 15 seconds". https://kubernetes.io/docs/concepts/workloads/autoscaling/horizontal-pod-autoscale/
- GKE: tolerance "no scaling action is taken if the ratio of the current metric value to the target metric value is within 10% of 1.0." Scale-down window "defaults to 300 seconds (five minutes) in GKE." Several metrics: "The largest scale is selected for the autoscale action." Missing metric: "still scales up based on the largest size calculated, but does not scale down."
- GKE 1.37 or later can scale to and from zero replicas with HPA.
- Trap: "it is recommended that the value of spec.replicas of the Deployment and / or StatefulSet be removed from their manifest(s)", otherwise each apply resets the count. https://kubernetes.io/docs/concepts/workloads/autoscaling/horizontal-pod-autoscale/

S5. Custom versus external metrics. "A custom metric is reported from your application running in Kubernetes." "An external metric is reported from an application or service not running on your cluster, but whose performance impacts your Kubernetes application." "you can autoscale on any metric in Cloud Monitoring, including Pub/Sub or Dataflow." Recommended source: "We recommend that you use Managed Service for Prometheus to create and manage custom metrics." https://docs.cloud.google.com/kubernetes-engine/docs/concepts/custom-and-external-metrics
- Pub/Sub backlog metric: "the number of unacknowledged messages remaining in a Pub/Sub subscription." Trade-off: "This can effectively reduce latency before it becomes a problem, but might use relatively more resources than autoscaling based on CPU utilization." https://docs.cloud.google.com/kubernetes-engine/docs/tutorials/autoscaling-metrics

S6. Schedule-based cron metrics (Preview, Pasada 2, mark the badge). "You can define schedule-based cron metrics in an AutoscalingMetric custom resource to scale workloads on recurring schedules without querying Monitoring." Requires "GKE version 1.37.2-gke.1325000 or later." With CPU in the same HPA: "combining both metric types sets a scheduled replica floor and lets load trigger higher scale-ups." https://docs.cloud.google.com/kubernetes-engine/docs/how-to/autoscale-using-metrics. Fits LigaBarrio's Sunday 16:00 to 20:00 window and C2/C3 pre-warming.

S7. VPA in GKE. https://docs.cloud.google.com/kubernetes-engine/docs/concepts/verticalpodautoscaler (S7 and S8)
- What: it can "generate resource recommendations or automatically adjust Pod requests and limits". "For workloads that experience sudden spikes in traffic or demand, scale replica counts with horizontal Pod autoscaling instead."
- "Vertical Pod autoscaling is enabled by default in Autopilot clusters."
- Modes: Auto (Recreate), the default, "evicts a Pod if it needs to change the Pod's resource requests". Initial "only assigns resource requests on Pod creation and never changes them later." InPlaceOrRecreate (Preview, 1.34.0-gke.2201000 and later) "aims to reduce service disruption by attempting to update Pod resources without re-creating the Pod." Off: "doesn't automatically apply any changes to a Pod. You can still view recommended values". There is no mode called "Recommendation" (Q198 option B means Off).
- Timing: "In Auto or Recreate mode, updates usually happen after a Pod is at least 24 hours old".

S8. VPA limits. "Use horizontal Pod autoscaling for workloads with sudden spikes in demand." "Vertical Pod autoscaling is designed for steady-state rightsizing and is not a solution for sudden, short-lived resource spikes." With HPA: "don't use the horizontal Pod autoscaler together with standard vertical Pod autoscaler on CPU or memory" (HPA concept page), unless HPA rightsizing with VPA (Preview) or multidimensional Pod autoscaling. VPA plus HPA on custom or external metrics is allowed. Also "not ready for use with JVM-based workloads".

### 2d. Node scaling

N1. Cluster autoscaler (Standard). "The cluster autoscaler adds nodes when unschedulable Pods need capacity and removes underutilized nodes to help to reduce compute costs." It works "per node pool" with "a minimum and maximum size". It decides on requests: "based on the resource requests (rather than actual resource utilization) of Pods". https://docs.cloud.google.com/kubernetes-engine/docs/concepts/cluster-autoscaler (N1 and N2)
- In Autopilot, "GKE automatically provisions and scales node pools through node pool auto-creation without manual node management."

N2. Node pools are managed instance groups, but do not autoscale them yourself. It resizes "by adding or removing virtual machine (VM) instances in the underlying Compute Engine Managed Instance Group (MIG)". "Don't enable Compute Engine autoscaling for managed instance groups for your cluster nodes." Zones, for MIGs of one node pool with the same instance type: "the cluster autoscaler attempts to keep these managed instance group sizes balanced when scaling up." "Cluster autoscaler only balances across zones during a scale-up event."

N3. Node pool auto-creation (current name). "Node pool auto-creation is an extension of the GKE cluster autoscaler". It lets GKE "create new node pools in your cluster that meet the requirements of your workloads." For Standard. Two enablement methods: workload-level with ComputeClasses (recommended) and cluster-level, still called "node auto-provisioning". https://docs.cloud.google.com/kubernetes-engine/docs/concepts/node-auto-provisioning (page title "About node pool auto-creation")

N4. How Autopilot scales. "GKE automatically provisions new nodes for those Pods, and automatically expands the resources in your existing nodes based on need." "In Autopilot, GKE automatically scales your nodes based on the number of Pods in your cluster." Empty cluster: "Autopilot automatically scales the cluster down to zero nodes" after "three hours" by default. Best practice: use HPA for Pods. https://docs.cloud.google.com/kubernetes-engine/docs/concepts/autopilot-overview

N5. Zones (Q203). "by default, regional clusters are created as multi-zonal clusters, so worker nodes are distributed across multiple zones in a region." Standard after an outage: "you must rebalance nodes manually or by using the cluster autoscaler." https://docs.cloud.google.com/kubernetes-engine/docs/concepts/regional-clusters. Multi-zonal: "all of the node pools are replicated to those zones automatically." https://docs.cloud.google.com/kubernetes-engine/docs/concepts/node-pools

N6. Service types for Q106 (recall chapter 3). ClusterIP: "Choosing this value makes the Service only reachable from within the cluster. This is the default". NodePort: "Exposes the Service on each Node's IP at a static port". https://kubernetes.io/docs/concepts/services-networking/service/

### 2e. Rollouts (rules for `rollout_en_vivo`)

R1. Strategies. "RollingUpdate" is the default. Recreate: "All existing Pods are killed before new ones are created". https://kubernetes.io/docs/concepts/workloads/controllers/deployment/ (R1 to R8)

R2. maxUnavailable: "the maximum number of Pods that can be unavailable during the update process." "The absolute number is calculated from percentage by rounding down." "The value cannot be 0 if .spec.strategy.rollingUpdate.maxSurge is 0. The default value is 25%."

R3. maxSurge: "the maximum number of Pods that can be created over the desired number of Pods." "The absolute number is calculated from the percentage by rounding up." "The value cannot be 0 if maxUnavailable is 0." Default 25%.

R4. What the defaults give. "it ensures that at least 75% of the desired number of Pods are up (25% max unavailable)." "it ensures that at most 125% of the desired number of Pods are up (25% max surge)." For 3 replicas: "It makes sure that at least 3 Pods are available and that at max 4 Pods in total are available." For 4 replicas: "the number of Pods would be between 3 and 5." Behavior: "It does not kill old Pods until a sufficient number of new Pods have come up".

R5. Exact rules per step, derived from R2 to R4 (arithmetic, check against the template limits):
- Allowed total = replicas + maxSurge. Minimum available (Ready old or new) = replicas minus maxUnavailable.
- 3 replicas, defaults: maxSurge = ceil(0.75) = 1, maxUnavailable = floor(0.75) = 0. Same as Q20 answer B. Total at most 4, always 3 available.
- 4 replicas, defaults: maxSurge 1, maxUnavailable 1. Between 3 and 5 Pods (R4 quote).
- 3 replicas, maxSurge 0 and maxUnavailable 1 (Q20 option A): total at most 3, at least 2 available. An old Pod leaves before a new one exists.
- Recreate with 3 replicas: 0 available during the swap. In the template this is `max_surge` 0 and `max_unavailable` 3 (a drawing choice, Recreate has no such fields).
- "Available" means Ready: "minReadySeconds ... defaults to 0 (the Pod will be considered available as soon as it is ready)." A creating or terminating Pod is not available (terminating endpoints are not ready, L5).
- Terminating Pods may exceed the total briefly: "the total number of all pods can temporarily exceed .spec.replicas." Show "terminando" and the next "creando" on separate rows to stay within `replicas + max_surge` chips.

R6. A bad version stops the rollout. Example on the page: one new Pod in `ImagePullBackOff`, three old Pods still Running. "The Deployment controller stops the bad rollout automatically, and stops scaling up the new ReplicaSet." No automatic rollback: "Kubernetes takes no action on a stalled Deployment other than to report a status condition with reason: ProgressDeadlineExceeded." `progressDeadlineSeconds` "defaults to 600". `kubectl rollout status` "returns a non-zero exit code if the Deployment has exceeded the progression deadline."

R7. Revisions and rollback. "the new revision is created if and only if the Deployment's Pod template (.spec.template) is changed". Scaling does not create a revision. `revisionHistoryLimit` default: "By default, 10 old ReplicaSets will be kept". Setting it to 0 means "a new Deployment rollout cannot be undone". CHANGE-CAUSE comes from the annotation `kubernetes.io/change-cause`. "the --record flag ... is deprecated and will be removed in a future release." `kubectl rollout pause` and `resume` group several template edits.

R8. Proportional scaling (Pasada 2). When an autoscaler scales a Deployment mid-rollout, "the Deployment controller balances the additional replicas in the existing active ReplicaSets". Page example: 10 replicas, maxSurge 3, maxUnavailable 2, scaled to 15: "3 replicas are added to the old ReplicaSet and 2 replicas are added to the new ReplicaSet."

R9. Canary with plain Kubernetes. Two Deployments share a Service label, `track: stable` and `track: canary`. "With this ratio, approximately 25% of traffic goes to the canary and 75% to the stable version." (3 stable, 1 canary). https://kubernetes.io/docs/tutorials/stateless-application/canary-deployment/ (added July 2026). The exact percent needs a mesh or Gateway: Istio uses "a sequence of routing rules that redirect a percentage of traffic". https://istio.io/latest/docs/tasks/traffic-management/traffic-shifting/. "Anthos Service Mesh and Traffic Director are now Cloud Service Mesh." and it can "Create canary and blue-green deployments." https://docs.cloud.google.com/service-mesh/docs/overview (mesh detail belongs to the second half)

R10. Cloud Deploy (recall module 01 chapter 6). Two strategies only: Standard ("there is no splitting between the old and new versions") and Canary ("A canary deployment reduces the risk of introducing changes by reducing the number of users likely to be affected by a bug"). https://docs.cloud.google.com/deploy/docs/deployment-strategies

### 2f. Disruptions and node upgrades

D1. Voluntary versus involuntary. Involuntary examples: "a hardware failure of the physical machine backing the node", "a kernel panic". Voluntary examples: "updating a deployment's pod template causing a restart" and "Draining a node for repair or upgrade." https://kubernetes.io/docs/concepts/workloads/pods/disruptions/ (D1 and D2)

D2. PodDisruptionBudget. "A PDB limits the number of Pods of a replicated application that are down simultaneously from voluntary disruptions." "A web front end might want to ensure that the number of replicas serving load never falls below a certain percentage of the total." Tools must use the Eviction API, for example `kubectl drain`. Bypass: "deleting deployments or pods bypasses Pod Disruption Budgets." "Involuntary disruptions cannot be prevented by PDBs; however they do count against the budget."
- Rollouts, doc conflict (Q224): kubernetes.io says "workload resources (such as Deployment and StatefulSet) are not limited by PDBs when doing rolling upgrades." Google says "the defined disruption budget is respected at rollouts, node upgrades, and at any autoscaling activities." https://docs.cloud.google.com/architecture/best-practices-for-running-cost-effective-kubernetes-applications-on-gke. Safe teaching: maxSurge and maxUnavailable control the rollout itself, the PDB guards evictions (drains, upgrades, scale-down) that may happen at the same time.

D3. PDB fields. One of `minAvailable` or `maxUnavailable` ("You can specify only one"). Percentages: "Kubernetes rounds up to the nearest integer" (7 Pods at minAvailable 50% means 4). Recommended: "The use of maxUnavailable is recommended as it automatically responds to changes in the number of replicas". Stateless front ends: "Concern: don't reduce serving capacity by more than 10%. Solution: use PDB with minAvailable 90% for example." Zero evictions block drains: "the drain never completes." https://kubernetes.io/docs/tasks/run-application/configure-pdb/
- Google: "it's a best practice to define a Pod Disruption Budget for every application." (cost-effective GKE URL)

D4. Node surge upgrades, Standard. "Nodes are upgraded in a rolling window." Steps: "Provision a new node.", "Wait for the new node to be ready.", cordon, then drain "respecting PodDisruptionBudget and GracefulTerminationPeriod settings for up to one hour. After one hour, any remaining Pods are forcefully evicted". Default profile: "Balanced (Default)" is `maxSurge=1 maxUnavailable=0`. Blue-green node upgrades keep old nodes "available for rolling back". https://docs.cloud.google.com/kubernetes-engine/docs/concepts/node-pool-upgrade-strategies
- Naming trap: node surge upgrades use the words maxSurge and maxUnavailable for nodes, Deployment rollouts use them for Pods.

D5. Autopilot upgrades. "GKE uses surge upgrades for Autopilot nodes, upgrading up to 20 nodes in a group at the same time." During the drain "PodDisruptionBudget is respected for 1 hour." and terminationGracePeriodSeconds "is limited to 10 minutes (600 seconds) for most Pods except for Spot Pods, which are limited to 25 seconds." Bare Pods: "Kubernetes ignores any Pods that aren't managed by a workload controller." https://docs.cloud.google.com/kubernetes-engine/docs/concepts/cluster-upgrades-autopilot
- Long jobs on Autopilot: the `cluster-autoscaler.kubernetes.io/safe-to-evict=false` annotation, "Pods are protected from eviction caused by node auto-upgrades or scale-down events for up to seven days." https://docs.cloud.google.com/kubernetes-engine/docs/concepts/autopilot-overview

## 3. Current commands and manifests (exactly as the docs show them)

Probes, from https://kubernetes.io/docs/concepts/workloads/pods/probes/ (container part):
```
    startupProbe:
      httpGet:
        path: /healthz
        port: 8080
      failureThreshold: 30
      periodSeconds: 10
    livenessProbe:
      httpGet:
        path: /healthz
        port: 8080
      initialDelaySeconds: 10
      periodSeconds: 5
      timeoutSeconds: 3
      failureThreshold: 3
    readinessProbe:
      httpGet:
        path: /readyz
        port: 8080
      periodSeconds: 5
```
The full example is a Pod `probe-example` with image `registry.k8s.io/e2e-test-images/agnhost:2.66.1` and `containerPort: 8080`. For LigaBarrio, swap only the image for `us-central1-docker.pkg.dev/PROJECT_ID/liga/marcador:TAG` and keep the probe block.

Lifecycle hooks, from https://kubernetes.io/docs/tasks/configure-pod-container/attach-handler-lifecycle-event/:
```
apiVersion: v1
kind: Pod
metadata:
  name: lifecycle-demo
spec:
  containers:
  - name: lifecycle-demo-container
    image: nginx
    lifecycle:
      postStart:
        exec:
          command: ["/bin/sh", "-c", "echo Hello from the postStart handler > /usr/share/message"]
      preStop:
        exec:
          command: ["/bin/sh","-c","nginx -s quit; while killall -0 nginx; do sleep 1; done"]
```
`terminationGracePeriodSeconds` goes in the Pod `spec` (default 30). Avoid showing a value without a reason, docs advise less than 10 minutes (L6).

CrashLoopBackOff diagnosis (GKE troubleshooting and pod-lifecycle pages):
```
kubectl describe pod POD_NAME
kubectl logs POD_NAME --previous
```

HPA on CPU, from https://docs.cloud.google.com/kubernetes-engine/docs/how-to/horizontal-pod-autoscaling:
```
apiVersion: autoscaling/v2
kind: HorizontalPodAutoscaler
metadata:
  name: nginx
spec:
  scaleTargetRef:
    apiVersion: apps/v1
    kind: Deployment
    name: nginx
  # Set the minimum and maximum number of replicas the Deployment can scale to.
  minReplicas: 1
  maxReplicas: 10
  metrics:
  - type: Resource
    resource:
      # The target average CPU utilization percentage across all Pods.
      name: cpu
      target:
        type: Utilization
        averageUtilization: 50
```
```
kubectl apply -f nginx-hpa.yaml
kubectl get hpa
kubectl get hpa nginx -o yaml
```
Imperative form, flag conflict: the GKE page shows `kubectl autoscale deployment nginx --cpu-percent=50 --min=1 --max=10`. The kubectl v1.37 reference lists only `--cpu`, for example `kubectl autoscale deployment bar --min=2 --max=8 --cpu=60% --memory=70%` (https://kubernetes.io/docs/reference/kubectl/generated/kubectl_autoscale/). Prefer the YAML on slides.

HPA on the Pub/Sub backlog, from https://docs.cloud.google.com/kubernetes-engine/docs/tutorials/autoscaling-metrics:
```
apiVersion: autoscaling/v2
kind: HorizontalPodAutoscaler
metadata:
  name: pubsub
spec:
  minReplicas: 1
  maxReplicas: 5
  metrics:
  - external:
      metric:
       name: pubsub.googleapis.com|subscription|num_undelivered_messages
       selector:
         matchLabels:
           resource.labels.subscription_id: echo-read
      target:
        type: AverageValue
        averageValue: 2
    type: External
  scaleTargetRef:
    apiVersion: apps/v1
    kind: Deployment
    name: pubsub
```
The indentation under `metric:` is uneven on the page itself (7 spaces). It is valid YAML, keep it or normalize to 8 spaces and say so in notes.

Disable HPA scale-down, from the kubernetes.io HPA page:
```
behavior:
  scaleDown:
    selectPolicy: Disabled
```

Cron metric (Preview), from https://docs.cloud.google.com/kubernetes-engine/docs/how-to/autoscale-using-metrics:
```
apiVersion: autoscaling.gke.io/v1beta1
kind: AutoscalingMetric
metadata:
  name: scheduled-replicas
  namespace: default
spec:
  metrics:
  - cron:
      name: weekday-baseline
      timeZone: "America/New_York"
      outScheduleValue: 1
      schedules:
      - start: "0 12 * * 5"
        end: "0 14 * * 5"
        value: 15
      - start: "0 8 * * 1-5"
        end: "0 18 * * 1-5"
        value: 10
```
(Block checked character by character against the page's code block.) LigaBarrio adaptation, values only: one schedule `start: "0 16 * * 0"`, `end: "0 20 * * 0"`. The page requires the HPA target `type: AverageValue` with `averageValue: "1"` so the value maps to replicas, and warns "don't use the type: Value setting for cron metrics". Time zone for the case: an IANA name, which zone is a case decision.

VPA recommendations only, from https://docs.cloud.google.com/kubernetes-engine/docs/how-to/vertical-pod-autoscaling:
```
apiVersion: autoscaling.k8s.io/v1
kind: VerticalPodAutoscaler
metadata:
  name: my-rec-vpa
spec:
  targetRef:
    apiVersion: "apps/v1"
    kind:       Deployment
    name:       my-rec-deployment
  updatePolicy:
    updateMode: "Off"
```
Standard only (Autopilot has it on): `gcloud container clusters update CLUSTER_NAME --enable-vertical-pod-autoscaling`

Cluster autoscaler on a new Standard cluster, from https://docs.cloud.google.com/kubernetes-engine/docs/how-to/cluster-autoscaler:
```
gcloud container clusters create my-cluster --enable-autoscaling \
    --num-nodes=30 \
    --min-nodes=15 --max-nodes=50 \
    --location=us-central1
```
`--min-nodes` and `--max-nodes` are per zone ("increase the node pool to a maximum of 50 nodes per zone"). `--total-min-nodes` and `--total-max-nodes` set totals and are mutually exclusive with them.

Rolling update strategy, from the Deployment page (its YAML uses one-space indentation under `spec`, kept here):
```
 strategy:
   type: RollingUpdate
   rollingUpdate:
     maxSurge: 1
     maxUnavailable: 1
```
For Q20 the fragment is the same with `maxUnavailable: 0`.

Rollout commands, from https://kubernetes.io/docs/concepts/workloads/controllers/deployment/:
```
kubectl set image deployment/nginx-deployment nginx=nginx:1.16.1
kubectl rollout status deployment/nginx-deployment
kubectl rollout history deployment/nginx-deployment
kubectl rollout history deployment/nginx-deployment --revision=2
kubectl rollout undo deployment/nginx-deployment
kubectl rollout undo deployment/nginx-deployment --to-revision=2
kubectl annotate deployment/nginx-deployment kubernetes.io/change-cause="image updated to 1.16.1"
kubectl rollout pause deployment/nginx-deployment
kubectl rollout resume deployment/nginx-deployment
kubectl scale deployment/nginx-deployment --replicas=10
```
Documented outputs: `Waiting for rollout to finish: 2 out of 3 new replicas have been updated...` then `deployment "nginx-deployment" successfully rolled out`. Stalled: `error: deployment "nginx" exceeded its progress deadline` (exit status 1). Progress deadline: `kubectl patch deployment/nginx-deployment -p '{"spec":{"progressDeadlineSeconds":600}}'`.

Canary with two Deployments, from https://kubernetes.io/docs/tutorials/stateless-application/canary-deployment/: stable `replicas: 3` with labels `app.kubernetes.io/name: rollout-demo` and `track: stable`, canary `replicas: 1` with `track: canary`, one `ClusterIP` Service selecting only `app.kubernetes.io/name: rollout-demo`. Promotion: `kubectl scale deployment/rollout-demo-canary --replicas=2`. The tutorial image is `gcr.io/google-samples/hello-app:2.0`. In the deck use the Artifact Registry path `us-docker.pkg.dev/google-samples/containers/gke/hello-app:2.0` (chapter 2 errata E7, path pattern confirmed for 1.0, version 2.0 there is UNVERIFIED) or LigaBarrio's own image.

PodDisruptionBudget, from https://kubernetes.io/docs/tasks/run-application/configure-pdb/:
```
apiVersion: policy/v1
kind: PodDisruptionBudget
metadata:
  name: zk-pdb
spec:
  minAvailable: 2
  selector:
    matchLabels:
      app: zookeeper
```
```
kubectl apply -f mypdb.yaml
kubectl get poddisruptionbudgets
```
Output columns: `NAME MIN AVAILABLE MAX UNAVAILABLE ALLOWED DISRUPTIONS AGE`.

## 4. Errata for the course text, and doc conflicts

Course text (chapter 5 has no lab, these rows touch its topics):

| # | Course says | Current fact | URL |
|---|---|---|---|
| E15 | GSP100 links "Automatic scaling" of the node count to `cloud.google.com/kubernetes-engine/docs/cluster-autoscaler` | The URL redirects to "About GKE cluster autoscaling", which is for Standard node pools. In Autopilot "GKE automatically scales your nodes based on the number of Pods" | https://docs.cloud.google.com/kubernetes-engine/docs/concepts/cluster-autoscaler, https://docs.cloud.google.com/kubernetes-engine/docs/concepts/autopilot-overview |
| E16 | GSP021 "In this lab, you choose a port so that health checks are easier to configure later on." | The lab never configures health checks. Health is declared per container with `readinessProbe` and `livenessProbe`. GKE Ingress builds the load balancer check from the readiness probe or a BackendConfig | https://kubernetes.io/docs/concepts/workloads/pods/probes/, https://docs.cloud.google.com/kubernetes-engine/docs/troubleshooting/ingress-health-checks |
| E17 | GSP021 `fortune-app` Pod sets only `resources.limits` (`cpu: 0.2`, `memory: "20Mi"`) | With limits only, "Autopilot sets requests to the value of limits". Requests below the Autopilot minimum are raised automatically. HPA percentages and the cluster autoscaler both read requests, so set them explicitly | https://docs.cloud.google.com/kubernetes-engine/docs/concepts/autopilot-resource-requests, https://kubernetes.io/docs/concepts/configuration/manage-resources-containers/ |
| E18 | GSP021 "you can scale the number of Pods by changing the number specified in the Replicas field" | Still true. With an HPA, remove `spec.replicas` from the manifest, or every apply resets the count | https://kubernetes.io/docs/concepts/workloads/autoscaling/horizontal-pod-autoscale/ |

Doc conflicts and moved pages (for notes, never on a slide as fact):
- `kubectl autoscale`: GKE how-to and the kubernetes.io Deployment page use `--cpu-percent`, the kubectl v1.37 reference lists only `--cpu`.
- GKE HPA how-to note says "This example uses apiVersion: autoscaling/v1" above a manifest that is `autoscaling/v2`.
- PDB during rollouts: kubernetes.io versus Google cost guide (D2).
- Probes and other services: kubernetes.io allows back-end checks in readiness, Google says never (P5).
- Spot Pods: 15 seconds on preemption (chapter 2 CC4) and 25 seconds during an Autopilot upgrade drain (D5). Different events, not a contradiction.
- Module 01 chapter 6 (`content/01-foundations/06-deploying.json`, 10 citations) cites `cloud.google.com/architecture/application-deployment-and-testing-strategies`, which now redirects to the `architecture/application-development` landing page. Flag to the owner.
- The 2018 Google blog says "Kubernetes does not wait for the preStop hook to finish". Current docs: the hook "must complete before the TERM signal ... can be sent", and the grace period runs from before the hook. Use the current docs.

## 5. Bank questions

Suggested quiz order for this half that keeps REGLA 8 (no run of 3 letters): Q12 B, Q106 C, Q222 A, Q146 C, Q85 A, Q198 C, Q20 B, Q203 A,C, Q211 B, Q224 A, Q239 C, Q324 C. Inside the scaling block alone the bank letters are C, C, C, A+C, so the scaling questions must be interleaved with the others or placed apart.

### Q12 (bank B, verified B, agree)
Stem: HTTP health check at `/healthz`, decide whether the load balancer routes traffic to the Pod. Options are images (OCR correct, checked visually): A `livenessProbe`, B `readinessProbe`, C `loadbalancerHealthCheck`, D `healthCheck`, all with `httpGet`, `path: /healthz`, `port: 80`. Images carry a third-party watermark: retype the YAML, never reuse the images.
- B right: "Readiness probes determine when a container is ready to accept traffic." and GKE Ingress "creates the health check ... based on the readiness probe" (P4, P9).
- A: reinicia el contenedor, no quita tráfico.
- C: campo inexistente en la especificación del contenedor.
- D: campo inexistente, solo existen tres sondas.
- Teach first: Pod spec, probe, readiness versus liveness, load balancer health check, Ingress (one line, second half owns it).

### Q85 (bank A, verified A, agree)
- A right: "A container works best when a single application runs inside it." and "do not run PHP and MySQL in the same container" (L7). Probes give the restart and traffic decisions (P3, P4).
- B: varios procesos en un contenedor, señales mal manejadas.
- C: un script no reemplaza al orquestador.
- D: procesos en segundo plano, PID 1 sin señales.
- Note: on GKE, MySQL as a container is a stateful workload (second half). Do not add Cloud SQL as the answer, it is not an option.
- Teach first: container, process, PID 1, probe. Recall 04-containers #64.

### Q211 (bank B, verified B, agree with a flag)
- B right by mechanics: only a failing liveness probe triggers a restart, and preStop runs "before a container is terminated due to ... a liveness/startup probe failure" (L4). Task page: preStop "is helpful if the Container is being terminated because of a failure."
- Flag for the explanation: Google says "Never make any probe logic access other services." (P5). Say in the explanation that the exam wants B, and that in practice a dependency check belongs in readiness and the liveness probe checks only the app. Not obsolete, B is still the only option that does what the stem asks.
- A: los Jobs corren aparte, no vigilan el contenedor.
- C: postStart corre una sola vez al iniciar.
- D: initContainer corre antes de arrancar, una vez.
- OCR fixes: "Prestop" (B and D) to "PreStop", "PostStart" is fine as the hook name. YAML fields are `postStart` and `preStop`.
- Teach first: liveness probe, restart, lifecycle hook, preStop, postStart, init container (one line), Job (one line), SIGTERM, grace period.

### Q222 (bank A, verified A, agree)
- A right: "If a startup probe is configured, Kubernetes does not execute liveness or readiness probes until the startup probe succeeds" and use it "Rather than set a long liveness interval" (P2).
- B: retraso fijo falla si el arranque varía. The docs still list initialDelaySeconds as an option, so the explanation must say "variable startup" is the key word. Origin: 2018 advice (O4).
- C: más CPU no detiene la sonda de vida.
- D: readiness no evita reinicios por liveness, "Liveness probes do not wait for readiness probes to succeed."
- Teach first: startup probe, failureThreshold times periodSeconds, initialDelaySeconds.

### Q106 (bank C, verified C, agree)
- C right: HPA adds Pods for load, and ClusterIP "makes the Service only reachable from within the cluster" (S2, N6). VPA: "For workloads that experience sudden spikes in traffic or demand, scale replica counts with horizontal Pod autoscaling instead." (S7)
- A: VPA no reacciona rápido a picos.
- B: VPA lento y NodePort expone en cada nodo.
- D: NodePort abre un puerto en cada nodo.
- Teach first: HPA, VPA, replica, ClusterIP, NodePort (recall chapter 3).

### Q146 (bank C, verified C, agree)
- C right: CPU is built in, "horizontal Pod autoscaling, which can scale Pods based on the built-in CPU and memory metrics" (N4 best practice, S3). Fewest changes.
- A: VPA cambia tamaño, no cantidad de Pods.
- B: VPA y métrica propia, doble cambio.
- D: métrica personalizada exige exportarla primero (S5, Managed Service for Prometheus or Cloud Monitoring).
- OCR fixes: "duster" to "cluster", "CPU toad" to "CPU load", "Company�s" to "Company's".
- Teach first: HPA, CPU utilization target, request (needed for percentages, S3), custom metric.

### Q198 (bank C, verified C, agree)
- C right: Pub/Sub is outside the cluster, "An external metric is reported from an application or service not running on your cluster" and the backlog metric "can effectively reduce latency before it becomes a problem" (S5).
- A: VPA no suma Pods ante ráfagas.
- B: modo "Recommendation" no existe, Off solo recomienda.
- D: CPU sube tarde, la cola ya creció.
- Teach first: Pub/Sub subscription and backlog (recall module 02), external metric, HPA, VPA modes.

### Q203 (bank A and C, verified A and C, agree)
- A right: one node pool across zones, "all of the node pools are replicated to those zones automatically", and the autoscaler keeps the zone MIGs of one node pool balanced on scale-up (N2, N5).
- C right: cluster autoscaler for nodes plus HPA for Pods, exactly the 2016 pairing (O3, N1, S3).
- B: varios grupos por zona, más piezas que gestionar. (The documented zone balancing is inside one node pool, nothing is stated for separate pools.)
- D: GKE pide no autoescalar sus MIG. Quote: "Don't enable Compute Engine autoscaling for managed instance groups for your cluster nodes." (N2)
- E: escalado manual con guardia, no automático.
- Note: in Autopilot both are automatic (N4), the question assumes Standard. "Choose two": check that the quiz type supports two correct letters.
- OCR fixes: bullets rendered as "�", restore "•".
- Teach first: zone, multi-zonal node pool, MIG, cluster autoscaler, HPA.

### Q20 (bank B, verified B, agree)
Stem image (checked visually): Deployment `ecommerce-frontend-deployment`, `replicas: 3`, image `ecommerce-frontend-webapp:1.7.9`, `containerPort: 80`, no strategy. OCR wrote "1.7." for "1.7.9". The image has a third-party watermark: retype it.
- B right: maxUnavailable 0 keeps all old Pods, maxSurge 1 adds one new Pod first (R2 to R5).
- A: maxUnavailable 1 quita un Pod viejo antes.
- C: Recreate no usa maxSurge ni maxUnavailable, borra todo primero.
- D: Recreate borra todos los Pods viejos antes.
- Teaching note: with 3 replicas the defaults already compute to maxSurge 1 and maxUnavailable 0 (R5). Setting them explicitly keeps the guarantee at any replica count (with 4 replicas the defaults allow 1 unavailable).
- Teach first: rolling update, maxSurge, maxUnavailable, Recreate, readiness (a new Pod is "healthy" when Ready).

### Q224 (bank A, verified A, agree with a conflict note)
- A right per Google: "it's a best practice to define a Pod Disruption Budget for every application" and the budget "is respected at rollouts, node upgrades, and at any autoscaling activities" (D2, D3).
- Conflict: kubernetes.io says Deployments "are not limited by PDBs when doing rolling upgrades." Explanation must not claim the PDB paces the rollout. It keeps 80 percent of Pods during evictions that coincide (drain, upgrade, scale-down). The rollout pace comes from maxSurge, maxUnavailable and readiness, and `kubectl rollout undo` is the escape.
- B: la política de HPA no protege un despliegue.
- C: StatefulSet innecesario para una app sin estado.
- D: StatefulSet y HPA, ninguno reduce el riesgo.
- Teach first: rolling update, PDB, voluntary disruption, StatefulSet (one line, second half owns it), HPA scale-down policy (S4, `selectPolicy: Disabled`).

### Q239 (bank B, verified C, DISAGREE)
- C right: a small percentage of traffic to the new version is the subset of production users the stem asks for. Istio "redirect a percentage of traffic" (R9). Cloud Service Mesh can "Create canary and blue-green deployments." Two Deployments with version labels is the documented canary shape.
- A: recrea Pods para todos, sin subconjunto.
- B (bank answer): cambia todo el tráfico de golpe. It is blue-green, all users switch at once, no subset. Also an Ingress cannot point at a Service in another namespace: "The service must exist in the same namespace as the Ingress object." https://kubernetes.io/docs/reference/kubernetes-api/networking/ingress-v1/ The bank explanation itself calls C "technically superior for granular A/B testing".
- D: rolling update mezcla usuarios al azar, sin control.
- Rename fix: "Anthos Service Mesh" is now "Cloud Service Mesh" (R9). Keep the original option text but say so in the explanation, or update the name in the option (owner choice).
- OCR fixes: bullets "�" to "•".
- Teach first: A/B testing, canary, blue-green (recall 01-foundations ch. 6 #33 to #35), service mesh (second half), Ingress (second half), traffic split by weight.
- Placement: it needs the mesh block. Put it after the service mesh block of the second half, or in the chapter-end quiz.

### Q324 (bank C, verified C, agree with a note)
- C right: "A PDB limits the number of Pods of a replicated application that are down simultaneously from voluntary disruptions." and node upgrades drain "respecting PodDisruptionBudget ... for up to one hour" (D2, D4).
- A: VPA cambia tamaño, no protege drenajes.
- B: más réplicas no frenan el desalojo.
- D: maxReplicas no actúa durante un drenaje.
- Note: the stem's "serving capacity of 10% of the Pods" matches `minAvailable: 10%` literally. The docs' own front-end example is the opposite reading, "don't reduce serving capacity by more than 10%" gives "minAvailable 90%" (D3). Use this contrast in a prediction slide, do not change the bank answer.
- Teach first: drain, cordon, surge upgrade, PDB minAvailable, auto-upgrade (recall chapter 2 release channels).

## 6. Overlap with earlier decks (recall, do not repeat)

Numbers from `inspect_deck.py` today. Module 01 numbers are per chapter deck.
- 07-kubernetes #31 `c02-default-requests` and #32 to #33 `c02-pred-billing`: Autopilot default requests 0.5 vCPU and 2 GiB, billing by requests. Recall before S1.
- 07-kubernetes #25 `c02-modes-analogy`, #26 `c02-modes-compare`: Autopilot manages nodes and scaling. Recall before N4.
- 07-kubernetes #19 and #20 `c02-reconcile-loop`, `c02-reconcile-extra`: ReplicaSet restores the count. Recall before restarts (L2) and rollouts (R4).
- 07-kubernetes #36 `c02-arm-spot`: Spot Pods and their eviction. Recall in D5.
- 07-kubernetes #61 `c02-release-channels`, #62 `c02-cluster-notifications`: upgrades arrive by channel. Recall before D4.
- 05-cloud-run #40 `c01-startup-probes`: startup and liveness probes in Cloud Run YAML. GKE adds readiness.
- 05-cloud-run #44 `c01-lifecycle-shutdown`: SIGTERM gives 10 seconds in Cloud Run, GKE default is 30 (L5).
- 05-cloud-run #48 to #54: Cloud Run autoscaling by traffic and CPU, max instances. Contrast with HPA.
- 05-cloud-run #155 and #157 `c03-rollout-sequence`, `c03-traffic-split`: Cloud Run revisions and canary by percentage. Contrast with R9.
- 04-containers #64 `c01-pid1-signals`: PID 1 and SIGTERM. Recall in L5 and Q85.
- 04-containers #126 `c02-cr-autoscaling`: Cloud Run autoscaling signals.
- 04-containers #136 `c02-k8s-deployment`: Deployment YAML with replicas and ReplicaSet.
- 01-foundations chapter 6, #33 `c06-release-strategies`, #34 `c06-blue-green-vs-canary`, #35 `c06-traffic-splitting`: the three strategies and A/B testing. Do not re-teach, recall before R9 and Q239. Those slides cite the removed Architecture Center page (section 4).
- 01-foundations chapter 6, #31 `c06-cloud-deploy`: Cloud Deploy promotion. Recall in R10.
- 01-foundations chapter 7, #10 `c07-mig-autoscaling`, #13 `c07-autoscaler-tuning`: MIG autoscaling and cool-down. Recall before N2 (node pools are MIGs, but never autoscale them yourself).

New in this half: the three probe types in GKE and their fields, Pod phases, restartPolicy and CrashLoopBackOff, hooks and the termination flow, limits, HPA (metrics, formula, external and cron metrics), VPA modes, cluster autoscaler and node pool auto-creation, Autopilot scaling, rolling update arithmetic, rollout history and undo, canary with labels, PDB, node surge upgrades.

## 7. Proposed analogies and term ownership

One everyday image per concept, all from LigaBarrio's match day, none reusing chapter 2 images (helmsman, thermostat, squad versus minutes, match day checklist, stadium gates, key ring):
- Startup probe: the warm-up. The referee does not judge a player still warming up.
- Liveness probe: the team doctor. A player down who cannot get up is replaced (restart).
- Readiness probe: the substitute waiting at the halfway line. He only enters after the referee's signal (traffic only when ready).
- CrashLoopBackOff: a player who gets hurt every time he comes back. The coach waits longer each time (10 s, 20 s, 40 s, up to 5 minutes).
- Grace period and preStop: the ten seconds a substituted player has to leave the field. IFAB Law 3: the player "must be off the field of play within ten seconds of the substitution board being shown". https://www.theifab.com/laws/latest/the-players/ (Kubernetes default 30 s).
- Rolling update order: football substitutes the opposite way. Law 3: "The substitute only enters ... after the player being replaced has left" (that is maxSurge 0, maxUnavailable 1, Q20 option A). With maxSurge 1 the new Pod is on the field and Ready before the old one leaves. Use this contrast in the `rollout_en_vivo` notes.
- Recreate: the whole team leaves at half time and the new team walks in, the field is empty meanwhile.
- PDB minAvailable: Law 3, "A match may not start or continue if either team has fewer than seven players". Same URL.
- HPA: opening more food stands when the queue at the stadium grows, closing them after the match.
- VPA: giving the same stand a bigger grill instead of a second stand (recreated to resize).
- Cluster autoscaler: renting another field when teams wait with nowhere to play (pending Pods need nodes).
- Limits: the stand's grill can only take so many sausages, the rest waits (throttling), too many and it burns (OOM).
- Cron metric or pre-warming: opening the stands before the 16:00 kickoff on Sundays, not when the queue already exists (C2, C3).
- Canary: one of four stands sells the new recipe, about 25 percent of buyers try it (R9 ratio).
- Node surge upgrade: open a new field, move the match, then resurface the old one.

Terms this half defines (max 3 new per slide): sonda (probe), startup probe, liveness probe, readiness probe, kubelet (if chapter 3 does not), restartPolicy, CrashLoopBackOff, fase del Pod, hook, postStart, preStop, SIGTERM, SIGKILL, terminationGracePeriodSeconds, limit, OOM, throttling, HPA, VPA, métrica personalizada, métrica externa, cluster autoscaler, node pool auto-creation, MIG (recall), rolling update, maxSurge, maxUnavailable, Recreate, revisión, rollback, canary (recall), blue-green (recall), PDB, disrupción voluntaria, drain, cordon, surge upgrade. Recall only: requests, Pod, Deployment, ReplicaSet, Service, ClusterIP, NodePort, Pub/Sub, node pool, Autopilot, Standard, Spot Pod.

## 8. Candidate images (do not download yet)

Google Cloud docs: CC BY 4.0 per page footer ("Except as otherwise noted, the content of this page is licensed under the Creative Commons Attribution 4.0 License"). kubernetes.io: "Documentation Distributed under CC BY 4.0", author The Kubernetes Authors.

1. Rolling update, four frames. https://kubernetes.io/docs/tutorials/kubernetes-basics/public/images/module_06_rollingupdates1.svg (and `...2.svg`, `...3.svg`, `...4.svg`, all return 200) on https://kubernetes.io/docs/tutorials/kubernetes-basics/update/update-intro/. CC BY 4.0, The Kubernetes Authors. Page text: "Rolling updates allow Deployments' update to take place with zero downtime by incrementally updating Pods instances with new ones." Good reference for the `rollout_en_vivo` colors, but the native slide type is better than the image.
2. Ingress health check troubleshooting flowchart. https://docs.cloud.google.com/static/kubernetes-engine/images/ingress-health-checks.svg on the ingress-health-checks page. CC BY 4.0, Google LLC. Alt "Troubleshooting Ingress health checks." Too dense for Pasada 1, Pasada 2 or notes only.
3. Substitution board in a football match. https://commons.wikimedia.org/wiki/File:Substitution_board_being_used_in_a_football_match.jpg, CC0, Samson Ssemakadde, 2026-05-31. For the grace period or readiness analogy.
4. Fourth official with the board. https://commons.wikimedia.org/wiki/File:Substitutions.jpg, CC BY 4.0, Keiteay, 2026-08-08 (Leagues Cup, Club León versus Orlando City). Shows a real referee, keep the caption factual. Alternate: https://commons.wikimedia.org/wiki/File:Substitution_board.jpg, CC0, same author as 3.

No official diagram found on the current GKE HPA, VPA, cluster autoscaler or node upgrade pages (no images in their HTML). Draw HPA, VPA and the autoscaler with native shapes (`flujo`, `barras_tiempo`, `comparador`).

## 9. UNVERIFIED items (do not put on slides)

- That the Kubernetes VPA descends from Google's Borg Autopilot (O6). Only the shared problem is sourced.
- Exact Autopilot minimum requests (chapter 2 already lists this as unverified). E17 only says "raised to the minimum".
- Whether `us-docker.pkg.dev/google-samples/containers/gke/hello-app:2.0` exists (only 1.0 is confirmed in chapter 2).
- Whether the Deployment controller waits for a terminating Pod to disappear before creating the next surge Pod. The docs only say the total "can temporarily exceed .spec.replicas".
- That `--cpu-percent` is formally deprecated in kubectl. The v1.37 reference simply no longer lists it.
- The original intent of Q324's "10%" wording (minAvailable 10 percent versus losing at most 10 percent).
- Which time zone LigaBarrio uses for the cron example.
- Zee 5 and Pokémon GO figures are self-reported by the companies and Google, not independent measurements.

## 10. Proposed block plan for this half

Slide ids `c05-`. "Más allá del curso" badge on every block. A `prediccion` at most every 6 slides. Concrete before abstract. LigaBarrio's `marcador` with 3 replicas is the running example.

### Block 1. Qué pide el examen de GKE (Pasada 1)
- `c05-map`: the seven exam areas of the chapter (this half: sondas, escalado, rollouts). Notes: course never teaches them (E15, E16).
- `c05-origin` (origen): 2015 HPA, 2016 Deployments and cluster autoscaler, all from Google engineers (O1 to O3). Case Pokémon GO (C1).
- `c05-case-zee5`: autoscaling plus pre-warming before kick-off (C2, C3), bridge to LigaBarrio's Sundays.

### Block 2. Sondas: arrancar, vivir, estar listo (Pasada 1, fields in Pasada 2)
- `c05-pred-slow-start` (prediccion): the marcador takes 60 s to load fixtures, liveness every 10 s, what happens?
- `c05-three-probes` (tarjetas or `comparador`): startup, liveness, readiness, what each one does on failure (P1 to P4). Analogies warm-up, doctor, halfway line.
- `c05-probe-yaml` (codigo_paso): the probes YAML of section 3, focos on the three blocks and the 300 s formula (P7).
- `c05-probe-mechanisms`: exec, grpc, httpGet, tcpSocket, success rules, exec timeout since GKE 1.35 (P6, P8).
- `c05-readiness-lb`: readiness drives the GKE load balancer health check (P9).
- `c05-probe-myths` (mito_realidad): "liveness should check the database" (P5), "readiness restarts the Pod" (P4), "initialDelaySeconds is the only way" (P2).
- Questions: Q12, Q222, Q85.

### Block 3. Ciclo de vida y apagado (Pasada 1 phases and CrashLoopBackOff, Pasada 2 hooks detail)
- `c05-phases` (estados): Pending, Running, Succeeded, Failed, Unknown, Status versus phase (L1).
- `c05-crashloop` (detective_sintomas): `kubectl describe pod`, `kubectl logs --previous`, OOMKilled or liveness (L2, L3). Avoid repeating chapter 1's detective example, use the liveness cause.
- `c05-pred-grace` (prediccion): preStop sleeps 25 s, app needs 10 s to stop, grace 30 s, what happens? (L4 example logic).
- `c05-termination-flow` (flujo_eventos): delete, preStop, SIGTERM, endpoints not ready, SIGKILL at 30 s (L5, L6). Recall 04 #64 and 05 #44.
- `c05-hooks`: postStart runs with the ENTRYPOINT, preStop runs before TERM, also on liveness failure (L4).
- Questions: Q211.

### Block 4. Escalar Pods (Pasada 1 HPA, Pasada 2 metrics and VPA)
- `c05-requests-limits` (antes_despues): request reserves, limit caps, throttling versus OOM (S1). Recall 07 #31.
- `c05-hpa-loop` (flujo): metric, formula, new replica count, 15 s, 10 percent tolerance, 5 min scale-down window (S3, S4). Example: 3 marcador Pods at 100 percent CPU with a 50 percent target go to 6.
- `c05-pred-hpa-no-requests` (prediccion): HPA at 50 percent CPU on Pods without requests in Standard, what happens? ("takes no action", S3).
- `c05-hpa-yaml` (codigo_paso): the GKE HPA manifest.
- `c05-metric-types` (comparador): resource, custom, external, cron (Preview). Pub/Sub backlog example (S5, S6).
- `c05-hpa-vs-vpa` (duelo or comparador): more Pods versus bigger Pods, VPA modes, never both on CPU (S7, S8).
- Questions: Q106, Q146, Q198.

### Block 5. Escalar nodos (Pasada 2)
- `c05-node-scaling` (capas): HPA adds Pods, cluster autoscaler adds nodes by requests, node pool auto-creation adds pools, Autopilot does both (N1 to N4).
- `c05-mig-trap`: node pools are MIGs, never add Compute Engine autoscaling (N2). Recall 01-07 #10.
- `c05-multizone`: regional clusters spread nodes across zones, balancing inside one node pool (N2, N5).
- Questions: Q203.

### Block 6. Rollouts en vivo (Pasada 1)
- `c05-pred-rollout` (prediccion): marcador v1 to v2 with 3 replicas and defaults, how many Pods at most? (4, R4).
- `c05-rollout-surge` (`rollout_en_vivo`): replicas 3, max_surge 1, max_unavailable 0, six rows: [actual, actual, actual, creando], [actual, actual, terminando, nueva], [actual, actual, nueva, creando], [actual, terminando, nueva, nueva], [actual, nueva, nueva, creando], [terminando, nueva, nueva, nueva]. Every row has at most 4 chips and at least 3 actual or nueva. `concepto_clave`: only Ready Pods count.
- `c05-rollout-fail` (`rollout_en_vivo`): same settings, rows [actual, actual, actual, creando], [actual, actual, actual, falla]. Text: three v1 keep serving, the rollout stops, no automatic rollback (R6).
- `c05-rollout-unavailable` (`rollout_en_vivo`): replicas 3, max_surge 0, max_unavailable 1, rows [terminando, actual, actual], [creando, actual, actual], [nueva, terminando, actual], [nueva, creando, actual], [nueva, nueva, terminando], [nueva, nueva, creando]. Notes: this is how football substitutes (Law 3).
- `c05-rounding` (tarjetas): maxSurge rounds up, maxUnavailable rounds down, 25 percent default, both never 0, 3 replicas give 1 and 0, 4 replicas give 1 and 1 (R2 to R5).
- `c05-rollout-commands` (terminal_paso): set image, rollout status, history, undo, change-cause (R7).
- `c05-recreate`: Recreate empties the field first (R1). Optional `rollout_en_vivo` with max_unavailable 3.
- Questions: Q20.

### Block 7. Interrupciones y estrategias (Pasada 2)
- `c05-voluntary` (tarjetas): voluntary versus involuntary disruptions (D1).
- `c05-pdb-yaml` (codigo_paso): PDB with minAvailable, rounding up, maxUnavailable recommended, never 0 (D2, D3).
- `c05-pred-pdb` (prediccion): front end must lose at most 10 percent, minAvailable 10 or 90 percent? (D3, prepares Q324).
- `c05-node-upgrades` (flujo_eventos): surge node, cordon, drain with PDB up to 1 hour, delete. Autopilot: 20 nodes per group, grace capped at 10 minutes (D4, D5). Recall 07 #61.
- `c05-canary-labels` (selector_etiquetas or codigo_paso): stable 3 plus canary 1 behind one Service, about 25 percent (R9). Recall 01-06 #33 to #35.
- `c05-pdb-rollout-conflict` (notes or a short `mito_realidad`): what paces a rollout (maxSurge, maxUnavailable, readiness) versus what a PDB guards (D2).
- Questions: Q324, Q224. Q239 after the second half's mesh block.

Question placement summary: Q12, Q222, Q85 (block 2). Q211 (block 3). Q106, Q146, Q198 (block 4, interleave with others in the quiz). Q203 (block 5). Q20 (block 6). Q324, Q224 (block 7). Q239 after the service mesh block or in the chapter-end quiz.
