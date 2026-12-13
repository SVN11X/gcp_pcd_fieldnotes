# Module 07 chapter 5, part C: verified facts (exposure and service mesh)

Research for the writer brief of `05-exam-gke.json`, the blocks "Exposición" (Ingress, Gateway API, NEG, internal load balancing) and "Malla de servicios" (Cloud Service Mesh, Istio, mTLS, traffic splitting), plus bank questions Q246 and Q277 for chapter 6. Facts only, no deck content. Checked on 2026-12-13 against the live official pages (downloaded and read as text, not summarized). Every quote has at most 25 words. Anything not confirmed in an official page is in the UNVERIFIED list. Part A (`module-07-ch5a-facts.md`) is recalled by fact number (P9, R9, D2 and so on) and never repeated.

- Course source: chapter 5 has no lab. The course text never mentions Ingress, Gateway API, NEGs, internal load balancers or a service mesh. Its only related lines are the `type=LoadBalancer` Services of GSP100 and GSP021 (already ERRATA E10 and chapter 3 E13) and the GSP318 console menu "Gateways, Services & Ingress" (chapter 4 E8). No new errata rows (section 4).
- URL moves found today (cite the new URLs): GKE `concepts/ingress-xlb`, `concepts/ingress-ilb` and `concepts/container-native-load-balancing` now open `concepts/ingress`. `how-to/container-native-load-balancing` opens `how-to/load-balance-ingress`. Cloud Service Mesh `by-example/mtls` opens `tutorials/mtls`, `traffic-control` opens `service-routing/advanced-traffic-management`, `observability/explore-dashboard` opens `observability-overview`, `managed/provision-managed-anthos-service-mesh` opens `onboarding/provision-control-plane`, `set-up-gke-pods` and `set-up-gke-pods-auto` open `legacy/load-balancing-apis/...`. `cloud.google.com/apis/design/versioning` redirects to `google.aip.dev/185`.
- Terms owned elsewhere (recall, do not redefine): Service, ClusterIP, NodePort, LoadBalancer, EndpointSlice, sidecar (one line), label, selector, firewall rule for NodePort (chapter 3). Cluster, control plane, namespace, release channel, Autopilot (chapter 2). Readiness probe, load balancer health check, BackendConfig, canary with labels, PodDisruptionBudget (part A: P4, P9, R9, D2). NetworkPolicy (part B, teams and security).

## 1. Origin facts

Already covered elsewhere, recall only:
- Release strategies, canary, blue-green, traffic splitting, A/B tests: 01-foundations chapter 6, #33 to #35.
- Cloud Run percentage split with revisions: 05-cloud-run #157 `c03-traffic-split`.
- Load balancer health checks need a firewall rule: 01-foundations chapter 7, #23 `c07-lb-health-check-firewall`. HTTPS load balancer architecture: #22.
- Four golden signals and SLOs: 01-foundations chapter 8, #7 `c08-golden-signals`, #29 `c08-slo`.

New in the guide (first time anywhere): Ingress, container-native load balancing with NEGs, Gateway API, Istio and Envoy, Traffic Director, Cloud Service Mesh.

O1. Ingress arrived as beta in Kubernetes 1.1 (November 9, 2015). "HTTP load balancer (Beta): Kubernetes now has the built-in ability to route HTTP traffic based on the packets introspection." "Read more about the Ingress object." https://kubernetes.io/blog/2015/11/kubernetes-1-1-performance-upgrades-improved-tooling-and-a-growing-community/
- Stable today: "Feature state: Stable since Kubernetes v1.19". https://kubernetes.io/docs/concepts/services-networking/ingress/

O2. Container-native load balancing with NEGs, Google Cloud blog, Neha Pattan and Minhan Xia.
- Beta, October 12, 2018: "now you can program load balancers with arbitrary network endpoints as IP port pairs using network endpoint groups (NEGs)". The problem: "Load balancers were initially built to support resource allocation for virtual machines". https://cloud.google.com/blog/products/containers-kubernetes/introducing-container-native-load-balancing-on-google-kubernetes-engine
- GA, September 20, 2019: "Container-native load balancing removes the second hop between virtual machines running containers in your Google Kubernetes Engine (GKE) cluster and the containers serving the requests". https://cloud.google.com/blog/products/containers-kubernetes/container-native-load-balancing-on-gke-now-generally-available

O3. Gateway API.
- Born at KubeCon 2019: "It was at Kubecon 2019 San Diego when a passionate group of contributors gathered to discuss the evolution of Ingress." The problem: "five years after the creation of Ingress, there are signs of fragmentation into different but strikingly similar CRDs and overloaded annotations." Post by Mark Church (Google) and others, April 22, 2021. https://kubernetes.io/blog/2021/04/22/evolving-kubernetes-networking-with-the-gateway-api/
- GKE Gateway controller Preview, April 29, 2021 (Mark Church, Bowei Du): Over a year in the making, "the GKE Gateway controller manages internal and external HTTP/S load balancing for a GKE cluster or a fleet of GKE clusters." https://cloud.google.com/blog/products/containers-kubernetes/new-gke-gateway-controller-implements-kubernetes-gateway-api
- GKE Gateway controller GA, November 11, 2022, "supporting single cluster deployments, in GKE 1.24+ clusters." https://cloud.google.com/blog/products/containers-kubernetes/google-kubernetes-engine-gateway-controller-is-now-ga
- Gateway API v1.0, October 31, 2023 (Shane Utt, Nick Young, Rob Scott of Google): "This release includes the graduation of Gateway, GatewayClass, and HTTPRoute to v1, which means they are now generally available (GA)." https://kubernetes.io/blog/2023/10/31/gateway-api-ga/

O4. Istio. "Founded by Google, IBM and Lyft in 2016, Istio is a graduated project in the Cloud Native Computing Foundation". https://istio.io/latest/about/service-mesh/
- First public release, May 24, 2017: "Google, IBM, and Lyft are proud to announce the first public release of Istio". The problem: "As monolithic applications are decomposed into microservices, software teams have to worry about the challenges inherent in integrating services in distributed systems". https://istio.io/latest/news/releases/0.x/announcing-0.1/
- 1.0, July 31, 2018: "Istio is ready for production use with its 1.0 release." https://istio.io/latest/news/releases/1.0.x/announcing-1.0/
- CNCF graduation, July 12, 2023: "Istio is now a graduated Cloud Native Computing Foundation (CNCF) project." https://istio.io/latest/blog/2023/istio-graduates-within-cncf/

O5. Envoy, the proxy inside the mesh. "Lyft developed Envoy to address their internal operability challenges." "Lyft open sourced Envoy after successfully using it in production for over a year". Istio "is built using the battle-tested Envoy proxy from Lyft". https://istio.io/latest/news/releases/0.x/announcing-0.1/

O6. Traffic Director, announced at Next '19. Blog of April 17, 2019 (Anna Berenberg, Arunkumar Jayaraman): "Traffic Director is Google Cloud's fully managed traffic control plane for service mesh." It "works out of the box for both VMs and containers." https://cloud.google.com/blog/products/networking/traffic-director-global-traffic-management-for-open-service-mesh

O7. Cloud Service Mesh, the current name. Release note of May 23, 2024: "Anthos Service Mesh and Traffic Director have converged into a single, unified product: Cloud Service Mesh." Banner on every page today: "Anthos Service Mesh and Traffic Director are now Cloud Service Mesh." https://docs.cloud.google.com/service-mesh/docs/release-notes, https://docs.cloud.google.com/service-mesh/docs/overview

O8. Google's internal roots (context, not lineage). BeyondProd: "A service mesh is a shared fabric at the infrastructure layer that envelops and connects all microservices." "ALTS is a mutual authentication and transport encryption system for services in Google infrastructure." https://docs.cloud.google.com/docs/security/beyondprod
- Istio says so itself: "Istio delivers the value of BeyondProd in open source". https://istio.io/latest/about/service-mesh/. Istio 0.1 security "is based on similar systems that have been tested extensively inside Google." (O4 URL)

Real cases (no Google Cloud customer page about Cloud Service Mesh or GKE Gateway was found today, see UNVERIFIED):

C1. Lyft built Envoy for its own microservices and ran it in production for over a year before open sourcing it (O5). Envoy's creator on Traffic Director: "Traffic Director makes it easier to bring the benefits of service mesh and Envoy to production environments," (Matt Klein, O6 URL).

C2. Google itself: "Most Google services run as microservices on top of Borg, and these microservices each have their own ALTS identity." (BeyondProd URL, O8). This is the mTLS idea at Google scale.

C3. Why Gateway API was needed: Ingress "created a diverse ecosystem of Ingress controllers which were used across hundreds of thousands of clusters in a standardized and consistent way." (O3, 2021 post)

## 2. Core concepts at beginner level

### 2a. How to expose an app (recall the chapter 3 Service types)

X1. Layer 4 versus layer 7 in GKE. https://docs.cloud.google.com/kubernetes-engine/docs/concepts/service-networking
- Layer 4 load balancers "route traffic based on network information like port and protocol". Layer 7 load balancers "have awareness of application information like client sessions."
- The page's table: L4 (TCP, UDP) is ClusterIP, NodePort, Internal LoadBalancer and External LoadBalancer Services. L7 (HTTP, HTTPS, HTTP2) is Internal Ingress, External Ingress and Multi Cluster Ingress.
- By network: Internal is ClusterIP, NodePort, Internal LoadBalancer Service, Internal Ingress. External is NodePort, External LoadBalancer Service, External Ingress, Multi Cluster Ingress.
- Controllers: "GKE provides a built-in GKE Ingress controller and GKE Service controller which deploy load balancers on behalf of GKE users."

X2. A LoadBalancer Service is a passthrough (layer 4) load balancer. "When you create a LoadBalancer Service, GKE configures a Google Cloud pass-through load balancer whose characteristics depend on parameters of your Service manifest." https://docs.cloud.google.com/kubernetes-engine/docs/concepts/service-load-balancer (X2 to X4)
- External: "regional external passthrough Network Load Balancers" (chapter 3 recall).
- Internal: "Internal LoadBalancer Services are implemented by using internal passthrough Network Load Balancers." Who reaches it: "Clients located in the same VPC network or in a network connected to the cluster's VPC network".

X3. Internal LoadBalancer Service, how to ask for it.
- Recommended field: in GKE 1.33.1-gke.1779000 or later with GKE subsetting, add `spec.loadBalancerClass: "networking.gke.io/l4-regional-internal"`. "We recommend that you use this field because it always creates an internal passthrough Network Load Balancer with GCE_VM_IP NEG backends." "The spec.loadBalancerClass field is immutable".
- Annotation (the form exam questions use): "In clusters that run any supported GKE version, you can add the networking.gke.io/load-balancer-type: "Internal" annotation". Parameters page: `networking.gke.io/load-balancer-type: "Internal"` works in "all supported versions." https://docs.cloud.google.com/kubernetes-engine/docs/concepts/service-load-balancer-parameters
- GKE subsetting: "GKE subsetting is automatically enabled if your cluster runs GKE 1.36 or later." Without it, more than 250 nodes causes problems: internal load balancers "can only distribute packets to 250 or fewer backend node VMs."
- Global access, Pasada 2: with `networking.gke.io/internal-load-balancer-allow-global-access: "true"`, "Clients located in any region of the VPC network or a network connected to the cluster's VPC network can access the load balancer." (parameters page)

X4. Pasada 2, external default since 1.37. "In clusters that run GKE 1.37 or later, GKE automatically creates a backend service-based regional external passthrough Network Load Balancer with GCE_VM_IP NEG backends." Older default, target pools: "We don't recommend using target pool-based regional external passthrough Network Load Balancers."

### 2b. Ingress

X5. What Ingress is. kubernetes.io: "Ingress exposes HTTP and HTTPS routes from outside the cluster to services within the cluster." (chapter 3 S11 already quotes it). "An Ingress does not expose arbitrary ports or protocols." "You must have an Ingress controller to satisfy an Ingress. Only creating an Ingress resource has no effect." https://kubernetes.io/docs/concepts/services-networking/ingress/
- GKE: "GKE provides a built-in and managed Ingress controller called GKE Ingress." When you create an Ingress, "the controller automatically configures an HTTPS load balancer that allows HTTP or HTTPS traffic to reach your Services." https://docs.cloud.google.com/kubernetes-engine/docs/concepts/ingress (X5 to X10, X13 unless noted)
- Spec fields: `defaultBackend`, `ingressClassName`, `rules`, `tls`. There is no `type` field. https://kubernetes.io/docs/reference/kubernetes-api/networking/ingress-v1/

X6. Ingress today: frozen upstream, maintenance mode in GKE.
- GKE: "GKE Ingress is in maintenance mode. No new functionality will be added except as needed to fix bugs." Then: "We recommend that you use GKE Gateway API."
- kubernetes.io: "The Kubernetes project recommends using Gateway instead of Ingress. The Ingress API has been frozen." Not removed: "The Kubernetes project has no plans to remove Ingress from Kubernetes."
- Teach both. The exam still asks about Ingress (Q70, Q143, Q180), and the current recommendation is Gateway.

X7. The two GKE Ingress classes.
- External: "Ingress for external Application Load Balancers deploys the classic Application Load Balancer." It runs on Google Front Ends: "These proxies are not located within your VPC network."
- Internal: "These internal Application Load Balancers are powered by Envoy proxy systems outside of your GKE cluster, but within your VPC network."
- The class is chosen by annotation, `kubernetes.io/ingress.class: "gce"` or `"gce-internal"`. "You cannot specify a GKE Ingress using spec.ingressClassName." With no annotation: "Process the Ingress manifest and create an external Application Load Balancer." https://docs.cloud.google.com/kubernetes-engine/docs/how-to/load-balance-ingress
- Warning for internal: "Any Ingress resource deployed on GKE without the kubernetes.io/ingress.class annotation is interpreted as an external Ingress resource". https://docs.cloud.google.com/kubernetes-engine/docs/how-to/internal-load-balance-ingress

X8. Routing rules: host and path (Q143, Q180).
- GKE: "You can configure routing rules based on hostnames, URL paths, or a combination of both". https://docs.cloud.google.com/kubernetes-engine/docs/concepts/ingress-routing-security
- kubernetes.io: "Name-based virtual hosts support routing HTTP traffic to multiple host names at the same IP address." Fanout: "A fanout configuration routes traffic from a single IP address to more than one Service, based on the HTTP URI being requested." "An Ingress allows you to keep the number of load balancers down to a minimum." (kubernetes.io Ingress URL)
- One Ingress, one load balancer: "Combining multiple Ingress resources into a single Google Cloud load balancer is not supported."
- One backend service per Service and port: the controller "creates a dedicated Google Cloud backend service for every unique (service.name, service.port) combination referenced in the Ingress manifest."
- Limits: "The only supported wildcard character for the path field of an Ingress is the * character." "Ingress can only expose HTTP ports 80 and 443 for its frontend."
- Same namespace (recall part A, Q239): "The service must exist in the same namespace as the Ingress object." (Ingress API URL, X5)

X9. What GKE builds for one Ingress (the page's list): "A forwarding rule and IP address." Firewall rules "for load balancer health checks and application traffic". "A target HTTP proxy and a target HTTPS proxy, if you configured TLS." "A URL map". "NEGs which hold a list of Pod IP addresses from each Service as endpoints."
- Firewall for external Ingress is automatic: "These rules allow traffic from Google's known IP address ranges (130.211.0.0/22 and 35.191.0.0/16)."
- Never edit those resources by hand: "Any changes that you make are overwritten by GKE."

X10. Which Service type goes behind an Ingress. "If you use container-native load balancing, use type: ClusterIP." "If you use instance groups, use type: NodePort." https://docs.cloud.google.com/kubernetes-engine/docs/concepts/ingress-routing-security. And "LoadBalancer Services are not supported as Ingress backends." (load-balance-ingress URL, X7)

X11. Static IP for an Ingress (Q143 option D).
- "If you want a permanent IP address, you must reserve a global static external IP address before you create an Ingress." (load-balance-ingress URL)
- Otherwise the IP is tied to the object: if you delete the Ingress and create it again from the same manifest, "you are not guaranteed to get the same external IP address." (routing and security URL)
- The annotation takes a name, not an IP: it "specifies the name of the global IP address resource to be associated with the load balancer." And "Global IP addresses only work with Ingress resource type". https://docs.cloud.google.com/kubernetes-engine/docs/tutorials/configuring-domain-name-static-ip

X12. Health checks (recall part A P9). Ingress builds the load balancer health check from the readiness probe or a BackendConfig. Gateway does not: "GKE Gateway behaves differently than Ingress, in that Gateway does not infer health check parameters." It uses a HealthCheckPolicy. https://docs.cloud.google.com/kubernetes-engine/docs/how-to/deploying-gateways

X13. TLS at the load balancer, Pasada 2 (Q192 option A context).
- "the load balancer terminates the TLS encryption, and forwards the request without encryption to the application." (routing and security URL)
- Certificates: Google-managed certificates "Google provisions, renews, and manages for your domain names." "GKE Ingress does not support certificates managed by Certificate Manager." (same URL)
- "You must turn off mutual TLS on your application because it is not supported for external Application Load Balancers." (Ingress concept URL)
- Recall 05-cloud-run #21: the Cloud Run proxy also ends HTTPS before the container.

X14. Internal Ingress prerequisites, Pasada 2. https://docs.cloud.google.com/kubernetes-engine/docs/how-to/internal-load-balance-ingress
- "You must use Network Endpoint Groups (NEGs) as backends for your Service." VPC-native cluster required.
- Proxy-only subnet: "A region's internal Application Load Balancer uses the proxy-only subnet for that region in your VPC network to assign internal IP addresses to each proxy". (Ingress concept URL)
- Firewall is manual here: "The Ingress controller does not create a firewall rule to allow connections from the load balancer proxies in the proxy-subnet."
- "You can't enable global access for your internal Application Load Balancer. If you need global access, we recommend that you deploy an internal Gateway."

### 2c. Container-native load balancing (NEG)

X15. What it is. "Container-native load balancing is the practice of load balancing directly to Pod endpoints in GKE." It "uses Network Endpoint Groups (NEGs) of type GCE_VM_IP_PORT, where the endpoints are the Pods' IP addresses." https://docs.cloud.google.com/kubernetes-engine/docs/concepts/ingress (X15 and X16)
- "Container-native load balancing is always used for internal GKE Ingress and is optional for external Ingress."
- Default when the cluster is VPC-native, without Shared VPC, without GKE Network Policy and with the HttpLoadBalancing add-on. Then Services get the annotation `cloud.google.com/neg: '{"ingress": true}'` automatically. Otherwise: "it must be enabled explicitly on a per-Service basis."
- "NEGs are a zonal resource and for multi-zonal clusters, one is created per Service per zone." (internal Ingress URL, X14)
- Do not touch the annotation: "Don't remove or modify the cloud.google.com/neg: '{"ingress": true}' annotation after you apply it to a Service." (load-balance-ingress URL)

X16. Why it matters (antes y después).
- Before, with instance groups: "It incurs two hops of load balancing". The load balancer "has no direct visibility to Pods resulting in suboptimal traffic balancing."
- After: "traffic is load balanced directly to the Pods, bypassing the need to route through the VM IP and kube-proxy networking on the node."
- Health: "Pod readiness gates are implemented to determine Pod health from the load balancer's perspective, rather than relying solely on in-cluster health probes." The 2019 GA post adds that rolling updates "will proceed only after the pods are ready and fully configured to serve traffic." (O2 GA URL). Recall part A L6: with NEGs, fail readiness on SIGTERM.
- Mesh link: "the NEG data model is required to use Cloud Service Mesh".
- Two NEG kinds, never merge them on a slide: `GCE_VM_IP_PORT` (Pod IP and port, container-native, layer 7) and `GCE_VM_IP` (node IPs, behind LoadBalancer Services with subsetting, chapter 3 S10).

### 2d. Gateway API

X17. What it is. "Gateway API is a family of API kinds that provide dynamic infrastructure provisioning and advanced traffic routing." Roles named by kubernetes.io: Infrastructure Provider, Cluster Operator, Application Developer. https://kubernetes.io/docs/concepts/services-networking/gateway/
- GKE: "Gateway API evolves the Ingress resource and improves upon it". Expressive: "built-in capabilities for header-based matching, traffic weighting, CORS, and other capabilities that are only possible in Ingress through custom annotations." https://docs.cloud.google.com/kubernetes-engine/docs/concepts/gateway-api (X17 to X20, X22)

X18. The three resources (GKE wording).
- GatewayClass: "a cluster-scoped resource that's a template for creating load balancers in a cluster."
- Gateway: "defines where and how the load balancers listen for traffic." "Cluster operators create Gateways in their clusters based on a GatewayClass."
- HTTPRoute: "defines protocol-specific rules for routing requests from a Gateway to Kubernetes services." "Application developers create HTTPRoute resources".
- Binding: "Gateway and Route binding is bidirectional, which means that both resources must select each other for them to bind." kubernetes.io: "By default, a Gateway only accepts Routes from the same namespace." Cross-namespace backends need a ReferenceGrant.
- Sharing: "When multiple HTTPRoute resources reference the same Gateway, they are all compiled into a single URL map".

X19. GKE GatewayClasses (names exactly). Single-cluster: `gke-l7-global-external-managed`, `gke-l7-regional-external-managed`, `gke-l7-rilb` (internal Application Load Balancer), `gke-l7-gxlb` (classic). Multi-cluster: the same names with `-mc`, plus `gke-l7-cross-regional-internal-managed-mc`. Mesh: `gke-td` "Multi-cluster Cloud Service Mesh" and `asm-l7-gxlb`, both Preview.
- Advice: "we do recommend to use the gke-l7-global-external-managed(-mc) GatewayClasses over the gke-l7-gxlb(-mc) GatewayClasses".
- "Only single-cluster GatewayClasses are installed automatically." (deploying-gateways URL)

X20. The GKE Gateway controller. Unlike Ingress, "the Gateway controllers are not hosted on GKE control planes or in the user project". "Both Gateway controllers are Generally Available (GA)." "The Gateway controllers themselves are not a networking data plane and they do not process any traffic." Price: "The single-cluster Gateway controller is offered at no additional charge as a part of GKE Standard and Autopilot pricing."

X21. Turning it on and first result. https://docs.cloud.google.com/kubernetes-engine/docs/how-to/deploying-gateways
- "GKE Gateway is always enabled on Autopilot clusters." Standard: `--gateway-api=standard` installs "the CRDs of the Gateway API Standard Channel".
- Requirements: "Gateway API is supported on VPC-native clusters only." "If you are using the regional or cross-region GatewayClasses, you must enable a proxy-only subnet." HttpLoadBalancing add-on enabled.
- A Gateway with no route: "Without Routes, all traffic goes to a default backend, which returns an HTTP 404." Ready signal: "the status of True for the Programmed condition indicates that the Gateway is ready."

X22. Ingress and Gateway side by side.
- "A single Ingress corresponds to both a Gateway (for frontend configuration) and an HTTPRoute (for routing configuration)."
- "Gateway and Ingress are both open source standards for routing traffic and can be used simultaneously without conflict." But "GKE Gateway does not support referencing a Service that is also referenced by a GKE Ingress." (deploying-gateways URL)
- Settings: "You cannot use a FrontendConfig or a BackendConfig to configure a Gateway. You must use a Policy." GCPGatewayPolicy "is similar to a FrontendConfig", GCPBackendPolicy "is similar to a BackendConfig".

X23. Traffic splitting by weight and by header (Pasada 1 for the idea, Pasada 2 for YAML). https://docs.cloud.google.com/kubernetes-engine/docs/concepts/traffic-management
- "Traffic splitting uses an explicit ratio, called a weight, that defines the proportion of HTTP requests that are sent to a Service." "This capability is useful for splitting traffic during rollouts, canarying changes, or for emergencies."
- Weight ignores health: "weight does not change the proportion of traffic based on utilization or health."
- "The gke-l7-gxlb GatewayClass does not support traffic splitting."
- Header routing, documented example: "Traffic to store.example.com with the HTTP header "env: canary" goes to the Service store-v2." (deploying-gateways URL)
- Contrast with part A R9: label ratio gives "approximately 25%", weights give an exact share.

X24. Certificates for a Gateway, Pasada 2. Certificate Manager is recommended "when you need 15 or more certificates per Gateway or you need to use wildcard certificates." "You can't automatically generate a Google-managed SSL certificate with Gateways but you can manually create and reference a Google-managed SSL certificate." (deploying-gateways URL)

### 2e. API versions in the URL (Q180)

X25. Google's own API rule (AIP-185): "All Google API interfaces must provide a major version number" which is "included as the first part of the URI path for REST APIs." https://google.aip.dev/185 (redirect target of https://cloud.google.com/apis/design/versioning). With path rules (X8), `/v1` and `/v2` can reach different Services behind one address.

### 2f. Service mesh

M1. What a service mesh is. "A service mesh is an architecture that enables managed, observable, and secure communication among your services". "Architecturally, a service mesh consists of one or more control planes and a data plane." "On Kubernetes, a proxy is deployed by a sidecar pattern to the microservices in the mesh." https://docs.cloud.google.com/service-mesh/docs/overview (M1 to M4)
- Istio: "Istio uses a proxy to intercept all your network traffic". It gives load balancing, authentication and monitoring "with few or no service code changes." https://istio.io/latest/docs/overview/what-is-istio/
- Word collision: the mesh control plane is not the chapter 2 cluster control plane. Say "plano de control de la malla".

M2. Cloud Service Mesh. "Cloud Service Mesh is a service mesh available on Google Cloud and across supported GKE platforms." "For Compute Engine workloads, Cloud Service Mesh uses Google Cloud-specific service routing APIs." "For Google Kubernetes Engine (GKE) workloads, Cloud Service Mesh uses the open source Istio APIs."
- No code changes: it "lets you manage, observe, and secure your services without having to change your application code."
- Managed: "Google's fully managed service mesh lets you manage complex environments and enjoy the benefits they promise."
- Deployment options: managed control and data plane for GKE "(recommended)", and "In-cluster control plane for GKE with Istio APIs (Deprecated)".
- New GKE users: "you will use Istio APIs with the Traffic Director control plane implementation."
- Features listed: "Create canary and blue-green deployments." "Set up circuit breakers."

M3. Old names, for a names translator slide (Q111, Q192, Q246, Q277 use them).
- "If you were an Anthos Service Mesh user on Google Cloud, you are using Istio APIs."
- "If you were a Traffic Director user, you are using Cloud Service Mesh's managed control plane with Google Cloud APIs."
- "Istio on GKE" was a GKE add-on (versions 1.4 and 1.6 Beta) with a guide "to managed Cloud Service Mesh with the Google-managed control plane". https://docs.cloud.google.com/service-mesh/v1.20/docs/migrate-service-mesh. Its end date is UNVERIFIED.
- The open source Istio is a different thing: "You can install Istio yourself, or a large number of vendors have products that integrate Istio and manage it for you." (Istio what-is URL, M1)

M4. Data plane choices: sidecar or proxyless gRPC.
- "If you are updating an existing application, the sidecar-based approach allows for integration into the mesh without changing your application." "If you want to avoid the overhead of running a sidecar, you can update your application to use gRPC."
- "If you use open source Istio APIs, your data plane is provided by Envoy proxies."
- Proxyless: "gRPC applications can participate in a service mesh without needing a sidecar proxy." "If you are deploying only gRPC services that Cloud Service Mesh configures, you can create a service mesh without deploying any proxies at all." https://docs.cloud.google.com/service-mesh/docs/service-routing/proxyless-overview
- So a REST service needs a sidecar (Q246, Q277, Q328 option B).

M5. Istio data plane modes, Pasada 2. https://istio.io/latest/docs/overview/dataplane-modes/
- Sidecar mode "deploys an Envoy proxy along with each pod". Ambient mode "uses a per-node Layer 4 proxy, and optionally a per-namespace Envoy proxy for Layer 7 features."
- "Sidecar mode is well understood and thoroughly battle-tested, but comes with a resource cost and operational overhead." Adding workloads: "Label a namespace and restart all pods to have sidecars added".
- Teach sidecar only for Cloud Service Mesh. Ambient support in managed Cloud Service Mesh today is UNVERIFIED.

M6. Managed data plane (the Google part of "sidecar versus managed"). https://docs.cloud.google.com/service-mesh/docs/onboarding/provision-control-plane (M6 and M7)
- "If you use managed Cloud Service Mesh, Google fully manages upgrades of your proxies." It restarts workloads "to re-inject new versions of the proxy", which "normally completes within 2 weeks after starting."
- Tie to part A D2: "The evictions are done gradually, honoring the pod disruption budget and controlling the rate of change."
- If disabled: "proxy management is done passively - driven by the natural lifecycle of the pods".
- Overview: "Google handles upgrades, scaling, and security for you, minimizing manual user maintenance." (M1 URL)

M7. What setup needs (Pasada 2).
- "Your clusters must be registered to a fleet." New mesh components arrive by GKE release channel, rapid first (recall chapter 2 release channels).
- Autopilot cost (ties to chapter 2 billing by requests): "the default proxy resource requests and limits are set to 500m CPU and 512 Mb memory."
- Injection: label the namespace with `istio-injection=enabled`. "If you have any existing workloads in labeled namespaces, then restart them so they get proxies injected."
- With the Traffic Director implementation, "All services (including ClusterIP, NodePort, and LoadBalancer types) in a mesh-enabled namespace are automatically annotated with the cloud.google.com/neg annotation."

M8. mTLS. https://docs.cloud.google.com/service-mesh/docs/security/security-overview
- "mTLS is an implementation of TLS in which both client and server present certificates to each other and verify each other's identities." "mTLS is the means by which Cloud Service Mesh implements both authentication and encryption between services."
- Default: "In Cloud Service Mesh, auto mTLS is enabled by default." But "services accept both plain-text and mTLS traffic." Advice: "we recommend that you migrate your services to only accept mTLS traffic."
- Keys: "Cloud Service Mesh takes care of rotating mTLS keys and certificates for mesh workloads without disrupting communications." It includes "a managed multi-regional private certificate authority".
- Recall the 2017 aim: operators can secure traffic "without burdening the developer or the operator with cumbersome certificate management tasks." (O4 0.1 URL)

M9. PERMISSIVE and STRICT. https://istio.io/latest/docs/concepts/security/
- "PERMISSIVE: Workloads accept both mutual TLS and plain text traffic." "STRICT: Workloads only accept mutual TLS traffic." DISABLE turns it off.
- "Mesh-wide peer authentication policies with an unset mode use the PERMISSIVE mode by default."
- Mesh-wide STRICT: the policy "shouldn't have a selector and must be applied in the root namespace, istio-system." https://docs.cloud.google.com/service-mesh/docs/tutorials/mtls
- What breaks (prediction material): "Your request fails as we are sending plaintext traffic from sidecar-less workload where STRICT peerAuthentication policy is applied." (same tutorial)

M10. AuthorizationPolicy (Q177). https://istio.io/latest/docs/concepts/security/
- "The authorization policy enforces access control to the inbound traffic in the server side Envoy proxy."
- Actions ALLOW, DENY and CUSTOM. "Istio checks for matching policies in layers, in this order: CUSTOM, DENY, and then ALLOW."
- No policy means open: "For workloads without authorization policies applied, Istio allows all requests." With one ALLOW policy, the rest is denied ("deny by default").
- It sees URLs: `paths` is "A list of paths as specified in the HTTP request." https://istio.io/latest/docs/reference/config/security/authorization-policy/
- Symptom: a denied request shows "RBAC: access denied". https://istio.io/latest/docs/tasks/security/authorization/authz-http/

M11. NetworkPolicy contrast (part B owns NetworkPolicy, recall only). "If you want to control traffic flow at the IP address or port level (OSI layer 3 or 4), NetworkPolicies allow you to specify rules". Not in the API: "Anything TLS related (use a service mesh or ingress controller for this)." https://kubernetes.io/docs/concepts/services-networking/network-policies/

M12. Traffic management in Istio. https://istio.io/latest/docs/concepts/traffic-management/
- VirtualService sends traffic "to different versions of a service, specified as service subsets." Header match example routes user `jason` to subset v2.
- Weights: "you can distribute traffic by percentage “weight”. This is useful for A/B testing and canary rollouts". Example 75 and 25.
- DestinationRule defines subsets by labels: "Each subset is defined based on one or more labels".
- Istio and Gateway API: "Istio supports the Kubernetes Gateway API and intends to make it the default API for traffic management in the future." https://istio.io/latest/docs/tasks/traffic-management/traffic-shifting/
- Q239 (part A) is answered here: "a sequence of routing rules that redirect a percentage of traffic" (part A R9).

M13. Resilience (Q178). Same URL as M12.
- "Istio provides opt-in failure recovery and fault injection features that you can configure dynamically at runtime."
- Timeout: "The Envoy timeout for HTTP requests is disabled in Istio by default."
- Retries: "The default retry behavior for HTTP requests is to retry twice before returning the error."
- Circuit breaker: "Once that limit has been reached the circuit breaker “trips” and stops further connections to that host." "Using a circuit breaker pattern enables fast failure rather than clients trying to connect to an overloaded or failing host."

M14. Services outside the cluster (Q178). ServiceEntry lets you "Define retry, timeout, and fault injection policies for external destinations." Without it: "you can’t use Istio features to control the traffic to destinations that aren’t registered in the mesh." (M12 URL)
- Istio scope: "services running on Kubernetes or VMs, multi-cloud, hybrid, or on-premises, can be included within a single mesh." (O4 about URL)

M15. Observability. https://docs.cloud.google.com/service-mesh/docs/observability-overview
- "Cloud Service Mesh relies on sidecar proxies that you inject as a separate container into the same Pods as your workloads." "service developers don't have to instrument their code to collect telemetry data."
- Dashboards give "three of the four golden signals of monitoring: latency, traffic, and errors." (recall 01-08 #7). Also SLOs (recall 01-08 #29) and "a service topology graph visualization".
- Limit: "metrics are displayed only for HTTP services on the Cloud Service Mesh pages in the Google Cloud console."

M16. Health checks in a Google Cloud mesh (Q328, Q246, Q277).
- Probe source: "Health checks for Cloud Service Mesh backends come from the IP address ranges in the following table". For instance groups and zonal NEGs with `GCE_VM_IP_PORT` endpoints (what GKE uses): IPv4 `35.191.0.0/16`, IPv6 `2600:2d00:1:b029::/64`. https://docs.cloud.google.com/load-balancing/docs/health-check-concepts
- Envoy probes only special NEGs: "Cloud Service Mesh programs Envoy proxies to perform health checks for internet NEGs (INTERNET_FQDN_PORT endpoints) and hybrid NEGs (NON_GCP_PRIVATE_IP_PORT endpoints)." (same URL)
- Why central: "having every client proxy health-check every server instance creates an n2 health-checking problem". "Traffic Director solves this by centralizing health-checks, where a globally distributed, resilient system monitors all service instances." (O6 URL)
- Firewall: without allow rules for probers, "the implied deny ingress firewall action blocks traffic, causing your backends to be unhealthy." (health check URL). The legacy GKE setup creates `fw-allow-health-checks` from `35.191.0.0/16,130.211.0.0/22`. https://docs.cloud.google.com/service-mesh/legacy/load-balancing-apis/set-up-gke-pods
- Managed mesh on GKE today: "To enable health checking, the snk daemonset is created in the kube-system namespace of the cluster and a per-cluster firewall rule is created." https://docs.cloud.google.com/service-mesh/docs/modernization
- These are load balancer health checks, not Kubernetes probes (part A P9).

M17. Service Directory (Q111 and Q180 distractors). "Service Directory is a single place to publish, discover, and connect to services in a consistent and reliable way, regardless of their environment." Its own warning on plain DNS: "DNS resolvers can be unreliable in terms of respecting TTLs and caching". https://docs.cloud.google.com/service-directory/docs/overview

M18. Internal Application Load Balancer today (Q111 option D). Cross-region mode: "Load balancer can send traffic to backends in any region." Routing: "The target HTTP(S) proxy uses URL maps to make a routing determination based on HTTP attributes (such as the request path, cookies, or headers)." https://docs.cloud.google.com/load-balancing/docs/l7-internal

M19. Header routing in Cloud Service Mesh service routing APIs (Compute Engine side, Q111). "you can specify that a rule matches a request's header if the header's name matches exactly or only partially". Example: requests "with the user-agent:Android header" go to the Android service. https://docs.cloud.google.com/service-mesh/docs/service-routing/advanced-traffic-management

## 3. Current commands and manifests (exactly as the docs show them)

Region for LigaBarrio is `us-central1`. Swap only image paths and names, keep the structure. Hostnames for the case are placeholders (case decision).

External Ingress with two paths, from https://docs.cloud.google.com/kubernetes-engine/docs/how-to/load-balance-ingress:
```
apiVersion: networking.k8s.io/v1
kind: Ingress
metadata:
  name: my-ingress
  annotations:
    # If the class annotation is not specified it defaults to "gce".
    kubernetes.io/ingress.class: "gce"
spec:
  rules:
  - http:
      paths:
      - path: /*
        pathType: ImplementationSpecific
        backend:
          service:
            name: hello-world-1
            port:
              number: 60000
      - path: /v2
        pathType: ImplementationSpecific
        backend:
          service:
            name: hello-world-2
            port:
              number: 80
```
```
kubectl apply -f my-ingress.yaml
kubectl get ingress my-ingress --output yaml
```
Documented output fragment: `status:` `loadBalancer:` `ingress:` `- ip: 203.0.113.1`. The page's Deployments use `us-docker.pkg.dev/google-samples/containers/gke/hello-app:1.0` and `:2.0`. "Wait about five minutes for the load balancer to be configured".

Two hosts on one IP (Q143), from https://kubernetes.io/docs/concepts/services-networking/ingress/:
```
apiVersion: networking.k8s.io/v1
kind: Ingress
metadata:
  name: name-virtual-host-ingress
spec:
  rules:
  - host: foo.bar.com
    http:
      paths:
      - pathType: Prefix
        path: "/"
        backend:
          service:
            name: service1
            port:
              number: 80
  - host: bar.foo.com
    http:
      paths:
      - pathType: Prefix
        path: "/"
        backend:
          service:
            name: service2
            port:
              number: 80
```
In GKE add the `kubernetes.io/ingress.class` annotation as above (X7).

Static IP, from https://docs.cloud.google.com/kubernetes-engine/docs/tutorials/configuring-domain-name-static-ip:
```
gcloud compute addresses create helloweb-ip --global
gcloud compute addresses describe helloweb-ip --global
```
```
apiVersion: networking.k8s.io/v1
kind: Ingress
metadata:
  name: helloweb
  annotations:
    kubernetes.io/ingress.global-static-ip-name: helloweb-ip
  labels:
    app: hello
spec:
  defaultBackend:
    service:
      name: helloweb-backend
      port:
        number: 8080
```
A LoadBalancer Service needs a regional address instead: `gcloud compute addresses create helloweb-ip --region us-central1` (same page).

NEG annotation on a Service, from the load-balance-ingress page (fragment as printed):
```
kind: Service
...
  annotations:
    cloud.google.com/neg: '{"ingress": true}'
...
```

Internal Ingress, from https://docs.cloud.google.com/kubernetes-engine/docs/how-to/internal-load-balance-ingress:
```
gcloud compute networks subnets create proxy-only-subnet \
    --purpose=REGIONAL_MANAGED_PROXY \
    --role=ACTIVE \
    --region=COMPUTE_REGION \
    --network=NETWORK_NAME \
    --range=10.129.0.0/23
```
```
gcloud compute firewall-rules create allow-proxy-connection \
    --allow=TCP:CONTAINER_PORT \
    --source-ranges=10.129.0.0/23 \
    --network=NETWORK_NAME
```
```
apiVersion: networking.k8s.io/v1
kind: Ingress
metadata:
  name: ilb-demo-ingress
  namespace: default
  annotations:
    kubernetes.io/ingress.class: "gce-internal"
spec:
  defaultBackend:
    service:
      name: hostname
      port:
        number: 80
```

Internal LoadBalancer Service (recommended form), from https://docs.cloud.google.com/kubernetes-engine/docs/how-to/internal-load-balancing:
```
apiVersion: v1
kind: Service
metadata:
  name: ilb-svc
spec:
  type: LoadBalancer
  # Request an internal load balancer.
  loadBalancerClass: networking.gke.io/l4-regional-internal
  # Evenly route external traffic to all endpoints.
  externalTrafficPolicy: Cluster
  # Prioritize routing traffic to endpoints that are in the same zone.
  trafficDistribution: PreferSameZone
  selector:
    app: ilb-deployment
  # Forward traffic from TCP port 80 to port 8080 in backend Pods.
  ports:
  - name: tcp-port
    protocol: TCP
    port: 80
    targetPort: 8080
```
```
kubectl apply -f ilb-svc.yaml
kubectl get service ilb-svc --output yaml
```
Annotation form (all supported versions): `networking.gke.io/load-balancer-type: "Internal"` under `metadata.annotations` (parameters page, X3). `PreferSameZone` needs 1.35.0-gke.1811000 or later, earlier versions use `PreferClose` (same page). For a beginner slide, drop `trafficDistribution` and say so in notes.
GKE subsetting before 1.36 (the page omits the backslash after `--location=LOCATION`, fixed here):
```
gcloud container clusters update CLUSTER_NAME \
    --location=LOCATION \
    --enable-l4-ilb-subsetting
```

Gateway API on a Standard cluster, from https://docs.cloud.google.com/kubernetes-engine/docs/how-to/deploying-gateways (the page prints `--location=CLUSTER_LOCATION\` with no space before the backslash, fixed here):
```
gcloud container clusters update CLUSTER_NAME \
    --location=CLUSTER_LOCATION \
    --gateway-api=standard
```
```
kubectl get gatewayclass
```
Documented output lists `gke-l7-global-external-managed`, `gke-l7-regional-external-managed`, `gke-l7-gxlb`, `gke-l7-rilb`, controller `networking.gke.io/gateway`, `ACCEPTED True`.

Proxy-only subnet for regional Gateways (same page):
```
gcloud compute networks subnets create SUBNET_NAME \
    --purpose=REGIONAL_MANAGED_PROXY \
    --role=ACTIVE \
    --region=COMPUTE_REGION \
    --network=VPC_NETWORK_NAME \
    --range=CIDR_RANGE
```

Internal Gateway and HTTPRoute with a header canary (same page):
```
kind: Gateway
apiVersion: gateway.networking.k8s.io/v1
metadata:
   name: internal-http
spec:
  # Specify an existing GatewayClass.
  gatewayClassName: gke-l7-rilb
  listeners:
  # Listen for HTTP traffic on port 80.
  - name: http
    protocol: HTTP
    port: 80
```
```
kind: HTTPRoute
apiVersion: gateway.networking.k8s.io/v1
metadata:
  name: store
spec:
  # Attach the HTTPRoute to a Gateway.
  parentRefs:
  - kind: Gateway
    name: internal-http
  # Route requests that have `store.example.com` in the Host header.
  hostnames:
  - "store.example.com"
  rules:
  # Send requests with the `env: canary` header to the `store-v2` Service.
  - matches:
    - headers:
      - name: env
        value: canary
    backendRefs:
    - name: store-v2
      port: 8080
  # Send requests with `/de` in the path to the `store-german` Service.
  - matches:
    - path:
        value: /de
    backendRefs:
    - name: store-german
      port: 8080
  # Send unmatched requests to the store-v1 Service.
  - backendRefs:
    - name: store-v1
      port: 8080
```
```
kubectl apply -f gateway.yaml
kubectl describe gateways.gateway.networking.k8s.io internal-http
kubectl apply -f store-route.yaml
kubectl describe httproute store
```
The page's `metadata:` line indents `name: internal-http` by three spaces. It is valid YAML, keep it or normalize to two spaces and say so in notes.

External Gateway, from the same page (Pasada 2, the certificate map comes from Certificate Manager):
```
kind: Gateway
apiVersion: gateway.networking.k8s.io/v1
metadata:
  name: external-http
  annotations:
    networking.gke.io/certmap: store-example-com-map
spec:
  # This GatewayClass uses a global external Application Load Balancer.
  gatewayClassName: gke-l7-global-external-managed
  listeners:
  - name: https
    protocol: HTTPS
    port: 443
```

Weighted split 90 and 10, single cluster, from the GA blog (O3, November 11, 2022), which used `v1beta1` and one-space indentation under `spec`:
```
apiVersion: gateway.networking.k8s.io/v1beta1
kind: HTTPRoute
metadata:
  name: store
spec:
 parentRefs:
 - kind: Gateway
   name: internal-http
 hostnames:
 - "store.example.com"
 rules:
 - backendRefs:
   - name: store-v1
     port: 8080
     weight: 90
   - name: store-v2
     port: 8080
     weight: 10
```
Current GKE docs use `apiVersion: gateway.networking.k8s.io/v1` for HTTPRoute (deploying-gateways page). The multi-cluster tutorial shows the same `weight: 90` and `weight: 10` fields on ServiceImport backends. https://docs.cloud.google.com/kubernetes-engine/docs/how-to/deploy-gateway-traffic-splitting. On the slide, use `v1` and say in notes that the blog example was written for `v1beta1`.

Cloud Service Mesh on GKE with the fleet API, from https://docs.cloud.google.com/service-mesh/docs/onboarding/provision-control-plane:
```
gcloud services enable mesh.googleapis.com \
      --project=FLEET_PROJECT_ID
```
```
gcloud container fleet mesh enable --project FLEET_PROJECT_ID
```
```
gcloud container clusters update CLUSTER_NAME \
  --location CLUSTER_LOCATION \
  --fleet-project FLEET_PROJECT_ID
```
```
gcloud container fleet memberships list --project FLEET_PROJECT_ID
```
```
  gcloud container fleet mesh update \
     --management automatic \
     --memberships MEMBERSHIP_NAME \
     --project FLEET_PROJECT_ID \
     --location MEMBERSHIP_LOCATION
```
```
gcloud container fleet mesh describe --project FLEET_PROJECT_ID
```
```
kubectl label namespace NAMESPACE \
    istio.io/rev- istio-injection=enabled --overwrite
```
```
  kubectl get namespace -L istio-injection
```
Documented outputs: membership `cluster-1 ... us-central1`, describe shows `implementation: ISTIOD | TRAFFIC_DIRECTOR` and `'Revision(s) ready for use: asm-managed.'`, namespace column `ISTIO-INJECTION enabled`. Drop the leading spaces of the indented lines on the slide.

STRICT mTLS for one namespace, from https://istio.io/latest/docs/concepts/security/:
```
apiVersion: security.istio.io/v1
kind: PeerAuthentication
metadata:
  name: "example-policy"
  namespace: "foo"
spec:
  mtls:
    mode: STRICT
```
Mesh-wide, from https://docs.cloud.google.com/service-mesh/docs/tutorials/mtls (the Google tutorial uses `v1beta1`):
```
kubectl apply -f - <<EOF
apiVersion: "security.istio.io/v1beta1"
kind: "PeerAuthentication"
metadata:
  name: "mesh-wide"
  namespace: "istio-system"
spec:
  mtls:
    mode: STRICT
EOF
```
```
kubectl get peerauthentication --all-namespaces
```

AuthorizationPolicy by path, from https://istio.io/latest/docs/concepts/security/:
```
apiVersion: security.istio.io/v1
kind: AuthorizationPolicy
metadata:
  name: tester
  namespace: default
spec:
  selector:
    matchLabels:
      app: products
  action: ALLOW
  rules:
  - to:
    - operation:
        paths: ["/test/*", "*/info"]
```

Weights, timeout, retries and circuit breaker, from https://istio.io/latest/docs/concepts/traffic-management/:
```
spec:
  hosts:
  - reviews
  http:
  - route:
    - destination:
        host: reviews
        subset: v1
      weight: 75
    - destination:
        host: reviews
        subset: v2
      weight: 25
```
```
apiVersion: networking.istio.io/v1
kind: VirtualService
metadata:
  name: ratings
spec:
  hosts:
  - ratings
  http:
  - route:
    - destination:
        host: ratings
        subset: v1
    timeout: 10s
```
```
    retries:
      attempts: 3
      perTryTimeout: 2s
```
```
apiVersion: networking.istio.io/v1
kind: DestinationRule
metadata:
  name: reviews
spec:
  host: reviews
  subsets:
  - name: v1
    labels:
      version: v1
    trafficPolicy:
      connectionPool:
        tcp:
          maxConnections: 100
```
ServiceEntry (same page):
```
apiVersion: networking.istio.io/v1
kind: ServiceEntry
metadata:
  name: svc-entry
spec:
  hosts:
  - ext-svc.example.com
  ports:
  - number: 443
    name: https
    protocol: HTTPS
  location: MESH_EXTERNAL
  resolution: DNS
```

Firewall for mesh health checks (legacy load balancing APIs setup), from https://docs.cloud.google.com/service-mesh/legacy/load-balancing-apis/set-up-gke-pods:
```
gcloud compute firewall-rules create fw-allow-health-checks \
    --network NETWORK_NAME \
    --action ALLOW \
    --direction INGRESS \
    --source-ranges 35.191.0.0/16,130.211.0.0/22 \
    --rules tcp
```

## 4. Errata for the lab, and doc conflicts

No new errata rows. The course text never covers Ingress, Gateway API, NEGs, internal load balancing or a service mesh. Its related lines are already in ERRATA E10 (GSP100 LoadBalancer), chapter 3 E13 (GSP021 LoadBalancer) and chapter 4 E8 (GSP318 console menu).

| # | Course says | Current fact | URL |
|---|---|---|---|
| none | (no course text on these topics) | Teach exposure and mesh from the official docs above, marked "Más allá del curso" | n/a |

Doc conflicts and doc typos (notes only, never on a slide as fact):
- Health check ranges. The GKE Ingress page says the automatic rules allow "130.211.0.0/22 and 35.191.0.0/16" for GFEs and health checks. The health check page now lists only `35.191.0.0/16` (IPv4) as probe source, and the firewall rules page lists `130.211.0.0/22` as a GFE proxy range. A rule with both ranges is still correct for an external load balancer. 01-foundations #23 uses both. https://docs.cloud.google.com/load-balancing/docs/firewall-rules
- `kubernetes.io/ingress.class` is deprecated upstream but GKE requires it: "GKE Ingress continues to rely exclusively on the kubernetes.io/ingress.class annotation." Ignore the deprecation warning (GKE Ingress page).
- deploying-gateways prints `--location=CLUSTER_LOCATION\` without a space. internal-load-balancing omits the backslash after `--location=LOCATION`. load-balance-ingress shows the static IP snippet with a stray "```" line. Fixed in section 3.
- PeerAuthentication `apiVersion`: Google tutorial `security.istio.io/v1beta1`, istio.io `security.istio.io/v1`. HTTPRoute: GA blog `v1beta1`, current GKE docs `v1`.
- FIPS: the Cloud Service Mesh overview says "FIPS 140-2", the security overview says the data plane "uses FIPS 140-3 validated encryption modules". Leave FIPS off slides.
- Managed Cloud Service Mesh with the ISTIOD implementation "is deprecated", fleets must move to TRAFFIC_DIRECTOR. New GKE users get TRAFFIC_DIRECTOR (M2).
- Part A UNVERIFIED item, partly resolved: the GKE Ingress how-to uses `us-docker.pkg.dev/google-samples/containers/gke/hello-app:2.0` in its manifest. Pulling it was not tested.

## 5. Bank questions

Suggested order inside each block (REGLA 8, no run of 3 letters): exposure Q70 A, Q143 B, Q180 A. Mesh Q131 B, Q177 C, Q192 D, Q178 B, Q239 C (from part A), Q328 A+E. If the owner keeps Q111 (A), put it between Q177 and Q192.

### Q70 (bank A, verified A, agree with a note)
Stem: expose a GKE app publicly behind a Cloud Load Balancing HTTP(S) load balancer.
- A right: "the controller automatically configures an HTTPS load balancer that allows HTTP or HTTPS traffic to reach your Services." External Ingress "deploys the classic Application Load Balancer." (X5, X7)
- B: Service sin tipo queda solo interno (ClusterIP, part A N6).
- C: Ingress no tiene campo type. (Spec fields X5.)
- D: LoadBalancer crea balanceador de capa 4. ("pass-through load balancer", X2.)
- Note for the explanation: GKE Ingress is in maintenance mode and Google recommends Gateway API (X6). A is still the only layer 7 option offered. Not obsolete.
- OCR: none.
- Teach first: layer 4 versus layer 7, Ingress, Ingress controller, Application Load Balancer, LoadBalancer Service (recall chapter 2 #44 and chapter 3).

### Q143 (bank B, verified B, agree)
Stem: a European version on a new domain must share the same HTTP(S) load balancer external IP.
- B right: "Name-based virtual hosts support routing HTTP traffic to multiple host names at the same IP address." and "Combining multiple Ingress resources into a single Google Cloud load balancer is not supported." (X8)
- A: Ingress nuevo crea otro balanceador e IP.
- C: capa 4 no lee nombres de dominio. Also "Global IP addresses only work with Ingress resource type" (X11).
- D: anotación pide nombre, no comparte balanceador. ("the name of the global IP address resource", X11.)
- OCR: none. Options have no final period, fine.
- Teach first: host rule, URL map, backend service, static IP, `kubernetes.io/ingress.global-static-ip-name`.

### Q180 (bank A, verified A, agree with a note)
Stem: several REST microservices as Kubernetes Services, API changes must not break consumers or third parties.
- A right: path rules send `/v1` and `/v2` to different Services behind one address, "based on the HTTP URI being requested" (X8), and Google APIs put the major version in "the first part of the URI path for REST APIs" (X25).
- B: el cliente elige backend, queda acoplado.
- C: más clústeres y DNS con caché. ("DNS resolvers can be unreliable in terms of respecting TTLs and caching", M17.)
- D: versiones mezcladas, solo sirve en POST.
- Note: today the same answer is built with a Gateway and HTTPRoute path matches (X22). Say it in the explanation, keep A.
- OCR: none.
- Teach first: REST API version, path rule, Ingress fanout, Service Directory (one line), DNS cache (one line).

### Q111 (bank A, OBSOLETE, discard or rewrite)
Stem: backends in Docker on Compute Engine MIGs in several regions, loose coupling, pick the implementation by an HTTP header.
- Bank A (Traffic Director) was right for its time: service routing APIs match headers on Compute Engine (M19).
- Why obsolete: "Anthos Service Mesh and Traffic Director are now Cloud Service Mesh." (O7). Options A and C now name the same product (M3). Option D is also defensible today: the cross-region internal Application Load Balancer "can send traffic to backends in any region" and routes on "headers" (M18).
- If the owner keeps it: answer A, and the explanation must say that A and C are both Cloud Service Mesh today and that in 2023 C meant the Istio-based GKE mesh. Reasons: B: Service Directory registra, no enruta por cabecera. C: entonces era la malla para GKE. D: entonces era un balanceador de una región.
- Recommendation: discard, or write an own question about Cloud Service Mesh service routing APIs on Compute Engine with header matching.
- OCR: none.

### Q131 (bank B, verified B, agree with a rename note)
Stem: some GKE apps talk in clear text inside the cluster. Encrypt quickly, minimal app changes, keep Google support.
- B right: sidecar injection plus mTLS encrypts without code changes. "mTLS is the means by which Cloud Service Mesh implements both authentication and encryption between services." (M8). Injection label (M7), STRICT (M9).
- Rename note: the Google-supported Istio today is Cloud Service Mesh, "Google's fully managed service mesh" (M2). In 2019 to 2022 the option meant the "Istio on GKE" add-on (M3). Say so in the explanation.
- A: NetworkPolicy bloquea tráfico, no lo cifra. ("Anything TLS related" is out of NetworkPolicy, M11.)
- C: cambia cada app y no cifra.
- D: cambia las apps y Google no lo soporta.
- OCR: none.
- Teach first: plain text, TLS, mTLS, sidecar proxy, injection label, Cloud Service Mesh, NetworkPolicy (recall part B), Let's Encrypt (one line).

### Q177 (bank C, verified C, agree)
Stem: Istio with AuthorizationPolicy, NetworkPolicy and mTLS. Requests to some URLs fail, others succeed.
- C right: AuthorizationPolicy matches `paths`, "A list of paths as specified in the HTTP request." It runs "in the server side Envoy proxy" (M10).
- A: NetworkPolicy no ve URL, solo IP. ("IP address or port level (OSI layer 3 or 4)", M11.)
- B: puerto erróneo fallaría todas las rutas.
- D: PERMISSIVE acepta texto plano, no falla. ("Workloads accept both mutual TLS and plain text traffic", M9.)
- OCR: none.
- Teach first: URL path, layer 7 versus layer 3 and 4, AuthorizationPolicy, NetworkPolicy (recall part B), PERMISSIVE, STRICT, "RBAC: access denied".

### Q178 (bank B, verified B, agree with a note)
Stem: GKE microservices call an on-premises CRM and a MySQL database with PII over Cloud VPN. Fluctuating bandwidth causes latency and crashes.
- B right: the mesh adds timeouts, retries and circuit breakers without code changes (M13), and outside services can join it: ServiceEntry lets you "Define retry, timeout, and fault injection policies for external destinations." (M14). Istio covers "hybrid, or on-premises" (M14).
- A: copiar PII a la nube rompe la norma.
- C: más túneles suman capacidad, no toleran latencia. Fact for notes: "Each Cloud VPN tunnel supports up to 250,000 packets per second", "between 1 Gbps and 3 Gbps". https://docs.cloud.google.com/network-connectivity/docs/vpn/concepts/overview
- D: MTU menor no estabiliza el ancho. Fact for notes: Cloud VPN MTU is "1460 bytes" and you must "enable prefragmentation on your peer VPN gateway". https://docs.cloud.google.com/network-connectivity/docs/vpn/concepts/mtu-considerations
- Note: say "Cloud Service Mesh, the Google-managed Istio" in the explanation.
- OCR: none.
- Teach first: latency, timeout, retry, circuit breaker, ServiceEntry, Cloud VPN (one line), PII (one line), Memorystore (one line).

### Q192 (bank D, verified D, agree with a rename)
Stem: hundreds of microservices on GKE, secure their communication with a managed service.
- D right with today's name: Cloud Service Mesh is managed ("Google handles upgrades, scaling, and security for you", M6) and does mTLS (M8). "Anthos Service Mesh and Traffic Director are now Cloud Service Mesh." (O7)
- A: cifra hasta el balanceador, no entre servicios. ("forwards the request without encryption to the application", X13.)
- B: Istio abierto lo instalas y operas tú. ("You can install Istio yourself", M3.)
- C: renueva certificados, no crea mTLS gestionado. Recall module 01 Q267, where cert-manager is already discarded as self-operated.
- Rename fix: keep the option text and explain the rename, or write "Cloud Service Mesh" in option D (owner choice, same as Q239 in part A).
- OCR: none.
- Teach first: east-west versus north-south traffic, mTLS, managed control plane, cert-manager (one line).

### Q328 (bank A and E, verified A and E, agree with a wording fix)
Stem: app on GKE calls a REST service deployed in two GKE clusters in two regions. Set up the connection and health checks.
- A right: REST needs a sidecar. "If you use open source Istio APIs, your data plane is provided by Envoy proxies." Proxyless only fits gRPC services (M4).
- E right: probes for zonal NEG backends come from `35.191.0.0/16` and must be allowed by a firewall rule (M16).
- B: sin proxy exige gRPC, este es REST.
- C: el rango de Services no envía sondeos.
- D: el plano de control GKE no sondea.
- Wording fix: GKE has no "check probe". Suggest "Google Cloud health check probes' IP ranges" for E.
- OCR fixes: "service�s", "control plane�s", "check probe�s" to straight apostrophes.
- "Choose two": the quiz type must support two letters (as Q203 in part A).
- Teach first: multi-cluster, sidecar, proxyless gRPC, NEG, load balancer health check versus probe (recall part A P9), health check firewall rule (recall 01-07 #23).

### Q246 (bank A and C, verified A and E, DISAGREE, chapter 6)
Stem: app on GKE connects to a legacy REST service in two GKE clusters in two regions, resilient, health checks on a separate port.
- A right: Traffic Director (now Cloud Service Mesh, O7) with a sidecar, because the service is REST (M4).
- E right: the probes are centralized, not sent by proxies. "Traffic Director solves this by centralizing health-checks, where a globally distributed, resilient system monitors all service instances." (M16). Their source is `35.191.0.0/16` for zonal NEGs (M16).
- C (bank answer) is wrong per the docs: Envoy proxies probe only "internet NEGs (INTERNET_FQDN_PORT endpoints) and hybrid NEGs (NON_GCP_PRIVATE_IP_PORT endpoints)" (M16). GKE NEGs are `GCE_VM_IP_PORT`. The bank explanation itself says health checks "are performed by the global load balancer infrastructure".
- B: sin proxy exige gRPC, este es REST.
- C: con NEG de GKE el proxy no sondea.
- D: la aplicación no envía los sondeos.
- Rename: "Traffic Director" is Cloud Service Mesh today. Keep the original text and explain, or update the name (owner choice).
- OCR: none.

### Q277 (bank A and C, verified A and E, DISAGREE, chapter 6)
Same scenario as Q246 plus "fewest number of steps" and "probe-based health checks". Same verdict and reasons.
- A right: sidecar (M4). E right: centralized health checks from Google's probe ranges (M16).
- Extra point for "fewest steps": on managed Cloud Service Mesh today, "a per-cluster firewall rule is created" for health checking (M16).
- B: sin proxy exige gRPC, este es REST.
- C: con NEG de GKE el proxy no sondea.
- D: la aplicación no envía los sondeos.
- OCR fix: "Kubemetes" to "Kubernetes".
- Duplicate: Q246 and Q277 are near-identical and both close to Q328. Use one of them in chapter 6 (suggest Q277), or put the two far apart.

### Concepts Q246 and Q277 need from chapters 1 to 5 (chapter 6 spaced review)
- Chapter 2: cluster, regional versus zonal, two clusters in two regions (`c02-cluster-anatomy`, `c02-modes-compare`).
- Chapter 3: Service and ClusterIP (`c03-service-types`), sidecar in one line, firewall rules (`c03-nodeport-firewall`).
- Chapter 5 part A: readiness probe versus load balancer health check (`c05-readiness-lb`, P9).
- Chapter 5 part C: sidecar versus proxyless gRPC, Traffic Director renamed Cloud Service Mesh, NEG, centralized health checks and `35.191.0.0/16` (`c05-csm-names`, `c05-mesh-anatomy`, `c05-mesh-health`).
- Module 01: health check firewall rule, 01-foundations chapter 7 #23 `c07-lb-health-check-firewall`.

## 6. Overlap with earlier decks (recall, do not repeat)

Numbers from `inspect_deck.py` today. Module 01 numbers are per chapter deck. Point with `{lamina:...}`, never by hand.
- 07-kubernetes #44 `c02-lab-expose`: LoadBalancer Service opens the app to internet. Recall before X2.
- 07-kubernetes #42 and #43 `c02-pred-port`: `port` versus `targetPort`. Recall in the Ingress and internal LoadBalancer YAML.
- 07-kubernetes chapter 3 (planned ids): `c03-service-types`, `c03-nodeport-firewall`, `c03-traffic-path` (GCE_VM_IP NEG, Dataplane V2). Recall before X1 and X15.
- 01-foundations chapter 7, #22 `c07-https-lb-architecture`: HTTPS load balancer with a managed certificate. Recall before X7 and X13.
- 01-foundations chapter 7, #23 `c07-lb-health-check-firewall`: health check firewall rule with `130.211.0.0/22,35.191.0.0/16`. Recall in M16, Q328, Q246, Q277.
- 01-foundations chapter 6, #33 `c06-release-strategies`, #34 `c06-blue-green-vs-canary`, #35 `c06-traffic-splitting`: do not re-teach canary or A/B, recall before X23 and M12.
- 01-foundations chapter 8, #7 `c08-golden-signals`, #29 `c08-slo`: recall in M15.
- 01-foundations chapter 4 quiz, Q267: cert-manager and a self-run Ingress controller are discarded as not managed. Recall in Q192 option C.
- 05-cloud-run #157 `c03-traffic-split`: Cloud Run splits by revision percentage. Contrast with HTTPRoute and VirtualService weights.
- 05-cloud-run #21 `c01-https-proxy-port`: the Cloud Run proxy ends HTTPS before the container. Recall in X13.
- 05-cloud-run #57 `c01-ingress-settings`: Cloud Run "ingress" is a network filter setting, not a Kubernetes Ingress (word collision, section 7).
- 04-containers #128 `c02-cr-global-lb`: global load balancer for custom domain and several regions. Recall before X7.
- 04-containers #122 `c02-cr-grpc`: REST and gRPC defined. Recall before M4.
- 00-overview #13 `o02-s12`: the exam guide names Cloud Service Mesh and Kubernetes network policies (notes). Use it as the "why this is on the exam" line.

New in this part: layer 4 versus layer 7 in GKE, internal LoadBalancer Service, Ingress classes and rules, static IP, NEG and container-native load balancing, Gateway API and GatewayClasses, weights and header routing, service mesh, Istio, Envoy, Cloud Service Mesh and its old names, sidecar versus proxyless versus managed data plane, mTLS modes, AuthorizationPolicy, timeouts, retries, circuit breakers, ServiceEntry, mesh telemetry, centralized health checks.

## 7. Proposed analogies and term ownership

New images, all from LigaBarrio, none in the brief's "Analogies" list. Two worlds keep them apart: the league's central mailroom for layer 7 exposure, the interpreters for the mesh.
- Layer 7 (Ingress, Gateway): the league's central mailroom (sala de correo). One street address. The clerk reads the addressee (host) and the department line (path) on each letter and drops it in the right pigeonhole (Service).
- Layer 4 (LoadBalancer Service): recall chapter 3's public phone line. The call passes through without anyone listening to it (passthrough). Internal LoadBalancer is the same line with an internal number that only league offices can dial.
- Q143: a new club joins the cup, so add a pigeonhole label in the same mailroom. A second mailroom means a second street address.
- Static IP: the league's registered street address, it stays even if the mailroom is rebuilt.
- NEG and container-native load balancing: deliver straight to each player's own mailbox instead of to the club house, where someone forwards it again (two hops). The mailroom keeps the mailbox list up to date and lists only players ready to receive (readiness gates).
- Gateway API roles: the postal catalog of counter types (GatewayClass, public counter for the world or internal mail between offices), the counter the league opens at its address (Gateway), and each club's own sorting card (HTTPRoute).
- Weights: the sorter sends exactly 1 of every 10 letters to the new desk. This extends part A's canary image (one stand of four sells the new recipe), it does not replace it.
- Proxy-only subnet (Pasada 2): the desk area reserved for the mailroom's clerks.
- Service mesh and sidecar proxy: every player gets a personal interpreter (intérprete). Players talk only to their interpreter, interpreters talk to each other.
- Mesh control plane: the interpreters' agency, it trains them and hands out the current rules. Managed data plane: the agency replaces outdated interpreters itself, a few at a time, never leaving a team below seven players (part A PDB image).
- Proxyless gRPC: players who already speak the league's common language talk directly and only receive the rulebook.
- mTLS: before talking, both interpreters show each other their agency badge with photo, then switch to a private code. PERMISSIVE: during the transition the agency still lets players without an interpreter talk in plain words. STRICT: only badge holders. This is a mutual check between two people, unlike chapter 2's gate list.
- AuthorizationPolicy: the interpreter's rule card, "only the treasurer may ask for /pagos". NetworkPolicy (part B) cannot read the request, it only sees who calls and on which line.
- Timeout and retries: the interpreter waits at most 10 seconds for an answer, then asks again up to the allowed number of times.
- Circuit breaker: the stadium's electrical breaker that trips on overload so the rest keeps working. The term itself comes from this image.
- ServiceEntry: adding the old registry office outside the league to the interpreters' list of known offices, so the same timeout and retry rules apply.
- Mesh telemetry: the interpreters' shared logbook, how many calls, how slow, how many failed (latency, traffic, errors).
- Centralized health checks: one league inspector visits every office on a schedule and posts who is open, instead of every interpreter phoning every office.

Words that collide (add to the brief's list):
- "Ingress" (Kubernetes object, capital I) versus Cloud Run "ingress" setting (05-cloud-run #57) versus firewall direction "INGRESS" (01-07 #23). Use `glossary_exclude` where the build matches the wrong one.
- "Gateway" (Gateway API resource) versus API Gateway (product, module 09) versus an Istio ingress gateway. Write "Gateway de Kubernetes" on first use.
- Kubernetes Service versus Google Cloud backend service: "one Kubernetes Service object can be related to several Google Cloud backend services." (GKE Ingress page)
- "Plano de control" of the cluster (chapter 2) versus "plano de control de la malla".
- "Proxy": proxy-only subnet (Google's load balancer proxies) versus sidecar proxy (Envoy in your Pod).
- Health check (load balancer) versus probe (part A).

Terms this part defines (max 3 new per slide): capa 4, capa 7, Application Load Balancer, passthrough Network Load Balancer, LoadBalancer interno, `loadBalancerClass`, GKE subsetting (Pasada 2), acceso global (Pasada 2), Ingress, controlador de Ingress, regla de host, regla de ruta, URL map, servicio de backend, IP estática global, NEG, balanceo nativo de contenedores, readiness gate, proxy-only subnet, Gateway API, GatewayClass, Gateway, HTTPRoute, peso (weight), ReferenceGrant (one line), HealthCheckPolicy (one line), Certificate Manager (one line), malla de servicios, Istio, Envoy, proxy sidecar, plano de datos, plano de control de la malla, Cloud Service Mesh, Traffic Director y Anthos Service Mesh (historical names), plano de datos gestionado, gRPC sin proxy, xDS (Pasada 2, one line), etiqueta de inyección, mTLS, PeerAuthentication, PERMISSIVE, STRICT, AuthorizationPolicy, VirtualService, DestinationRule, subset, timeout, reintento, circuit breaker, ServiceEntry, Service Directory (one line).
Recall only: Service, ClusterIP, NodePort, LoadBalancer, EndpointSlice, sidecar, label, namespace, firewall rule, readiness probe, BackendConfig, canary, blue-green, PDB, NetworkPolicy, release channel, Autopilot billing by requests, golden signals, SLO, REST, gRPC.

## 8. Candidate images (do not download yet)

Google Cloud docs: CC BY 4.0 per page footer ("Except as otherwise noted, the content of this page is licensed under the Creative Commons Attribution 4.0 License"), author Google LLC. kubernetes.io: "Documentation Distributed under CC BY 4.0", The Kubernetes Authors. All URLs below returned 200 today.

1. Gateway API roles. https://docs.cloud.google.com/static/kubernetes-engine/images/gateway-architecture.png on https://docs.cloud.google.com/kubernetes-engine/docs/concepts/gateway-api. Alt: "GKE provides Gateway classes. Cluster operators create Gateway resources based on these classes. Application developers create HTTPRoute resources that bind to Gateway resources." Pasada 1 candidate.
2. HTTPRoute rules of the store example. https://docs.cloud.google.com/static/kubernetes-engine/images/httproute-store.svg on the deploying-gateways page. Pairs with the YAML in section 3.
3. Weighted split 90 and 10. https://docs.cloud.google.com/static/kubernetes-engine/images/traffic-split.svg on https://docs.cloud.google.com/kubernetes-engine/docs/concepts/traffic-management.
4. LoadBalancer Service decision tree. https://docs.cloud.google.com/static/kubernetes-engine/images/choose-lb-svc.svg on https://docs.cloud.google.com/kubernetes-engine/docs/concepts/service-load-balancer. Pasada 2, dense.
5. Internal Application Load Balancer flow with proxy-only subnet. https://docs.cloud.google.com/static/kubernetes-engine/images/gke-internal-lb.svg on https://docs.cloud.google.com/kubernetes-engine/docs/concepts/ingress. Pasada 2.
6. Sidecar versus proxyless mesh. https://docs.cloud.google.com/static/service-mesh/docs/images/csm-proxy-enabled.svg and https://docs.cloud.google.com/static/service-mesh/docs/images/csm-proxyless-enabled.svg on the proxyless overview page.
7. Ingress name-based hosting and fanout. https://kubernetes.io/docs/images/ingressNameBased.svg and https://kubernetes.io/docs/images/ingressFanOut.svg on https://kubernetes.io/docs/concepts/services-networking/ingress/. Good for Q143 and Q180.
8. Gateway API kinds. https://kubernetes.io/docs/images/gateway-kind-relationships.svg on https://kubernetes.io/docs/concepts/services-networking/gateway/.

Not recommended: istio.io images (for example https://istio.io/latest/img/service-mesh.svg), because the page footer shows only "© 2026 the Istio Authors" and no license (UNVERIFIED). No mailroom or interpreter photo is proposed (REGLA 9, no generic stock photos). Draw the mailroom and interpreters with native shapes (`flujo`, `comparador`).

## 9. UNVERIFIED items (do not put on slides)

- The official answer keys of Q246, Q277 and Q111. The verdicts above rest on the docs only.
- Date and wording of the rename from "Internal HTTP(S) Load Balancing" to "internal Application Load Balancer" (Q111 option D). Current docs use only the new name.
- Whether managed Cloud Service Mesh supports Istio ambient mode today. A July 25, 2024 release note says "Istio's Ambient mode is not supported", the current supported-features page has no ambient row.
- End date of the "Istio on GKE" add-on.
- The older annotation `cloud.google.com/load-balancer-type: "Internal"`. It is not on the current GKE pages, which show `networking.gke.io/load-balancer-type`.
- License of istio.io content and images.
- A Google Cloud customer page for Cloud Service Mesh or GKE Gateway. None found today.
- The year Lyft open sourced Envoy. The Istio page only says "after successfully using it in production for over a year".
- That `us-docker.pkg.dev/google-samples/containers/gke/hello-app:2.0` pulls today (it is referenced, not tested).
- Exact current wording of the PCD exam guide about Cloud Service Mesh (taken from the 00-overview notes, not re-read today).

## 10. Proposed block plan for this part

Slide ids `c05-`. "Más allá del curso" badge on both blocks. A `prediccion` at most every 6 slides. Concrete before abstract. LigaBarrio case: `frontend` and `marcador` go out through one external Gateway, `auth` stays inside the VPC for the league office tools, and every call between the three runs in the mesh with STRICT mTLS. The old player registry runs on premises (Q178 shape). Placeholder hostnames are a case decision.

### Block A. Exponer la app: Ingress, Gateway y balanceo interno (Pasada 1 essentials, Pasada 2 details)
- `c05-expose-map` (`arbol_decision`, Pasada 1): who calls and what protocol. Inside the cluster ClusterIP, inside the VPC internal LoadBalancer, internet over TCP external LoadBalancer, HTTP with hosts and paths Ingress or Gateway (X1, X2). Recall chapter 3 types and chapter 2 #44.
- `c05-l4-l7` (`comparador`, Pasada 1): phone line passthrough versus mailroom that reads host and path (X1, X2, X5). Analogy slide.
- `c05-ingress-origin` (`origen`, Pasada 1): 2015 Ingress beta, 2018 NEG beta, 2019 Gateway idea, 2022 GKE Gateway GA, 2023 Gateway API GA, today Ingress frozen and in maintenance mode (O1 to O3, X6, C3).
- `c05-ingress-yaml` (`codigo_paso`, Pasada 1): Ingress with two paths, `gce` versus `gce-internal`, what GKE builds (X7, X8, X9). LigaBarrio: `/` to `frontend`, `/api/marcador` to `marcador`.
- `c05-pred-second-domain` (`prediccion`, Pasada 1): the cup site needs the same IP, new Ingress or a new host rule? (X8, prepares Q143).
- `c05-static-ip` (`terminal_paso`, Pasada 2): reserve a global address, annotation takes the name, LoadBalancer needs a regional one (X11).
- `c05-neg` (`antes_despues`, Pasada 1): two hops through the node versus straight to the Pod, readiness gates, ClusterIP behind Ingress (X10, X15, X16). Recall part A L6.
- `c05-gateway-roles` (`capas` or `flujo`, Pasada 1): GatewayClass, Gateway, HTTPRoute and who owns each, image 1 (X17, X18, X22).
- `c05-gateway-yaml` (`codigo_paso`, Pasada 1): internal Gateway plus HTTPRoute with the `env: canary` header and the 90 and 10 weights (X21, X23).
- `c05-pred-gateway-404` (`prediccion`, Pasada 2): a Gateway with no HTTPRoute, what does a request get? (404, X21).
- `c05-gatewayclasses` (`tarjetas`, Pasada 2): global external managed, regional external, internal `rilb`, classic `gxlb`, `-mc`, mesh classes in Preview (X19, X20).
- `c05-internal-lb` (`codigo_paso`, Pasada 2): internal LoadBalancer for `auth`, `loadBalancerClass` versus the annotation, subsetting, global access (X3).
- `c05-internal-l7` (`tarjetas`, Pasada 2): internal Ingress or Gateway needs NEGs, a proxy-only subnet and a manual firewall rule (X14, X21).
- Questions: Q70 (A), Q143 (B), Q180 (A), in that order.

### Block B. Malla de servicios: Cloud Service Mesh, mTLS y tráfico (Pasada 1 why and mTLS, Pasada 2 policies and health)
- `c05-mesh-why` (`origen`, Pasada 1): many microservices, each repeating TLS, retries and metrics. 2016 to 2017 Google, IBM and Lyft, Envoy from Lyft, BeyondProd inside Google (O4, O5, O8, C1, C2).
- `c05-mesh-anatomy` (`flujo`, Pasada 1): control plane of the mesh, data plane of sidecars, injection label and restart (M1, M7). Interpreters analogy.
- `c05-csm-names` (`tarjetas`, Pasada 1): Anthos Service Mesh and Traffic Director became Cloud Service Mesh on May 23, 2024, Istio APIs for GKE, service routing APIs for Compute Engine (O6, O7, M2, M3). Names translator for Q111, Q192, Q246, Q277.
- `c05-dataplane-choices` (`comparador`, Pasada 2): sidecar, proxyless gRPC, managed data plane, Autopilot proxy requests 500m CPU and 512 Mb (M4 to M7). Recall part A D2 and chapter 2 billing by requests.
- `c05-mtls` (`antes_despues`, Pasada 1): TLS where only the server shows a badge versus mTLS where both do, auto mTLS default, PERMISSIVE then STRICT, YAML (M8, M9).
- `c05-pred-strict` (`prediccion`, Pasada 1): a Pod without a sidecar calls `marcador` after STRICT, what happens? (fails, M9).
- `c05-authz` (`codigo_paso`, Pasada 2): AuthorizationPolicy by path, order CUSTOM then DENY then ALLOW, "RBAC: access denied", contrast with NetworkPolicy (M10, M11).
- `c05-mesh-traffic` (`codigo_paso`, Pasada 2): VirtualService weights 75 and 25, header match, DestinationRule subsets (M12). Recall 01-06 #33 to #35 and part A R9.
- `c05-resilience` (`tarjetas`, Pasada 1): timeout, retries, circuit breaker, ServiceEntry for the on-premises registry (M13, M14).
- `c05-mesh-observability` (`tarjetas`, Pasada 2): latency, traffic, errors, SLOs, topology, HTTP only (M15). Recall 01-08 #7 and #29.
- `c05-mesh-health` (`flujo`, Pasada 2): centralized health checks, `35.191.0.0/16`, firewall rule, Envoy probes only internet and hybrid NEGs (M16). Recall 01-07 #23 and part A P9.
- Questions: Q131 (B), Q177 (C), Q192 (D), Q178 (B), Q239 (C, from part A), Q328 (A and E), in that order. If Q111 is kept, insert it after Q177.

Chapter 6: Q246 and Q277 test the same idea as Q328 with "Traffic Director" in the options and answer A and E. Use one of them (suggest Q277, it adds "fewest steps"), late in the review after a question on probes or Services, and never next to another A plus E question. The concepts each needs are listed at the end of section 5.
