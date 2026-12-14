# Module 07 chapter 5, part B: verified facts (workloads and storage, teams and security)

Research for the writer brief of `05-exam-gke.json`, blocks 8 and 9 of the chapter (part A, `module-07-ch5a-facts.md`, covers blocks 1 to 7. Exposure and service mesh are in part C). Facts only, no deck content. Checked on 2026-12-13 against the live official pages (downloaded and read as text, not summarized). Every quote has at most 25 words. Anything not confirmed in an official page is in the UNVERIFIED list. Fact ids continue part A without reusing its prefixes: origins O7 and up, cases C4 and up, errata E19 and up.

- Course source: chapter 5 has no lab. The course text touches this half only twice, both already in the chapter 3 errata: GSP021 volumes (ch3 E6) and the `tls-certs` Secret (ch3 E22). One new row in section 4.
- URL moves found today: the GKE DaemonSet concept page (`concepts/daemonset`) and the GKE Jobs how-to (`how-to/jobs`) now 301-redirect to `get-started/deploy-workloads`, so DaemonSet and Job facts come from kubernetes.io. `concepts/secret` now redirects to `tutorials/workload-identity-secrets` (ch3 fact C3 still cites the old URL). `troubleshooting/troubleshooting-gke-storage` redirects to `troubleshooting/storage`. `concepts/network-policy` returns 404, use `how-to/network-policy`.
- Name changes found today: "Workload Identity" is now "Workload Identity Federation for GKE" (O15). "Anthos Policy Controller" is now "Policy Controller", deprecated since November 12, 2026 (B3). IAM Owner, Editor and Viewer are now "legacy basic roles", the basic roles are Admin, Writer and Reader (T3). `--enable-binauthz` is deprecated in favor of `--binauthz-evaluation-mode` (section 3).
- Deck 07 already defines (do not redefine, recall): namespace (`c02-kube-contexts`, "LigaBarrio usará uno por club"), taint and toleration (`c02-arm-spot`), node pool, Autopilot, Standard, requests, Pod, Deployment, ReplicaSet, Service. Chapter 3 owns volume, ConfigMap, Secret, sidecar, annotation and headless Service (one line each). Part A owns limit, restartPolicy, HPA, PDB and the Autopilot `safe-to-evict` annotation.

## 1. Origin facts

Already covered elsewhere, recall only:
- Kubernetes, GKE, Borg: deck 07-kubernetes `c02-k8s-origin` (chapter 2).
- Unix cron (1975) and Cloud Scheduler: 02-orchestration #203 `c03-cron-origin`, #204 `c03-scheduler-origin`. Cron format #208, time zones #211.
- Cloud Run jobs: 05-cloud-run #24 to #26.
- Binary Authorization: 04-containers #67 `c01-binary-auth` teaches it. For a date in notes: the release notes start on July 25, 2018 and say on September 16, 2019 "The General Availability (GA) version of Binary Authorization is a feature of the Anthos platform." https://docs.cloud.google.com/binary-authorization/docs/release-notes
- Workload Identity: 01-foundations chapter 4 #25 `c04-workload-identity` teaches the concept with no origin. O15 adds the origin because it explains the rename.
- Job objects reached beta in Kubernetes 1.1, the same post as part A O1.

New in this chapter (first time in the guide): StatefulSet, DaemonSet, Kubernetes Job and CronJob, PersistentVolume and PersistentVolumeClaim, StorageClass, Filestore on GKE, RBAC, ResourceQuota, LimitRange, NetworkPolicy, GKE Dataplane V2.

O7. Job, Kubernetes 1.1, David Aronchick (Google), November 9, 2015. The problem: "frequent request for integrated batch jobs, such as processing a batch of images to create thumbnails". The answer: "Job objects introduces a new API object that runs a workload, restarts it if it fails, and keeps trying until it's successfully completed." https://kubernetes.io/blog/2015/11/kubernetes-1-1-performance-upgrades-improved-tooling-and-a-growing-community/

O8. DaemonSet, Kubernetes 1.2, David Aronchick (Google), March 17, 2016. "Simplified One-Pod-Per-Node Applications (via the Beta DaemonSet API)" that "allows you to schedule a service (such as a logging agent) that runs one, and only one, pod per node." The logging agent is the example from day one (Q166). https://kubernetes.io/blog/2016/03/kubernetes-1-2-even-more-performance-upgrades-plus-easier-application-deployment-and-management/

O9. StatefulSet started as PetSet.
- Kubernetes 1.3, Aparna Sinha (Google), July 6, 2016: for "stateful workloads (such as databases or key value stores)" there was "a new 'PetSet' object with raft of alpha features". https://kubernetes.io/blog/2016/07/kubernetes-1-3-bridging-cloud-native-and-enterprise-workloads/
- Kubernetes 1.5, December 13, 2016: "StatefulSet beta (formerly known as PetSet) allows workloads that require persistent identity or per-instance storage to be created, scaled, deleted and repaired on Kubernetes." https://kubernetes.io/blog/2016/12/kubernetes-1-5-supporting-production-workloads/
- Kubernetes 1.9, December 15, 2017, GA of apps/v1: "The Apps Workloads API groups the DaemonSet, Deployment, ReplicaSet, and StatefulSet APIs together". https://kubernetes.io/blog/2017/12/kubernetes-19-workloads-expanded-ecosystem/

O10. StorageClass and dynamic provisioning, Saad Ali, Michelle Au, Matthew De Lio (Google), March 29, 2017. The problem: "Before dynamic provisioning, cluster administrators had to manually make calls to their cloud or storage provider to provision new storage volumes". "In the Kubernetes 1.6 release, dynamic provisioning has been promoted to stable (having entered beta in 1.4)." https://kubernetes.io/blog/2017/03/dynamic-provisioning-and-storage-classes-kubernetes/

O11. RBAC.
- Beta in 1.6, Jacob Simpson, Greg Castle, CJ Cullen (Google), April 6, 2017. The problem with the older ABAC: it "requires ssh and root filesystem access on the master VM of the cluster to make authorization policy changes" and "the cluster API server must be restarted." https://kubernetes.io/blog/2017/04/rbac-support-in-kubernetes/
- GA in 1.8, Eric Chiang (CoreOS), October 28, 2017: "Users start with no permissions and must explicitly be granted access by an administrator." https://kubernetes.io/blog/2017/10/using-rbac-generally-available-18/

O12. NetworkPolicy stable in Kubernetes 1.7, Aparna Sinha (Google) and Ihor Dvoretskyi (Mirantis), June 30, 2017. "The Network Policy API is promoted to stable." It "allows users to set and enforce rules governing which pods can communicate with each other." https://kubernetes.io/blog/2017/06/kubernetes-1-7-security-hardening-stateful-application-extensibility-updates/

O13. CronJob stable in Kubernetes 1.21, April 8, 2021. "CronJobs (previously ScheduledJobs) has been a beta feature since Kubernetes 1.8!" and "With 1.21 we get to finally see this widely used API graduate to stable." https://kubernetes.io/blog/2021/04/08/kubernetes-1-21-release-announcement/

O14. Filestore, Tad Hunt and Chris Talbott (Google), June 26, 2018: "managed file storage for applications that require a file system interface and a shared file system", for "Google Compute Engine and Kubernetes Engine instances". https://cloud.google.com/blog/products/gcp/new-cloud-filestore-service-brings-gcp-users-high-performance-file-storage. Release notes: "Beta release of Cloud Filestore" on July 12, 2018, "GA release of Cloud Filestore" on April 08, 2019. https://docs.cloud.google.com/filestore/docs/release-notes. The product name today is "Filestore".

O15. Workload Identity.
- Mike Danese and Aaron Small (Google), June 24, 2019, in beta: "the new—and now recommended—way for GKE applications to authenticate to and consume other Google Cloud services." The two old ways: "Storing service account keys as Kubernetes secrets, or using the node's IAM service account." https://cloud.google.com/blog/products/containers-kubernetes/introducing-workload-identity-better-authentication-for-your-gke-applications
- Rename, Cynthia Thomas and Shaun Liu (Google), November 21, 2024: "Earlier this year, we renamed it Workload Identity Federation for GKE". IAM now references KSAs directly, "six configuration steps to three". https://cloud.google.com/blog/products/identity-security/make-iam-for-gke-easier-to-use-with-workload-identity-federation

O16. GKE Dataplane V2, Gobind Johar and Varun Marupadi (Google), August 19, 2020: "Today, we're introducing GKE Dataplane V2, an opinionated dataplane that harnesses the power of eBPF and Cilium". Editor's note: "As of May 10, 2021, GKE Dataplane V2 is generally available starting with GKE version 1.20.6-gke.700." https://cloud.google.com/blog/products/containers-kubernetes/bringing-ebpf-and-cilium-to-google-kubernetes-engine
- November 19, 2026: "the preview of in-place migration, allowing you to transition eligible VPC-native clusters from GKE Dataplane V1 to GKE Dataplane V2". https://cloud.google.com/blog/products/networking/gke-dataplane-v2-in-place-migration

Real cases (self-reported, say so in notes):

C4. Jellyfish, WordPress on GKE with Filestore (2018 blog of O14): "Cloud Filestore enabled us to simply and natively integrate Wordpress on Kubernetes Engine". Ashley Maloney, Lead DevOps Engineer at Jellyfish Online Marketing. Matches Q175 (shared files without rewriting) and Q97 (blogs).

C5. Google's own SaaS example, a documentation example, not a customer (use it as the Q97 scenario): "a blogging platform could run on a multi-tenant cluster." "The platform's control plane and each hosted blog would all run in separate namespaces." https://docs.cloud.google.com/kubernetes-engine/docs/concepts/multitenancy-overview

## 2. Core concepts at beginner level

### 2a. Workload controllers

W1. StatefulSet. https://kubernetes.io/docs/concepts/workloads/controllers/statefulset/ (W1 to W3 unless noted)
- "A StatefulSet runs a group of Pods, and maintains a sticky identity for each of those Pods."
- "These pods are created from the same spec, but are not interchangeable: each has a persistent identifier that it maintains across any rescheduling."
- Use it for: "Stable, unique network identifiers.", "Stable, persistent storage.", "Ordered, graceful deployment and scaling.", "Ordered, automated rolling updates."
- Otherwise: "Deployment or ReplicaSet may be better suited to your stateless needs."
- GKE: "StatefulSets represent a set of Pods with unique, persistent identities, and stable hostnames that GKE maintains regardless of where they are scheduled." "For stateless applications, use Deployments." https://docs.cloud.google.com/kubernetes-engine/docs/concepts/statefulset

W2. Identity and order.
- Names: hostname pattern `$(statefulset name)-$(ordinal)`, "The example above will create three Pods named web-0,web-1,web-2."
- DNS: each Pod gets `$(podname).$(governing service domain)`. "StatefulSets currently require a Headless Service to be responsible for the network identity of the Pods. You are responsible for creating this Service."
- Order: "created sequentially, in order from {0..N-1}" and "terminated in reverse order, from {N-1..0}". "web-1 will not be deployed before web-0 is Running and Ready". `OrderedReady` is the default policy, `Parallel` relaxes the order.
- GKE caveat: "the IP addresses that are assigned to a replica can change if GKE reschedules or evicts a Pod." Use Services, never fixed IPs (GKE StatefulSet URL).

W3. Storage per Pod.
- "For each VolumeClaimTemplate entry defined in a StatefulSet, each Pod receives one PersistentVolumeClaim."
- Data safety first: "Deleting and/or scaling a StatefulSet down will not delete the volumes associated with the StatefulSet."
- `persistentVolumeClaimRetentionPolicy` (stable since 1.32): `whenDeleted` and `whenScaled`, each `Retain` (default) or `Delete`.
- GKE: "StatefulSets are the recommended method of deploying stateful applications that require a unique volume per replica." https://docs.cloud.google.com/kubernetes-engine/docs/concepts/persistent-volumes

W4. The Deployment plus disk trap (Pasada 1 prediction). https://docs.cloud.google.com/kubernetes-engine/docs/concepts/persistent-volumes
- "all replicas of a Deployment share the same PersistentVolumeClaim." "only volumes with the ReadWriteMany mode can work in this setting."
- "Even Deployments with one replica using ReadWriteOnce volume are not recommended." The rollout creates the new Pod first (part A R5) and "the second Pod can't start because the ReadWriteOnce volume is already in use".
- Managed alternative: "A managed database, such as Cloud SQL or Spanner, provides reduced operational overhead". "In GKE, PersistentVolume storage is backed by Compute Engine disks." https://docs.cloud.google.com/kubernetes-engine/docs/get-started/deploy-workloads

W5. DaemonSet. https://kubernetes.io/docs/concepts/workloads/controllers/daemonset/
- "A DaemonSet ensures that all (or some) Nodes run a copy of a Pod." "As nodes are added to the cluster, Pods are added to them."
- Typical uses: "running a cluster storage daemon on every node", "running a logs collection daemon on every node", "running a node monitoring daemon on every node".
- Node changes vanish, use a DaemonSet: "Modifications on the boot disk of a node VM do not persist across node re-creations." Re-creation happens on upgrades, auto-repair and autoscaling. "To preserve modifications across node re-creation, use a DaemonSet." https://docs.cloud.google.com/kubernetes-engine/docs/concepts/node-images
- Own log agent on GKE: "you can deploy your own custom fluentd or fluentbit DaemonSet to collect application logs." Caution: with both agents collecting the same logs "you will see duplicate logs in Logging." https://docs.cloud.google.com/kubernetes-engine/docs/concepts/about-logs
- GKE itself ships DaemonSets: Dataplane V2 runs "as a DaemonSet named anetd to each node in the cluster" (K3 URL).
- Autopilot: default requests for "Containers in DaemonSets": "CPU: 50 mCPU", "Memory: 100 MiB" (https://docs.cloud.google.com/kubernetes-engine/docs/concepts/autopilot-resource-requests). "Autopilot blocks SSH access to nodes." Read-only hostPath is allowed "for /var/log/ path prefixes" (https://docs.cloud.google.com/kubernetes-engine/docs/concepts/autopilot-security). Privileged agents need a partner allowlist, since Autopilot clusters "don't usually allow workloads that require elevated privileges" (https://docs.cloud.google.com/kubernetes-engine/docs/resources/autopilot-partners).

W6. Job. https://kubernetes.io/docs/concepts/workloads/controllers/job/
- "Jobs represent one-off tasks that run to completion and then stop." "A Job creates one or more Pods and will continue to retry execution of the Pods until a specified number of them successfully terminate."
- "Only a RestartPolicy equal to Never or OnFailure is allowed." (recall part A L2)
- Retries: "The .spec.backoffLimit is set by default to 6". Failed Pods come back "with an exponential back-off delay (10s, 20s, 40s ...) capped at ten minutes." (Container restarts cap at 5 minutes, part A L2. Different mechanism, not a conflict.)
- Three shapes: non-parallel, fixed completion count (`.spec.completions`), work queue (`.spec.parallelism` only).
- Deadline: "a Job's .spec.activeDeadlineSeconds takes precedence over its .spec.backoffLimit." Cleanup with `ttlSecondsAfterFinished` (stable since 1.23).
- Long Jobs on Autopilot: recall part A D5 (`safe-to-evict=false`, up to seven days).

W7. CronJob. https://kubernetes.io/docs/concepts/workloads/controllers/cron-jobs/
- "A CronJob creates Jobs on a repeating schedule." "One CronJob object is like one line of a crontab (cron table) file on a Unix system." For "backups, report generation, and so on."
- Format (recall 02-orchestration #208): "0 3 * * 1 means this task is scheduled to run weekly on a Monday at 3 AM."
- Time zone: "For CronJobs with no time zone specified, the kube-controller-manager interprets schedules relative to its local time zone." Set `.spec.timeZone` (stable since 1.27). `CRON_TZ` or `TZ` inside the schedule fails validation.
- `concurrencyPolicy`: "Allow (default)", Forbid "skips the new Job run", Replace "replaces the currently running Job run with a new Job run".
- "the Jobs that you define should be idempotent." History defaults: successful 3, failed 1. Name at most 52 characters.
- GKE: "CronJobs is generally available (GA) in Google Kubernetes Engine (GKE) version 1.21 and later." https://docs.cloud.google.com/kubernetes-engine/docs/how-to/cronjobs

### 2b. Storage

V1. Volumes are present when the process starts (recall ch3 C4 and E6 for ephemeral versus persistent). "a process in the container sees a filesystem view composed from the initial contents of the container image, plus volumes (if defined)". "After a crash, kubelet restarts the container with a clean state." https://kubernetes.io/docs/concepts/storage/volumes/

V2. PersistentVolume and PersistentVolumeClaim. https://kubernetes.io/docs/concepts/storage/persistent-volumes/
- "A PersistentVolume (PV) is a piece of storage in the cluster that has been provisioned by an administrator or dynamically provisioned using Storage Classes." It has "a lifecycle independent of any individual Pod that uses the PV."
- "A PersistentVolumeClaim (PVC) is a request for storage by a user. It is similar to a Pod." "Pods consume node resources and PVCs consume PV resources."
- "PVCs are requests for those resources and also act as claim checks to the resource." (base for the coat check analogy)
- Static or dynamic: "There are two ways PVs may be provisioned: statically or dynamically."
- GKE: "In GKE, a PersistentVolume is typically backed by a persistent disk." "Pods use claims as volumes." "Most of the time, you don't need to directly configure PersistentVolume objects or create Compute Engine persistent disks." https://docs.cloud.google.com/kubernetes-engine/docs/concepts/persistent-volumes

V3. StorageClass. https://kubernetes.io/docs/concepts/storage/storage-classes/
- "A StorageClass provides a way for administrators to describe the classes of storage they offer." Fields `provisioner`, `parameters`, `reclaimPolicy`.
- "If no reclaimPolicy is specified when a StorageClass object is created, it will default to Delete."
- Binding: "When unset, Immediate mode is used by default." `WaitForFirstConsumer` "will delay the binding and provisioning of a PersistentVolume until a Pod using the PersistentVolumeClaim is created."
- Only grow: "You can only use the volume expansion feature to grow a Volume, not to shrink it."

V4. StorageClasses on GKE.
- The Compute Engine persistent disk CSI Driver installs "standard-rwo, using balanced persistent disk" and "premium-rwo, using SSD persistent disk". It "is always enabled in Autopilot clusters and can't be disabled or edited." https://docs.cloud.google.com/kubernetes-engine/docs/how-to/persistent-volumes/gce-pd-csi-driver
- Defaults by access mode: "For ReadWriteOnce claims: GKE defaults to the standard-rwo StorageClass." "For ReadWriteMany claims: In GKE version 1.37.1 and later, GKE defaults to the regional-rwx StorageClass." `standard-rwo` uses `WaitForFirstConsumer`: "the PersistentVolume won't be created until a Pod is scheduled to consume the volume." (persistent-volumes URL of V2)

V5. Access modes.
- kubernetes.io (V2 URL): ReadWriteOnce "mounted as read-write by a single node", ReadOnlyMany "read-only by many nodes", ReadWriteMany "read-write by many nodes", ReadWriteOncePod "read-write by a single Pod". RWO "still can allow multiple pods to access ... that volume when the pods are running on the same node." Trap: "Volume access modes do not enforce write protection once the storage has been mounted."
- GKE (V2 GKE URL): "Filestore is the recommended solution for multi-writer shared file access on GKE." "Standard Compute Engine persistent disks don't support this access mode." (RWX). Persistent disks do support ROX, "An example use case is serving static content across multiple replicas." "you can't attach persistent disks in write mode on multiple nodes at the same time" (exception: Hyperdisk Balanced High Availability with `volumeMode: Block`, Pasada 2 at most).

V6. Reclaim policy (GKE V2 URL unless noted).
- "reclaimPolicy: Delete: This is the default policy. When the PVC is deleted, the PersistentVolume (PV) object and the underlying disk ... are automatically deleted."
- "reclaimPolicy: Retain: If you set this policy, the PersistentVolume and the underlying disk are not deleted when you delete the PersistentVolumeClaim."
- Lost disks: "the most common cause is a reclaimPolicy field that's set to Delete in the StorageClass".
- Cluster deletion: "When a GKE cluster is deleted, GKE retains PersistentVolume resources with either the Delete or Retain reclaim policy."

V7. Pre-existing disk as a PV. https://docs.cloud.google.com/kubernetes-engine/docs/how-to/persistent-volumes/preexisting-pd
- "Dynamically provisioned PersistentVolume resources are empty when they are created." (V2 GKE URL)
- The `storageClassName` of PV and PVC must match. "if you need extra functionality configured by a StorageClass, like volume resizing, then storageClassName must refer to an existing StorageClass object."
- "The persistent disk must be in the same zone as the cluster nodes."

V8. Volume expansion (Q280).
- kubernetes.io (V2 URL): "To request a larger volume for a PVC, edit the PVC object and specify a larger size." "A new PersistentVolume is never created to satisfy the claim. Instead, an existing volume is resized." Warning: "Directly editing the size of a PersistentVolume can prevent an automatic resize of that volume." "Any in-use PVC automatically becomes available to its Pod as soon as its file system has been expanded." File systems: "XFS, Ext3, or Ext4."
- GKE: needs `allowVolumeExpansion: true` in the StorageClass, then "Request a change in volume capacity by editing your PersistentVolumeClaim's spec.resources.requests.storage field." "Don't edit the capacity of the PersistentVolume object directly." Otherwise "Kubernetes will assume that the backing volume was manually resized, and that no expansion is required." "You can't use volume expansion when using ReadOnlyMany access mode." StatefulSets: edit each PVC, editing `volumeClaimTemplates` "will cause an error." https://docs.cloud.google.com/kubernetes-engine/docs/how-to/persistent-volumes/volume-expansion
- GKE fix when the PV was edited: "Edit the PersistentVolumeClaim object and set spec.resources.requests.storage to a value that is higher than was used in the PersistentVolume." Then "PersistentVolume, PersistentVolumeClaim and container file system should be automatically resized by the kubelet." https://docs.cloud.google.com/kubernetes-engine/docs/troubleshooting/storage

V9. Filestore on GKE.
- "Filestore instances are fully managed file servers on Google Cloud". It "provides multiple reader, multiple writer access, letting you mount your GKE PersistentVolumes as read-write by many nodes." https://docs.cloud.google.com/filestore/docs/overview
- "Use Filestore storage if your applications need network file system (NFS) access and multiple readers and writers." Suitable for "content management systems, application migration, data analytics, rendering, and media processing." https://docs.cloud.google.com/kubernetes-engine/docs/concepts/storage-overview
- "The Filestore CSI driver is the primary way for you to use Filestore instances with Google Kubernetes Engine (GKE)." "The Filestore CSI driver is enabled by default for Autopilot clusters." "In Google Kubernetes Engine version 1.36.3 and later, GKE enables the Filestore CSI driver by default on all new Standard and Autopilot clusters." Provisioner `filestore.csi.storage.gke.io`. Linux nodes only. https://docs.cloud.google.com/kubernetes-engine/docs/how-to/persistent-volumes/filestore-csi-driver (rest of V9)
- Installed StorageClasses: `zonal-rwx`, `enterprise-rwx`, `enterprise-multishare-rwx`, `standard-rwx` (basic HDD), `premium-rwx` (basic SSD). RWX claims without a class get `regional-rwx` (1.37.1 and later). "Filestore uses the NFSv3 file system protocol on the Filestore instance by default".
- Filestore needs no zone from the Pod: "Filestore instances are accessible from any zone." Expansion and snapshots (backups) are supported.

V10. Cloud Storage FUSE is not a shared NFS disk (Q175 option A).
- "Cloud Storage FUSE is not POSIX compliant. For a POSIX file system product in Google Cloud, see Google Cloud Managed Lustre or Filestore." "Cloud Storage FUSE does not support file locking or file patching." Same object from several mounts: the first flush wins, the others get `ESTALE`, "we strongly recommend against multiple sources modifying the same object." https://docs.cloud.google.com/storage/docs/cloud-storage-fuse/overview
- Filestore overview lists what FUSE lacks: "POSIX compliance", "Hard links and file locking" (V9 URL).

V11. ConfigMap and NFS volumes (Q175 option D, Q116). https://kubernetes.io/docs/reference/storage/volume-types/
- "A ConfigMap is always mounted as readOnly." Size: "The data stored in a ConfigMap cannot exceed 1 MiB." (https://kubernetes.io/docs/concepts/configuration/configmap/)
- "NFS can be mounted by multiple writers simultaneously." "You must have your own NFS server running with the share exported before you can use it."
- Autopilot allows "nfs for network file system volumes" (W5 autopilot-security URL).

### 2c. Teams: namespaces, IAM and RBAC, quotas

T1. Namespaces (recall chapter 2, add only these). https://kubernetes.io/docs/concepts/overview/working-with-objects/namespaces/
- "Namespaces are intended for use in environments with many users spread across multiple teams, or projects."
- "Namespaces are a way to divide cluster resources between multiple users (via resource quota)."
- "For a production cluster, consider not using the default namespace."

T2. Multi-tenancy on GKE. https://docs.cloud.google.com/kubernetes-engine/docs/concepts/multitenancy-overview
- "A multi-tenant cluster is shared by multiple users and/or workloads which are referred to as "tenants"."
- Advantages over many clusters: "Reduced management overhead", "Reduced resource fragmentation", "No need to wait for cluster creation for new tenants".
- Enterprise: "Typically, each tenant has a corresponding namespace." "Alternative models of multi-tenancy with a tenant per cluster, or a tenant per Google Cloud project, are harder to manage."
- Honest limit: "Kubernetes cannot guarantee perfectly secure isolation between tenants".
- Environments go in separate clusters, namespaces carry the team: "avoid tying the environment name (development, staging, and production) to the namespace name and instead use the same name across environments." https://docs.cloud.google.com/kubernetes-engine/docs/best-practices/enterprise-multitenancy
- kubernetes.io: "it is critical to ensure that each tenant has the appropriate access to only the namespaces they need, and no more." https://kubernetes.io/docs/concepts/security/multi-tenancy/

T3. IAM and RBAC in GKE.
- "IAM is not specific to Kubernetes" and "operates primarily at the level of the Google Cloud project." RBAC "lets you create and grant roles (sets of permissions) for any object or type of object within the cluster." https://docs.cloud.google.com/kubernetes-engine/docs/how-to/role-based-access-control (rest of this bullet group)
- "To authorize an action, GKE checks for an RBAC policy first. If there isn't an RBAC policy, GKE checks for IAM permissions."
- "by default Google Cloud users do not have any Kubernetes RBAC RoleBindings." "In almost all cases, Kubernetes RBAC can be used instead of IAM."
- Getting in: "GKE users require at minimum, the container.clusters.get IAM permission in the project that contains the cluster." It is in Kubernetes Engine Cluster Viewer (`roles/container.clusterViewer`) and "does not authorize them to perform any actions inside those clusters."
- IAM cannot target a namespace: "An IAM role grants privileges across all clusters in the project". You can't "limit creation to a specific Namespace or to a specific cluster in the project." https://docs.cloud.google.com/kubernetes-engine/docs/concepts/access-control
- Kubernetes Engine Developer (`roles/container.developer`): "Provides access to Kubernetes API objects inside clusters." Lowest grant level: Project. https://docs.cloud.google.com/kubernetes-engine/docs/how-to/iam
- Basic roles today: "The basic roles in IAM are Admin (roles/admin), Writer (roles/writer), and Reader (roles/reader)." Owner, Editor and Viewer are "legacy basic roles". Viewer: "Permissions for read-only actions that don't affect state". Editor: "All viewer permissions, plus permissions for actions that modify state". "In production environments, do not grant basic roles unless there is no alternative." https://docs.cloud.google.com/iam/docs/roles-overview

T4. RBAC objects. https://kubernetes.io/docs/reference/access-authn-authz/rbac/ (T4 and T5)
- Four kinds: Role, ClusterRole, RoleBinding, ClusterRoleBinding. "Permissions are purely additive (there are no "deny" rules)."
- "A Role always sets permissions within a particular namespace". ClusterRole "is a non-namespaced resource."
- A binding "holds a list of subjects (users, groups, or service accounts), and a reference to the role being granted." "A RoleBinding grants permissions within a specific namespace whereas a ClusterRoleBinding grants that access cluster-wide."
- A RoleBinding may point to a ClusterRole and "bind that ClusterRole to the namespace of the RoleBinding." "After you create a binding, you cannot change the Role or ClusterRole that it refers to."
- GKE subjects: Google Cloud user (`User`, email), Kubernetes ServiceAccount (`ServiceAccount`), IAM service account (`User`, email), Google Group (`Group`, member of `gke-security-groups`). Test with `kubectl auth can-i`: without `--as` IAM decides, "when you append the --as flag, Kubernetes RBAC performs the authorization." (T3 RBAC URL)

T5. Default user-facing ClusterRoles (Q207).
- cluster-admin: "Allows super-user access to perform any action on any resource."
- admin: "intended to be granted within a namespace using a RoleBinding." It "allows read/write access to most resources in a namespace, including the ability to create roles and role bindings within the namespace." It "does not allow write access to resource quota or to the namespace itself."
- edit: "Allows read/write access to most objects in a namespace." It "does not allow viewing or modifying roles or role bindings."
- view: "Allows read-only access to see most objects in a namespace." It "does not allow viewing Secrets".
- GKE enterprise guide uses exactly this: tenant admin is "Defined with the admin ClusterRole in a RoleBinding" (T2 enterprise URL).

T6. ResourceQuota. https://kubernetes.io/docs/concepts/policy/resource-quotas/
- The problem: "one team could use more than its fair share of resources." A ResourceQuota "provides constraints that limit aggregate resource consumption per namespace."
- Rejection: "the control plane rejects that request with HTTP status code 403 Forbidden."
- With cpu or memory quotas, "users must specify requests or limits for those values when they define a Pod; otherwise, the quota system may reject pod creation."
- Deployment caveat: its creation "succeeds, but the Deployment may not be able to get all of the Pods it manages to exist."
- "Neither contention nor changes to quota will affect already created resources." Oversubscribed clusters: "first-come-first-served".
- GKE: "Resource quotas let you ensure that no tenant uses more than its assigned share of cluster resources." (T2 URL). Enterprise guide: "To ensure all tenants that share a cluster have fair access to the cluster resources, enforce resources quotas." (T2 enterprise URL)
- Noisy neighbor: "Quotas prevent a single tenant from consuming greater than their allocated share of resources" (T2 kubernetes.io URL).

T7. LimitRange. https://kubernetes.io/docs/concepts/policy/limit-range/
- "By default, containers run with unbounded compute resources on a Kubernetes cluster."
- A LimitRange is "a policy to constrain the resource allocations (limits and requests) that you can specify for each applicable object kind" in a namespace.
- It can enforce min and max per Pod or container, min and max storage per PVC, a request to limit ratio, and "Set default request/limit for compute resources in a namespace and automatically inject them to Containers at runtime."
- "LimitRange validations occur only at Pod admission stage, not on running Pods." Two LimitRanges: "it is not deterministic which default value will be applied." A default limit below a submitted request makes the Pod unschedulable.
- Quota plus LimitRange (Q113): "You can define a LimitRange to force defaults on pods that make no compute resource requirements" (T6 URL).

### 2d. Identity and secrets

I1. Kubernetes ServiceAccount (KSA). "A service account is a type of non-human account that, in Kubernetes, provides a distinct identity in a Kubernetes cluster." https://kubernetes.io/docs/concepts/security/service-accounts/. "If you don't assign a ServiceAccount to your workload, Kubernetes assigns the default ServiceAccount in the namespace." (I5 URL). KSA versus IAM service account: KSAs "provide an identity for processes running in your GKE pods", IAM service accounts "allow applications to make authorized calls to Google Cloud APIs" (I2 URL).

I2. Workload Identity Federation for GKE, what it is. https://docs.cloud.google.com/kubernetes-engine/docs/concepts/workload-identity (I2 to I4)
- "In most cases, Workload Identity Federation for GKE is the recommended way" for GKE workloads that call Google Cloud.
- It grants "access to specific Google Cloud APIs without needing manual configuration or less secure methods like service account key files." It lets you "assign distinct, fine-grained identities and authorization for each application in your cluster."
- GKE creates the pool `PROJECT_ID.svc.id.goog`. "Google Cloud manages the workload identity pool and provider for you". The GKE metadata server "intercepts credential requests from workloads, on every node."
- "Enabling Workload Identity Federation for GKE on the cluster doesn't grant your workloads any additional IAM permissions."

I3. Credential flow (for `flujo_eventos`): ADC asks the metadata server, the GKE metadata server gets a KSA token (a JWT signed by the API server), Security Token Service exchanges it for "a short-lived federated access token". Code does not change: "Existing code that authenticates using the instance metadata server (like code using the Google Cloud client libraries) should work without modification." (I5 URL). Images still pull with the node: GKE "still uses the configured IAM service account for the node pool to pull container images".

I4. Principals and identity sameness.
- One KSA: `principal://iam.googleapis.com/projects/PROJECT_NUMBER/locations/global/workloadIdentityPools/PROJECT_ID.svc.id.goog/subject/ns/NAMESPACE/sa/SERVICEACCOUNT`. Whole namespace: `principalSet://.../namespace/NAMESPACE`.
- Trap: grant IAM access to a namespace name that exists in two clusters and "the workloads in that namespace in both clusters get that access." Limit with IAM conditions.

I5. Enabling it. https://docs.cloud.google.com/kubernetes-engine/docs/how-to/workload-identity
- "In Autopilot, Workload Identity Federation for GKE is always enabled."
- Standard: cluster first, then node pools. "Existing node pools are unaffected, but any new node pools in the cluster use Workload Identity Federation for GKE." Updating a pool "immediately enables Workload Identity Federation for GKE for any workloads running in the node pool".
- Best practice: "Use IAM principal identifiers to configure Workload Identity Federation for GKE." Linking a KSA to an IAM service account is the "Alternative" for APIs with limitations, and then "Both the IAM allow policy and the annotation are required".
- With network policy in Standard: "You must allow egress to the metadata server if you use network policy with Workload Identity Federation for GKE." (K2 URL)

I6. Secrets at rest (recall ch3 C2 and C3, add the mechanism). https://docs.cloud.google.com/kubernetes-engine/docs/how-to/encrypting-secrets
- "Application-layer secrets encryption provides an additional layer of security for sensitive data stored in the cluster state database." You "use a key managed with Cloud KMS".
- GKE 1.35 or later: with Spanner as the store it "encrypts all Kubernetes API objects", with etcd it "primarily encrypts Secrets."
- Envelope encryption: a data encryption key (DEK) encrypts the Secrets, a key encryption key (KEK) encrypts the DEK, "Kubernetes does not store the KEK."
- Upstream wording for Q171: the KMS provider "uses gRPC to communicate with a specific KMS plugin", KMS v1 is "deprecated (since Kubernetes v1.28)", use v2. https://kubernetes.io/docs/tasks/administer-cluster/kms-provider/

I7. Secret Manager is Google's first choice (Q171 note).
- "Whenever possible, we recommend that you programmatically access secrets through the Secret Manager API." https://docs.cloud.google.com/kubernetes-engine/docs/tutorials/workload-identity-secrets (moved from `concepts/secret`)
- Secret Manager add-on with rotation: "secret updates in Secret Manager are periodically pushed to mounted Pod volumes without requiring a Pod restart." Default interval 2 minutes, minimum 60 seconds, needs GKE 1.32.2-gke.1059000 or later. https://docs.cloud.google.com/secret-manager/docs/secret-manager-managed-csi-component. Recall 05-cloud-run #114.

I8. Why keys are the old way (recall 01-foundations ch. 4 #17 `c04-sa-key-risks`): the 2019 post says keys "only expire every 10 years (or until you manually rotate them)" and the node account is shared, "every other pod on the node should not" have its access (O15 URL).

### 2e. Network policy and Dataplane V2

K1. NetworkPolicy basics. https://kubernetes.io/docs/concepts/services-networking/network-policies/
- For "traffic flow at the IP address or port level (OSI layer 3 or 4)". Peers are other Pods, namespaces and IP blocks.
- Default: "By default, a pod is non-isolated for ingress; all inbound connections are allowed." Same for egress.
- "Network policies do not conflict; they are additive." "both the egress policy on the source pod and the ingress policy on the destination pod need to allow the connection."
- Node exception: "traffic to and from the node where a Pod is running is always allowed".
- Default deny: a policy "that selects all pods but does not allow any ingress traffic to those pods."

K2. Enforcement on GKE. https://docs.cloud.google.com/kubernetes-engine/docs/how-to/network-policy
- "By default, all Pods within a cluster can communicate with each other freely." "Network policies create Pod-level firewall rules".
- Multi-tenancy: "you can provide secure multi-tenancy by defining a tenant-per-namespace model."
- Needs a plugin: "If no network plugin is configured, network policies aren't enforced." (kubernetes.io: "Creating a NetworkPolicy resource without a controller that implements it will have no effect.")
- Two mutually exclusive plugins: "GKE Dataplane V2 is the recommended network plugin for all clusters and is default for Autopilot clusters." Calico "is available only in Standard clusters."
- Legacy Standard path: enable the add-on and enforcement, "Both ... are required". "Enabling network policy enforcement requires that your nodes be re-created." It costs "approximately 128 MB" and "approximately 300 millicores of CPU".
- Enterprise guide: "you should block traffic between namespaces that host different tenants' applications." (T2 enterprise URL)

K3. GKE Dataplane V2. https://docs.cloud.google.com/kubernetes-engine/docs/concepts/dataplane-v2
- "GKE Dataplane V2 is implemented using eBPF." "GKE Dataplane V2 is implemented using Cilium. The legacy dataplane for GKE is implemented using Calico."
- "Kubernetes NetworkPolicy is always on in clusters with GKE Dataplane V2." Network policy logging "is built-in". It "doesn't use kube-proxy".
- "GKE Dataplane V2 is enabled by default for all new Autopilot clusters." Standard: "You can enable GKE Dataplane V2 only when you create a new GKE cluster." (https://docs.cloud.google.com/kubernetes-engine/docs/how-to/dataplane-v2, see the conflict in section 4)

### 2f. Supply chain and guardrails

B1. Binary Authorization (recall 04-containers #67, add GKE detail). https://docs.cloud.google.com/binary-authorization/docs/overview
- "Binary Authorization enforces deploy-time security controls to help you deploy only trusted container images."
- Two modes: Enforce, and Monitor with continuous validation (Preview). Platforms: GKE, Cloud Run, Cloud Service Mesh, Google Distributed Cloud.
- "An attestation certifies that a specific image has completed a previous stage". "Binary Authorization is based on the Kritis specification, which is part of the Grafeas open source project."
- Scope on GKE: it "only scans images in the containers and ephemeralContainers fields of the PodSpec." "Init containers and image volumes aren't scanned at deployment time." https://docs.cloud.google.com/binary-authorization/docs/setting-up
- "Binary Authorization works with Autopilot or Standard clusters." https://docs.cloud.google.com/binary-authorization/docs/creating-cluster

B2. Audit logs record, they do not block (Q97 option C). They answer "Who did what, where, and when?" "You can't disable Admin Activity audit logs." https://docs.cloud.google.com/kubernetes-engine/docs/how-to/audit-logging

B3. Policy Controller (Q113 option E). "Based on the open source Open Policy Agent Gatekeeper project". "Policy Controller is deprecated as of November 12, 2026, and reaches end of support on December 31, 2027." GKE 1.39 blocks upgrades of clusters that have it. https://docs.cloud.google.com/kubernetes-engine/policy-controller/docs/overview. Current admission options on the multi-tenancy page: Kubernetes ValidatingAdmissionPolicy (CEL) and the PodSecurity admission controller (T2 URL).

B4. Taints and anti-affinity are not security (recall ch2 `c02-arm-spot` for the terms). "Node taints and tolerations alone cannot securely enforce policy on clusters with untrusted tenants." "Pod anti-affinity alone cannot securely enforce policy on clusters with untrusted tenants." (T2 URL)

## 3. Current commands and manifests (exactly as the docs show them)

StatefulSet with its headless Service, from https://kubernetes.io/docs/concepts/workloads/controllers/statefulset/:
```
apiVersion: v1
kind: Service
metadata:
  name: nginx
  labels:
    app: nginx
spec:
  ports:
  - port: 80
    name: web
  clusterIP: None
  selector:
    app: nginx
---
apiVersion: apps/v1
kind: StatefulSet
metadata:
  name: web
spec:
  selector:
    matchLabels:
      app: nginx # has to match .spec.template.metadata.labels
  serviceName: "nginx"
  replicas: 3 # by default is 1
  minReadySeconds: 10 # by default is 0
  template:
    metadata:
      labels:
        app: nginx # has to match .spec.selector.matchLabels
    spec:
      terminationGracePeriodSeconds: 10
      containers:
      - name: nginx
        image: registry.k8s.io/nginx-slim:0.24
        ports:
        - containerPort: 80
          name: web
        volumeMounts:
        - name: www
          mountPath: /usr/share/nginx/html
  volumeClaimTemplates:
  - metadata:
      name: www
    spec:
      accessModes: [ "ReadWriteOnce" ]
      storageClassName: "my-storage-class"
      resources:
        requests:
          storage: 1Gi
```
The page adds: "For production use, the Kubernetes project recommends using the ReadWriteOncePod access mode instead." On GKE the class would be `standard-rwo` (V4). LigaBarrio adaptation, values only: names and image, for example the `resultados` database.

DaemonSet, from https://kubernetes.io/docs/concepts/workloads/controllers/daemonset/:
```
apiVersion: apps/v1
kind: DaemonSet
metadata:
  name: fluentd-elasticsearch
  namespace: kube-system
  labels:
    k8s-app: fluentd-logging
spec:
  selector:
    matchLabels:
      name: fluentd-elasticsearch
  template:
    metadata:
      labels:
        name: fluentd-elasticsearch
    spec:
      tolerations:
      # these tolerations are to have the daemonset runnable on control plane nodes
      # remove them if your control plane nodes should not run pods
      - key: node-role.kubernetes.io/control-plane
        operator: Exists
        effect: NoSchedule
      - key: node-role.kubernetes.io/master
        operator: Exists
        effect: NoSchedule
      containers:
      - name: fluentd-elasticsearch
        image: quay.io/fluentd_elasticsearch/fluentd:v5.0.1
        resources:
          limits:
            memory: 200Mi
          requests:
            cpu: 100m
            memory: 200Mi
        volumeMounts:
        - name: varlog
          mountPath: /var/log
      # it may be desirable to set a high priority class to ensure that a DaemonSet Pod
      # preempts running Pods
      # priorityClassName: important
      terminationGracePeriodSeconds: 30
      volumes:
      - name: varlog
        hostPath:
          path: /var/log
```
On GKE the control plane is managed and has no nodes in the cluster, so the two tolerations do nothing there (say it in notes or cut them and say so). On Autopilot the `hostPath` must be read-only (W5).

Job, from https://kubernetes.io/docs/concepts/workloads/controllers/job/:
```
apiVersion: batch/v1
kind: Job
metadata:
  name: pi
spec:
  template:
    spec:
      containers:
      - name: pi
        image: perl:5.34.0
        command: ["perl",  "-Mbignum=bpi", "-wle", "print bpi(2000)"]
      restartPolicy: Never
  backoffLimit: 4
```
```
kubectl apply -f https://kubernetes.io/examples/controllers/job.yaml
kubectl describe job pi
```
Documented output line: `Pods Statuses:  0 Running / 1 Succeeded / 0 Failed`.

CronJob, from https://docs.cloud.google.com/kubernetes-engine/docs/how-to/cronjobs (defaults written out):
```
# cronjob.yaml
apiVersion: batch/v1
kind: CronJob
metadata:
  name: hello
spec:
  schedule: "*/1 * * * *"
  concurrencyPolicy: Allow
  startingDeadlineSeconds: 100
  suspend: false
  successfulJobsHistoryLimit: 3
  failedJobsHistoryLimit: 1
  jobTemplate:
    spec:
      template:
        spec:
          containers:
          - name: hello
            image: busybox
            args:
            - /bin/sh
            - -c
            - date; echo "Hello, World!"
          restartPolicy: OnFailure
```
`kubectl apply -f PATH_TO_FILE`. LigaBarrio adaptation, values only: `schedule: "0 8 * * 1"` (Monday 08:00, the kubernetes.io Monday example pattern) plus a `timeZone:` field with an IANA name (the zone is a case decision, part A UNVERIFIED list).

PVC and Pod with dynamic provisioning, from https://docs.cloud.google.com/kubernetes-engine/docs/concepts/persistent-volumes:
```
# pvc-pod-demo.yaml
apiVersion: v1
kind: PersistentVolumeClaim
metadata:
  name: pvc-demo
spec:
  accessModes:
    - ReadWriteOnce
  resources:
    requests:
      storage: 30Gi
  storageClassName: standard-rwo
---
kind: Pod
apiVersion: v1
metadata:
  name: pod-demo
spec:
  volumes:
    - name: pvc-demo-vol
      persistentVolumeClaim:
       claimName: pvc-demo
  containers:
    - name: pod-demo
      image: nginx
      resources:
        limits:
          cpu: 10m
          memory: 80Mi
        requests:
          cpu: 10m
          memory: 80Mi
      ports:
        - containerPort: 80
          name: "http-server"
      volumeMounts:
        - mountPath: "/usr/share/nginx/html"
          name: pvc-demo-vol
```
(`claimName` has 7 spaces of indentation on the page, valid YAML, keep or normalize and say so.) The created PV shows `pv.kubernetes.io/provisioned-by: pd.csi.storage.gke.io` and `persistentVolumeReclaimPolicy: Delete`.

Persistent disk StorageClass, from https://docs.cloud.google.com/kubernetes-engine/docs/how-to/persistent-volumes/gce-pd-csi-driver:
```
apiVersion: storage.k8s.io/v1
kind: StorageClass
metadata:
  name: pd-example
provisioner: pd.csi.storage.gke.io
# Recommended setting. Delays the binding and provisioning of a PersistentVolume until a Pod that uses the
# PersistentVolumeClaim is created and scheduled on a node.
volumeBindingMode: WaitForFirstConsumer
allowVolumeExpansion: true
parameters:
  type: pd-balanced
```
`kubectl get sc` lists the installed classes.

Filestore, from https://docs.cloud.google.com/kubernetes-engine/docs/how-to/persistent-volumes/filestore-csi-driver:
```
gcloud container clusters update CLUSTER_NAME \
   --update-addons=GcpFilestoreCsiDriver=ENABLED
```
```
apiVersion: storage.k8s.io/v1
kind: StorageClass
metadata:
  name: filestore-example
provisioner: filestore.csi.storage.gke.io
volumeBindingMode: Immediate
allowVolumeExpansion: true
parameters:
  tier: standard
  network: default
```
```
kind: PersistentVolumeClaim
apiVersion: v1
metadata:
  name: podpvc
spec:
  accessModes:
  - ReadWriteMany
  storageClassName: filestore-example
  resources:
    requests:
      storage: 1Ti
```
The page then mounts `claimName: podpvc` in a Deployment with `replicas: 3`: "Multiple Pods can share the same PersistentVolumeClaim." `kubectl get pvc` shows `BOUND` when provisioning ends. The update command has no `--location` on the page (part A convention: prefer `--location`, say so in notes).

Volume expansion, from https://docs.cloud.google.com/kubernetes-engine/docs/how-to/persistent-volumes/volume-expansion and the troubleshooting page:
```
kubectl edit pvc pvc-name
kubectl get pvc pvc-name -o yaml
kubectl exec POD_NAME -- /bin/bash -c "df -h"
```
The edited field is `spec.resources.requests.storage` (example 30Gi to 40Gi). Success shows the new size in `status.capacity`.

RBAC, from https://kubernetes.io/docs/reference/access-authn-authz/rbac/:
```
apiVersion: rbac.authorization.k8s.io/v1
kind: Role
metadata:
  namespace: default
  name: pod-reader
rules:
- apiGroups: [""] # "" indicates the core API group
  resources: ["pods"]
  verbs: ["get", "watch", "list"]
```
```
apiVersion: rbac.authorization.k8s.io/v1
# This role binding allows "jane" to read pods in the "default" namespace.
# You need to already have a Role named "pod-reader" in that namespace.
kind: RoleBinding
metadata:
  name: read-pods
  namespace: default
subjects:
# You can specify more than one "subject"
- kind: User
  name: jane # "name" is case sensitive
  apiGroup: rbac.authorization.k8s.io
roleRef:
  # "roleRef" specifies the binding to a Role / ClusterRole
  kind: Role #this must be Role or ClusterRole
  name: pod-reader # this must match the name of the Role or ClusterRole you wish to bind to
  apiGroup: rbac.authorization.k8s.io
```
The Q207 answer in one command: `kubectl create rolebinding bob-admin-binding --clusterrole=admin --user=bob --namespace=acme`. On GKE the user is the Google account email (T4).

Checking access, from https://kubernetes.io/docs/reference/access-authn-authz/authorization/:
```
kubectl auth can-i create deployments --namespace dev
kubectl auth can-i create deployments --namespace prod
kubectl auth can-i list secrets --namespace dev --as dave
```
Documented outputs: `yes`, `no`, `no`.

ResourceQuota, from https://kubernetes.io/docs/concepts/policy/resource-quotas/:
```
apiVersion: v1
kind: ResourceQuota
metadata:
  name: compute-resources
spec:
  hard:
    requests.cpu: "1"
    requests.memory: "1Gi"
    limits.cpu: "2"
    limits.memory: "2Gi"
    requests.nvidia.com/gpu: 4
```
```
kubectl create namespace myspace
kubectl create -f ./compute-resources.yaml --namespace=myspace
kubectl describe quota compute-resources --namespace=myspace
```
Documented output columns: `Resource  Used  Hard`. Object counts: `kubectl create quota test --hard=count/deployments.apps=2,count/replicasets.apps=4,count/pods=3,count/secrets=4 --namespace=myspace`. Drop the GPU line for LigaBarrio and say so.

LimitRange, from https://kubernetes.io/docs/tasks/administer-cluster/manage-resources/memory-default-namespace/:
```
apiVersion: v1
kind: LimitRange
metadata:
  name: mem-limit-range
spec:
  limits:
  - default:
      memory: 512Mi
    defaultRequest:
      memory: 256Mi
    type: Container
```
```
kubectl create namespace default-mem-example
kubectl apply -f https://k8s.io/examples/admin/resource/memory-defaults.yaml --namespace=default-mem-example
```

Workload Identity Federation for GKE, from https://docs.cloud.google.com/kubernetes-engine/docs/how-to/workload-identity (Standard only for the first three, Autopilot skips them):
```
gcloud container clusters update CLUSTER_NAME \
    --location=LOCATION \
    --workload-pool=PROJECT_ID.svc.id.goog
```
```
gcloud container node-pools create NODEPOOL_NAME \
    --cluster=CLUSTER_NAME \
    --location=CONTROL_PLANE_LOCATION \
    --workload-metadata=GKE_METADATA
```
```
gcloud container node-pools update NODEPOOL_NAME \
    --cluster=CLUSTER_NAME \
    --location=CONTROL_PLANE_LOCATION \
    --workload-metadata=GKE_METADATA
```
Both modes:
```
gcloud container clusters get-credentials CLUSTER_NAME \
    --location=CONTROL_PLANE_LOCATION
kubectl create namespace NAMESPACE
kubectl create serviceaccount KSA_NAME \
    --namespace NAMESPACE
gcloud storage buckets add-iam-policy-binding gs://BUCKET \
    --role=roles/storage.objectViewer \
    --member=principal://iam.googleapis.com/projects/PROJECT_NUMBER/locations/global/workloadIdentityPools/PROJECT_ID.svc.id.goog/subject/ns/NAMESPACE/sa/KSA_NAME \
    --condition=None
```
Pod side, the page's test manifest:
```
apiVersion: v1
kind: Pod
metadata:
  name: test-pod
  namespace: NAMESPACE
spec:
  serviceAccountName: KSA_NAME
  containers:
  - name: test-pod
    image: google/cloud-sdk:slim
    command: ["sleep","infinity"]
    resources:
      requests:
        cpu: 500m
        memory: 512Mi
        ephemeral-storage: 10Mi
```
Standard only adds `nodeSelector: iam.gke.io/gke-metadata-server-enabled: "true"`, and Autopilot "reject this nodeSelector". The alternative (impersonation) adds `roles/iam.workloadIdentityUser` with `--member "serviceAccount:PROJECT_ID.svc.id.goog[NAMESPACE/KSA_NAME]"` plus `kubectl annotate serviceaccount KSA_NAME --namespace NAMESPACE iam.gke.io/gcp-service-account=IAM_SA_NAME@IAM_SA_PROJECT_ID.iam.gserviceaccount.com`. That is the method 01-foundations #25 shows.

NetworkPolicy default deny, from https://kubernetes.io/docs/concepts/services-networking/network-policies/:
```
---
apiVersion: networking.k8s.io/v1
kind: NetworkPolicy
metadata:
  name: default-deny-ingress
spec:
  podSelector: {}
  policyTypes:
  - Ingress
```
"This ensures that even pods that aren't selected by any other NetworkPolicy will still be isolated for ingress." The same page's `test-network-policy` (role `db`, ingress from `ipBlock` 172.17.0.0/16, `namespaceSelector` `project: myproject`, `podSelector` `role: frontend`, TCP 6379) is the full anatomy example for Pasada 2.

Network policy on GKE, from https://docs.cloud.google.com/kubernetes-engine/docs/how-to/network-policy and https://docs.cloud.google.com/kubernetes-engine/docs/how-to/dataplane-v2:
```
gcloud container clusters create CLUSTER_NAME \
    --location=CONTROL_PLANE_LOCATION \
    --enable-dataplane-v2
```
Legacy Standard (Calico), both required, nodes are re-created:
```
gcloud container clusters update CLUSTER_NAME --update-addons=NetworkPolicy=ENABLED
gcloud container clusters update CLUSTER_NAME --enable-network-policy
```
On a Dataplane V2 cluster that request fails with `Enabling NetworkPolicy for clusters with DatapathProvider=ADVANCED_DATAPATH is not allowed.`

Binary Authorization, from https://docs.cloud.google.com/binary-authorization/docs/creating-cluster (new cluster, enforcement only, the page uses `gcloud beta`):
```
gcloud beta container clusters create CLUSTER_NAME \
    --location=LOCATION \
    --binauthz-evaluation-mode=PROJECT_SINGLETON_POLICY_ENFORCE \
    --project=CLUSTER_PROJECT_ID
```
Existing regional cluster, from https://docs.cloud.google.com/binary-authorization/docs/enable-cluster:
```
gcloud container clusters update NAME \
    --region REGION \
    --binauthz-evaluation-mode=PROJECT_SINGLETON_POLICY_ENFORCE
```
The gcloud reference lists the values as `disabled, project-singleton-policy-enforce` and marks `--enable-binauthz` "(DEPRECATED)". https://docs.cloud.google.com/sdk/gcloud/reference/container/clusters/update

## 4. Errata for the course text, and doc conflicts

Course text (chapter 5 has no lab):

| # | Course says | Current fact | URL |
|---|---|---|---|
| E19 | GSP021 "Pods provide a shared namespace for their contents" | That "namespace" is a Linux kernel namespace, not the Kubernetes Namespace object of this half. "The shared context of a Pod is a set of Linux namespaces, cgroups". Say it once to avoid the collision | https://kubernetes.io/docs/concepts/workloads/pods/ |
| (ch3 E6) | GSP021 "Volumes are data disks that live as long as the Pods live" | Already in ch3. Part B adds: PVs "have a lifecycle independent of any individual Pod that uses the PV" | https://kubernetes.io/docs/concepts/storage/persistent-volumes/ |
| (ch3 E22) | GSP021 `kubectl create secret generic tls-certs --from-file tls/` | Already in ch3. Part B adds application-layer secrets encryption and Secret Manager (I6, I7) | I6 and I7 URLs |

Doc conflicts and doc errors (for notes, never on a slide as fact):
- IAM and RBAC: the RBAC page authorizes users with "sufficient permissions according to either tool", the IAM page says "An entity must have sufficient RBAC and IAM permissions". Safe teaching: IAM `container.clusters.get` gets you in, then RBAC or IAM authorizes the action (T3).
- Default StorageClass on Standard: the persistent disk CSI page says it "uses the Kubernetes in-tree gcePersistentDisk volume plugin", the PV concept page says RWO claims default to `standard-rwo`. Teach `standard-rwo` with the version note, avoid the in-tree detail.
- Filestore page: "The minimum instance size is 1 TiB." versus a "Basic HDD (100 GiB - 63.9 TiB)" row on the same page. Its list of installed StorageClasses omits `regional-rwx`, which the defaulting section assigns. It also says the Deployment consumes "the PersistentVolume resource named pvc-example.yaml" (a file name). Avoid sizes on slides.
- StatefulSet PVC retention: "Stable since Kubernetes v1.32" but the same section still says to enable the `StatefulSetAutoDeletePVC` feature gate.
- Dataplane V2 on existing clusters: the how-to says it can be enabled "only when you create a new GKE cluster", the gcloud `update` reference now has `--[no-]enable-dataplane-v2` ("causes a re-creation of all cluster nodes"), and in-place migration is in Preview since November 19, 2026 (O16). Teach: new clusters, migration in Preview.
- Binary Authorization: the create page uses `gcloud beta` with `--location`, the enable page uses GA `update` with `--zone` or `--region`, uppercase values versus lowercase values in the gcloud reference.
- Enterprise multi-tenancy guide YAML is broken: the ResourceQuota has `hard: "1"` followed by indented keys, and the "deny-all" NetworkPolicy has an empty `matchLabels:` and an ingress rule from `podSelector: {}`, which allows traffic from its own namespace rather than denying all. Never copy them, use the kubernetes.io examples above.
- Workload Identity how-to: the quota-project `add-iam-policy-binding` example ends its last line with a backslash. Do not copy (owner rule on backslashes).
- Moved pages: GKE `concepts/secret` (ch3 C3 cites it), `concepts/daemonset`, `how-to/jobs`, `troubleshooting/troubleshooting-gke-storage`, `concepts/network-policy` (404).

Earlier decks to flag to the owner (not errata of the course):
- 01-foundations chapter 4 #25 `c04-workload-identity`: old name "Workload Identity", shows only the impersonation method the docs now call "Alternative", the cluster command has no `--location`, and Standard also needs `--workload-metadata=GKE_METADATA` on node pools (I5).
- 01-foundations chapter 4 #8 `c04-iam-roles`: basic roles are now Admin, Writer and Reader, Owner, Editor and Viewer are "legacy basic roles" (T3).

## 5. Bank questions

Suggested quiz order for this half that keeps REGLA 8 (no run of 3 letters): block 8 Q40 B, Q166 A, Q175 C, Q116 B, Q280 C. Block 9 Q207 D, Q240 D, Q113 B+C, Q97 B. Q171 D goes after part C's service mesh block (its option B needs the mesh). Boundaries: part A's block 7 ends with A or C, so Q40 B is safe. Part C's first question after Q97 should not be B.

### Q40 (bank B, verified B, agree)
- B right: StatefulSets are for "Stable, unique network identifiers." and "Stable, persistent storage." and "each Pod receives one PersistentVolumeClaim" (W1, W3). It still scales horizontally (`replicas`).
- A: Deployment comparte un PVC entre réplicas. "all replicas of a Deployment share the same PersistentVolumeClaim" (W4).
- C: ReplicaSet no da identidad ni disco propio.
- D: ReplicationController es API antigua, sin identidad estable. "Legacy API ... Superseded by the Deployment and ReplicaSet APIs." https://kubernetes.io/docs/concepts/workloads/controllers/replicationcontroller/
- OCR fix: option D "ReplicaController" to "ReplicationController" (UNVERIFIED whether the typo is in the exam itself).
- Teach first: stateful versus stateless (recall ch2), StatefulSet, ordinal name, headless Service (ch3 one line), volumeClaimTemplates, PV and PVC, ReplicationController in one glossary line.

### Q166 (bank A, verified A, agree)
- A right: "A DaemonSet ensures that all (or some) Nodes run a copy of a Pod", a typical use is "running a logs collection daemon on every node" (W5). GKE: "you can deploy your own custom fluentd or fluentbit DaemonSet". Origin: a logging agent was the 2016 example (O8).
- B: Mezcla agente y app en una imagen. (recall part A L7, one app per container)
- C: Cambios por SSH se pierden al recrear nodos. "Modifications on the boot disk of a node VM do not persist across node re-creations." Autopilot "blocks SSH access to nodes." (W5)
- D: Deployment no garantiza un Pod por nodo. Terraform is not the problem, the Deployment is.
- Note for the explanation: in Standard, the GKE agent may already collect the same logs, "you will see duplicate logs in Logging." In Autopilot a privileged agent needs a partner allowlist (W5).
- Teach first: node, DaemonSet, logging agent, node re-creation (recall part A D4 surge upgrades), Terraform (recall 01-foundations glossary), SSH.

### Q175 (bank C, verified C, agree)
- C right: "Use Filestore storage if your applications need network file system (NFS) access and multiple readers and writers", suitable for "application migration" (V9). RWX: "Filestore is the recommended solution for multi-writer shared file access on GKE." (V5). No code change, the app keeps reading a file path. Case C4 (Jellyfish).
- A: FUSE no es POSIX ni bloquea archivos. Same object from several mounts ends in `ESTALE` (V10).
- B: Persistent Disk no admite escritura multinodo. "you can't attach persistent disks in write mode on multiple nodes at the same time" (V5).
- D: ConfigMap se monta siempre en solo lectura. "A ConfigMap is always mounted as readOnly." (V11)
- Teach first: PV, PVC, access modes (RWX), NFS, Filestore, Filestore CSI driver, Cloud Storage FUSE (recall 05-cloud-run #143, one line), ConfigMap (recall ch3).

### Q116 (bank B, verified B, agree with a note)
- B right: a PVC backed by the NFS share (Filestore CSI, or an `nfs` PV) is mounted before the process starts, "a process in the container sees a filesystem view composed from ... the container image, plus volumes" (V1). "Pods use claims as volumes." (V2). The ENTRYPOINT script then reads the config and starts the server, so no traffic before that.
- A: gsutil es heredado y config vive en NFS. "gsutil is not the recommended CLI for Cloud Storage. Use gcloud storage commands" https://docs.cloud.google.com/storage/docs/gsutil
- C: COPY congela la config al construir imagen. The stem wants it retrieved from the share.
- D: Cambios en nodos se pierden al recrearlos. Node pools are managed instance groups (recall part A N2) and "To preserve modifications across node re-creation, use a DaemonSet." (W5)
- Note for the explanation: today a readiness probe (part A P4) is the Kubernetes way to hold traffic until the app is ready. It is not an option, so B stays.
- Teach first: volume, PV, PVC, NFS, Filestore, ENTRYPOINT (recall 04-containers), readiness (part A), gsutil in one glossary line, startup script and instance group (recall 01-foundations chapter 7 #10).

### Q280 (bank C, verified C, agree with a note)
- C right: "To request a larger volume for a PVC, edit the PVC object and specify a larger size." The kubelet then grows the file system, in use, no restart: "Any in-use PVC automatically becomes available to its Pod as soon as its file system has been expanded." (V8)
- A: Editar el PV bloquea la expansión automática. "Directly editing the size of a PersistentVolume can prevent an automatic resize of that volume." GKE: "Don't edit the capacity of the PersistentVolume object directly." (V8)
- B: Recrear Pods no amplía el sistema de archivos. The PVC size is unchanged, and "you don't need to delete and recreate a Pod or deployment". The command also lacks `-f` (`kubectl apply -f deployment.yaml`).
- D: El kubelet expande el sistema, no fdisk. GKE: the file system "should be automatically resized by the kubelet." (V8)
- Notes: the static PV and PVC need a `storageClassName` that names a real StorageClass with `allowVolumeExpansion: true` (V7, V8). The stem's order (disk resized in Compute Engine first, PVC edited after) is not documented step by step, see UNVERIFIED. The answer is still the only documented path.
- Teach first: PV, PVC, StorageClass, `allowVolumeExpansion`, file system, kubelet (recall part A), fdisk or parted in one glossary line.

### Q207 (bank D, verified D, agree)
- D right: a namespace for the other team and RBAC `admin` on it. admin "allows read/write access to most resources in a namespace", granted "within a namespace using a RoleBinding" (T5). The GKE enterprise guide does exactly this for tenant admins.
- A: Viewer solo lee, no puede desplegar nada. Viewer is "Permissions for read-only actions that don't affect state" (T3).
- B: Editor en proyecto alcanza todos los clústeres. "An IAM role grants privileges across all clusters in the project" (T3). A second cluster also costs more.
- C: IAM no limita permisos a un namespace. You can't "limit creation to a specific Namespace" with IAM (T3).
- Notes: "Admin role" means the default `admin` ClusterRole bound by a RoleBinding, `kubectl create rolebinding ... --clusterrole=admin ... --namespace=...` (section 3). To reach the cluster at all the team also needs `container.clusters.get`, for example Kubernetes Engine Cluster Viewer (T3). Viewer and Editor are now "legacy basic roles". The bank explanation only restates option D, rewrite it.
- Teach first: IAM (recall 01-foundations ch. 4), basic roles, RBAC, Role, ClusterRole, RoleBinding, default ClusterRoles, namespace (recall ch2).

### Q240 (bank D, verified D, agree)
- D right: "Typically, each tenant has a corresponding namespace." and "Resource quotas let you ensure that no tenant uses more than its assigned share" (T2, T6). One shared cluster: "Reduced management overhead" and "Reduced resource fragmentation".
- A: Las cuotas viven por namespace, no por rol. A ResourceQuota limits "aggregate resource consumption per namespace" (T6). With every team in one namespace, quotas cannot separate them.
- B: Google separa entornos en clústeres, no namespaces. "avoid tying the environment name (development, staging, and production) to the namespace name" (T2).
- C: Un clúster por equipo cuesta y complica más. "a tenant per cluster ... are harder to manage." (T2)
- OCR fix: "team�s" to "team's".
- Teach first: namespace (recall), multi-tenancy, tenant, ResourceQuota, RBAC, environment.

### Q113 (bank B and C, verified B and C, agree)
- B right: namespace per team plus quotas, "Resource quotas let you ensure that no tenant uses more than its assigned share of cluster resources." (T6)
- C right: LimitRange defaults, "Set default request/limit for compute resources in a namespace and automatically inject them to Containers" (T7). With cpu or memory quotas, Pods without requests "may" be rejected, LimitRange fills them in (T6, T7).
- A: Depende de cada equipo, no es política. Good practice, but nothing enforces it.
- D: Una cuenta de servicio no reparte recursos. A KSA "provides a distinct identity" (I1), it sets no resource rule.
- E: Policy Controller obsoleto, taints se pueden eludir. "Policy Controller is deprecated as of November 12, 2026" (B3). Taints "alone cannot securely enforce policy" (B4). The bank's "Anthos Policy Controller" is today "Policy Controller", say so in the explanation.
- "Choose two": check that the quiz type supports two correct letters (same as part A Q203).
- Teach first: ResourceQuota, LimitRange, request and limit (recall part A S1), KSA, Policy Controller (one line), taint and toleration (recall ch2), annotation (recall ch3).

### Q97 (bank B, verified B, agree)
- B right: GKE "you can provide secure multi-tenancy by defining a tenant-per-namespace model." and the SaaS page puts "each hosted blog" in "separate namespaces" (K2, C5). Without a policy, "all Pods within a cluster can communicate with each other freely." (K2)
- A: Cifra Secrets en reposo, no aísla inquilinos. Application-layer secrets encryption protects "data stored in the cluster state database" (I6).
- C: Los registros detectan después, no previenen nada. Audit logs answer "Who did what, where, and when?" (B2).
- D: Verifica imágenes, no aísla tráfico entre clientes. Binary Authorization helps "deploy only trusted container images" (B1).
- Notes: network policy needs Dataplane V2 (Autopilot default) or Calico enforcement in Standard, otherwise "network policies aren't enforced" (K2). A full answer today adds RBAC and quotas (T2), not in the options. Option A's name today is "application-layer secrets encryption".
- Teach first: tenant, namespace, NetworkPolicy, Dataplane V2, application-layer secrets encryption, Cloud Audit Logs, Binary Authorization (recall 04-containers #67).

### Q171 (bank D, verified D, agree with a note)
- D right among the options: a Kubernetes Secret plus Cloud KMS application-layer encryption, "you use a key managed with Cloud KMS to encrypt this data at the application layer." (I6). "KMS plugin" is the upstream term (I6).
- A: Un sidecar no almacena ni rota credenciales.
- B: La malla controla tráfico, no guarda credenciales. (Needs part C's service mesh block first.)
- C: Un PVC es para datos, no secretos. Durable disks are for application data (V2), and Secret volumes are "backed by tmpfs" (ch3 C4).
- Note for the explanation: Google's first choice today is Secret Manager, "Whenever possible, we recommend that you programmatically access secrets through the Secret Manager API", and the Secret Manager add-on pushes rotated values "without requiring a Pod restart" (I7). Not an option, so D stays. Not obsolete, but the explanation must say this.
- Placement: chapter-end quiz or after part C's service mesh block, like part A's Q239.
- Teach first: Secret (recall ch3), Cloud KMS, envelope encryption, Secret Manager (recall 05-cloud-run #114), sidecar (recall ch3), service mesh (part C), PVC.

## 6. Overlap with earlier decks (recall, do not repeat)

Numbers from `inspect_deck.py` today. Module 01 numbers are per chapter deck.
- 07-kubernetes #51 `c02-kube-contexts`: namespace defined, "uno por club". Recall before T1 and the whole block 9.
- 07-kubernetes #36 `c02-arm-spot`: taint and toleration defined. Recall in B4 and Q113 option E.
- 07-kubernetes #15 `c02-node-pools` and #31 `c02-default-requests`: node pools and Autopilot default requests. Recall in W5 (DaemonSet defaults) and T7.
- 04-containers #137 `c02-k8s-network-storage`: Volume and PersistentVolume in one card, notes name DaemonSet, StatefulSet and Jobs as "verás en el módulo 07". Recall at the start of block 8.
- 04-containers #145 `c02-duel-stateful-control`: GKE wins when PersistentVolume and Network Policies are needed. Recall before W1 and K1.
- 04-containers #67 `c01-binary-auth` and #191 `c03-final-flashcards`: Binary Authorization with attestations. Recall in B1, do not re-teach.
- 05-cloud-run #24 to #26 (`c01-services-vs-jobs`, `c01-jobs-vs-services`, `c01-myth-services-jobs`): Cloud Run jobs. Contrast with Kubernetes Jobs in W6.
- 05-cloud-run #143 `c03-filesystem-storage`: Filestore or Cloud Storage FUSE for network files. Recall in V9 and V10.
- 05-cloud-run #114 `c02-secret-manager-vault`: Secret Manager. Recall in I7 and Q171.
- 02-orchestration #203 `c03-cron-origin`, #208 `c03-scheduler-cron`, #211 `c03-scheduler-timezone`: cron origin, format, time zone. Recall in W7.
- 01-foundations chapter 3 #46 `c03-decision-other`: Persistent Disk as block storage. Recall in V2.
- 01-foundations chapter 4 #8 `c04-iam-roles`, #17 `c04-sa-key-risks`, #25 `c04-workload-identity`, #27 `c04-workload-federation`: IAM role types, key risks, Workload Identity, general Workload Identity Federation. Recall in T3 and I2 to I5, and flag #8 and #25 to the owner (section 4).
- 01-foundations chapter 7 #10 `c07-mig-autoscaling`: managed instance groups. Recall in Q116 option D.
- Chapter 3 facts (no slide ids yet): volume, ConfigMap and Secret volumes (C1 to C4), headless Service in one line, sidecar. Recall by chapter 3 slide id once written.
- Part A: L2 restartPolicy (Jobs), D4 and D5 node re-creation and `safe-to-evict` (DaemonSet and long Jobs), P4 readiness (Q116 note), R5 rollout arithmetic (W4 deadlock).

New in this half: StatefulSet, DaemonSet, Job, CronJob, PV, PVC, StorageClass, access modes, reclaim policy, volume expansion, Filestore CSI, IAM versus RBAC, Role, ClusterRole, RoleBinding, ClusterRoleBinding, default ClusterRoles, ResourceQuota, LimitRange, KSA, Workload Identity Federation for GKE (current form), application-layer secrets encryption, NetworkPolicy, Dataplane V2, Policy Controller status.

## 7. Proposed analogies and term ownership

One everyday image per concept, all from LigaBarrio, none reusing an image in the brief's "Analogies" section or part A's list (no ticket windows, locker room, kit bag, shirt numbers, stadium gates, key ring, sealed envelope as a new image, food stands, fields being resurfaced):
- Deployment versus StatefulSet: chapter 3's Sunday ticket windows are interchangeable. StatefulSet is the numbered scorer tables (mesa 0, 1, 2), each with its own bound score binder. If the person at mesa 1 leaves, the replacement sits at mesa 1 with the same binder. Mesa 1 opens only after mesa 0 is ready.
- Headless Service: each scorer table has its own name plate you can call directly, instead of one general counter.
- DaemonSet: a water station at every field. When the league opens a new field, a station appears there. Close the field and the station goes.
- Job: the post-match cleanup crew, they work until the field is clean and come back if interrupted, up to six tries (backoffLimit 6).
- CronJob: publishing the standings table every Monday at 08:00, with the league's time zone written on the calendar. `Forbid`: if last week's publication is still running, skip this one.
- PV, PVC, StorageClass: the stadium coat check. The PVC is the claim ticket (kubernetes.io's own "claim checks"), the PV is the hanger with your things, the StorageClass is the kind of locker you ask for (standard or premium), and dynamic provisioning is the attendant setting up a new hanger when none fits.
- Access modes: RWO is one field's storeroom with a single key holder field, ROX is the printed rulebook copied at every field (read only), RWX is the league's shared equipment depot with a key for every field (Filestore), RWOP is the captain's armband (one player only).
- Volume expansion: ask for a bigger storeroom by changing the request ticket (PVC), not by repainting the size on the door (PV).
- Reclaim policy: when the club leaves, its storeroom is demolished with everything inside (Delete) or locked with its contents kept (Retain).
- Cloud Storage FUSE versus Filestore: FUSE is like mailing photos to an archive, two people editing the same photo and the second copy bounces. Filestore is the shared depot where people open the same binder.
- IAM versus RBAC: IAM is the federation card, valid in every club area of the complex at once. RBAC is each club's own staff list, valid only in that club's area. Q207: give the visiting team the staff list of their own new area, not a federation card.
- Role, RoleBinding, ClusterRole: the Role is the written task list ("can edit lineups"), the RoleBinding is the signature that hands it to named people, a ClusterRole is the league's standard template (admin, edit, view) any club can sign over in its own area.
- ResourceQuota: weekly field hours per club in the league calendar. Once used, bookings are refused (403).
- LimitRange: default and maximum booking length, a booking with no length gets 90 minutes, no booking over 2 hours.
- KSA and Workload Identity Federation: the program badge "marcador" (KSA) lets the league desk print a one-hour purchase voucher for the supplier, instead of handing out a photocopy of the league's credit card (a key file).
- Application-layer secrets encryption: chapter 3's sealed envelopes go into a safe whose key stays with the league treasurer (Cloud KMS).
- NetworkPolicy: internal fences between fields. Without fences players and balls cross freely, a policy fences one field and opens a gate only for the teams it names. Different from chapter 2's stadium entrance with an accredited list.
- Dataplane V2 versus Calico: fences built into the new complex and always there, versus hiring an outside fencing contractor you must call and wait for.
- Binary Authorization: only players with a signed medical certificate can be registered for the match.
- Audit logs: the league's minutes book records who changed what, after the fact, it stops nobody.
- Taints as security: a "reserved" sign any team can ignore by writing its own name on it.

Terms this half defines (max 3 new per slide): StatefulSet, ordinal, headless Service (recall ch3), DaemonSet, Job, backoffLimit, CronJob, concurrencyPolicy, PersistentVolume, PersistentVolumeClaim, StorageClass, dynamic provisioning, access mode (RWO, ROX, RWX, RWOP), reclaim policy, volume expansion, CSI driver, Filestore, NFS, POSIX, tenant, multi-tenancy, RBAC, Role, ClusterRole, RoleBinding, ClusterRoleBinding, ResourceQuota, LimitRange, Kubernetes ServiceAccount (KSA), Workload Identity Federation for GKE, GKE metadata server, Security Token Service, application-layer secrets encryption, Cloud KMS, envelope encryption, NetworkPolicy, Dataplane V2, eBPF, Policy Controller, attestation. One-line glossary only: ReplicationController, gsutil, fdisk, parted, startup script, Cloud Audit Logs. Recall only: namespace, taint, toleration, node pool, Autopilot, Standard, request, limit, volume, ConfigMap, Secret, sidecar, annotation, IAM, basic roles, Persistent Disk, Cloud Storage FUSE, Secret Manager, Binary Authorization, Terraform, ENTRYPOINT, MIG.

## 8. Candidate images (do not download yet)

Google Cloud docs: CC BY 4.0 per page footer ("Except as otherwise noted, the content of this page is licensed under the Creative Commons Attribution 4.0 License"), author Google LLC. All four SVGs below return 200 today.
1. SaaS multi-tenancy diagram. https://docs.cloud.google.com/static/kubernetes-engine/images/saas-multitenancy.svg on https://docs.cloud.google.com/kubernetes-engine/docs/concepts/multitenancy-overview, next to the blogging platform text (C5, Q97). No alt text on the page, describe it in notes.
2. Enterprise multi-tenancy diagram. https://docs.cloud.google.com/static/kubernetes-engine/images/enterprise-multitenancy.svg, same page (roles cluster admin, namespace admin, developer).
3. Workload Identity Federation credential flow. https://docs.cloud.google.com/static/kubernetes-engine/images/workload-identity-token-flow.svg on the workload-identity concept page, caption "Figure 1: How a workload gets a federated access token with Workload Identity Federation for GKE." Dense (322 KB), Pasada 2 or notes. A native `flujo_eventos` is better.
4. Dataplane V2 packet path. https://docs.cloud.google.com/static/kubernetes-engine/images/dataplanev2.svg on the dataplane-v2 concept page, alt "The path of a packet through a node using GKE Dataplane V2." Pasada 2 only.
5. Several amateur pitches side by side (namespaces as fields, or NetworkPolicy fences). <https://commons.wikimedia.org/wiki/File:Football_pitches_on_Tooting_Bec_Common_-_geograph.org.uk_-_1120553.jpg>, Oxyman, CC BY-SA 2.0, 14 January 2009 (Geograph).
6. Fenced five-a-side pitches. <https://commons.wikimedia.org/wiki/File:Five-a-Side_football_pitches%2C_Wembley_-_geograph.org.uk_-_2402018.jpg>, Stanley Howe, CC BY-SA 2.0, 7 May 2011 (Geograph). Not opened: check that fences show before use. CC BY-SA asks for share-alike on the derived image.

No official diagram found on the kubernetes.io StatefulSet, DaemonSet, Job, PV, RBAC, ResourceQuota or NetworkPolicy pages, nor on the GKE PV, Filestore CSI, RBAC or Binary Authorization pages (no content images in their HTML). Draw these with native shapes.

## 9. UNVERIFIED items (do not put on slides)

- Q280's exact order: the disk resized in Compute Engine first, then the PVC edited to the same size. The docs cover editing the PVC and editing the PV directly, not this sequence. That the CSI driver then only grows the file system is not stated.
- Whether Autopilot applies a namespace LimitRange default before or after its own default requests.
- Whether option D of Q40 says "ReplicaController" in the real exam or only in the OCR.
- Origin dates of ResourceQuota and LimitRange (no official post found).
- The month of the 2024 rename to Workload Identity Federation for GKE (the blog only says "Earlier this year" on November 21, 2024).
- When "Anthos Policy Controller" became "Policy Controller" (only the current name is confirmed).
- That the Commons photos in section 8 show what their titles say (not opened).
- Binary Authorization GA in 2018: only a partner blog says so. The release notes give September 16, 2019 (used in section 1).
- Jellyfish's statement is self-reported.

## 10. Proposed block plan for this half

Slide ids `c05-`. "Más allá del curso" badge on every block. A `prediccion` at most every 6 slides. Concrete before abstract. LigaBarrio case: the `marcador` stays a Deployment, a new `resultados` database is the stateful example, each club gets a namespace (chapter 2 promise).

### Block 8. Cargas con estado y almacenamiento (Pasada 1 core, Pasada 2 GKE details)
- `c05-origin-workloads` (origen, Pasada 1): 2015 Jobs, 2016 DaemonSet with a logging agent, PetSet renamed StatefulSet, 2017 StorageClass (O7 to O10). Recall 04 #137.
- `c05-workload-kinds` (tarjetas, Pasada 1): Deployment (recall), StatefulSet, DaemonSet, Job, CronJob, one LigaBarrio example each. Images: scorer tables, water station, cleanup crew, Monday standings.
- `c05-pred-shared-disk` (prediccion, Pasada 1): `resultados` as a Deployment of 3 replicas with one RWO disk, what happens to the Pods on other nodes? (W4, V5)
- `c05-pv-pvc` (flujo, Pasada 1): PVC as claim ticket, StorageClass, PV, Persistent Disk, dynamic provisioning (V2, V3). Coat check image.
- `c05-access-modes` (comparador, Pasada 1): RWO, ROX, RWX, RWOP and what backs each on GKE (V5).
- `c05-statefulset-yaml` (codigo_paso, Pasada 1): section 3 StatefulSet, focos on `clusterIP: None`, `serviceName`, `volumeClaimTemplates`, Pods `web-0` to `web-2` (W1 to W3).
- `c05-statefulset-order` (estados, Pasada 2): create 0 to N-1, delete N-1 to 0, PVCs kept by default (W2, W3).
- Question Q40.
- `c05-pred-ssh-agent` (prediccion, Pasada 1): you install an agent on a node by SSH, the node pool auto-upgrades, what is left? (W5)
- `c05-daemonset` (concepto_visual, Pasada 1): one Pod per node, logging agent, Autopilot limits (W5).
- Question Q166.
- `c05-job-cronjob` (antes_despues, Pasada 1): Job to completion with backoffLimit 6, CronJob with schedule, time zone, concurrencyPolicy, idempotent (W6, W7). Recall 02-orchestration #208 and 05-cloud-run #24.
- `c05-cronjob-yaml` (codigo_paso, Pasada 2): the GKE CronJob, LigaBarrio values.
- `c05-storageclass-gke` (tarjetas, Pasada 2): `standard-rwo`, `premium-rwo`, Filestore classes, `regional-rwx` default for RWX, WaitForFirstConsumer, Delete by default (V3, V4, V6).
- `c05-filestore` (concepto_visual, Pasada 1): managed NFS, RWX, CSI driver on by default, case Jellyfish (V9, C4).
- `c05-pred-shared-folder` (prediccion, Pasada 1): three `marcador` Pods on three nodes must write the same folder of match photos, Persistent Disk, Filestore or ConfigMap? (V5, V9, V11. A different scenario from Q175, no spoiler)
- `c05-storage-myths` (mito_realidad, Pasada 2): "FUSE is a shared NFS disk", "a ConfigMap can hold a file the app writes", "any disk can be shared read-write" (V5, V10, V11).
- Questions Q175, Q116.
- `c05-volume-expansion` (caza_error, Pasada 2): two faults, a StorageClass without `allowVolumeExpansion` and a PV whose capacity was edited. Solution fixes both: class field plus edit the PVC, check with `df -h` (V7, V8).
- `c05-reclaim` (antes_despues, Pasada 2): Delete versus Retain, the most common cause of lost disks (V6).
- Question Q280.

### Block 9. Equipos y seguridad en un clúster compartido (Pasada 1 namespaces, RBAC and quotas, Pasada 2 identity, network and supply chain)
- `c05-origin-rbac` (origen, Pasada 1): 2017 RBAC replaces ABAC that needed SSH and restarts, NetworkPolicy stable 2017, Workload Identity 2019 and its 2024 rename, Dataplane V2 2020 (O11, O12, O15, O16).
- `c05-multitenancy-map` (capas, Pasada 1): one cluster, one namespace per club, four guardrails: who (RBAC), how much (ResourceQuota, LimitRange), who talks (NetworkPolicy), which Google APIs (Workload Identity Federation) (T1, T2). Recall `c02-kube-contexts`.
- `c05-pred-iam-editor` (prediccion, Pasada 1): the Águilas delegate gets IAM Editor on the project to deploy in their namespace, what else can they change? (T3)
- `c05-iam-vs-rbac` (comparador, Pasada 1): IAM project wide and all clusters, RBAC per namespace, GKE checks RBAC first, `container.clusters.get` to get in, legacy basic roles (T3).
- `c05-rbac-objects` (tarjetas, Pasada 1): Role, ClusterRole, RoleBinding, ClusterRoleBinding, additive, roleRef fixed (T4).
- `c05-rbac-default-roles` (tarjetas, Pasada 1): cluster-admin, admin, edit, view and what each does not allow (T5).
- `c05-rbac-commands` (terminal_paso, Pasada 2): `kubectl create rolebinding ... --clusterrole=admin`, `kubectl auth can-i` yes and no (section 3).
- Question Q207.
- `c05-quota` (codigo_paso, Pasada 1): ResourceQuota, 403, requests needed (T6).
- `c05-limitrange` (codigo_paso, Pasada 1): defaults injected at admission only (T7).
- `c05-pred-quota-no-requests` (prediccion, Pasada 1): a namespace with a CPU quota and no LimitRange, a Pod without requests, what happens? (T6)
- Question Q240.
- `c05-ksa-wif` (flujo_eventos, Pasada 2): KSA, GKE metadata server, Security Token Service, federated token, Google API. Autopilot always on (I1 to I5).
- `c05-wif-commands` (terminal_paso, Pasada 2): create namespace and KSA, IAM binding with `principal://`, Pod with `serviceAccountName`. Recall 01-foundations #25 as the older alternative.
- `c05-secrets-layers` (capas, Pasada 2): Secret (recall ch3), default encryption at rest, application-layer secrets encryption with Cloud KMS, Secret Manager add-on with rotation (I6, I7).
- Question Q113 (after the KSA slide, so option D is taught).
- `c05-netpol` (codigo_paso, Pasada 1): default deny ingress, additive rules, both sides must allow, needs a plugin (K1, K2).
- `c05-pred-netpol` (prediccion, Pasada 1): after default deny in club-aguilas, can its own `frontend` reach its own `marcador`? (K1, the rule selects every Pod in the namespace)
- `c05-dataplane-v2` (antes_despues, Pasada 2): Calico with iptables (Standard only, two commands, node re-creation) versus Dataplane V2 with eBPF (Autopilot default, always on, logging) (K2, K3).
- `c05-binauthz` (flujo, Pasada 2): attestation, enforce versus monitor, init containers not scanned, the cluster flag (B1). Recall 04 #67.
- `c05-guardrails-myths` (mito_realidad, Pasada 2): "audit logs stop a bad container" (B2), "taints keep tenants apart" (B4), "Policy Controller is the current tool" (B3).
- Question Q97.

Question placement summary: block 8 Q40, Q166, Q175, Q116, Q280. Block 9 Q207, Q240, Q113, Q97. Q171 after part C's service mesh block or in the chapter-end quiz. Quiz letter order as in section 5.
