# Module 09: verified facts (Develop and Secure APIs with Apigee X)

Research for the writer brief of the single deck `09-apis` (course_templates/714, six labs, the last course of the Professional Cloud Developer path). Facts only, no deck content. Checked on 2026-12-14 against the live official pages (downloaded and read as text, not summarized). Every quote has at most 25 words. Anything not confirmed in an official page is in the UNVERIFIED list.

- Course source: `google_skills_pde_extractor/certifications/pcd_path_82/ai_library/by_path/path_82/09_develop-and-secure-apis-with-apigee-x/`. Labs GSP294 (manual updated Sep 29, 2026), GSP842 (Nov 6, 2026), GSP843 (Oct 27, 2026), GSP844 (Oct 27, 2026), GSP845 (Nov 6, 2026) and the challenge GSP363 (manual Dec 4, 2026, tested Aug 12, 2026).
- Fact id prefixes: O origins, CS customer cases, A calling APIs (ch1), F API product family, B Apigee building blocks, M mediation, caching and Google auth (ch2), U publishing (ch3), S security (ch4), G Google Cloud services from Apigee (ch5), X exam topics beyond the labs, E errata.
- URL moves found today: most `cloud.google.com/apigee/docs/...` links in the labs 301 to `docs.cloud.google.com/apigee/docs/...`. `apigee/docs/api-platform/reference/organization-types` returns 404 (eval org facts come from `get-started/compare-paid-eval`). API hub docs live under `apigee/docs/apihub/`. The hybrid "latest" page resolves to `hybrid/v1.17`. `endpoints/docs/overview` resolves to `endpoints/docs/openapi/about-cloud-endpoints`. `translate/docs/editions` resolves to `translate/docs/overview`.
- Name changes found today: docs pages say "Apigee" and "Apigee hybrid", the release notes still label entries "Apigee X" (F2). Trace is now Debug, Debug v1 was turned down on January 20, 2026 (B16). The Apigee Classic UI shutdown completed on November 2, 2025 (O5). Cloud Functions is Cloud Run functions (recall 03). reCAPTCHA is now part of Google Cloud Fraud Defense (X9). Geocoding API v4 is GA (E16). `TimeoutInSec` is deprecated (E18).
- Running case FeriaVecinal: no collision. The running cases in `content/*/deck.json` are Bookshelf (01), Comanda (02), Boletería (03), FotoLab (04), RutaExpress (05, deliveries), MenteClara (06) and LigaBarrio (07). No file contains "feria". RutaExpress is a delivery company, so name the partner delivery apps of FeriaVecinal differently.

## 1. Origin facts

Already covered elsewhere, recall only:
- Cloud Functions origin: 03-functions #8 `c01-gcf-origin`.
- Pub/Sub origin: 02-orchestration #83 `c02-pubsub-origin`.
- Ingress origin: 07-kubernetes #424 `c05-ingress-origin`. Istio: 07-kubernetes #448 `c05-mesh-why`.

New in this module (first time in the guide): Apigee, Apigee hybrid, API hub, API Gateway, Cloud Endpoints.

O1. Apigee started as another company in 2004. Apigee's own S-1 filing (March 20, 2015): "incorporated in the State of Delaware as Nexgen Machines, Inc. on June 3, 2004", renamed Sonoa Systems on November 15, 2004, and "changed our name to Apigee Corporation on September 21, 2010." https://www.sec.gov/Archives/edgar/data/1324772/000119312515099211/d804501ds1.htm

O2. Google announced the acquisition on September 8, 2016 (Diane Greene, CEO Google Cloud): "Google has entered into a definitive agreement to acquire Apigee, a provider of application programming interface (API) management." Customers named: "Walgreens, AT&T, Bechtel, Burberry, First Data and Live Nation." Walgreens used Apigee for partner APIs such as the "Photo Prints API" and the "Prescription API". https://cloud.google.com/blog/products/gcp/google-to-acquire-apigee

O3. The deal closed on November 10, 2016 (Chet Kapoor): "Google has completed the previously announced acquisition of Apigee." He thanks "the over 300 customers". https://cloud.google.com/blog/products/api-management/apigee-is-now-part-of-google

O4. Apigee X launched on February 4, 2021 (Amit Zavery): "we're announcing Apigee X. A major release of our API management platform". Same post: "as Apigee turns 10 this month" and "deploy their APIs across 24 Google Cloud regions and enhance caching at more than 100 locations." It integrated "Cloud Armor web application firewall" and Cloud IAM. https://cloud.google.com/blog/products/api-management/apigee-x-google-clouds-more-powerful-api-management-platform

O5. Recent product timeline from the release notes. November 2, 2025: "The Apigee Classic UI shutdown is complete." and "All Apigee functionality is now available in the Apigee UI in the Google Cloud console." January 20, 2026: "Debug v1 has been turned down". The latest note today is December 11, 2026. https://docs.cloud.google.com/apigee/docs/release-notes

O6. Apigee hybrid today: supported versions v1.14 to v1.17 (latest), v1.13 and older unsupported. https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/what-is-hybrid

Customer cases (Google Cloud pages, figures are self-reported by the customer):

CS1. AccuWeather (Google Cloud blog, March 21, 2019, Chris Patti, CTO). "We built the AccuWeather API Developer Portal" on Apigee. Since "launching the AccuWeather API Developer Portal in May 2017", developers signed up "grow to more than 60,000." Analytics helped them shape API products. Fits chapter 3 (portal, products). https://cloud.google.com/blog/topics/customers/its-raining-apis-how-accuweather-shares-data-with-developers-using-apigee

CS2. Traveloka (Google Cloud blog, October 7, 2019, Felix Perdana). Per-partner rate limits: "if partner A has a throughput of 100 calls per second, but partner B needs 500". Portal speed: "It used to take up to three months to deploy a new API for a partner." and "Now that we have the Apigee developer portal, it just takes a few days." Fits chapters 3 and 4 (quota per app, SpikeArrest). https://cloud.google.com/blog/products/api-management/how-traveloka-brings-partners-in-for-a-smooth-landing-with-apis

CS3. Orange España (Google Cloud customer page). "Currently 50 different partners consume about 100 APIs through the developer portal." The portal is "a point of entry for partners to access services and APIs." Fits chapter 3. https://cloud.google.com/customers/orange-espana

## 2. Core concepts at beginner level

### 2a. Calling APIs and Google APIs (chapter 1, GSP294)

A1. Google designs its APIs around resources. "Resource-oriented design is a pattern for specifying RPC APIs", built from "resources (nouns)" and "A small number of standard methods (verbs)". The standard methods are Get, List, Create, Update and Delete (AIP-130 table). https://google.aip.dev/121, https://google.aip.dev/130

A2. Two kinds of Google Cloud API keys. "Both keys let you associate a request with a project for billing and quota purposes." But "A standard API key doesn't authenticate a principal." An authorization key is bound to a service account, and the page warns: "don't use authorization keys in production." https://docs.cloud.google.com/docs/authentication/api-keys

A3. Key restrictions. "Unrestricted API keys are insecure." Today "In the Google Cloud console and the gcloud CLI, you must add at least one API restriction to create an API key." https://docs.cloud.google.com/docs/authentication/api-keys

A4. Calling a Google REST API from a terminal: the Cloud Storage docs send `-H "Authorization: Bearer $(gcloud auth print-access-token)"` to `https://storage.googleapis.com/storage/v1/b?project=PROJECT_IDENTIFIER`. https://docs.cloud.google.com/storage/docs/creating-buckets

A5. Storage classes: Multi-Regional is one of the "legacy storage classes", and "Unless you already are using one of these legacy classes, you should use Standard storage instead." https://docs.cloud.google.com/storage/docs/storage-classes

A6. "Generally, using uniform bucket-level access is recommended" and it "prevents unintended data exposure from ACLs." The JSON API example creates the bucket with `uniformBucketLevelAccess` enabled. https://docs.cloud.google.com/storage/docs/uniform-bucket-level-access

A7. Google Fit, the lab's sample API: "The Google Fit APIs, including the Google Fit REST API, will be deprecated in 2026." and since May 1, 2024 "developers cannot sign up to use these APIs." https://developers.google.com/fit

A8. OAuth scopes and the access token versus ID token split are already taught (recall 01 ch4 #34 and 05 #84). The lab's OAuth 2.0 Playground still exists as a learning tool (https://developers.google.com/oauthplayground/, page linked from the lab, not re-checked today beyond the redirect).

### 2b. The API product family (chapter 1 map, chapter 7 decision)

F1. What Apigee is: "Apigee is Google Cloud's native API management platform that can be used to build, manage, and secure APIs". "Apigee supports REST, gRPC, SOAP, and GraphQL." It "provides an API proxy layer that sits between your backend services and internal or external clients." Roles named on the page: API producers, API consumers and a "developer-focused portal". https://docs.cloud.google.com/apigee/docs/api-platform/get-started/what-apigee

F2. Names. Docs pages carry the banner "This page applies to Apigee and Apigee hybrid" and a link "View Apigee Edge documentation" (Edge is the older product, separate docs). The release notes still label entries "Apigee X". Teach "Apigee" and say once that the course and the release notes call it Apigee X. https://docs.cloud.google.com/apigee/docs/api-platform/get-started/what-apigee, https://docs.cloud.google.com/apigee/docs/release-notes

F3. Google's own comparison table on the product page:
- Apigee: "Fully managed comprehensive solution", best for "Managing high value/volume of APIs with enterprise-grade security and dev engagement".
- Apigee hybrid: best for "Maintaining and processing API traffic within your own kubernetes cluster".
- Cloud Endpoints: "Customer managed service to run co-located gateway or private networking", best for "Managing gRPC services with locally hosted gateway for private networking".
- API Gateway: "Fully managed service to package serverless functions as REST APIs", best for "Building proof-of-concepts or entry-level API use cases".
https://cloud.google.com/apigee

F4. Apigee hybrid: "The hybrid model includes a management plane hosted by Apigee in the Cloud and a runtime plane that you install" on your own Kubernetes cluster. "All API traffic passes through and is processed within the runtime plane." https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/what-is-hybrid

F5. API hub is a catalog, not a gateway: "Apigee API hub lets you consolidate and organize information about all of the APIs of interest to your organization." It lets you "import and register APIs, search APIs, track dependencies, perform linting on API specifications". https://docs.cloud.google.com/apigee/docs/apihub/what-is-api-hub

F6. Cloud Endpoints: "Endpoints is a distributed API management system." It runs a proxy next to your code, ESP or ESPv2. "ESP is maintained for preexisting users. New users are encouraged to follow the tutorials for ESPv2." For Cloud Run functions, ESPv2 is deployed as its own Cloud Run service, and each function is listed with `x-google-backend` (OpenAPI 2.0) or `x-google-api-management` (OpenAPI 3.x). Endpoints quotas are marked Beta. https://docs.cloud.google.com/endpoints/docs/openapi/about-cloud-endpoints, https://docs.cloud.google.com/endpoints/docs/openapi/set-up-cloud-functions-espv2, https://docs.cloud.google.com/endpoints/docs/openapi/quotas-overview

F7. Endpoints versioning (Q107): "Endpoints can run more than one major version of an API concurrently." Breaking change: copy the OpenAPI file, raise `info.version` to 2.0 and `basePath` to `/v2`, deploy both. The lifecycle page also recommends "Implement all major API versions in a single backend." https://docs.cloud.google.com/endpoints/docs/openapi/versioning-an-api, https://docs.cloud.google.com/endpoints/docs/openapi/lifecycle-management

F8. API Gateway: "API Gateway enables you to provide secure access to your services through a well-defined REST API". Backends named: Cloud Run functions, Cloud Run and App Engine standard environment. Its API key "identifies a Google Cloud project for quota, billing, and monitoring purposes", so it does not identify a person (Q336). https://docs.cloud.google.com/api-gateway/docs/about-api-gateway, https://docs.cloud.google.com/api-gateway/docs/authentication-method

### 2c. Apigee building blocks (chapter 2, GSP842)

B1. "Every Apigee organization belongs to exactly one Google Cloud project, and a project can contain at most one organization." https://docs.cloud.google.com/apigee/docs/api-platform/fundamentals/organization-structure

B2. The labs use an evaluation org. "Free trial (evaluation) organizations are limited to a 60-day lifespan, after which the organization is deleted." and "Evaluation organizations can't be converted to paid organizations." https://docs.cloud.google.com/apigee/docs/api-platform/get-started/compare-paid-eval

B3. Environments and environment groups (Q281). "You define hostnames on your environment groups (not on individual environments)". "An environment must be a member of at least one environment group before you can access proxies deployed within it." "Hostnames assigned to a group must be unique to that group". Hostnames "do not route to a specific environment", so to serve one environment from one hostname "create another environment group that contains only the environment". https://docs.cloud.google.com/apigee/docs/api-platform/fundamentals/environments-overview

B4. Network path. Two provisioning options, with and without VPC peering. "To route traffic from client apps on the internet to Apigee, we use an external Application Load Balancer (XLB)". Each instance "exposes an HTTPS endpoint via self-signed certificate" (why the labs use `curl -k` from a VM). https://docs.cloud.google.com/apigee/docs/api-platform/architecture/overview, https://docs.cloud.google.com/apigee/docs/api-platform/get-started/compare-apigee-products

B5. API proxy: "API proxies that act as managed 'facades' for backend services". ProxyEndpoint "Defines the way client apps consume your APIs". TargetEndpoint "Defines the way the API proxy interacts with your backend services." https://docs.cloud.google.com/apigee/docs/api-platform/fundamentals/understanding-apis-and-api-proxies

B6. Revision versus version: "Don't confuse the version of an API ... with the revision of an API proxy". Same page: proxies are Standard or Extensible, and "Standard proxies ... cannot be included in API products." https://docs.cloud.google.com/apigee/docs/api-platform/fundamentals/understanding-apis-and-api-proxies

B7. Flow order. ProxyEndpoint: PreFlow, conditional flows, PostFlow, PostClientFlow. TargetEndpoint: PreFlow, conditional flows, PostFlow. "Only one conditional flow is executed per segment". Security goes first: "you put security and quota policies in the PreFlow segment". https://docs.cloud.google.com/apigee/docs/api-platform/fundamentals/what-are-flows

B8. PostClientFlow runs "after a response is sent to the client" and accepts only FlowCallout, MessageLogging and ServiceCallout. "A PostClientFlow is good for final logging." https://docs.cloud.google.com/apigee/docs/api-platform/fundamentals/what-are-flows

B9. Routing. The RouteRule "determines the target of the API proxy", is evaluated after the ProxyEndpoint request flows, and "The first RouteRule to match gets executed." A RouteRule with no TargetEndpoint is a null route (the lab's `noTarget`, used by the token endpoint and services-v1). https://docs.cloud.google.com/apigee/docs/api-platform/fundamentals/understanding-routes

B10. Policies come in two types. Standard: CORS, PublishMessage, RaiseFault, ReadPropertySet, OASValidation, HTTPModifier, AccessControl, HMAC, DecodeJWT, VerifyJWT, VerifyIAM, SpikeArrest, AssertCondition, ExternalCallout. Extensible: FlowCallout, JavaScript, MessageLogging, ServiceCallout, AssignMessage, ExtractVariables, KeyValueMapOperations, OAuthv2, VerifyAPIKey, GenerateJWT, the cache policies, Quota, ResetQuota. "Extensible policies can be used with intermediate and comprehensive environment types only." When both fit, "use the standard policy." https://docs.cloud.google.com/apigee/docs/api-platform/reference/policies/reference-overview-policy

B11. Shared flows: "Although it's like a proxy, a shared flow has no endpoint." It is called with a FlowCallout policy or attached with a flow hook, from the same organization. https://docs.cloud.google.com/apigee/docs/api-platform/fundamentals/shared-flows

B12. Conditions. The docs example `(proxy.pathsuffix MatchesPath "/statuses") and (request.verb = "GET")`. Operators include `LesserThan` (`<`), `MatchesPath`, `JavaRegex`. https://docs.cloud.google.com/apigee/docs/api-platform/reference/conditions-reference

B13. Message templates (used in GSP363): "The firstnonnull() function returns the value of the left-most, non-null argument." and `jsonPath(json-path,json-var,want-array)` reads a value from a JSON variable. https://docs.cloud.google.com/apigee/docs/api-platform/reference/message-template-intro

B14. TargetServer (Q317, beyond the labs): "Target servers decouple concrete endpoint URLs from target endpoint configurations." The load balancer supports "RoundRobin, Weighted, and LeastConnections", round robin is the default. https://docs.cloud.google.com/apigee/docs/api-platform/deploy/load-balancing-across-backend-servers

B15. `system.region.name` (Q317): "The name of the data center region where the proxy is running." Multi-region Apigee helps because "Additional regions can lower the overall transaction latency for clients". https://docs.cloud.google.com/apigee/docs/api-platform/reference/variables-reference, https://docs.cloud.google.com/apigee/docs/api-platform/system-administration/multi-region

B16. Debug: "Debug is a tool for troubleshooting and monitoring API proxies". "In previous versions of Apigee, the Debug tool was referred to as the Trace tool." Debug v1 was turned down on January 20, 2026, "Please use Debug v2 (now referred to as Debug)". https://docs.cloud.google.com/apigee/docs/api-platform/debug/trace-overview, https://docs.cloud.google.com/apigee/docs/release-notes

### 2d. Mediation, caching and Google authentication (chapter 2, GSP842)

M1. Calling Google from a proxy: "Apigee supports using Google OAuth tokens or OpenID Connect tokens to authenticate with Google services". The `<Authentication>` element goes in AssignMessage, ServiceCallout, ExternalCallout and TargetEndpoint. `GoogleIDToken` with an `<Audience>` calls Cloud Run, `GoogleAccessToken` with `<Scopes>` calls Google APIs. https://docs.cloud.google.com/apigee/docs/api-platform/security/google-auth/overview, https://docs.cloud.google.com/apigee/docs/api-platform/reference/api-proxy-configuration-reference

M2. The proxy needs a service account chosen at deploy time. Steps on the page: create it in the same project, give the deployer `iam.serviceAccounts.actAs`, and "grant the Apigee service account the iam.serviceAccountTokenCreator role on the proxy service account". The service agent is `service-PROJECT_NUMBER@gcp-sa-apigee.iam.gserviceaccount.com`. https://docs.cloud.google.com/apigee/docs/api-platform/security/google-auth/overview

M3. With `useTargetUrl="true"`, the GoogleIDToken audience is set automatically from the target URL. https://docs.cloud.google.com/apigee/docs/api-platform/reference/api-proxy-configuration-reference

M4. ServiceCallout calls another service from inside a flow, with `<Request variable="...">`, `<Response>` and `<HTTPTargetConnection>`. The docs sample stores the reply in `GeocodingResponse`, the same idea as the lab. https://docs.cloud.google.com/apigee/docs/api-platform/reference/policies/service-callout-policy

M5. ExtractVariables pulls values from `<URIPath>`, `<QueryParam>`, headers or `<JSONPayload>` into variables. https://docs.cloud.google.com/apigee/docs/api-platform/reference/policies/extract-variables-policy

M6. AssignMessage builds or changes messages and sets variables. "The AssignMessage policy executes actions in the order in which they appear in the policy configuration." `<AssignVariable>` takes `Name`, `PropertySetRef`, `Ref`, `ResourceURL`, `Template` or `Value`. `<AssignTo createNew="true">` makes a new message. Extensible policy. https://docs.cloud.google.com/apigee/docs/api-platform/reference/policies/assign-message-policy

M7. JavaScript policy: "Apigee supports JavaScript running on the Rhino JavaScript engine 1.7.13." Code uses `context.getVariable` and `context.setVariable`. Apigee does not recommend it for logging, MessageLogging in the PostClientFlow is better. https://docs.cloud.google.com/apigee/docs/api-platform/reference/policies/javascript-policy

M8. Caching. "A shared cache is included by default." To use it, "omit the <CacheResource> element". After a lookup, `lookupcache.{policy-name}.cachehit` says if it hit. L1 is in memory for one second, then entries are persisted for the whole environment. "List and delete are the only cache API operations available." `TimeoutInSeconds` "replaces the now-deprecated TimeoutInSec element." https://docs.cloud.google.com/apigee/docs/api-platform/reference/policies/lookup-cache-policy, https://docs.cloud.google.com/apigee/docs/api-platform/reference/policies/populate-cache-policy, https://docs.cloud.google.com/apigee/docs/api-platform/cache/cache-internals

M9. Property sets "store non-expiring data that shouldn't be hard-coded in your API proxy logic". Read them as `propertyset.[property_set_name].[property_name]`. Scope is a proxy revision or an environment. https://docs.cloud.google.com/apigee/docs/api-platform/cache/property-sets

M10. KVMs for secrets: "KVMs are always encrypted." A KVM is "a custom collection of encrypted key/value String pairs". Use the `private.` prefix "to hide the KVM information in a debug" session. https://docs.cloud.google.com/apigee/docs/api-platform/get-started/compare-apigee-products, https://docs.cloud.google.com/apigee/docs/api-platform/cache/key-value-maps

M11. The lab backend on Cloud Run (recall 05): "Cloud Run assigns a hash-based non-deterministic URL to all services" and also a deterministic URL `https://[TAG---]SERVICE_NAME-PROJECT_NUMBER.REGION.run.app`, which "is given priority when displayed". Max instances are set "for your Cloud Run service", there is no cluster. https://docs.cloud.google.com/run/docs/triggering/https-request, https://docs.cloud.google.com/run/docs/configuring/max-instances

M12. Firestore today: "You can create multiple Firestore databases per project." The unnamed one is `(default)`. https://docs.cloud.google.com/firestore/native/docs/manage-databases

M13. Geocoding API: "Version 4 of the Geocoding API is generally available." v3 users "should migrate to the v4 Reverse geocode a location method". The lab still calls v3 (`maps.googleapis.com/maps/api/geocode/json`). https://developers.google.com/maps/documentation/geocoding/guides-v3/overview, https://developers.google.com/maps/documentation/geocoding/geocoding-v4-migrate

### 2e. Publishing APIs (chapter 3, GSP843)

U1. API products: "an API product bundles together one or more operations." "API products are the central mechanism for access control to your APIs." "API keys are provisioned, not for APIs themselves, but for API products." Tier example: "Premium: Unlimited requests per day", Basic up to 1000, Free up to 100. Apigee recommends a one-to-one mapping between OpenAPI spec, proxy and product. https://docs.cloud.google.com/apigee/docs/api-platform/publish/what-api-product

U2. Resource paths in an operation: "/" covers "the base path and all subpaths of the base path". "/**" covers "all subpaths of the base path ... (but not the base path)". "/*" covers only one level down. https://docs.cloud.google.com/apigee/docs/api-platform/publish/create-api-products

U3. A product quota alone does nothing: "Entering a quota value does not automatically enforce restrictions" and "You must also add the Quota policy". https://docs.cloud.google.com/apigee/docs/api-platform/publish/create-api-products

U4. Developers and apps: "When registering an app, the app developer selects which API products to use and Apigee provides a single API key". You can revoke an app's key at any time. https://docs.cloud.google.com/apigee/docs/api-platform/publish/creating-apps-surface-your-api

U5. What the key proves: "An API key (known in Apigee as a consumer key)" identifies the client app. Keys "work better as unique app identifiers, rather than security tokens." https://docs.cloud.google.com/apigee/docs/api-platform/security/api-keys

U6. VerifyAPIKey "ensures that API keys are valid, have not been revoked, and are approved to consume the specific resources associated with your API products." "In OAuth, API keys are referred to as "client id"." Errors such as `oauth.v2.InvalidApiKey` return 401. https://docs.cloud.google.com/apigee/docs/api-platform/reference/policies/verify-api-key-policy

U7. Quota policy. "A quota is an allotment of requests that an API proxy will accept over a time period". It resets at the end of the interval or with ResetQuota. "Quotas apply to individual API proxies and are not distributed among API proxies." Types: calendar, rollingwindow, flexi. Over the limit, Apigee "returns an HTTP status code 429 Too Many Requests." https://docs.cloud.google.com/apigee/docs/api-platform/reference/policies/quota-policy

U8. Quota counters (Q375). Distributed false: "you might exceed your quota". Synchronous true: "Set to true if it is essential that you not allow any API calls over the quota." Synchronous false: "some API calls exceeding the quota will go through", but "you will not face the potential performance impacts". The asynchronous update interval defaults to 10 seconds. https://docs.cloud.google.com/apigee/docs/api-platform/reference/policies/quota-policy

U9. `<UseQuotaConfigInAPIProduct stepName="...">` reads the product's quota through a VerifyAPIKey or OAuthv2 policy, `<DefaultConfig>` applies when the product has none. TimeUnit is minute, hour, day, week or month. https://docs.cloud.google.com/apigee/docs/api-platform/reference/policies/quota-policy

U10. ResetQuota: "Use the ResetQuota policy to dynamically modify the remaining number of requests allowed by the target Quota policy." https://docs.cloud.google.com/apigee/docs/api-platform/reference/policies/reset-quota-policy

U11. CORS policy (Standard). The default UI policy echoes `{request.header.origin}` and caches preflights for 3628800 seconds. Allowing "*" "effectively disables the same-origin protection". `MaxAge` of -1 disables caching. On an OPTIONS preflight, execution "transfers directly to the Proxy Response PreFlow, skipping the request flows". https://docs.cloud.google.com/apigee/docs/api-platform/reference/policies/cors-policy

U12. Developer portals: the Apigee integrated portal (hosted by Apigee), Drupal 10 modules, or a portal you build yourself. Audience management is "Preview": "To manage audiences, you must enroll in the Preview release". https://docs.cloud.google.com/apigee/docs/api-platform/publish/intro-portals, https://docs.cloud.google.com/apigee/docs/api-platform/publish/portal/portal-audience

### 2f. Securing APIs (chapter 4, GSP844)

S1. OAuthV2 (Extensible) has JWT operations `GenerateJWTAccessToken`, `VerifyJWTAccessToken` and `RefreshJWTAccessToken`. `<Algorithm>` valid values: "HS256, HS384, HS512, RS256, RS384, RS512". HS uses a shared secret, RS a key pair. "OAuth tokens are cached for three minutes (180 seconds)". The page points to the Standard VerifyIAM policy for Google identities. https://docs.cloud.google.com/apigee/docs/api-platform/reference/policies/oauthv2-policy

S2. SpikeArrest (Standard) "protects against traffic surges with the <Rate> element". "Use Quota to enforce business contracts or SLAs with developers and partners", "Use SpikeArrest to protect against sudden spikes in API traffic." https://docs.cloud.google.com/apigee/docs/api-platform/reference/policies/spike-arrest-policy

S3. SpikeArrest algorithm. `UseEffectiveCount` true counts "across message processors (MPs) in a region" with a "sliding window". False is a "token bucket". "The use of <UseEffectiveCount> with a value or false is not supported for any Apigee organizations". "Apigee organizations should set this element to true." https://docs.cloud.google.com/apigee/docs/api-platform/reference/policies/spike-arrest-policy

S4. Property sets versus secrets: the lab says "Property set values are stored in plaintext", which is right. KVMs are encrypted (M10). Even encrypted data shows in Debug unless the variable has the `private.` prefix: "Variables without the private. prefix are displayed in clear text in Trace and debug sessions". https://docs.cloud.google.com/apigee/docs/api-platform/security/data-masking

S5. Debug masks: "The mask configuration is a singleton resource that you define at the environment level." "By default, no data masking is in effect." It is updated with a PATCH to `/organizations/{org}/environments/{env}/debugmask` (the lab uses the API Explorer form for the same method). https://docs.cloud.google.com/apigee/docs/api-platform/security/data-masking

S6. Fault handling. On an error the proxy enters an error state and "it cannot return processing back to the normal flow pipeline." "only one FaultRule is executed when an API proxy goes into an error state." By default backend "response codes in the range 4xx-5xx" are failures, `success.codes` changes that. Conditions use `fault.name`, for example `(fault.name = "QuotaViolation")`. https://docs.cloud.google.com/apigee/docs/api-platform/fundamentals/fault-handling

S7. RaiseFault (Standard) returns a custom error from a flow, the lab's 400 for a bad token request and 404 catch-all. https://docs.cloud.google.com/apigee/docs/api-platform/reference/policies/raise-fault-policy

### 2g. Google Cloud services from Apigee (chapter 5, GSP845)

G1. PublishMessage (Standard) lets you "publish your API proxy flow information to a Google Cloud Pub/Sub topic". One topic per policy, `<Topic>` accepts message templates. The proxy service account needs `pubsub.topics.publish`. https://docs.cloud.google.com/apigee/docs/api-platform/reference/policies/publish-message-policy

G2. MessageLogging (Extensible) writes to Cloud Logging (or syslog). Docs sample `<LogName>projects/{organization.name}/logs/{log.id}</LogName>`. The service account needs `logging.logEntries.create`, `roles/logging.logWriter` is suggested. In the PostClientFlow it "executes after the response is sent to the requesting client". https://docs.cloud.google.com/apigee/docs/api-platform/reference/policies/message-logging-policy

G3. Natural Language sentiment: "score of the sentiment ranges between -1.0 (negative) and 1.0 (positive)". Magnitude goes from 0.0 to +inf. The REST API has `v1`, `v1beta2` and `v2` resources (`POST /v2/documents:analyzeSentiment`), the lab uses `v1`. https://docs.cloud.google.com/natural-language/docs/basics, https://docs.cloud.google.com/natural-language/docs/reference/rest

G4. Pub/Sub console: "To create a default subscription for the topic, select Add a default subscription. This option is enabled by default." This is why the lab says a topic and a subscription appear. https://docs.cloud.google.com/pubsub/docs/create-topic

G5. Translation (chapter 6): "Cloud Translation - Basic API provides quick, plug-and-play access to the standard Neural Machine Translation (NMT) model." Advanced adds a Translation LLM, glossaries and batch. The challenge uses Basic (`language/translate/v2`). https://docs.cloud.google.com/translate/docs/overview

### 2h. Exam topics beyond the labs (chapters 4, 5 and 7)

X1. Apigee API Analytics (Q294) "offers deep-dive operational monitoring for specific Apigee gateway instances". It answers "How is my API traffic trending over time?" and "Who are my top developers?" https://docs.cloud.google.com/apigee/docs/api-platform/analytics/analytics-services-overview

X2. Apigee IAM roles (Q294). Analytics Viewer (`roles/apigee.analyticsViewer`) "Views analytics data for an organization. This role can get environment stats." API Reader (`roles/apigee.apiReaderV2`) "Provides read-only access to most Apigee features". Roles can be granted on one environment: "restricts the user's permissions to a specific environment". API Admin "replaces the deprecated API Creator role." https://docs.cloud.google.com/apigee/docs/api-platform/system-administration/apigee-roles, https://docs.cloud.google.com/iam/docs/roles-permissions/apigee

X3. Cloud Armor "helps protect your Google Cloud deployments from threats such as distributed denial-of-service (DDoS) attacks and application attacks like cross-site scripting (XSS) and SQL injection (SQLi)". It "automatically provides DDoS protection for global external Application Load Balancers". Preconfigured WAF rules include `sqli-v422-stable` and cross-site scripting sets. https://docs.cloud.google.com/armor/docs/cloud-armor-overview, https://docs.cloud.google.com/armor/docs/waf-rules

X4. Cloud Armor in front of Apigee (Q347): "If there are no Cloud Armor rule violations, the external Application Load Balancer routes the request to Apigee." Then "Apigee processes the request, executes the security policies, and allows or denies the request." https://docs.cloud.google.com/architecture/best-practices-securing-applications-and-apis-using-apigee

X5. WAAP (Cloud Armor, reCAPTCHA and Apigee), same page. For website calls, reCAPTCHA scores traffic. "For any API requests, after the Cloud Armor OWASP rules and DDoS protection are evaluated, the request is then forwarded to Apigee". "Apigee determines whether the API keys or access tokens used in the request are valid" and "can send a 403 response code." https://docs.cloud.google.com/architecture/best-practices-securing-applications-and-apis-using-apigee

X6. Apigee's DoS page: "you can add Google Cloud Armor to protect your API endpoints against DoS and web attacks." The page "applies to Apigee, but not to Apigee hybrid." https://docs.cloud.google.com/apigee/docs/api-platform/system-administration/preventing-dos

X7. Memorystore for Redis (Q305) builds "application caches that provide sub-millisecond data access" and gives "low latency access and high throughput for heavily accessed data". Recall 01 ch3 #44. https://docs.cloud.google.com/memorystore/docs/redis/memorystore-for-redis-overview

X8. Exponential backoff (Q305): "a standard error handling strategy for network applications in which a client periodically retries a failed request with increasing delays". Recall 01 ch3 #14 and 06 #100. https://docs.cloud.google.com/memorystore/docs/redis/exponential-backoff

X9. reCAPTCHA naming (Q347 option C): "reCAPTCHA has become a part of Google Cloud Fraud Defense", with tiers "Enterprise, Premium, and Essentials." The exam still says "reCAPTCHA Enterprise". https://docs.cloud.google.com/recaptcha/docs/overview

X10. Security Command Center (Q336 option B) "is a cloud-based risk management solution", it finds risks, it does not authenticate API callers. https://docs.cloud.google.com/security-command-center/docs/security-command-center-overview

## 3. Current commands and manifests (exactly as the docs show them)

Every non-final line of a multi-line command ends with a backslash. Real region in examples: us-central1. Placeholders in capitals come from the docs.

K1. Create a bucket with the Cloud Storage JSON API (replaces the lab's OAuth Playground token, E7). The docs JSON has a trailing comma after the `uniformBucketLevelAccess` block (invalid JSON, doc conflict 1), so use this valid form:

```json
{
  "name": "BUCKET_NAME",
  "location": "US",
  "storageClass": "STANDARD",
  "iamConfiguration": {
    "uniformBucketLevelAccess": {
      "enabled": true
    }
  }
}
```

```bash
curl -X POST --data-binary @values.json \
  -H "Authorization: Bearer $(gcloud auth print-access-token)" \
  -H "Content-Type: application/json" \
  "https://storage.googleapis.com/storage/v1/b?project=PROJECT_IDENTIFIER"
```

K2. Upload an object (https://docs.cloud.google.com/storage/docs/uploading-objects):

```bash
curl -X POST --data-binary @OBJECT_LOCATION \
  -H "Authorization: Bearer $(gcloud auth print-access-token)" \
  -H "Content-Type: OBJECT_CONTENT_TYPE" \
  "https://storage.googleapis.com/upload/storage/v1/b/BUCKET_NAME/o?uploadType=media&name=OBJECT_NAME"
```

K3. Create a restricted API key, GA command (replaces `gcloud alpha`, E15). Docs example, one line (https://docs.cloud.google.com/sdk/gcloud/reference/services/api-keys/create):

```bash
gcloud services api-keys create --api-target=service=bar.googleapis.com --api-target=service=foo.googleapis.com
```

K4. Let the Apigee service agent mint tokens for the proxy service account (https://docs.cloud.google.com/apigee/docs/api-platform/security/google-auth/overview):

```bash
gcloud iam service-accounts add-iam-policy-binding SERVICE_ACCOUNT_EMAIL \
  --member="serviceAccount:service-PROJECT_NUMBER@gcp-sa-apigee.iam.gserviceaccount.com" \
  --role="roles/iam.serviceAccountTokenCreator"
```

K5. TargetEndpoint to Cloud Run with an ID token (docs sample, https://docs.cloud.google.com/apigee/docs/api-platform/reference/api-proxy-configuration-reference):

```xml
<TargetEndpoint name="TargetEndpoint-1">
  <HTTPTargetConnection>
    <Properties/>
    <URL>https://cloudrun-hostname.a.run.app/test</URL>
    <Authentication>
      <GoogleIDToken>
        <Audience>https://cloudrun-hostname.a.run.app/test</Audience>
      </GoogleIDToken>
    </Authentication>
  </HTTPTargetConnection>
</TargetEndpoint>
```

K6. Calling a Google API with an access token (same page, Secret Manager example). The lab's Natural Language and Translation callouts use the same shape with scopes `cloud-language` and `cloud-translation`:

```xml
<HTTPTargetConnection>
  <Authentication>
    <GoogleAccessToken>
      <Scopes>
        <Scope>https://www.googleapis.com/auth/cloud-platform</Scope>
      </Scopes>
    </GoogleAccessToken>
  </Authentication>
  <URL>https://secretmanager.googleapis.com/v1/projects/project-id/secrets/secret-id</URL>
</HTTPTargetConnection>
```

K7. Conditional route, then a default route last (https://docs.cloud.google.com/apigee/docs/api-platform/fundamentals/understanding-routes):

```xml
<RouteRule name="MyRoute">
  <Condition>request.header.routeTo = "TargetEndpoint1"</Condition>
  <TargetEndpoint>TargetEndpoint1</TargetEndpoint>
</RouteRule>
<RouteRule name="default">
  <TargetEndpoint>TargetEndpoint2</TargetEndpoint>
</RouteRule>
```

Null route: `<RouteRule name="GoNowhere"/>`.

K8. PopulateCache with the shared cache and the current expiry element (https://docs.cloud.google.com/apigee/docs/api-platform/reference/policies/populate-cache-policy). The docs sample shows `<CacheResource/>`, `<Scope>Exclusive</Scope>` and `<TimeoutInSeconds>300</TimeoutInSeconds>` inside `<ExpirySettings>`. Teach the lab's PC-StoreAddress as:

```xml
<ExpirySettings>
  <TimeoutInSeconds>3600</TimeoutInSeconds>
</ExpirySettings>
```

K9. Quota reading the product configuration (https://docs.cloud.google.com/apigee/docs/api-platform/reference/policies/quota-policy):

```xml
<UseQuotaConfigInAPIProduct stepName="POLICY_NAME">
  <DefaultConfig>
    <Allow>allow_count</Allow>
    <Interval>interval</Interval>
    <TimeUnit>[minute|hour|day|week|month]</TimeUnit>
  </DefaultConfig>
</UseQuotaConfigInAPIProduct>
```

K10. SpikeArrest as Apigee wants it today. The docs default and Example 1 still show `false` (doc conflict 2), so teach the lab's second policy, which already uses `true`:

```xml
<SpikeArrest name="SA-LimitRateByApp">
  <Rate>5pm</Rate>
  <Identifier ref="client_id" />
  <UseEffectiveCount>true</UseEffectiveCount>
</SpikeArrest>
```

K11. MessageLogging to Cloud Logging (docs sample, https://docs.cloud.google.com/apigee/docs/api-platform/reference/policies/message-logging-policy):

```xml
<CloudLogging>
  <LogName>projects/{organization.name}/logs/{log.id}</LogName>
  <Message contentType="application/json">{"{message.queryparam.key}": "{message.queryparam.value}"}</Message>
</CloudLogging>
```

K12. Update a debug mask (docs sample, https://docs.cloud.google.com/apigee/docs/api-platform/security/data-masking). Lab values in place of the XML example: `{"responseJSONPaths": ["$[*].balance"], "variables": ["propertyset.oauth.secret"]}`.

```bash
curl "https://apigee.googleapis.com/v1/organizations/myorg/environments/test/debugmask" \
  -X PATCH \
  -H "Authorization: Bearer $TOKEN" \
  -H "Content-type: application/json" \
  -d '{"requestXPaths": ["/ns1:employee/ns1:name"], "namespaces": {"ns1": "http://example.com"}}'
```

K13. Endpoints versioned OpenAPI files (Q107): two files, `openapi-v1.yaml` with `basePath: /v1` and `info.version: 1.0`, `openapi-v2.yaml` with `basePath: /v2` and `info.version: 2.0`, both deployed with `gcloud endpoints services deploy`. https://docs.cloud.google.com/endpoints/docs/openapi/versioning-an-api

## 4. Errata table

Ready to copy into `09_develop-and-secure-apis-with-apigee-x/ERRATA.md` in the extractor, with the same header as module 07:

- Title: `# Errata: Develop and Secure APIs with Apigee X (course_templates/714)`
- Line 2: `Checked on 2026-12-14 against the official Google Cloud and Apigee documentation for the gcp_pcd_fieldnotes module 09 deck.`
- Lines 3 and 4: copy from the module 07 file.

### Module overview and every lab

| # | Course says | Current fact | URL |
|---|---|---|---|
| E1 | Title and every lab say "Apigee X" | Docs pages say "This page applies to Apigee and Apigee hybrid", the product page says "Apigee". Release notes still label entries "Apigee X". Apigee Edge is the older product with separate docs | https://docs.cloud.google.com/apigee/docs/api-platform/get-started/what-apigee, https://docs.cloud.google.com/apigee/docs/release-notes |

### Lab GSP294, Explore APIs in Google Cloud

| # | Course says | Current fact | URL |
|---|---|---|---|
| E2 | Task 2 enables the "Google Fitness API" | "The Google Fit APIs, including the Google Fit REST API, will be deprecated in 2026." No new sign-ups since May 1, 2024. Use the Cloud Storage JSON API as the example | https://developers.google.com/fit |
| E3 | "API keys are secret tokens that usually come in the form of an encrypted string" | "A standard API key doesn't authenticate a principal." Apigee: keys "work better as unique app identifiers, rather than security tokens." | https://docs.cloud.google.com/docs/authentication/api-keys, https://docs.cloud.google.com/apigee/docs/api-platform/security/api-keys |
| E4 | "API keys give developers access to all of an API's functionality" | "Unrestricted API keys are insecure." The console and gcloud now require "at least one API restriction to create an API key." | https://docs.cloud.google.com/docs/authentication/api-keys |
| E5 | values.json `"storageClass": "multi_regional"` | Multi-Regional is a legacy class: "you should use Standard storage instead." Use `"STANDARD"` | https://docs.cloud.google.com/storage/docs/storage-classes |
| E6 | Sample output shows `"uniformBucketLevelAccess": {"enabled": false}` | "Generally, using uniform bucket-level access is recommended". The docs JSON example enables it | https://docs.cloud.google.com/storage/docs/uniform-bucket-level-access, https://docs.cloud.google.com/storage/docs/creating-buckets |
| E7 | Token from the OAuth 2.0 Playground with scope `devstorage.full_control`, then curl to `https://www.googleapis.com/storage/v1/b` | Docs use `-H "Authorization: Bearer $(gcloud auth print-access-token)"` and the host `storage.googleapis.com` for create and upload | https://docs.cloud.google.com/storage/docs/creating-buckets, https://docs.cloud.google.com/storage/docs/uploading-objects |
| E8 | Link to `https://curl.haxx.se/` | The address answers 301 to `https://curl.se/` | https://curl.se/ |

### Lab GSP842, Modernizing Applications with Apigee X

| # | Course says | Current fact | URL |
|---|---|---|---|
| E9 | Checkpoint "Enables the Cloud Run API and creates the App Engine app" | The lab's own script creates a Firestore in Native mode database, no App Engine app | (course text, task 1) |
| E10 | "A project can host a single Firestore database" | "You can create multiple Firestore databases per project." | https://docs.cloud.google.com/firestore/native/docs/manage-databases |
| E11 | "The script builds and deploys the simplebank-grpc service" | Every following command uses the `simplebank-rest` service | (course text, task 1) |
| E12 | "the number of instances in the Cloud Run cluster" | Cloud Run has services and instances, no cluster. Max instances are set "for your Cloud Run service" | https://docs.cloud.google.com/run/docs/configuring/max-instances |
| E13 | Service URLs like `https://simplebank-rest-zce6j3rjwq-uw.a.run.app` | Cloud Run also assigns `https://SERVICE_NAME-PROJECT_NUMBER.REGION.run.app`, "given priority when displayed" | https://docs.cloud.google.com/run/docs/triggering/https-request |
| E14 | `curl -k https://eval.example.com/...` from a test VM | Fine for the lab only: each instance "exposes an HTTPS endpoint via self-signed certificate". Clients on the internet reach Apigee through an external Application Load Balancer | https://docs.cloud.google.com/apigee/docs/api-platform/get-started/compare-apigee-products, https://docs.cloud.google.com/apigee/docs/api-platform/architecture/overview |
| E15 | `gcloud alpha services api-keys create ... --api-target=service=geocoding_backend` | GA command `gcloud services api-keys create --api-target=service=SERVICE` | https://docs.cloud.google.com/sdk/gcloud/reference/services/api-keys/create |
| E16 | ServiceCallout to Geocoding v3 `maps.googleapis.com/maps/api/geocode/json` | "Version 4 of the Geocoding API is generally available." v3 reverse geocoding users "should migrate to the v4 Reverse geocode" method. Keep v3 for the lab, say it once | https://developers.google.com/maps/documentation/geocoding/geocoding-v4-migrate |
| E17 | LookupCache and PopulateCache with `<CacheResource>AddressesCache</CacheResource>` | "A shared cache is included by default", to use it "omit the <CacheResource> element". A name that does not exist fails deployment (`InvalidCacheResourceReference`) | https://docs.cloud.google.com/apigee/docs/api-platform/reference/policies/populate-cache-policy, https://docs.cloud.google.com/apigee/docs/api-platform/reference/policies/lookup-cache-policy |
| E18 | PC-StoreAddress `<ExpirySettings><TimeoutInSec>3600</TimeoutInSec>` | `TimeoutInSeconds` "replaces the now-deprecated TimeoutInSec element." | https://docs.cloud.google.com/apigee/docs/api-platform/reference/policies/populate-cache-policy |

### Lab GSP843, Publishing APIs with Apigee X

| # | Course says | Current fact | URL |
|---|---|---|---|
| E19 | "the full access API product for your retail API" | The API in the lab is the SimpleBank API (`bank-v1`), not a retail API | (course text, task 2) |
| E20 | Default quota is "a maximum of 2 (Allow) requests per 1 (Interval) month (TimeUnit)" | The XML above it says `<TimeUnit>hour</TimeUnit>`, so 2 requests per hour | https://docs.cloud.google.com/apigee/docs/api-platform/reference/policies/quota-policy |
| E21 | `curl https://storage.googleapis.com/spls/shared/firestore-simplebank-data/dev-portal/simplebank-spec.yaml +%s) --output ~/simplebank-spec.yaml` | Broken shell line, a `?$(date ` fragment was lost. Drop ` +%s)` and keep the URL and `--output` | (course text, task 6) |
| E22 | "Enroll in beta for team and audience management features" | The docs call it Preview: "you must enroll in the Preview release of the audience management feature." | https://docs.cloud.google.com/apigee/docs/api-platform/publish/portal/portal-audience |

### Lab GSP844, Securing APIs with Apigee X

| # | Course says | Current fact | URL |
|---|---|---|---|
| E23 | "/** indicates that any request matching the base path will be allowed" | "/**" covers "all subpaths of the base path ... (but not the base path)". "/" covers the base path and all subpaths | https://docs.cloud.google.com/apigee/docs/api-platform/publish/create-api-products |
| E24 | Task 6 adds a SpikeArrest policy "that will use the API product quota configuration" | SpikeArrest uses its own `<Rate>`. Product quotas are read by the Quota policy with `UseQuotaConfigInAPIProduct`. "Use Quota to enforce business contracts" | https://docs.cloud.google.com/apigee/docs/api-platform/reference/policies/spike-arrest-policy, https://docs.cloud.google.com/apigee/docs/api-platform/reference/policies/quota-policy |
| E25 | SA-LimitTokenRate `<UseEffectiveCount>false</UseEffectiveCount>` (token bucket) | "not supported for any Apigee organizations or for Apigee hybrid organizations running production workloads." "Apigee organizations should set this element to true." | https://docs.cloud.google.com/apigee/docs/api-platform/reference/policies/spike-arrest-policy |
| E26 | "lick **Deploy** then **Confirm**" | Typo for "Click" | (course text, task 7) |

### Lab GSP845, Using Google Cloud Services with Apigee X

| # | Course says | Current fact | URL |
|---|---|---|---|
| E27 | "You might choose to create a Cloud Function" | Cloud Functions is now Cloud Run functions (recall deck 03) | https://docs.cloud.google.com/api-gateway/docs/about-api-gateway |
| E28 | Checkpoint "Create the service account and assign roles" | The text says `apigee-gc-service-access` "has already been pre-provisioned", the learner only checks it | (course text, task 1) |

### Lab GSP363, Develop and Secure APIs with Apigee X: Challenge Lab

| # | Course says | Current fact | URL |
|---|---|---|---|
| E29 | AssignVariable snippets close with `<AssignVariable>` | The closing tag is `</AssignVariable>` | https://docs.cloud.google.com/apigee/docs/api-platform/reference/policies/assign-message-policy |
| E30 | Item 6 shows `<Set>` inside `<AssignVariable>` | `<AssignVariable>` takes Name, PropertySetRef, Ref, ResourceURL, Template or Value. `<Set>` is a direct child of `<AssignMessage>` | https://docs.cloud.google.com/apigee/docs/api-platform/reference/policies/assign-message-policy |
| E31 | "Do not add authorization, CORS, or a quota using the Common Policies page of the proxy wizard" | The create-proxy page lists Template, Proxy details and an optional Deploy step for "Reverse proxy (Most common)", no Common Policies page | https://docs.cloud.google.com/apigee/docs/api-platform/develop/ui-create-proxy |
| E32 | "using the service account you just created" | Item 2 says the `apigee-proxy` account is "pre-created", the learner only grants it a role | (course text, task 1) |

Renamed or deprecated, one line each for a names translator slide: Apigee X to Apigee (course and release notes keep "Apigee X"). Trace to Debug, Debug v1 off since January 20, 2026. Apigee Classic UI to the Apigee UI in the Cloud console (November 2, 2025). Cloud Functions to Cloud Run functions. API Creator role to API Admin. ESP to ESPv2 for new Endpoints users. reCAPTCHA Enterprise to reCAPTCHA in Google Cloud Fraud Defense. `TimeoutInSec` to `TimeoutInSeconds`. `gcloud alpha services api-keys` to `gcloud services api-keys`. Multi-Regional storage to Standard. Google Fit APIs deprecated in 2026. Geocoding API v3 to v4.

Doc conflicts and doc errors (for notes, never on a slide as fact):
1. Cloud Storage create-bucket JSON example has a trailing comma after the `uniformBucketLevelAccess` block, invalid JSON. Use K1.
2. SpikeArrest page: the default UI policy and Example 1 use `<UseEffectiveCount>false</UseEffectiveCount>`, while notes on the same page say false is not supported for Apigee organizations. Teach true.
3. CORS how-to (`develop/adding-cors-support-api-proxy`): the heading says the request PreFlow of the ProxyEndpoint, the steps say "PreFlow under Target Endpoints > default". The CORS policy page and the lab use the ProxyEndpoint PreFlow before VerifyAPIKey. Teach the ProxyEndpoint.
4. PublishMessage syntax block has a broken attribute line `<Attribute> name=ATTRIBUTE_NAME>`. Do not copy it.
5. Cache: the cache internals page says an L1 cache "is created" when a caching policy runs, the PopulateCache error table says a missing `<CacheResource>` name fails deployment. The lab's `AddressesCache` deployed, so it is unclear whether named caches are created on use. Teach the shared cache (omit the element).
6. Endpoints versioning: the versioning page deploys two OpenAPI files, the lifecycle page recommends one backend for all major versions. Q107's option C uses two functions. Both are valid, say so in notes.

Earlier decks to flag to the owner (not errata of the course): none found. 01 ch4 #35 `c04-api-keys` already says a key identifies the app, not the person, which matches E3.

## 5. Bank questions

Suggested order in the deck, which keeps REGLA 8 (no run of 3 letters): ch1 Q236 B. ch2 Q281 D, Q317 D. ch3 Q307 A, Q375 A. ch4 Q336 C, Q347 D. ch5 Q294 B. ch7 Q107 C, Q305 A. Runs of two (D D, A A) are allowed, put a prediccion with another letter between them if the writer wants more spread.

No other unplaced API management questions exist. Related ones already placed or reserved: Q49 and Q169 (HipLocal, cross-module deck), Q331 (gRPC, reserved for module 08), Q302 (02 ch3), Q303 (03 ch3), Q343 (05 ch2), Q363 (04 ch2, Apigee plus Cloud Run), Q267 and Q134 (01 ch4).

### Q236 (bank B, verified B, agree with a note)
- B right: Endpoints "is a distributed API management system" with authentication, API keys, quotas, logs and metrics (F6). The diagram shows a laptop, Cloud Load Balancing, an empty box and a PHP app on Compute Engine, so the box is the gateway in front of the VM.
- A: App Engine aloja código, no gestiona APIs.
- C: IAP controla usuarios, no cuotas ni métricas.
- D: Ingress de GKE solo balancea tráfico, sin cuotas.
- Note: today Google's table steers high-value APIs to Apigee and keeps Endpoints for co-located or gRPC gateways (F3). Apigee is not an option here. Endpoints quotas are Beta (F6). Not obsolete.
- OCR: image description is empty in the bank ("[Imagen: sin descripción]"), describe it in notes.
- Teach first: API gateway idea, Cloud Endpoints and ESPv2 (F6), product map (F3), IAP one line (recall 01 ch4 #37).

### Q281 (bank D, verified D, agree)
- D right: "You define hostnames on your environment groups (not on individual environments)". One group per environment gives one hostname per environment (B3).
- A: Hostnames no se asignan a entornos individuales.
- B: Un grupo comparte sus hostnames con ambos entornos ("they do not route to a specific environment").
- C: Mismo error de A, hostname en el entorno.
- OCR fix: "Ink-42.com" to "lnk-42.com" so both URLs share the domain (UNVERIFIED which spelling the exam uses).
- Teach first: organization, environment, environment group, hostname (B1, B3).

### Q317 (bank D, verified D, agree with a note)
- D right: TargetServers "decouple concrete endpoint URLs" (B14) and `system.region.name` is "the data center region where the proxy is running" (B15), so the proxy can pick the local backend.
- A: Weighted reparte por pesos, ignora la región.
- B: Un registro DNS con ambas IPs no asegura afinidad regional.
- C: Un balanceador global externo agrega un salto fuera de Apigee.
- Note: the docs show RouteRule conditions (K7) and TargetServers, but no official page shows the exact `system.region.name` routing pattern (UNVERIFIED). Casing fix: "Targetserver" to "TargetServer" in option B.
- Teach first: TargetEndpoint (B5), TargetServer and load balancing (B14), flow variables and conditions (B12), multi-region instances (B15).

### Q307 (bank A, verified A, agree)
- A right: "Use Quota to enforce business contracts or SLAs with developers and partners" (S2). API keys identify the client app (U5), products carry per-tier quotas (U1, U9).
- B: SpikeArrest frena picos, no cuenta pedidos por día.
- C: Cuota QPS del balanceador no distingue clientes.
- D: Dos clústeres duplican costo sin necesidad.
- OCR fix: mixed quotes around "basic" and "premium" (`�basic"`). Use plain quotes.
- Teach first: API product tiers (U1), API key as app identity (U5), Quota versus SpikeArrest (S2).

### Q375 (bank A, verified A, agree)
- A right: with Synchronous false "some API calls exceeding the quota will go through" but "you will not face the potential performance impacts" (U8). ResetQuota resets on booking (U10).
- B: Firestore agrega una escritura por cada búsqueda.
- C: Contador en memoria no se comparte entre instancias.
- D: BigQuery es para análisis, no para cada petición.
- OCR fix: "user�s" to "user's" in option B.
- Teach first: Quota counters, Distributed and Synchronous (U8), ResetQuota (U10).

### Q336 (bank C, verified C, agree with a note)
- C right: Apigee is built to "build, manage, and secure APIs" (F1), with VerifyAPIKey and OAuthV2 for authentication and authorization (U6, S1). Bank has no explanation, write one.
- A: Cloud Armor frena DDoS pero no autoriza usuarios.
- B: Security Command Center detecta riesgos, no controla acceso.
- D: Una API key identifica un proyecto, no un usuario (F8).
- Name fixes: "Cloud API Gateway" is "API Gateway". "Cloud Functions" is "Cloud Run functions".
- Teach first: API Gateway (F8), Cloud Armor (X3), Security Command Center one line (X10), OAuth in Apigee (S1).

### Q347 (bank C, verified D, DIFFERS)
- D right: Google's WAAP flow sends API requests through Cloud Armor, then "the request is then forwarded to Apigee to check the validity of the API request." Apigee checks "API keys or access tokens" and "can send a 403 response code" (X4, X5). Option D repeats the docs wording. Cloud Armor covers DDoS, SQLi and XSS (X3).
- C: reCAPTCHA evalúa bots, no valida tokens OAuth.
- A: Mesh y firewall no frenan SQLi ni XSS.
- B: Apache propio en Cloud Run no es práctica recomendada.
- Bank explanation is wrong: it calls Apigee "primarily an API management tool focused on traffic governance and monetization", but Apigee is the piece that validates OAuth and returns 403 in Google's architecture.
- Name fix: "reCAPTCHA Enterprise" is now reCAPTCHA in Google Cloud Fraud Defense (X9). "SQL injection (SQL)" should read "(SQLi)".
- Teach first: Cloud Armor and WAF rules (X3, first time in the guide as a concept), WAAP flow (X5), OAuth in Apigee (S1), Service Mesh recall (07 #448).

### Q294 (bank B, verified B, agree)
- B right: Analytics Viewer "Views analytics data for an organization. This role can get environment stats." (X2). Apigee API Analytics answers "How is my API traffic trending over time?" (X1).
- A: Cloud Monitoring no muestra patrones por proxy y app.
- C: API Reader da más permisos de los necesarios.
- D: Mismo exceso de permisos que C.
- Teach first: Apigee roles and environment-level grants (X2), API Analytics (X1), Cloud Monitoring recall (01 ch8 #6).

### Q107 (bank C, verified C, agree with a note)
- C right: "Endpoints can run more than one major version of an API concurrently", with separate OpenAPI files on `/v1` and `/v2` (F7).
- A: Un balanceador reparte tráfico, no versiona la API.
- B: Nada enruta solo, falta un gateway.
- D: Redesplegar rompe a quienes usan la API original.
- Note: the Endpoints lifecycle page prefers one backend with both versions (doc conflict 6). D is still weaker because it has no gateway and no versioned paths. "Cloud Functions" is now Cloud Run functions. Not obsolete.
- Teach first: breaking change and semantic versioning (F7), Endpoints (F6), Cloud Run functions recall (03 #24).

### Q305 (bank A, verified A, agree)
- A right: Memorystore gives "sub-millisecond data access" for hot data, so Cloud SQL gets fewer reads (X7). Backoff retries "with increasing delays" (X8). Apigee fronts the API (F1).
- B: Pub/Sub encola, pero lecturas interactivas necesitan respuesta inmediata.
- C: Cloud CDN cachea respuestas públicas, no consultas por usuario.
- D: Más memoria y límites propios no quitan carga.
- Teach first: cache-aside with Memorystore (recall 01 ch3 #44), exponential backoff (recall 01 ch3 #14), Apigee ResponseCache as the in-proxy option (Extensible, M8).

## 6. Overlap with earlier decks (recall, do not repeat)

- 02-orchestration #32 `c01-micro-traits`: a microservice exposes an API. Recall in ch1.
- 02-orchestration #83 `c02-pubsub-origin`, #131 `c03-pubsub-parts`, #136 `c03-pull-push`: Pub/Sub topic and subscription. Recall in ch5 before PublishMessage.
- 03-functions #8 `c01-gcf-origin`, #24 `c01-two-types`, #27 `c01-http-function`: Cloud Run functions and HTTP functions. Recall for Q107 and Q336.
- 03-functions #125 `c02-cors-preflight`, #126 `c02-cors-bug`: OPTIONS preflight and the asterisk risk. Recall in ch3 before the CORS policy, teach only the Apigee policy.
- 04-containers #122 `c02-cr-grpc`: REST and gRPC on Cloud Run with Cloud CDN and Cloud Armor named. Recall in ch1 (Apigee supports gRPC).
- 05-cloud-run #20 (what Cloud Run is), #21 `c01-https-proxy-port`: SimpleBank backend runs on Cloud Run. Recall in ch2.
- 05-cloud-run #56 `c01-iam-invoker-gate`: only `roles/run.invoker` holders call a private service. Recall in ch2 for the 403 before `GoogleIDToken`.
- 05-cloud-run #81 `c02-gcp-apis-intro`, #83 `c02-service-account-badge`, #84 `c02-oauth-vs-oidc`, #87 `c02-s2s-flow`: access token for Google APIs, ID token between services. Recall in ch2 and ch5, teach only `GoogleIDToken` and `GoogleAccessToken`.
- 05-cloud-run #107 `c02-lab1-impersonation`: one account acting as another. Recall for TokenCreator (M2).
- 05-cloud-run #114 `c02-secret-manager-vault`: secrets in Secret Manager. Recall next to KVM and property sets in ch4.
- 05-cloud-run #168 `c03-pubsub-concepts`, #169 `c03-pubsub-push-vs-pull`: recall in ch5.
- 01-foundations ch4 (04-auth) #16 `c04-service-accounts`, #17 `c04-sa-key-risks`, #18 `c04-impersonation`, #23 `c04-attached-sa`: service accounts. #34 `c04-oauth-flow`: OAuth scopes. #35 `c04-api-keys`: "Una API key identifica la aplicación, pero no a la persona". #37 `c04-iap-web`: IAP. #44 `c04-secret-manager`. Recall in ch1 and ch4.
- 01-foundations ch3 (03-data-storage) #14 `c03-gcs-rate`: retries with exponential backoff. #18 `c03-firestore-modes`, #19 `c03-firestore-model`: Firestore. #44 `c03-memorystore`: cache. Recall for Q305 and the SimpleBank backend.
- 01-foundations ch8 (08-monitoring) #6 `c08-suite-overview`, #8 `c08-log-sources`, #9 `c08-structured-logs`, #14 `c08-log-routing`, #17 `c08-logging-query`: Cloud Logging and Monitoring. Recall in ch5 before MessageLogging and for Q294.
- 06-gemini #100 `c03-gcs-uri-vs-base64` (backoff), #104 `c03-bughunt-multimodal-429`, #114 `c03-quotas-costs-429`: 429 means too many requests. Recall in ch3 when the Quota policy returns 429.
- 07-kubernetes #201 `c03-service-types`, #420 `c05-expose-map`, #421 `c05-l4-l7`, #424 to #426 Ingress, #432 `c05-gateway-roles`, #440 `c05-gatewayclasses`, #441 `c05-internal-lb`: L7 load balancers and Gateway API. Recall in ch7 so "API gateway" (product category) is not confused with Kubernetes Gateway API. #448 `c05-mesh-why`: service mesh, recall for Q347 option A.

Cloud Armor is never taught as a concept in decks 01 to 07 (only in quiz options and one line in 04 #122). Chapter 4 owns it.

## 7. Proposed analogies and term ownership

All from FeriaVecinal, a neighborhood farmers' market cooperative whose stock and orders API serves partner delivery apps. None reuses the module 07 chapter 2 images (helmsman, thermostat, club squad, match day checklist, stadium gates, key ring).

- API: the order window with a printed card of what you can ask and how to write the order slip. REST resources are the things on the card (puestos, productos, pedidos), standard methods are the verbs (ver, listar, crear, cambiar, borrar).
- API key versus OAuth token versus service account: the key is the partner app's membership number, it says which app is calling, not which person. The OAuth token is a 30-minute wristband handed out after showing number and secret. The service account is the cooperative's own staff badge.
- API management products: API Gateway is a card reader on one stall, Cloud Endpoints is a reader you install in your own kiosk, Apigee is the market's full reception desk with contracts, counters and a sign-up office, Apigee hybrid is that desk running in your own building with rules sent from head office, API hub is the city directory of every market's windows.
- API proxy (facade): the reception desk. Riders never walk into the stalls, the desk takes the slip, checks it and passes it through the back door.
- ProxyEndpoint and TargetEndpoint: the front counter facing riders and the back door facing the stalls.
- Flows: the route an order slip follows, with stamps in a fixed order. PreFlow stamps every slip, a conditional flow only fruit orders or only egg orders, PostFlow stamps on the way out, PostClientFlow writes the logbook after the rider has left.
- Policy: one rubber stamp with one rule.
- Shared flow: the cooperative's standard "buscar dirección" routine that several desks reuse.
- Organization, environment, environment group, hostname: the cooperative (one per project), the practice hall and the real hall, and the sign over the street entrance. The sign belongs to the entrance (group), not to a hall.
- Revision versus version: a revision is a new printed edition of the desk's procedure, the version (v1, v2) is the order card partners rely on.
- ServiceCallout plus cache: the desk phones the city map office to turn a pickup point's coordinates into an address, then writes it on a whiteboard so the next order for the same point needs no call (cache hit).
- Property set versus KVM: a notice pinned on the desk (anyone at the desk reads it) versus a locked drawer (always encrypted).
- `private.` prefix and debug mask: blurring the membership number on the security camera recording.
- Debug: replaying the camera recording of one order to see each stamp.
- API product: a partner plan, which windows the app may use and how many orders per hour.
- Developer, app, consumer key: the delivery company signs up, registers each of its apps and gets one membership number per app.
- Quota: the plan's allowance, 500 orders a day for the basic plan, counted per app.
- SpikeArrest: the take-a-number dispenser at 7 am that releases one rider at a time so the desk is not flooded.
- ResetQuota: after a confirmed purchase, the desk gives the app back its search allowance.
- CORS: the list of partner web shops allowed to send orders from a browser. The preflight is the browser asking the guard first, and it gets an answer without showing a membership number.
- Developer portal: the market's notice board and sign-up office for partners.
- OAuth client credentials with JWT: the app shows number and secret once at the token window, gets a sealed wristband valid 30 minutes, and the desk checks the seal on every order.
- Fault rules and RaiseFault: a polite printed "no tenemos ese producto" slip instead of a stall owner shouting from the back.
- PublishMessage: ringing the quality committee's bell when a delivery review is angry.
- MessageLogging in PostClientFlow: writing the logbook after the rider has left, so nobody waits for the pen.
- Google authentication from the proxy: the desk's staff badge (service account) that opens the back office (Cloud Run, ID token) or a city service (Google API, access token).
- TargetServer and `system.region.name`: each branch of the market sends orders to the warehouse in its own town.
- Cloud Armor and WAAP: the guard at the parking entrance turns away bot crowds and people carrying crowbars (SQLi, XSS) before they reach the desk. The desk still checks every wristband.
- API Analytics: the weekly ledger of orders per partner and window.

Terms this module defines (max 3 new per slide): API (recall), REST resource, standard method, API key (recall), authorization key, API restriction, API management, API gateway, Apigee, Apigee hybrid, API hub, API Gateway (product), Cloud Endpoints, ESPv2, API proxy, ProxyEndpoint, TargetEndpoint, base path, revision, organization, environment, environment group, hostname, eval org, instance, flow, PreFlow, PostFlow, conditional flow, PostClientFlow, RouteRule, policy, Standard and Extensible policy, shared flow, FlowCallout, flow variable, condition, message template, ServiceCallout, ExtractVariables, AssignMessage, JavaScript policy, LookupCache, PopulateCache, cache hit, property set, KVM, `private.` variable, Debug, debug mask, GoogleIDToken, GoogleAccessToken, Apigee service agent, API product, operation, resource path, developer, app, consumer key and secret, VerifyAPIKey, Quota, SpikeArrest, ResetQuota, CORS policy, developer portal, OAuthV2, client credentials, JWT access token, FaultRule, RaiseFault, PublishMessage, MessageLogging, TargetServer, `system.region.name`, API Analytics, Analytics Viewer, Cloud Armor, WAF, WAAP, reCAPTCHA (Fraud Defense).

Recall, do not redefine: service account, impersonation, OAuth scope, access token, ID token, `roles/run.invoker`, Cloud Run, Cloud Run functions, Firestore, Memorystore, Pub/Sub topic and subscription, Cloud Logging, Cloud Monitoring, CORS and preflight, HTTP 401, 403, 404 and 429, exponential backoff, load balancer L4 and L7, IAP, Secret Manager, service mesh.

## 8. Candidate images (do not download yet)

Google Cloud docs: CC BY 4.0 per page footer, author Google LLC. All URLs below returned 200 today.
1. Proxy and flows. https://docs.cloud.google.com/static/apigee/docs/api-platform/images/ProxyToBackendWithFlows_v3.png on https://docs.cloud.google.com/apigee/docs/api-platform/fundamentals/what-are-flows. Ch2 flows block.
2. API proxy model. https://docs.cloud.google.com/static/apigee/docs/images/ApigeeProxyModel.png on https://docs.cloud.google.com/apigee/docs/api-platform/fundamentals/understanding-apis-and-api-proxies. Ch2 facade block.
3. Environments and requests. https://docs.cloud.google.com/static/apigee/docs/api-platform/images/ng-saas/environments-apirequests.png on https://docs.cloud.google.com/apigee/docs/api-platform/fundamentals/environments-overview. Ch2, Q281.
4. Apigee with Cloud Armor. https://docs.cloud.google.com/static/architecture/images/apigee-cloud-armor.svg on the architecture best practices page, alt "Architecture with Cloud Armor." Ch4, Q347. Large (318 KB SVG), convert under 180 KB.
5. WAAP request flow. https://docs.cloud.google.com/static/architecture/images/waap-workflow.png, same page, alt "Request flow for WAAP." Ch4 Pasada 2.
6. Apigee as a proxy layer. https://docs.cloud.google.com/static/architecture/images/apigee-proxy.svg, same page, alt "Apigee as a proxy layer." Ch1 or ch7 map.
7. Case intro only (REGLA 9 forbids stock photos on technical slides): market stall, https://commons.wikimedia.org/wiki/File:Agromercado_17_y_K_Vedado_Havana_market_stall_2026-11-17.jpg, Marcel601, CC0, November 17, 2026.
8. Case intro alternative: https://commons.wikimedia.org/wiki/File:Fruit_and_vegetable_stall_at_Southside_Farmers_Market_November_2025.jpg, Nick-D, CC BY-SA 4.0, November 30, 2025 (share-alike on derived images).

Draw with native shapes: Quota versus SpikeArrest (barras_tiempo), environment groups and hostnames (flujo), product family (comparador), WAAP flow if the SVG is too dense.

## 9. UNVERIFIED items (do not put on slides)

- Apigee IPO date (April 24, 2015 on NASDAQ per secondary sources) and the deal value (about $625 million per press, about $571 million per a search snippet of Alphabet's 10-K). Not read on an official page today.
- Apigee Edge retirement dates. Only the separate "Apigee Edge documentation" link was seen.
- Whether named caches such as `AddressesCache` are created on first use in Apigee (doc conflict 5).
- The exact `--api-target=service=` value for the Geocoding API (`geocoding_backend` in the lab, docs examples use `bar.googleapis.com`).
- Whether option C of Q107 and the wording of Q236 come from Google's official sample questions.
- Q281 spelling in the real exam ("lnk-42" or "Ink-42").
- Q317: no official page shows routing by `system.region.name`. Only community posts and an exam prep site do. Also whether a global external load balancer (option C) would keep regional affinity for Apigee egress.
- Whether the live Apigee UI still shows a "Common Policies" step for any template (E31 is based on the docs page).
- `beginOffset: -1` in the lab's Natural Language output, probably because no `encodingType` was sent, not checked.
- `bucketPolicyOnly` as the older name of uniform bucket-level access (not found on today's page).
- The OAuth 2.0 Playground page itself was not read today.
- Customer figures (60,000 developers, 100 and 500 calls per second, 50 partners and 100 APIs) are self-reported.
- Whether Debug v1 removal changed any lab screenshot (the labs already say "Debug").

## 10. Proposed block plan

Single deck `09-apis`, slide ids `c01-` to `c07-`. "Más allá del curso" badge on everything not in the labs. A `prediccion` at most every 6 slides, concrete before abstract. FeriaVecinal case: the stock and orders API `feria-v1` on Cloud Run with Firestore (lab's SimpleBank), a pickup-point address lookup (lab's geocoding shared flow), two partner plans (lab's readonly and fullaccess products), delivery reviews with sentiment (lab 05).

### Chapter 1. Explorar APIs en Google Cloud (GSP294)

#### Block 1. Origen y caso FeriaVecinal (Pasada 1)
- `c01-case-intro` (tarjetas): FeriaVecinal opens its API to delivery apps, what the module builds. Image 7 or 8.
- `c01-what-is-api` (concepto_visual): order window and card, resources and verbs (A1). Recall 02 #32.
- `c01-walgreens-api` (origen): 2016 Walgreens Photo Prints and Prescription APIs as partner APIs (O2).

#### Block 2. La biblioteca de APIs de Google (Pasada 1)
- `c01-api-library` (ui_mockup): enable an API in the API Library. Fit deprecation note visible (A7, E2).
- `c01-pred-key-power` (prediccion): a key leaks, what can someone do with it? (A2, A3)
- `c01-keys-vs-oauth` (comparador): standard key, authorization key, OAuth token, service account. Recall 01 ch4 #34, #35 and 05 #84 (A2, A3, E3, E4).

#### Block 3. Llamar una API REST con curl (Pasada 1)
- `c01-storage-json-create` (codigo_paso): K1 with STANDARD and uniform access (A4, A5, A6, E5 to E7).
- `c01-storage-json-upload` (codigo_paso): K2.
- `c01-http-codes-api` (visual.http_codes): 200, 401, 403, 404, 429 for an API call. Recall only.

#### Block 4. Mapa de productos de API (Pasada 2, más allá del curso)
- `c01-product-map` (comparador): Apigee, Apigee hybrid, API Gateway, Cloud Endpoints, API hub with Google's "best for" lines (F1 to F8). Image 6.
- `c01-endpoints-espv2` (concepto_visual): ESPv2 in front of the backend, OpenAPI file (F6).
- Question Q236.

### Chapter 2. Modernizar una app con un proxy de Apigee (GSP842)

#### Block 1. Origen de Apigee (Pasada 1)
- `c02-apigee-origin` (origen): Sonoa 2004, Apigee 2010, Google 2016, Apigee X 2021 (O1 to O4).
- `c02-names-translator` (tarjetas): Apigee X, hybrid, Edge, Trace to Debug, Classic UI (F2, O5, B16).

#### Block 2. Organización, entornos y grupos (Pasada 1)
- `c02-org-env-group` (flujo): org per project, eval org 60 days, environments, groups and hostnames, external load balancer (B1 to B4). Image 3.
- `c02-pred-hostname` (prediccion): FeriaVecinal puts test and prod in one group with two hostnames, which hall answers? (B3)
- Question Q281.

#### Block 3. El proxy como fachada (Pasada 1)
- `c02-facade` (concepto_visual): reception desk, ProxyEndpoint, TargetEndpoint, base path, revision versus version (B5, B6). Image 2.
- `c02-flows-order` (flujo): PreFlow, conditional, PostFlow, PostClientFlow, RouteRule (B7 to B9). Image 1.
- `c02-policy-types` (tarjetas, Pasada 2): Standard versus Extensible (B10).

#### Block 4. Llamar a Cloud Run de forma segura (Pasada 1)
- `c02-bughunt-403` (caza_error): proxy calls a private Cloud Run service and gets 403. Two causes, no invoker role and no ID token. Solution fixes both (M1, M2, K4, K5). Recall 05 #56 and #87.
- `c02-proxy-sa` (concepto_visual): deploy-time service account, TokenCreator for the Apigee service agent (M2, M3). Recall 05 #107.

#### Block 5. Mediación y caché con un flujo compartido (Pasada 1, Pasada 2 for XML)
- `c02-shared-flow` (flujo): pickup-point lookup, cache, ServiceCallout, ExtractVariables, PopulateCache (B11, M4, M5, M8).
- `c02-cache-xml` (codigo_paso, Pasada 2): shared cache, `TimeoutInSeconds` (K8, E17, E18).
- `c02-property-set` (antes_despues): hard-coded key versus property set, and why secrets go to a KVM (M9, M10).
- `c02-js-addaddress` (codigo_paso, Pasada 2): JavaScript in Rhino adds the address (M7).

#### Block 6. Varias regiones (Pasada 2, más allá del curso)
- `c02-targetserver-region` (concepto_visual): TargetServer, load balancing algorithms, `system.region.name` (B14, B15, K7).
- Question Q317.

### Chapter 3. Publicar APIs: productos, claves, cuotas y portal (GSP843)

#### Block 1. Productos y planes (Pasada 1)
- `c03-product-origin` (origen): AccuWeather portal and Orange España partners (CS1, CS3).
- `c03-api-product` (tarjetas): partner plans, operations, resource paths `/` versus `/**` (U1, U2, E23).
- `c03-dev-app-key` (flujo): developer, app, consumer key, revoke (U4, U5).

#### Block 2. Verificar la clave (Pasada 1)
- `c03-verify-key` (codigo_paso): VerifyAPIKey from a header, 401 errors (U6).
- `c03-pred-no-quota` (prediccion): product says 5 per minute, no Quota policy, what happens on call 6? (U3)

#### Block 3. Cuotas (Pasada 1, Pasada 2 for counters)
- `c03-quota` (barras_tiempo): calendar quota per app, 429, reset (U7, U9, E20).
- `c03-quota-counters` (comparador, Pasada 2): Distributed and Synchronous, speed versus exactness (U8, U10).
- Questions Q307, Q375.

#### Block 4. CORS y el portal (Pasada 1)
- `c03-cors-policy` (flujo): preflight answered before VerifyAPIKey (U11). Recall 03 #125, #126.
- `c03-portal` (ui_mockup): integrated portal, catalog, audiences in Preview (U12, E22). Case Traveloka 3 months to days (CS2).

### Chapter 4. Proteger APIs: OAuth, SpikeArrest, máscaras y errores (GSP844)

#### Block 1. Tokens OAuth con JWT (Pasada 1)
- `c04-client-credentials` (flujo): app shows key and secret at `/token`, gets a 30-minute JWT, the proxy verifies it (S1, B9 null route).
- `c04-hs-vs-rs` (comparador, Pasada 2): HS256 shared secret versus RS256 key pair (S1).

#### Block 2. Picos versus cuotas (Pasada 1)
- `c04-pred-spike` (prediccion): 50 orders arrive in the same second at 7 am, Quota or SpikeArrest? (S2)
- `c04-spike-vs-quota` (antes_despues): contract per day versus burst per second, Traveloka per-partner rates (S2, S3, CS2, E24, E25).
- `c04-spike-xml` (codigo_paso, Pasada 2): K10, `UseEffectiveCount` true.

#### Block 3. Secretos y Debug (Pasada 1)
- `c04-secret-where` (tarjetas): property set plaintext, KVM encrypted, `private.` prefix (S4, M10). Recall 05 #114.
- `c04-debug-mask` (codigo_paso, Pasada 2): K12 (S5).

#### Block 4. Errores con buena cara (Pasada 2)
- `c04-fault-rules` (estados): error state, one FaultRule, RaiseFault 400 and 404 (S6, S7).

#### Block 5. Seguridad en el borde (Pasada 2, más allá del curso)
- `c04-cloud-armor` (concepto_visual): Cloud Armor, DDoS, WAF rules for SQLi and XSS (X3, X6).
- `c04-waap-flow` (flujo): load balancer, Cloud Armor, reCAPTCHA, Apigee validates and returns 403 (X4, X5, X9). Image 4 or 5.
- Questions Q336, Q347.

### Chapter 5. Usar servicios de Google Cloud desde Apigee (GSP845)

#### Block 1. Un proxy sin backend (Pasada 1)
- `c05-no-target` (concepto_visual): delivery reviews proxy with a null route (B9).
- `c05-sentiment-callout` (codigo_paso): ServiceCallout to Natural Language with an access token, score -1 to 1 (G3, K6). Recall 05 #84.

#### Block 2. Avisar con Pub/Sub (Pasada 1)
- `c05-pred-angry-review` (prediccion): score -0.6, what should happen, and should the rider wait for it? (G1)
- `c05-publish-message` (flujo): PublishMessage to a topic per category, default subscription (G1, G4). Recall 02 #131 and 05 #168.

#### Block 3. Registrar en Cloud Logging (Pasada 1)
- `c05-message-logging` (codigo_paso): MessageLogging in the PostClientFlow, logWriter role (G2, B8, K11). Recall 01 ch8 #8.

#### Block 4. Analítica y roles (Pasada 2, más allá del curso)
- `c05-analytics` (kpi_heroe): API Analytics questions, Analytics Viewer versus API Reader at environment level (X1, X2).
- Question Q294.

### Chapter 6. Reto con pistas (GSP363)

Keep the lab's exact resource names (the checks look for them). Frame: FeriaVecinal wants product sheets translated for tourists, the lab's Cymbal Shops case stays as the official story. Every hint and solution on separate slides, no spoilers.

#### Block 1. Misión y lista de chequeo (Pasada 1)
- `c06-mission` (tarjetas): what to build, translate-v1 at `/translate/v1`, product, app, quota, logging, errors.
- `c06-checklist` (estados): the six tasks and the resource names to type exactly.

#### Block 2. Proxy y permisos (Pasada 1)
- `c06-hint-proxy` and `c06-solution-proxy`: Translation Basic target, `apigee-proxy` with logWriter, TokenCreator for the service agent, `GoogleAccessToken` with the cloud-translation scope (G5, K4, K6, E32).

#### Block 3. Mediación (Pasada 2)
- `c06-hint-assignmessage` and `c06-solution-assignmessage`: property set, `jsonPath` and `firstnonnull` templates, `createNew`, correct `</AssignVariable>` and `<Set>` placement (B13, M6, E29, E30).
- `c06-hint-js` and `c06-solution-js`: JavaScript reshapes the languages list (M7).

#### Block 4. Publicar y limitar (Pasada 1)
- `c06-hint-product` and `c06-solution-product`: translate-product with path `/`, GET and POST, 10 per minute, app, VerifyAPIKey on the `Key` header, calendar Quota with Distributed and Synchronous true (U2, U6, U9).

#### Block 5. Registro y errores (Pasada 2)
- `c06-hint-logging` and `c06-solution-logging`: MessageLogging to `logs/translate`, FaultRule with RaiseFault-style AssignMessage (G2, S6).

### Chapter 7. Repaso integrador y examen

#### Block 1. El viaje de un pedido (Pasada 1)
- `c07-request-journey` (flujo): app, load balancer with Cloud Armor, Apigee (key or token, SpikeArrest, Quota, cache, mediation), Cloud Run, Logging and Pub/Sub. One line per piece, chapter numbers.

#### Block 2. ¿Qué producto elijo? (Pasada 2)
- `c07-product-tree` (arbol): Apigee, hybrid, API Gateway, Endpoints, API hub (F3). Recall 07 #432 so Kubernetes Gateway API is not mixed with API management.
- `c07-versioning` (antes_despues): breaking change, v1 and v2 side by side (F7, K13).
- Question Q107.

#### Block 3. Rendimiento y protección (Pasada 2)
- `c07-cache-backoff` (comparador): Memorystore, Apigee ResponseCache, Cloud CDN, exponential backoff (X7, X8, M8). Recall 01 ch3 #14 and #44.
- Question Q305.
- `c07-names-review` (tarjetas): the renamed or deprecated list of section 4.
