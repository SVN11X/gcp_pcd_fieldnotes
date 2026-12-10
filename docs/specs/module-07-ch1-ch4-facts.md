# Module 07 research: chapter 1 (GSP055) and chapter 4 (GSP318)

Research for the writer brief of module 07, chapters 1 and 4. Facts only, no deck content. Researched on 2026-12-10 against the live pages. Every quote has at most 25 words. Anything not confirmed on an official page is in the UNVERIFIED list of its part.

Domain notes:
- `cloud.google.com/...` docs redirect to `docs.cloud.google.com/...`. Cite the `docs.cloud.google.com` URLs.
- Old Docker doc paths used by the lab answer 301: `engine/reference/builder` goes to `reference/dockerfile`, `engine/reference/commandline/inspect` to `reference/cli/docker/inspect/`, `engine/reference/commandline/exec` to `reference/cli/docker/container/exec/`, `engine/userguide` to `engine/daemon/`.
- Every Container Registry doc page (deprecation, release notes, transition guides) now redirects to the Artifact Registry overview (checked with curl on 2026-12-10). The shutdown quote "Container Registry is shut down as of March 18, 2025" was verified on 2026-12-09 for chapter 2 (E7) and can no longer be re-read live. Use the live Artifact Registry quotes in D30 instead when a slide needs a source.
- Module 07 slide numbers shift once chapter 1 is built, because it goes before chapter 2. Cite module 07 slides by id (`{lamina:id}`), not by number.

---

# Part A. Chapter 1 "Docker por dentro" (lab GSP055)

Course source: `07_.../01_lab_592456_introduction-to-docker.md` (GSP055, "Manual Last Updated on November 28, 2026", "Lab Last Tested September 28, 2026"). Tasks: 1 Hello world, 2 Build, 3 Run, 4 Debug, 5 Publish (create repository, authenticate, tag, push, wipe local, pull and run). One checkpoint worth 100 points, labeled "Publish your container image to Container Registry" at the top of the page and "...to Artifact Registry" at the end.

Main finding: module 04 chapter 1 already teaches almost the whole GSP055 flow (deck `04-containers`, slides #35 to #40: build, run with `-p` and `-d`, logs, exec, inspect, configure-docker, tag path, push, wipe and pull, plus a prediction on push denied). Chapter 1 should recall those slides and add what is new: how the Docker Engine works inside, EXPOSE versus publishing, foreground versus detached, the container lifecycle (ps -a, exit codes, writable layer, stop, rm, rmi), build context hygiene, creating the repository, the four-part image path, IAM roles, architectures, and the `detective_sintomas` diagnosis slides.

## A1. Origin facts

- Docker and OCI: covered in `04-containers` #9 `c01-docker-oci-origin` (Docker 2013, OCI 2015, Solomon Hykes). Skip.
- Artifact Registry: not new. Taught in `01-foundations` chapter 6 #24 [#471] `c06-artifact-registry` and `04-containers` #53 `c01-artifact-registry`. No origin slide in either, and none is needed here.
- Docker Hub is named for the first time on a slide, but it is a supporting term, not a technology the chapter introduces. One-line fact only (D2). I found no official page with its launch date, so no date on slides.
- Real cases: none needed (no new technology).

## A2. Core concepts at beginner level

Docker Engine, registries and names

D1. Client and daemon. "Docker Engine acts as a client-server application with:" a daemon ("A server with a long-running daemon process", `dockerd`), APIs, and "A command line interface (CLI) client". "The CLI uses Docker APIs to control or interact with the Docker daemon through scripting or direct CLI commands." https://docs.docker.com/engine/

D2. Registry and Docker Hub. "Docker Hub (`docker.io`) is Docker's public registry and the default one." A registry is "a service that stores images so anyone with access can pull them." "`docker pull` downloads an image from a registry without running it." "`docker run` pulls the image it needs if it isn't on your machine yet." https://docs.docker.com/get-started/docker-overview/

D3. Why `hello-world` pulls only the first time. "The `docker run` command runs a command in a new container, pulling the image if needed and starting the container." Default policy: "Pull the image if it was not found in the image cache, or use the cached image otherwise." https://docs.docker.com/reference/cli/docker/container/run/

D4. Image names and defaults. Format `[HOST[:PORT]/]NAMESPACE/REPOSITORY[:TAG]`. "If no tag is provided, Docker defaults to `latest`." "If omitted, Docker defaults to Docker Hub (`docker.io`)." For a private registry "you must include the registry hostname and port (if needed)." https://docs.docker.com/reference/cli/docker/image/tag/
- Consequence for the detective slides: `docker push node-app:0.2` with no hostname targets Docker Hub, not Artifact Registry.

D5. Name rules (OCI Distribution Spec, the canonical grammar). Repository `<name>` "MUST match" `[a-z0-9]+((\.|_|__|-+)[a-z0-9]+)*(\/[a-z0-9]+((\.|_|__|-+)[a-z0-9]+)*)*` (lowercase only). A tag "MUST be at most 128 characters in length" and match `[a-zA-Z0-9_][a-zA-Z0-9._-]{0,127}`. https://github.com/opencontainers/distribution-spec/blob/main/spec.md

Dockerfile and build

D6. Order and base. "A Dockerfile **must begin with a `FROM` instruction**." "Docker runs instructions in a Dockerfile in order." WORKDIR: "If the `WORKDIR` doesn't exist, it will be created even if it's not used in any subsequent Dockerfile instruction." https://docs.docker.com/reference/dockerfile/

D7. ADD versus COPY (the lab uses `ADD . /app`). "The `ADD` and `COPY` instructions are functionally similar, but serve slightly different purposes." (reference). ADD extras: "If `<src>` is a local tar archive, it is decompressed and extracted to the specified destination." (reference). Best practice: "The `ADD` instruction is best for when you need to download a remote artifact as part of your build." https://docs.docker.com/build/building/best-practices/

D8. EXPOSE does not publish. "The `EXPOSE` instruction doesn't actually publish the port." "It functions as a type of documentation between the person who builds the image and the person who runs the container," "To publish the port when running the container, use the `-p` flag on `docker run`". "By default, `EXPOSE` assumes TCP." https://docs.docker.com/reference/dockerfile/

D9. CMD. "There can only be one `CMD` instruction in a Dockerfile." "If you list more than one `CMD`, only the last one takes effect." Best practice: "`CMD` should almost always be used in the form of `CMD ["executable", "param1", "param2"]`." Arguments after the image in `docker run` "will override the default specified in `CMD`," reference and best-practices URLs. (ENTRYPOINT versus CMD is already in `04-containers` #29: recall only.)

D10. Build context and `.dockerignore`. "The build context is the set of files that your build can access." "You can use a `.dockerignore` file to exclude files or directories from the build context." "the build client looks for a file named `.dockerignore` in the root directory of the context." "This helps avoid sending unwanted files and directories to the builder," "improving build speed, especially when using a remote builder." https://docs.docker.com/build/concepts/context/

D11. Tag flag and builder. `-t`: "Image identifier (format: `[registry/]repository[:tag]`)", example `docker buildx build -t docker/apache:2.0 .` https://docs.docker.com/reference/cli/docker/buildx/build/ . "BuildKit is the default builder for Docker Desktop and Docker Engine users." https://docs.docker.com/build/buildkit/

D12. Base image choice and pinning. "When choosing an image, ensure it's built from a trusted source and keep it small." "To fully secure your supply chain integrity, you can pin the image version to a specific digest." https://docs.docker.com/build/building/best-practices/ (digests are owned by module 01 #25 [#472], recall).

Run, ports and lifecycle

D13. Ports are closed until published. "By default, for both IPv4 and IPv6, the Docker daemon blocks access to ports that have not been published." "`docker run -p 8080:80 [...]` creates a mapping between port 8080 on any address on the Docker host, and the container's port 80." "Publishing container ports is insecure by default." Loopback only: `docker run -p 127.0.0.1:8080:80 -p '[::1]:8080:80' nginx`. https://docs.docker.com/engine/network/port-publishing/
- Same page, `docker container inspect` port bindings: `{"80/tcp":[{"HostIp":"0.0.0.0","HostPort":"8080"},{"HostIp":"::","HostPort":""}]}`

D14. Foreground versus detached. "When you start a container, the container runs in the foreground by default." "If you want to run the container in the background instead, you can use the `--detach` (or `-d`) flag." https://docs.docker.com/engine/containers/run/ . "The `--detach` (or `-d`) flag starts a container as a background process that doesn't occupy your terminal window." "By design, containers started in detached mode exit when the root process used to run the container exits" https://docs.docker.com/reference/cli/docker/container/run/

D15. Shell `&` is not Docker's detached mode (GSP318 asks for `&`). "If a command is terminated by the control operator '&', the shell executes the command asynchronously in a subshell." "The shell does not wait for the command to finish, and the return status is 0 (true)." https://www.gnu.org/software/bash/manual/html_node/Lists.html . And `&&`: "command2 is executed if, and only if, command1 returns an exit status of zero (success)." Same URL. (`&&` and `$(...)` are taught in `04-containers` #33: recall.)

D16. Names and auto removal. "The `--name` flag lets you specify a custom identifier for a container." `--rm`: "Automatically remove the container and its associated anonymous volumes when it exits". https://docs.docker.com/reference/cli/docker/container/run/

D17. `docker ps`. "The `docker ps` command only shows running containers by default." `-a`: "Show all containers (default shows just running)". `-q`: "Only display container IDs". Status "exited": "A container which is no longer running." Example rows on the page (trimmed): `Up About a minute   0.0.0.0:32768->80/tcp   admiring_roentgen` (published), `Up 4 seconds        8080/tcp                dreamy_mccarthy` (exposed, not published), `Exited (0) 2 weeks ago   127.0.0.1:5000->5000/tcp`. https://docs.docker.com/reference/cli/docker/container/ls/

D18. Exit codes of `docker run`. "Exit code `125` indicates that the error is with Docker daemon itself." "Exit code `126` indicates that the specified contained command can't be invoked." "Exit code `127` indicates that the contained command can't be found." Example: `docker: Error response from daemon: Container command 'foo' not found or does not exist.` "Any exit code other than `125`, `126`, and `127` represent the exit code of the provided container command." https://docs.docker.com/engine/containers/run/ (exit code 0 is owned by `05-cloud-run` #16 to #18: recall.)

D19. Port already taken. Heading "`port already allocated` errors". Messages: `Bind for 0.0.0.0:8080 failed: port is already allocated` and `listen tcp:0.0.0.0:8080: bind: address is already in use`. Causes: "Another application on your system is already using the specified port." "A previously running container was not stopped properly and is still bound to the port." Fix: "decide whether to shut the other process down, or to use a different port in your Docker app." https://docs.docker.com/desktop/troubleshoot-and-support/troubleshoot/topics/ (a Docker Desktop page, the message comes from the engine). The lab avoids it on purpose: "You can't use host port 4000 because it's already in use."

Debug

D20. Logs. "The `docker logs` command batch-retrieves logs present at the time of execution." "The `docker logs --follow` command will continue streaming the new output from the container's `STDOUT` and `STDERR`." `--since` "shows only the container logs generated after a given date." https://docs.docker.com/reference/cli/docker/container/logs/

D21. Exec. "The `docker exec` command runs a new command in a running container." It "only runs while the container's primary process (`PID 1`) is running". "The command runs in the default working directory of the container." "The command must be an executable. A chained or a quoted command doesn't work." Example `docker exec -it mycontainer sh`. https://docs.docker.com/reference/cli/docker/container/exec/ (the lab uses `bash`, which the node image has. The docs example uses `sh`.)

D22. Inspect. "By default, `docker inspect` will render results in a JSON array." IP: `docker inspect --format='{{range .NetworkSettings.Networks}}{{.IPAddress}}{{end}}' $INSTANCE_ID`. Image name: `docker inspect --format='{{.Config.Image}}' $INSTANCE_ID`. https://docs.docker.com/reference/cli/docker/inspect/

D23. Stop. "The main process inside the container will receive `SIGTERM`, and after a grace period, `SIGKILL`." Default grace: "10 seconds for Linux containers, and 30 seconds for Windows containers." https://docs.docker.com/reference/cli/docker/container/stop/ (SIGTERM and PID 1 are in `04-containers` #64: recall.)

D24. Remove containers. "Remove one or more containers". `--force`: "Force the removal of a running container (uses SIGKILL)". Example `docker rm $(docker ps --filter status=exited -q)`. https://docs.docker.com/reference/cli/docker/container/rm/

D25. Writable layer, lost on `rm`. "When you start a container, a thin writable container layer is added on top of the other layers." "When the container is deleted, the writable layer is also deleted." "multiple containers can share access to the same underlying image and yet have their own data state." https://docs.docker.com/engine/storage/drivers/

D26. Remove images. "Removes (and un-tags) one or more images from the host node." "You cannot remove an image of a running container unless you use the `-f` option." "If an image has multiple tags, using this command with the tag as a parameter only removes the tag." https://docs.docker.com/reference/cli/docker/image/rm/ . Listing: "The default `docker images` will show all top level images, their repository and tags, and their size." Header on the page: `REPOSITORY  TAG  IMAGE ID  CREATED  SIZE`. https://docs.docker.com/reference/cli/docker/image/ls/

Artifact Registry

D27. Definition. "Artifact Registry lets you centrally store artifacts and build dependencies as part of an integrated Google Cloud experience." https://docs.cloud.google.com/artifact-registry/docs/overview

D28. Enable the API: `gcloud services enable artifactregistry.googleapis.com` https://docs.cloud.google.com/artifact-registry/docs/enable-service

D29. Create a repository (see A3). Role: "Artifact Registry Administrator (`roles/artifactregistry.admin`)". Location is among the settings "that cannot be changed after the repository is created." "For each repository location in a project, repository names must be unique." `--location`: "You can omit this flag if you set a default." https://docs.cloud.google.com/artifact-registry/docs/repositories/create-repos

D30. A push never creates the repository. "Unlike Container Registry, repository creation is a separate operation from pushing the first image." "Each Artifact Registry repository is a separate resource, so you cannot push an image to a path without a repository." "For example, us-west1-docker.pkg.dev/my-project/my-image:v1 is an invalid image path." https://docs.cloud.google.com/artifact-registry/docs/docker/troubleshoot . Only gcr.io gets create-on-push: Create-on-push Writer "Create gcr.io repositories when you push to `gcr.io` URLs." https://docs.cloud.google.com/artifact-registry/docs/access-control

D31. The four-part path. `LOCATION-docker.pkg.dev/PROJECT-ID/REPOSITORY/IMAGE:TAG`. LOCATION "is the regional or multi-regional location of the repository where the image is stored." IMAGE is "the image's name. It can be different than the image's local name." https://docs.cloud.google.com/artifact-registry/docs/docker/pushing-and-pulling . Quickstart bullets: "us-west1 is the repository location." "us-west1-docker.pkg.dev is the hostname for the Docker repository you created." "quickstart-docker-repo is the ID of the repository you created." "tag1 is a tag you're adding to the Docker image." https://docs.cloud.google.com/artifact-registry/docs/docker/store-docker-container-images

D32. Authentication. "The gcloud CLI credential helper is the simplest authentication method to set up." "It configures Docker with the credentials of the active user or service account in your gcloud CLI session." HOSTNAME-LIST is "a comma-separated list of repository hostnames to add to the credential helper configuration." "Your credentials are saved in your user home directory." https://docs.cloud.google.com/artifact-registry/docs/docker/authentication . gcloud reference: it "adds the Docker credHelper entry to Docker's configuration file, or creates the file if it doesn't exist." https://docs.cloud.google.com/sdk/gcloud/reference/auth/configure-docker

D33. Roles. Reader `roles/artifactregistry.reader` "View and get artifacts, view repository metadata." Writer `roles/artifactregistry.writer` "Read and write artifacts." Repository Administrator `roles/artifactregistry.repoAdmin` "Read, write, and delete artifacts." Administrator `roles/artifactregistry.admin` "Create and manage repositories and artifacts." "If some accounts require different levels of access, grant roles at the repository level." https://docs.cloud.google.com/artifact-registry/docs/access-control . Push needs Writer, pull needs Reader: "Tag and push images: Artifact Registry Writer" and "Pull images: Artifact Registry Reader". pushing-and-pulling URL.

D34. Check what you pushed. `gcloud artifacts docker images list LOCATION-docker.pkg.dev/PROJECT/REPOSITORY`. "`--include-tags` shows all versions of images, including digests and tags." "If this flag is omitted, the returned list only includes top level container images." https://docs.cloud.google.com/artifact-registry/docs/docker/manage-images

D35. Digests and immutable tags (Pasada 2, recall module 01 #25 [#472]). "Each version of an image has a unique image digest." With tag immutability "a tag must always reference the same image digest in the repository." Pull by digest: `docker pull LOCATION-docker.pkg.dev/PROJECT-ID/REPOSITORY/IMAGE@IMAGE-DIGEST`. pushing-and-pulling URL. Immutable tag error text: "The repository has enabled tag immutability". troubleshoot URL.

D36. Cloud Shell, where the lab runs. Docker is listed under "Additional tools". "Cloud Shell provisions 5 GB of free persistent disk storage mounted as your $HOME directory on the virtual machine instance." "after an hour of inactivity, your session terminates and its VM is discarded." https://docs.cloud.google.com/shell/docs/how-cloud-shell-works

Architectures (Pasada 2, links to chapter 2 Arm)

D37. Platforms. Multi-platform builds "create a single image that can run on multiple platforms, such as `linux/amd64`, `linux/arm64`, and `windows/amd64`." "you can't run a `linux/amd64` container on an arm64 host (without using emulation)." Command `docker buildx build --platform linux/amd64,linux/arm64 .` "You can push them to a container registry directly with `docker build --push`." "official BuildKit releases bundle QEMU user-mode emulators." https://docs.docker.com/build/building/multi-platform/

D38. The error in GKE. Section "Pods on Arm nodes crashing": "The following issue occurs when you deploy a Pod on an Arm node, but the container image isn't built for Arm architecture." Pod log line: `exec ./hello-app: exec format error`. Fix: "To resolve this issue, ensure that your container image supports Arm architecture." https://docs.cloud.google.com/kubernetes-engine/docs/troubleshooting/arm-workloads

D39. Multi-arch for GKE. "you must use container images that are compatible with the architecture of the node where you intend to run the workloads." A multi-arch image "is a list of images targeting multiple architectures organized by a manifest list." "When you deploy a multi-arch image to a cluster, GKE automatically chooses the right image" Command: `docker buildx build . -t PATH_TO_REGISTRY  --platform linux/amd64,linux/arm64 --push` (two spaces before `--platform` on the page). https://docs.cloud.google.com/kubernetes-engine/docs/how-to/build-multi-arch-for-arm . Check platforms: `docker buildx imagetools inspect alpine` prints lines like `Platform:  linux/amd64` and `Platform:  linux/arm64/v8`. https://docs.docker.com/reference/cli/docker/buildx/imagetools/inspect/

D40. curl exit code 7 (the symptom of an unpublished port). Man page: "7 Failed to connect to host." https://curl.se/docs/manpage.html . libcurl: "CURLE_COULDNT_CONNECT (7) Failed to connect() to host or proxy." https://curl.se/libcurl/c/libcurl-errors.html

### Symptoms for `detective_sintomas` (all documented)

Each pista needs a command and 1 to 3 output lines. Outputs marked "doc" are copied from a page. Outputs marked "format" follow a documented example with the lab's names. Never present a "format" line as a captured log.

| # | Symptom | Pistas (command, output) | Cause | Fix | Facts |
|---|---|---|---|---|---|
| S1 | `curl http://localhost:4000` fails while the container shows Up | `docker ps` gives `Up 4 seconds   80/tcp   my-app` (format of the doc row `Up 4 seconds 8080/tcp`, no arrow). `cat Dockerfile` gives `EXPOSE 80` | Ran without `-p`. EXPOSE only documents the port, and the daemon blocks unpublished ports | `docker rm -f my-app` then `docker run -d -p 4000:80 --name my-app node-app:0.1` | D8, D13, D17, D40 |
| S2 | `docker run -d` prints an ID but `docker ps` is empty | `docker ps -a` gives `Exited (1) ...` (format of the doc row `Exited (0) 2 weeks ago`). `docker logs my-app` shows the app error | The main process ended (crash or wrong command). Detached containers exit with their root process. 127 means the command was not found | Read the logs, fix the app or CMD, rebuild with a new tag, run again | D14, D17, D18, D20 |
| S3 | The second container does not start | Evidence: `Bind for 0.0.0.0:4000 failed: port is already allocated` (doc shows 8080). `docker ps` gives `0.0.0.0:4000->80/tcp   my-app` (format) | A running container already holds host port 4000 | Use another host port, as the lab does: `-p 8080:80`, or stop the old container | D19, D17 |
| S4 | `docker push` to Artifact Registry fails, although configure-docker already ran (module 04 #39 covers the missing configure-docker case) | `gcloud artifacts repositories list --project=PROJECT` (does the repository exist?). The tag `us-central1-docker.pkg.dev/PROJECT_ID/marcador:1.0` has no repository segment (doc: "us-west1-docker.pkg.dev/my-project/my-image:v1 is an invalid image path"). The pushing account lacks `roles/artifactregistry.writer` | Repository missing, path without repository, or no Writer role | `gcloud artifacts repositories create`, `docker tag` with the four parts, grant Writer on the repository | D29, D30, D31, D33 |
| S5 (Pasada 2) | LigaBarrio's Pods restart on GKE right after an image built on an Arm laptop | `kubectl logs POD_NAME` gives `exec ./hello-app: exec format error` (doc). `docker buildx imagetools inspect IMAGE` lists one `Platform:` line only (format) | The image was built for a different architecture than the node | `docker buildx build . -t PATH_TO_REGISTRY  --platform linux/amd64,linux/arm64 --push` | D37, D38, D39 |

Notes for the writer:
- S4: the exact text of the push-denied message (`denied: Permission "artifactregistry.repositories.uploadArtifacts" denied ...`) shows up only in forums. Do not show it as evidence. Say "docker push termina con denied".
- S5: the GKE page shows the Arm-node direction. The reverse case (arm64 image on x86 nodes) uses the same mechanism (D37), but no page shows that log line for it. Make the story match the doc: LigaBarrio's x86 image on Arm nodes requested with `autopilot-arm` (chapter 2 `c02-arm-spot`), or say "mensaje similar".
- S2: the doc's 127 message is in an older format. Current CLIs print a longer line. Teach the exit code, not the exact text.

## A3. Current commands (as the docs show them)

GSP055 the current way. Lab names stay (node-app, my-app, my-repository, REGION, PROJECT_ID). Split lines, never rename.

```
docker run hello-world
docker images
docker ps -a

docker build -t node-app:0.1 .
docker run -d -p 4000:80 --name my-app node-app:0.1
curl http://localhost:4000
docker logs -f my-app
docker exec -it my-app bash
docker inspect --format='{{range .NetworkSettings.Networks}}{{.IPAddress}}{{end}}' my-app
docker stop my-app
docker rm my-app
```

Current Dockerfile for the lab app (only change: COPY instead of ADD, D7). The lab's FROM is a lab variable, and its build log shows `docker.io/library/node:lts`:
```
FROM node:lts
WORKDIR /app
COPY . /app
EXPOSE 80
CMD ["node", "app.js"]
```

Artifact Registry, from create-repos, the Docker quickstart and pushing-and-pulling. The create-repos page shows extra optional flags (`--kms-key`, `--immutable-tags`, `--async`, `--disable-vulnerability-scanning`), which are left out here:
```
gcloud services enable artifactregistry.googleapis.com

gcloud artifacts repositories create my-repository \
    --repository-format=docker \
    --location=REGION \
    --description="Docker repository"

gcloud auth configure-docker REGION-docker.pkg.dev

docker tag node-app:0.2 \
REGION-docker.pkg.dev/PROJECT_ID/my-repository/node-app:0.2

docker push REGION-docker.pkg.dev/PROJECT_ID/my-repository/node-app:0.2

gcloud artifacts docker images list REGION-docker.pkg.dev/PROJECT_ID/my-repository
```
- The quickstart writes create on two continuation lines: `gcloud artifacts repositories create quickstart-docker-repo --repository-format=docker \` / `--location=us-west1 --description="Docker repository" \` / `--project=PROJECT`. Its tag line breaks after the source image and does not indent the target. Both forms are official.
- Quickstart smoke test: `docker run --rm busybox date` ("returns the current time and date").
- Cleanup: `gcloud artifacts repositories delete quickstart-docker-repo --location=us-west1`.

Fresh machine (the lab's "Test the image"):
```
docker stop $(docker ps -q)
docker rm $(docker ps -aq)
docker rmi -f $(docker images -aq)
docker run -d -p 4000:80 REGION-docker.pkg.dev/PROJECT_ID/my-repository/node-app:0.2
curl http://localhost:4000
```

LigaBarrio version for concept slides (brief path `us-central1-docker.pkg.dev/PROJECT_ID/liga/`):
```
gcloud artifacts repositories create liga \
    --repository-format=docker \
    --location=us-central1 \
    --description="Imagenes de LigaBarrio"
gcloud auth configure-docker us-central1-docker.pkg.dev
docker tag marcador:1.0 \
us-central1-docker.pkg.dev/PROJECT_ID/liga/marcador:1.0
docker push us-central1-docker.pkg.dev/PROJECT_ID/liga/marcador:1.0
```

Multi-arch (Pasada 2): `docker buildx build . -t PATH_TO_REGISTRY  --platform linux/amd64,linux/arm64 --push` (GKE page) or `docker buildx build --platform linux/amd64,linux/arm64 .` (Docker page). Inspect: `docker buildx imagetools inspect IMAGE`.

## A4. Errata for GSP055

| # | Course says | Current fact | URL |
|---|---|---|---|
| E1 | Checkpoint "Publish your container image to Container Registry" (top of the page) | Same checkpoint at the end says Artifact Registry, and the task uses `pkg.dev`. Container Registry was shut down on March 18, 2025 (verified 2026-12-09), and its docs now redirect to Artifact Registry | https://docs.cloud.google.com/artifact-registry/docs/docker/troubleshoot |
| E2 | Two `docker images` layouts: `IMAGE ID DISK USAGE CONTENT SIZE EXTRA` (tasks 1, 2, 5) and `REPOSITORY TAG IMAGE ID CREATED SIZE` (cleanup) | The reference shows only `REPOSITORY TAG IMAGE ID CREATED SIZE`. The layout depends on the Docker version. Show the command, not a table | https://docs.docker.com/reference/cli/docker/image/ls/ |
| E3 | Build output starts `+] Building 0.7s` | Copy error, the line starts with `[+]` (the lab's second build log shows it) | lab text |
| E4 | "Notice in Step 2 that you are using an existing cache layer. From Step 3 and on..." | Describes the old builder's "Step N" output. "BuildKit is the default builder", whose log does not number steps that way. Teach "unchanged layers come from cache" (module 04 #63) | https://docs.docker.com/build/buildkit/ |
| E5 | `ADD . /app` | Use `COPY . /app`. "The ADD instruction is best for when you need to download a remote artifact as part of your build." | https://docs.docker.com/build/building/best-practices/ |
| E6 | Base image node `lts` (build log `node:lts`) | Moving tag. "you can pin the image version to a specific digest." Say it in notes, keep the lab's image on lab slides | best-practices URL |
| E7 | Task 5 step 2 "Run the command to tag node-app:0.2", then runs `docker build -t REGION-docker.pkg.dev/...` | That is a rebuild under a new name. The docs tag with `docker tag SOURCE TARGET`, no rebuild | https://docs.cloud.google.com/artifact-registry/docs/docker/pushing-and-pulling |
| E8 | Creates `my-repository` in the console, then "Run the following command to create an Artifact Registry repository" with gcloud | Do one or the other. "For each repository location in a project, repository names must be unique", so the second create fails | https://docs.cloud.google.com/artifact-registry/docs/repositories/create-repos |
| E9 | Empty placeholders: "choose the location: ." and "remove the child images (of ) before" | Lab variables not rendered in the course text. Say "la región que te da el laboratorio" | lab text |
| E10 | Doc links `engine/reference/builder/#known-issues-run`, `engine/reference/commandline/inspect`, `.../exec`, `engine/userguide` | 301 to `reference/dockerfile`, `reference/cli/docker/inspect/`, `reference/cli/docker/container/exec/`, `engine/daemon/` | curl check 2026-12-10 |
| E11 | `docker inspect` sample `"Created": "2017-08-07T22:57:49..."` | Old sample, harmless. Do not reuse it as current output | lab text |
| E12 | Note under the Dockerfile: "official Docker image for node version long term support (lts)" | Fine as is. Contrast with E6 in notes | lab text |

Renamed or deprecated, for the names translator (chapter 2 `c02-names-translator` already lists Container Registry to Artifact Registry, so only recall): Container Registry `gcr.io` to Artifact Registry `pkg.dev`. Old builder "Step N/M" output to BuildKit.

## A5. Bank questions

None fit chapter 1 (owner decision). Own exam-style ideas grounded in the facts above:

1. m07-c1-q1 Ports. Stem idea: "A developer's Dockerfile has `EXPOSE 8080`. They run `docker run -d my-api:1.0` and `curl localhost:8080` fails, although `docker ps` shows the container Up. What should they do?" Correct: run it again with `-p 8080:8080` (D8, D13). Wrong: add a second EXPOSE line (still documentation only). Open a VPC firewall rule (no VM involved, the daemon blocks it). Rebuild with `--platform` (architecture is unrelated to ports).
2. m07-c1-q2 Path. Stem idea: "CI pushes `us-central1-docker.pkg.dev/my-project/web:v1` and the push fails. The Docker repository `web-repo` exists in us-central1 and the CI account has Writer. What is wrong?" Correct: the path lacks the repository segment, use `.../my-project/web-repo/web:v1` (D30, D31). Wrong: run `docker login` to Docker Hub (wrong registry). Re-enable Container Registry (shut down). Grant Reader (Reader only pulls).
3. m07-c1-q3 Least privilege. Stem idea: "A Cloud Build service account must only push images to one repository. Which grant follows least privilege?" Correct: `roles/artifactregistry.writer` on that repository (D33). Wrong: `roles/artifactregistry.admin` on the project (creates and manages repositories, too broad). `roles/artifactregistry.reader` (cannot push). `roles/artifactregistry.createOnPushWriter` (only for gcr.io repositories).
4. m07-c1-q4 Architecture. Stem idea: "A team builds images on Arm laptops and deploys to x86 GKE nodes. Pods log `exec format error`. What is the best fix?" Correct: build a multi-arch image with `docker buildx --platform linux/amd64,linux/arm64` and push it (D37 to D39). Wrong: add a toleration (scheduling, not the binary). Set `imagePullPolicy: Always` (pulls the same wrong image). Raise memory limits (not a resource problem). Note the reverse-direction caveat of S5.
5. m07-c1-q5 Build context. Stem idea: "Builds upload a large `.git` folder and local `node_modules` each time, and a local `.env` file ends up in the image. What fixes both?" Correct: a `.dockerignore` at the root of the build context (D10). Wrong: multi-stage build (shrinks the final image, the upload stays). A bigger Cloud Build machine (the upload stays, the file stays). `--no-cache` (rebuilds everything, slower).
- Letter runs (REGLA 8): when written, spread the correct letters (for example B, D, A, C, B).

## A6. Overlap with earlier decks (recall, do not repeat)

`04-containers` (deck numbers from `inspect_deck.py --index` and `build_decks.py --where`):
- #9 `c01-docker-oci-origin`: Docker 2013, OCI 2015.
- #10 `c01-image-vs-container`, #11 `c01-vm-vs-container`, #12 `c01-inside-container`: image on disk versus running process, shared kernel, own filesystem, network and process.
- #13 and #14 `c01-predict-container-stop`: the container ends when its only process stops, the image stays.
- #22 `c01-fotolab-dockerfile`, #23 `c01-dockerfile-layers`, #26 `c01-dockerfile-reference`: Dockerfile line by line, a layer per instruction, the six key instructions (FROM, WORKDIR, COPY, RUN, ENV and USER, ENTRYPOINT and CMD).
- #24 and #25 `c01-predict-build-context`: COPY only sees the build context.
- #27 `c01-bug-copy-before-from`: RUN before COPY of requirements.
- #28 `c01-complete-docker-build`: `-t` tags at build time.
- #29 and #30 `c01-predict-entrypoint-cmd`: RUN at build time, CMD and ENTRYPOINT at start.
- #32 to #34 `c01-ip-ports-cli-basics` (and `-2`, `-resumen`): IP and port, `-p 8080:80`, `.`, `&&`, `$(...)`.
- #35 `c01-lab-docker-build-run`: build, `run -p 8080:80 -d`, curl.
- #36 `c01-lab-docker-debug`: logs, `exec -it`, inspect.
- #37 `c01-lab-docker-publish`: configure-docker, tag with region, project, repository, push.
- #38 `c01-lab-docker-pull`: wipe local and pull.
- #39 and #40 `c01-predict-pkg-dev`: push denied because configure-docker is missing.
- #53 `c01-artifact-registry`: Artifact Registry replaces Container Registry.
- #61 to #63: distroless, multi-stage, cache order. #64 `c01-pid1-signals`: PID 1 and SIGTERM.

`01-foundations` chapter 6 (local number, module-wide in brackets): #24 [#471] `c06-artifact-registry` (repositories per format and location), #25 [#472] `c06-tags-digests` (promote by digest, not latest).

`05-cloud-run` chapter 1: #7 to #9 `c01-level0-containers` (image as a sealed recipe, container as the lunchbox), #16 to #18 `c01-level0-exit-zero` (exit code 0 means it ended without errors).

`07-kubernetes` chapter 2 (cite by id): `c02-arm-spot` (nodeSelector for arm64), `c02-compute-classes` (autopilot-arm), `c02-names-translator` (gcr.io to pkg.dev).

Suggested two recall slides: (1) "Ya sabes construir": 04 #10, #23, #26, #29, #35. (2) "Ya sabes publicar": 04 #36 to #39, 01 [#471] [#472], 05 #16.

New in chapter 1: Docker Engine client and daemon (D1), Docker Hub as the default registry (D2 to D4), name rules (D5), ADD versus COPY (D7), EXPOSE versus publish (D8, D13), `.dockerignore` (D10), foreground, `-d` and shell `&` (D14, D15), `ps -a`, exit codes, writable layer, stop, rm, rmi (D17, D18, D23 to D26), port conflicts (D19), `logs -f` and `inspect --format` (D20, D22), creating the repository and the four-part path (D29 to D31), IAM roles (D33), listing images (D34), architectures (D37 to D39), and the five symptoms.

## A7. Proposed analogies and term ownership

LigaBarrio images, none reused from chapter 2 (helmsman, thermostat, squad versus minutes, match day checklist, stadium gates, key ring) or from modules 04 and 05 (shipping container, sealed recipe and lunchbox, cranes). Chapter 2 also uses "vestuario" for node pools and "puerta pública 80" for the Service port, so avoid both.
- Client and daemon: the coach (DT) calls the play from the bench (`docker` CLI) and the kit manager (utilero, `dockerd`) does the actual work in the back room.
- Build context and `.dockerignore`: the kit bag handed to the utilero. He can only pack what is in the bag, and the list taped to it says what never goes in (muddy boots, the `.env`).
- Tag and `latest`: the shirt number plus season (`marcador:2026-1`). `latest` is "today's starter", which changes without warning.
- `-p 4000:80`: the club's phone exchange. Outside callers dial extension 4000 and the switchboard forwards them to internal extension 80. EXPOSE is the extension printed in the match program: it informs, it connects nothing.
- `-d` versus foreground: leaving the radio broadcast running while you do other things, versus sitting through the whole match.
- `docker logs`: the referee's match report (acta). You read it without stepping on the pitch.
- `docker exec -it`: stepping down to the bench during the match to ask in person.
- `docker inspect`: the player's registration card (ficha) with every detail.
- stop, rm, rmi: substituted (still on the roster), released from the squad (container gone, writable layer gone), removed from the league register (image gone).
- Artifact Registry repository and path: the league office archive. Region, club, folder, player and number, all four needed or the clerk cannot file it.
- Reader, Writer, Administrator: a fan reads the notice board, a delegate files forms, only the league secretary opens new folders.
- Multi-arch image: one box with the same boots in adult and youth sizes, and the kit manager hands each player the right size. `exec format error` is youth boots on an adult: they do not go on at all.
- `detective_sintomas`: the VAR review. The symptom (a disputed goal), the camera angles (clues), the verdict (cause) and the decision (fix).

Chapter 1 owns the definitions of: daemon (demonio), Docker Hub, registro por defecto, EXPOSE, ADD, `.dockerignore`, publicar un puerto, modo desacoplado (`-d`), `docker ps -a`, capa de escritura, `docker rmi`, repositorio de Artifact Registry, ruta de imagen de cuatro partes, rol Writer y Reader, ayudante de credenciales (credential helper), plataforma (`linux/amd64`, `linux/arm64`), imagen multiarquitectura.
It recalls without redefining: imagen, contenedor, Dockerfile, build context, FROM, RUN, COPY, CMD, ENTRYPOINT, tag, push, pull, localhost (module 04), digest (module 01), código de salida (module 05), Arm, nodeSelector, Pod, kubectl (chapter 2).

## A8. Candidate images

1. Container layers. https://docs.docker.com/engine/storage/drivers/images/container-layers.webp on https://docs.docker.com/engine/storage/drivers/ . Alt "Layers of a container based on the Ubuntu image". Docker Inc., docs repo under Apache License 2.0 (https://github.com/docker/docs LICENSE). Serves D25.
2. Containers sharing one image. https://docs.docker.com/engine/storage/drivers/images/sharing-layers.webp , same page and license. Alt "Containers sharing the same image". Serves D25 and two containers from 0.1 and 0.2.
3. Build cache stack (optional, module 04 #63 already teaches cache). https://docs.docker.com/build/images/cache-stack.svg on https://docs.docker.com/build/cache/ . Apache 2.0.
4. VAR monitor, for the detective analogy only. https://commons.wikimedia.org/wiki/File:VAR_by_BISO0074.jpg , CC BY 4.0, Biser Todorov, 2021, National Stadium Vasil Levski, Sofia.
5. Referee at the VAR screen. https://commons.wikimedia.org/wiki/File:Baldomero_Toledo_checks_VAR_-_Seattle_Sounders_vs._Sporting_Kansas_City.jpg , CC BY-SA 4.0, SounderBruce, 2018. Alternate: https://commons.wikimedia.org/wiki/File:Video_assistant_referee_en_el_Estadio_Azteca_1.jpg , CC BY-SA 4.0, ProtoplasmaKid, 2022.
- The Artifact Registry overview and the push pages have no diagram. Draw the four-part path with native shapes.
- REGLA 9: use 4 or 5 only on the analogy slide, never on a technical slide.

## A9. UNVERIFIED (part A)

- Exact text of the push-denied error (`denied: Permission "artifactregistry.repositories.uploadArtifacts" denied on resource ...`, or "Unauthenticated request"). Seen only in forums and third-party blogs.
- Exact current text of curl's message (`curl: (7) Failed to connect to localhost port 4000 ...`). Only the exit code meaning is verified.
- The error text for a duplicate container name (`Conflict. The container name "/my-app" is already in use`). Only third-party sources.
- That an app bound to 127.0.0.1 inside a container cannot be reached through a published port. Only community sources, no Docker page.
- Which Docker version switched `docker images` to the `IMAGE ID DISK USAGE CONTENT SIZE EXTRA` layout.
- BuildKit default since Engine 23.0 (the page says "default", not since when).
- That `docker logs` works on stopped containers (true in practice, not stated on the page).
- That locally pulled images in Cloud Shell are lost when the VM is discarded (inference from D36, no sentence about Docker storage).
- Docker Hub launch year.
- A current, live page that states the Container Registry shutdown date (verified 2026-12-09, page redirected 2026-12-10).

## A10. Proposed block plan for chapter 1

Slide ids use the prefix `c01-`. A prediction at most every 6 slides. Concrete before abstract (REGLA 6). No bank questions.

Block 1. Lo que ya sabes y el mapa (Pasada 1)
- `c01-recall-build` (repaso): "Ya sabes construir", 04 #10, #23, #26, #29, #35.
- `c01-recall-publish` (repaso): "Ya sabes publicar", 04 #36 to #39, 01 [#471] [#472], 05 #16.
- `c01-lab-map` (hoja_de_ruta): GSP055 tasks 1 to 5, one checkpoint of 100 points, the Container Registry label in notes (E1).

Block 2. Docker por dentro (Pasada 1)
- `c01-engine` (flujo_eventos): CLI, API, daemon, registry, Docker Hub by default. D1, D2. Coach and kit manager analogy.
- `c01-pred-hello-twice` (prediccion): you run `hello-world` twice. Does it download twice? D3.
- `c01-hello-world` (terminal_paso): `docker run hello-world`, `docker images`, `docker ps`, `docker ps -a`. D3, D17. Lab output trimmed (E2).
- `c01-container-lifecycle` (ciclo or estados): Created, Up, Exited, removed. Writable layer lost on rm, image 1 or 2. D17, D23 to D26.
- `c01-names-defaults` (tarjetas): name, tag, `latest`, Docker Hub when there is no hostname, lowercase rule. D4, D5. Shirt number analogy.

Block 3. Construir mejor (Pasada 1)
- `c01-lab-dockerfile` (codigo_paso): the lab Dockerfile with COPY, focus on WORKDIR, EXPOSE and CMD exec form. D6 to D9, E5, E6 in notes.
- `c01-expose-vs-publish` (antes_despues): EXPOSE documents, `-p` opens. D8, D13. Phone exchange analogy.
- `c01-dockerignore` (codigo_paso or caza_error): a context that sends `.git`, `node_modules` and `.env`, fixed with `.dockerignore`. D10.
- `c01-pred-cache` (prediccion): you edit `app.js` and rebuild 0.2. Which layers come from cache? Recall 04 #63, E4.

Block 4. Correr y depurar (Pasada 1)
- `c01-run-two-versions` (terminal_paso): 0.1 on 4000 and 0.2 on 8080 with `-d`, curl both. D13, D14, D16. Lab task 3.
- `c01-foreground-detached` (antes_despues): foreground, `-d`, shell `&`. D14, D15 (prepares chapter 4 errata).
- `c01-debug-new` (terminal_paso): `logs -f`, `inspect --format` for IP and image, `stop` with 10 s grace, `rm`, `rmi`. D20 to D24, D26. Recall 04 #36 for the basics.
- `c01-pred-exec-stopped` (prediccion): can you `docker exec` into an exited container? D21.

Block 5. Detective de síntomas (Pasada 1, last one Pasada 2)
- `c01-detective-intro` (concepto_visual): the VAR analogy, symptom, clues, verdict, decision. Image 4 or 5.
- `c01-det-port` (detective_sintomas): S1.
- `c01-det-exit` (detective_sintomas): S2.
- `c01-det-port-taken` (detective_sintomas): S3.
- `c01-det-push` (detective_sintomas): S4.
- `c01-det-arch` (detective_sintomas, Pasada 2): S5.
Split this block with a `pausa` and a prediction, because five detective slides in a row break REGLA 5 rhythm.

Block 6. Publicar en Artifact Registry (Pasada 1 lab, Pasada 2 IAM and architectures)
- `c01-ar-path` (concepto_visual, native shapes): the four parts, invalid example without repository. D30, D31. League office analogy.
- `c01-lab-create-repo` (terminal_paso): enable API, `repositories create`, configure-docker. D28, D29, D32, E8.
- `c01-lab-tag-push` (terminal_paso): `docker tag`, `docker push`, `images list`. D31, D34, E7.
- `c01-lab-fresh-machine` (terminal_paso): wipe, `docker run` from the registry, curl. Recall 04 #38.
- `c01-ar-roles` (tarjetas, Pasada 2): Reader, Writer, Repository Administrator, Administrator, grant per repository. D33.
- `c01-multiarch` (codigo_paso, Pasada 2, "más allá del curso"): buildx with two platforms, imagetools inspect. D37 to D39. Links to chapter 2 `c02-arm-spot`.

Block 7. Repaso y quiz
- `repaso`, one prediction, quiz with own questions m07-c1-q1 to q5 (A5), each with `descartes`.

---

# Part B. Chapter 4 "Reto del laboratorio" (challenge lab GSP318)

Course source: `07_.../04_lab_592459_deploy-kubernetes-applications-on-google-clo.md` (GSP318, "Manual Last Updated October 27, 2026", "Lab Last Tested October 27, 2026"). Scenario: Jooli Inc., supervisor Kurt, app `valkyrie-app`, cluster `valkyrie-dev`. Checkpoints: "Create a Docker image and store the Dockerfile" (25), "Push the Docker image in the Google Container Repository" (25), "Create and expose a deployment in Kubernetes" (50). Task 2 has no checkpoint.
Placeholders the extraction left blank (lab instance values, never invent them): image name, tag, repository name, region, zone.

Lab artifacts read on 2026-12-10 (public bucket, downloaded to the scratchpad, read as data and never executed):
- `gs://spls/gsp318/valkyrie-app.tgz` (Last-Modified 28 Dec 2020).
- `gs://spls/gsp318/script.sh` (Last-Modified 28 Aug 2025).

## B1. Origin facts

No new technology. Docker, Artifact Registry, GKE and Kubernetes origins are covered: `04-containers` #9, `07-kubernetes` `c02-k8s-origin`, `c02-gke-timeline`, `c02-gke-origin`. Jooli Inc. is the lab's fictional company. Skip.

## B2. Core concepts and facts

Lab artifacts

G1. The helper script (`script.sh`) does more than "check your progress". In order: `set -x`. `export ZONE=$(gcloud compute project-info describe --format="value(commonInstanceMetadata.items[google-compute-default-zone])")`. `gcloud config set compute/zone $ZONE`. `git clone` of `GoogleCloudPlatform/continuous-deployment-on-kubernetes`. `gcloud container clusters create valkyrie-dev --num-nodes 2 --machine-type e2-standard-2 --scopes "...source.read_write,cloud-platform"` (zonal Standard). `sleep 15`. `gcloud container clusters get-credentials valkyrie-dev`. `cd` back home. A commented line shows `create-auto valkyrie-dev --region us-central1`, and the old Jenkins steps are all commented out.

G2. Why `source` matters. "The . command reads and execute commands from the filename argument in the current shell context." (`source` is the same builtin.) https://www.gnu.org/software/bash/manual/html_node/Bourne-Shell-Builtins.html . So `ZONE` and `set -x` stay in the learner's shell. `-x`: "Print a trace of simple commands..." and "Using '+' rather than '-' causes these options to be turned off." https://www.gnu.org/software/bash/manual/html_node/The-Set-Builtin.html . `gcloud storage cat`: "outputs the contents of one or more URLs to stdout". https://docs.cloud.google.com/sdk/gcloud/reference/storage/cat

G3. Tarball contents. `valkyrie-app/source/` (main.go, html.go, main_test.go, Gopkg.toml, Gopkg.lock, vendor/), `valkyrie-app/Jenkinsfile`, `valkyrie-app/k8s/deployment.yaml`, `valkyrie-app/k8s/service.yaml`. No `go.mod`: dependencies use the old `dep` tool (Gopkg) plus a vendor folder.

G4. The app (main.go). Flags `-single`, `-version`, `-frontend`, `-port` (default 8080), `-backend-service` (default `http://127.0.0.1:8081`). It listens on `":<port>"`, all interfaces. The lab's ENTRYPOINT runs single mode on 8080.

G5. `deployment.yaml`: `apps/v1` Deployment `valkyrie-dev`, `replicas: 1`, selector `app: valkyrie-app`. Pod labels `app: valkyrie-app`, `role: frontend-backend`, `env: dev`. Two containers, both `image: IMAGE_HERE`, `imagePullPolicy: Always`, limits `cpu: "100m"`, `memory: "500Mi"`:
- `backend`: `command: ["app","-port=8080"]`, containerPort 8080, readinessProbe `httpGet /healthz` on 8080.
- `frontend`: `command: ["app","-frontend=true","-backend-service=http://127.0.0.1:8080","-port=80"]`, containerPort 80, readinessProbe `/healthz` on 80.

G6. `service.yaml`: Service `valkyrie-dev`, `type: LoadBalancer`, port 80 to targetPort 80 TCP, selector `app: valkyrie-app`, `role: frontend-backend`, `env: dev`.

Go version (Dockerfile `FROM golang:1.10`)

G7. "go1.10 (released 2018-02-16)". "Each major Go release is supported until there are two newer major releases." Latest listed: "go1.27.0 (released 2026-08-19)". https://go.dev/doc/devel/release
G8. "As of Go 1.16, module-aware mode is enabled by default, regardless of whether a `go.mod` file is present." "In `GOPATH` mode, the `go` command ignores modules; it looks in `vendor` directories and in `GOPATH` to find dependencies." https://go.dev/ref/mod . Inference (consistent with G3): the lab project, with no go.mod in `/go/src/app`, relies on GOPATH mode, so the lab keeps `golang:1.10` on purpose. The tag still exists on Docker Hub (API check 2026-12-10, amd64 among its images).

Kubernetes and GKE behavior the challenge touches

G9. `command` overrides ENTRYPOINT. "The `command` field corresponds to `ENTRYPOINT`, and the `args` field corresponds to `CMD` in some container runtimes." "The command and arguments that you define in the configuration file override the default command and arguments provided by the container image." "The command and arguments that you define cannot be changed after the Pod is created." https://kubernetes.io/docs/tasks/inject-data-application/define-command-argument-container/ . In the lab, each container's `command` replaces `-single=true` from the Dockerfile.

G10. Two containers, one localhost. "Every container in a Pod shares the network namespace, including the IP address and network ports." "Inside a Pod (and **only** then), the containers that belong to the Pod can communicate with one another using `localhost`." "Each Pod is assigned a unique IP address for each address family." https://kubernetes.io/docs/concepts/workloads/pods/ . Advanced pattern: "Grouping multiple co-located and co-managed containers in a single Pod is a relatively advanced use case." Same URL.

G11. Readiness gates traffic. "Readiness probes determine when a container is ready to accept traffic." "If the readiness probe returns a failed state, the EndpointSlice controller removes the Pod's IP address from the EndpointSlices of all Services that match the Pod." https://kubernetes.io/docs/concepts/workloads/pods/pod-lifecycle/ . CrashLoopBackOff: "the backoff delay mechanism is currently in effect for a given container that is in a crash loop, failing and restarting repeatedly." Restart delays "(10s, 20s, 40s, …), that is capped at 300 seconds (5 minutes)." Same URL. (CrashLoopBackOff is a bank topic for chapter 5: mention only.)

G12. Service selection and ports. "The set of Pods targeted by a Service is usually determined by a selector that you define." "The controller for that Service continuously scans for Pods that match its selector, and then makes any necessary updates to the set of EndpointSlices" "A Service can map _any_ incoming `port` to a `targetPort`." https://kubernetes.io/docs/concepts/services-networking/service/ . In the lab, port 80 goes to the `frontend` container.

G13. Limits without requests. When a limit is set and no request, "then Kubernetes copies the limit you specified and uses it as the requested value for the resource." https://kubernetes.io/docs/concepts/configuration/manage-resources-containers/

G14. Pull policy and back-off. `Always`: "every time the kubelet launches a container, the kubelet requests the container runtime to pull the image." "If you don't specify a registry hostname, Kubernetes assumes that you mean the Docker public registry." "The status `ImagePullBackOff` means that a container could not start because Kubernetes could not pull a container image" The delay grows "until it reaches a compiled-in limit, which is 300 seconds (5 minutes)." https://kubernetes.io/docs/concepts/containers/images/

G15. GKE image pull troubleshooting. ImagePullBackOff: "the kubelet failed to pull the image, but it will keep retrying with an increasing delay". ErrImagePull: "a general, non-recoverable, error during the image pull process." InvalidImageName: "the name of the container image specified in your Pod definition isn't valid." Not-found messages: `"IMAGE_ADDRESS": not found` and `repository IMAGE_ADDRESS not found`. Permission: `Failed to authorize: failed to fetch oauth token: unexpected status: 403 Forbidden`. Fix: "Review the manifest of your Pod and ensure that the name of your image and image tag are spelled correctly." Diagnose with `kubectl describe pod POD_NAME -n NAMESPACE`. https://docs.cloud.google.com/kubernetes-engine/docs/troubleshooting/image-pulls

G16. `IMAGE_HERE` breaks the name grammar. Repository names must be lowercase (D5), and `IMAGE_HERE` has capitals. Expect InvalidImageName (G15). Not tested in a cluster: see B9.

G17. Nodes pull from the registry, not from Cloud Shell. "The Compute Engine default service account is the identity for nodes." "If you use these defaults and grant the Compute Engine default service account" "the Artifact Registry Reader role (`roles/artifactregistry.reader`), then GKE can pull images" "from Artifact Registry repositories in the same Google Cloud project." Example `kubectl run [NAME] --image=LOCATION-docker.pkg.dev/PROJECT-ID/REPOSITORY/IMAGE:TAG`. https://docs.cloud.google.com/artifact-registry/docs/integrate-gke

G18. get-credentials location. "Prefer using this flag over the --region or --zone flags." `--zone`: "Compute zone (e.g. us-central1-a) for a zonal cluster." Example `gcloud container clusters get-credentials sample-cluster --location=us-central1-f`. https://docs.cloud.google.com/sdk/gcloud/reference/container/clusters/get-credentials . `gcloud container clusters list`: "List existing clusters for running containers." https://docs.cloud.google.com/sdk/gcloud/reference/container/clusters/list

G19. create versus apply. Imperative object configuration: "Create the objects defined in a configuration file:" `kubectl create -f nginx.yaml`. Declarative: `kubectl diff -f configs/` then `kubectl apply -f configs/`, and "Create, update, and delete operations are automatically detected per-object by `kubectl`." https://kubernetes.io/docs/concepts/overview/working-with-objects/object-management/ (chapter 2 `c02-imperative-declarative` owns the idea: recall.)

G20. kubectl quick reference lines. `kubectl apply -f ./my-manifest.yaml  # create resource(s)`. `kubectl set image deployment/frontend www=image:v2  # Rolling update "www" containers of "frontend" deployment, updating the image`. `kubectl logs my-pod -c my-container  # dump pod container logs (stdout, multi-container case)`. `kubectl get events --sort-by=.metadata.creationTimestamp`. https://kubernetes.io/docs/reference/kubectl/quick-reference/

G21. sed for the placeholder. `-i`: "This option specifies that files are to be edited in-place." "The syntax of the `s` command is 's/regexp/replacement/flags'." `g`: "Apply the replacement to _all_ matches to the regexp, not just the first." "The `/` characters may be uniformly replaced by any other single character within any given `s` command." (Use `#`, because the image path has slashes.) https://www.gnu.org/software/sed/manual/sed.html

G22. Web Preview. Apps run "on ports within the permitted range 2000 to 65000". https://docs.cloud.google.com/shell/docs/using-web-preview

G23. Console page name. The GKE console doc lists a page named "Services": "Services displays the load-balancing Service and traffic-routing Ingress objects associated with your project." https://docs.cloud.google.com/kubernetes-engine/docs/concepts/dashboards . The lab says "Gateways, Services & Ingress" (B9).

Facts from part A also used here: D4 (no hostname means Docker Hub), D13 and D14 (`-p`, `-d`), D15 (`&`), D19 (port taken), D29 to D33 (repository, path, auth, roles).

## B3. Tasks, current commands, hints in three levels and common mistakes

Placeholders: IMAGE and TAG (Task 1 values), REPOSITORY and REGION (Task 3 values), ZONE (Task 4, also exported by the script as `$ZONE`), PROJECT_ID. Keep the lab names `valkyrie-app` and `valkyrie-dev`. `reto_pistas` allows up to 8 solution lines.

### Task 1. Create a Docker image and store the Dockerfile (checkpoint 25)

```
source <(gcloud storage cat gs://spls/gsp318/script.sh)
gcloud storage cp gs://spls/gsp318/valkyrie-app.tgz .
tar -xzf valkyrie-app.tgz
cd valkyrie-app
cat > Dockerfile <<EOF
FROM golang:1.10
WORKDIR /go/src/app
COPY source .
RUN go install -v
ENTRYPOINT ["app","-single=true","-port=8080"]
EOF
docker build -t IMAGE:TAG .
docker images
```
This is 13 lines, more than 8. Split it: setup lines in notes, solution lines `cd ~/valkyrie-app`, create Dockerfile (5 lines), `docker build -t IMAGE:TAG .`
- Hints: (1) The Dockerfile goes next to the `source` folder, and the build context is the folder you build from. (2) Copy the five lines exactly, the lab's checker reads this file. (3) From `~/valkyrie-app` run `docker build -t IMAGE:TAG .` with the exact name and tag of the lab.
- Common mistakes: skipping the `source` line, or running the script with `bash` (then `$ZONE` and the cluster setup do not reach your shell, G1, G2). Saving the Dockerfile inside `source/` or in home. Building from `source/` (then `COPY source .` finds no `source` folder, D10). Forgetting the final `.`. A name or tag that differs from the lab's values. Typing a newer `golang` tag (GOPATH project, G8). Surprise: after `source`, every command echoes with a `+` (set -x). `set +x` turns it off (G2).

### Task 2. Test the created Docker image (no checkpoint)

```
docker run -d -p 8080:8080 IMAGE:TAG
curl http://localhost:8080
```
Lab version in notes: `docker run -p 8080:8080 IMAGE:TAG &`. Then Web Preview on port 8080.
- Hints: (1) The app listens on the port its ENTRYPOINT sets. (2) Publish host 8080 to container 8080 and keep the terminal free. (3) `docker run -d -p 8080:8080 IMAGE:TAG`, then Web Preview on 8080.
- Common mistakes: `-p 8080:80` (the app listens on 8080, G4). No `-p` at all (S1). Running it twice (port already allocated, D19). Using `&` and then losing the container's output in the prompt (shell job, not detached, D15). Previewing another port.

### Task 3. Push the Docker image to Artifact Registry (checkpoint 25)

```
gcloud artifacts repositories create REPOSITORY \
    --repository-format=docker \
    --location=REGION
gcloud auth configure-docker REGION-docker.pkg.dev
docker tag IMAGE:TAG \
REGION-docker.pkg.dev/PROJECT_ID/REPOSITORY/IMAGE:TAG
docker push REGION-docker.pkg.dev/PROJECT_ID/REPOSITORY/IMAGE:TAG
```
That is 7 lines. `--description` is optional.
- Hints: (1) A push never creates the repository, create it first (D30). (2) Docker needs the credential helper for the hostname of that region. (3) Re-tag with the four parts LOCATION, PROJECT, REPOSITORY, IMAGE:TAG and push that name.
- Common mistakes: repository name, format or region different from the lab's values (the checker). configure-docker for a different region's hostname. A path without the repository segment (D30). Pushing the short local name, which goes to Docker Hub (D4). Using `gcr.io` (Container Registry is gone). Creating the repository twice (A4 E8).

### Task 4. Create and expose a deployment in Kubernetes (checkpoint 50)

```
gcloud container clusters get-credentials valkyrie-dev \
    --location=ZONE
sed -i "s#IMAGE_HERE#REGION-docker.pkg.dev/PROJECT_ID/REPOSITORY/IMAGE:TAG#g" k8s/deployment.yaml
kubectl apply -f k8s/deployment.yaml
kubectl apply -f k8s/service.yaml
kubectl get pods
kubectl get service valkyrie-dev
```
Run from `~/valkyrie-app`. The `sed` line is 97 characters with placeholders, and a real lab project ID (like the lab's own sample `qwiklabs-gcp-03-738a984de075`) pushes it past the 108-character limit. On the slide, split it into `IMG=REGION-docker.pkg.dev/PROJECT_ID/REPOSITORY/IMAGE:TAG` and `sed -i "s#IMAGE_HERE#${IMG}#g" k8s/deployment.yaml`, the same `IMG` style as module 04 #37, and keep `IMG` unchanged everywhere. Alternative: `kubectl apply -f k8s/` (directory form, G19). Lab wording uses create: `kubectl create -f k8s/deployment.yaml` is also documented.
- Hints: (1) The cluster only sees images in the registry, never the ones in Cloud Shell (G17). (2) `deployment.yaml` has a placeholder in two containers, and both must point to your Artifact Registry path. (3) Replace with `sed ... g`, apply both files, and wait for EXTERNAL-IP on the `valkyrie-dev` Service.
- Common mistakes: get-credentials without location or with the wrong zone (`$ZONE` is lost if Cloud Shell restarted: `gcloud container clusters list` shows it, G18). Replacing only the first `IMAGE_HERE` (`sed` without `g`, or a hand edit of one line, G5, G21). Leaving the placeholder, which gives InvalidImageName (G15, G16). A local image name, which gives ImagePullBackOff and not-found (G14, G15). Running `kubectl create` twice (the second fails because the objects exist: use apply). Opening the IP while it still says `<pending>` (chapter 2 `c02-lab-expose`), or before both readiness probes pass (G11). Changing labels in one file only, so the Service finds no Pods (G12).

### Detective slide for chapter 4 (optional, `detective_sintomas`, Pasada 2)

Symptom: `kubectl get pods` shows the `valkyrie-dev` Pod not running. Pista 1: `kubectl describe pod POD_NAME` shows InvalidImageName or `repository IMAGE_ADDRESS not found` (G15 doc text). Pista 2: `grep image: k8s/deployment.yaml` shows `image: IMAGE_HERE` twice (G5, lab file). Cause: placeholder not replaced, or a path not in the registry. Fix: the `sed` line, then `kubectl apply -f k8s/deployment.yaml`.

## B4. Errata for GSP318

| # | Course says | Current fact | URL |
|---|---|---|---|
| E1 | Checkpoint "Push the Docker image in the Google Container Repository" | No product has that name. The task pushes to Artifact Registry. Container Registry was shut down on March 18, 2025 (verified 2026-12-09) | https://docs.cloud.google.com/artifact-registry/docs/docker/troubleshoot |
| E2 | Task 2 "Add `&` to the end of the command to cause the container to run in the background." | `&` runs the docker client as a shell job. Docker's way is `-d`: "starts a container as a background process that doesn't occupy your terminal window." | https://docs.docker.com/reference/cli/docker/container/run/ , https://www.gnu.org/software/bash/manual/html_node/Lists.html |
| E3 | Task 4 "Get the Kubernetes credentials using  zone" | Pass the zone with `--location`: "Prefer using this flag over the --region or --zone flags." | https://docs.cloud.google.com/sdk/gcloud/reference/container/clusters/get-credentials |
| E4 | `FROM golang:1.10` | Released 2018-02-16, long out of support. Keep it in the lab (GOPATH project with no go.mod, and the checker). In your own projects use a supported Go with go.mod and a multi-stage build (module 04 #62) | https://go.dev/doc/devel/release , https://go.dev/ref/mod |
| E5 | Task 1 "This will install the script you will use to help check your progress." | The script also turns on `set -x`, exports `ZONE`, sets `compute/zone`, clones a repository, creates the zonal Standard cluster `valkyrie-dev` and gets its credentials (G1) | lab file `gs://spls/gsp318/script.sh` |
| E6 | Task 4 "check and replace some placeholder values" | The placeholder is `IMAGE_HERE`, in two containers. Both must change | lab file `k8s/deployment.yaml` |
| E7 | Task 4 "Create the deployments from the deployment.yaml and service.yaml files" | One Deployment and one Service. Declarative `kubectl apply -f` is the current advice, `kubectl create -f` also works once | https://kubernetes.io/docs/concepts/overview/working-with-objects/object-management/ |
| E8 | Task 4 "Kubernetes Engine > Gateways, Services & Ingress" | The GKE console doc calls the page "Services". `kubectl get service valkyrie-dev` gives EXTERNAL-IP from the terminal | https://docs.cloud.google.com/kubernetes-engine/docs/concepts/dashboards |
| E9 | "Your know that Kurt" and "Before you create the deployments, Make sure" | Typos: "You know", lowercase "make" | lab text |
| E10 | Blank values: "a Docker image called  with the tag .", "a repository named  in Artifact Registry", "the  region", "using  zone" | Lab instance values, not in the extraction. Slides use IMAGE, TAG, REPOSITORY, REGION, ZONE | lab text |
| E11 | Re-tag link `cloud.google.com/artifact-registry/docs/docker/pushing-and-pulling#tag` | Redirects to docs.cloud.google.com | https://docs.cloud.google.com/artifact-registry/docs/docker/pushing-and-pulling |
| E12 | Script creates the cluster with `gcloud container clusters create` and a `compute/zone` default, no `--location` | Lab infrastructure, not a learner step. Note only. Current docs pass `--location` | https://docs.cloud.google.com/sdk/gcloud/reference/container/clusters/create |
| E13 | `deployment.yaml` sets limits but no requests | Not an error: requests copy the limits (G13). Note only, ties to chapter 2 `c02-default-requests` | https://kubernetes.io/docs/concepts/configuration/manage-resources-containers/ |

## B5. Bank questions

None (owner decision). Own question ideas that combine chapters 1 to 3:

1. m07-c4-q1 Placeholder. Stem idea: "After applying a teammate's manifest, the Pods show InvalidImageName. The container spec has `image: IMAGE_HERE`. What should you do?" Correct: set every container's image to the full Artifact Registry path `LOCATION-docker.pkg.dev/PROJECT/REPOSITORY/IMAGE:TAG` and apply again (G5, G15, G16, D31). Wrong: grant Writer to the node service account (nodes pull with Reader, and the name is invalid anyway). Change the Service to NodePort (Services do not pull images). Recreate the cluster (the manifest is the problem).
2. m07-c4-q2 Command versus ENTRYPOINT. Stem idea: "The Dockerfile ends with `ENTRYPOINT ["app","-single=true","-port=8080"]`. The Deployment's container sets `command: ["app","-frontend=true","-port=80"]`. What runs in the Pod?" Correct: only the Deployment's command, it replaces the image's ENTRYPOINT (G9). Wrong: the ENTRYPOINT always wins (`command` overrides it). Both run one after another (one main process). The command is appended as arguments (that is what `args` does with CMD).
3. m07-c4-q3 Two containers, one address. Stem idea: "In one Pod, the frontend container calls the backend at `http://127.0.0.1:8080` and it works. Why?" Correct: containers in a Pod share the network namespace and reach each other on localhost (G10). Wrong: the Service gives 127.0.0.1 to its Pods (a Service has its own address). `docker run -p` published 8080 on the node (no docker run in GKE). kube-proxy redirects localhost (it handles Service traffic).
4. m07-c4-q4 No traffic. Stem idea: "`kubectl get service` shows an EXTERNAL-IP, but the page does not load. `kubectl get pods` shows `1/2` READY for the only Pod. What is the most likely cause?" Correct: a container's readiness probe is failing, so the Pod is not among the Service's endpoints (G11). Read `kubectl describe pod` and `kubectl logs POD -c frontend` (G20). Wrong: the client IP is missing from authorized networks (that guards the control plane, chapter 2). The LoadBalancer is still `<pending>` (it already has an IP). The image is not in Artifact Registry (then the Pod would show ImagePullBackOff, not running containers).
- Letter runs: spread the correct letters (for example C, A, D, B).

## B6. Overlap with earlier decks (recall, do not repeat)

- Chapter 1 of this module (cite by id once written): Dockerfile and context (`c01-lab-dockerfile`), `-p` and `-d` (`c01-run-two-versions`, `c01-foreground-detached`), port conflict (`c01-det-port-taken`), the Artifact Registry path and push (`c01-ar-path`, `c01-lab-tag-push`).
- Chapter 2: `c02-lab-credentials` (get-credentials, auth plugin), `c02-lab-expose` (LoadBalancer, `<pending>` then IP), `c02-imperative-declarative` (create versus apply), `c02-kube-contexts` (contexts), `c02-default-requests` (requests).
- Chapter 3 (not written): labels and selectors (`selector_etiquetas`), YAML manifests of Deployment and Service, probes if chapter 3 defines them. The `valkyrie-dev` Service selector (three labels) is a good recall example.
- `04-containers` #62 multi-stage (for E4), #64 PID 1 and SIGTERM. `01-foundations` [#471] Artifact Registry.

## B7. Proposed analogies and term ownership

- The challenge lab as a whole: the cup final without the coach's script. You know the plays, and the DT only shouts hints from the touchline, first general, then concrete, then the exact play. These are the three hint levels of `reto_pistas`.
- `IMAGE_HERE`: a team sheet with "NOMBRE AQUÍ" still printed in two rows. The referee lets nobody play until both rows have a real name.
- Two containers in one Pod sharing localhost: two players in the same jersey sharing the same radio channel, they talk without going through the stadium speakers (the Service).
- Readiness probe: the referee's equipment check before a substitute enters. Until it passes, the substitute is not on the pitch (not in the endpoints).
Not reused: helmsman, thermostat, squad versus minutes, match day checklist (chapter 2 uses it for GSP100), stadium gates, key ring, vestuario, and the chapter 1 VAR, phone exchange and kit bag.

Chapter 4 owns the definitions of: marcador de posición (placeholder, `IMAGE_HERE`), `source` (cargar un script en la terminal actual), InvalidImageName, ImagePullBackOff, ErrImagePull, `sed -i`, Web Preview. If chapter 1's S5 shows a Pod error first, it only names it.
It recalls: everything from chapters 1 to 3, and readiness probe from chapter 3 or 5, whichever defines it first (coordinator decides).

## B8. Candidate images

- No diagram needed for the challenge. Draw the Pod with two containers and the Service with native shapes (`visual.cluster` from `scripts/renderer_extensions.py`): one Pod box, `frontend:80` and `backend:8080`, an arrow 127.0.0.1, and the Service on 80.
- Optional, for the "final sin libreto" analogy: none chosen. Do not use generic stock photos (REGLA 9).

## B9. UNVERIFIED (part B)

- What the GSP318 checker verifies exactly (Dockerfile text, image name and tag, repository location, Deployment image path).
- Whether the lab pre-creates `valkyrie-dev` or the sourced script creates it in the learner's shell (G1 shows the script runs the create, but if the cluster exists that step fails and the script goes on).
- That `IMAGE_HERE` produces InvalidImageName (inferred from D5 and G15, not tested).
- The exact text of `kubectl create` on an existing object (AlreadyExists).
- The current console label "Gateways, Services & Ingress".
- The default port of the Cloud Shell Web Preview menu (the doc gives the range and an 8080 example only).
- The instance values: image name, tag, repository, region, zone.

## B10. Proposed block plan for chapter 4

Slide ids use the prefix `c04-`. No bank questions. Each task is one `reto_pistas` (which expands into two slides) after a short warm-up.

Block 1. El reto y sus reglas (Pasada 1)
- `c04-lab-map` (hoja_de_ruta): 4 tasks, 3 checkpoints (25, 25, 50), Task 2 without checkpoint, placeholders the lab gives you (E10). The final analogy in notes.
- `c04-script` (terminal_paso or concepto_visual): what `source <(gcloud storage cat ...)` does: ZONE, `set -x`, cluster, credentials (G1, G2, E5).
- `c04-pred-source` (prediccion): you run the script with `bash` instead of `source`. Is `$ZONE` set in your terminal? G2.

Block 2. Tarea 1, imagen y Dockerfile (Pasada 1)
- `c04-reto-1` (reto_pistas): B3 Task 1. Notes: E4 (golang:1.10 and why).
- `c04-golang-old` (concepto_visual, short, "más allá"): GOPATH versus modules, Go support policy (G7, G8), link to module 04 #62.

Block 3. Tarea 2, probar el contenedor (Pasada 1)
- `c04-pred-port` (prediccion): which `-p` reaches the app? 8080:80, 8080:8080 or 80:8080 (G4).
- `c04-reto-2` (reto_pistas): B3 Task 2. Notes: E2 (`&` versus `-d`).

Block 4. Tarea 3, publicar (Pasada 1)
- `c04-reto-3` (reto_pistas): B3 Task 3. Notes: E1, E11.
- `pausa`.

Block 5. Tarea 4, desplegar y exponer (Pasada 1, detective Pasada 2)
- `c04-manifest-tour` (codigo_paso): `deployment.yaml` focus on the two `IMAGE_HERE` lines, the two `command` lines, the readiness probes, then `service.yaml` selector and ports (G5, G6, G9 to G12). Recall chapter 3 selectors.
- `c04-pod-two-containers` (concepto_visual, native shapes): frontend to backend over localhost, Service on 80 (G10, G12).
- `c04-reto-4` (reto_pistas): B3 Task 4. Notes: E3, E6, E7, E8.
- `c04-det-image` (detective_sintomas, Pasada 2): the B3 detective slide (G15, G16).

Block 6. Repaso y quiz
- `c04-errata-names` (tarjetas): the five renamed or old items of this lab (E1 to E4, E8).
- `repaso`, one prediction, quiz with m07-c4-q1 to q4 (B5), each with `descartes`.

---

Report
- Output: C:\Users\valde\AppData\Local\Temp\claude\s\347217277414\scratchpad\m07-research-ch1-ch4.md
- Facts: 40 numbered in part A (D1 to D40, plus 5 symptom rows) and 23 in part B (G1 to G23), with 12 errata rows for GSP055 and 13 for GSP318.
- Bank questions: none apply to chapters 1 and 4 (owner decision), so nothing differs from the bank or needs discarding. Nine own question ideas are proposed: 5 for chapter 1 and 4 for chapter 4.
