# Assumptions

Things taken as true without confirmation. Review the open ones in every pull request. Status is open, confirmed or discarded.

| Date | Assumption | Made by | Task | Status |
|------|------------|---------|------|--------|
| 2026-11-29 | A question belongs to the earliest module of path 82 that teaches its concept, unless a later module teaches the exact detail it asks (GKE objects, Cloud Run revisions, Cloud Run functions, Pub/Sub and Eventarc, container tooling, Apigee). | Claude Code | Module 01 deck | open |
| 2026-11-29 | The 19 HipLocal case study questions go to a separate cross-module deck, because each one needs the case text. | Claude Code | Module 01 deck | open |
| 2026-11-29 | The exam is taken in English, so quiz stems stay in English and explanations are in Spanish. | Claude Code | Module 01 deck | confirmed |
| 2026-11-30 | Question 251 (Service Directory) is taught by no module of path 82. It goes to module 02, chapter 1, as a microservices challenge on a slide marked beyond the course. | Claude Code | Module 02 deck | open |
| 2026-11-30 | Question 268 keeps the source answer D. The current Cloud Run ingress docs also treat Cloud Scheduler calls as internal in the same project with the run.app URL, so the question predates them. D is still the only option that routes the call through a source treated as internal. Evidence: https://cloud.google.com/run/docs/securing/ingress | Claude Code | Module 02 deck | open |
| 2026-11-30 | The study minutes per slide type that place the pauses are estimates, not measurements. | Claude Code | Module 02 deck | open |
| 2026-11-30 | The running case Comanda is fictional and avoids flower shops, because bank question 279 uses one. | Claude Code | Module 02 deck | open |
| 2026-11-30 | Pub/Sub detail questions go to module 05 (owner's answer, 2026-11-30). | Claude Code | Module 02 deck | confirmed |
| 2026-12-03 | Question 261 is skipped as an OCR duplicate of 275 ("Project IWhen" vs 275's cleaner wording). | Antigravity | Module 05 deck | open |
| 2026-12-03 | Advanced Cloud Run questions 153, 155, 157, 225 and 331 wait for module 08, and 305 waits for module 09 (owner's answer, 2026-12-03). | Antigravity | Module 05 deck | confirmed |
| 2026-12-03 | The running case RutaExpress is fictional and used only to teach Cloud Run services, jobs, IAM and events (owner's answer, 2026-12-03). | Antigravity | Module 05 deck | confirmed |
| 2026-12-03 | Module 05 discards deprecated tools and flags (gcr.io, --platform managed, Cloud Run Integrations, Cloud Source Repositories, Serverless VPC Access as primary default) in favor of current official Google Cloud documentation (Artifact Registry, Direct VPC egress, request-based vs instance-based billing, sidecars, impersonation). | Antigravity | Module 05 deck | confirmed |
| 2026-12-04 | Because `content/question-bank/preguntas.json` has 0 unplaced Gemini/Vertex AI questions (`Q379` remains in Module 01), Module 06 includes 20 original PCD-style practice questions verified against live Google Cloud documentation (owner's answer, 2026-12-04). | Antigravity | Module 06 deck | confirmed |
| 2026-12-04 | Module 06 keeps dual naming so learners connect Google Cloud's current Gemini Enterprise Agent Platform terminology with Vertex AI (`aiplatform.googleapis.com`, `roles/aiplatform.user`, `vertexai=True`) still used in APIs and exam questions (owner's answer, 2026-12-04). | Antigravity | Module 06 deck | confirmed |
| 2026-12-04 | The running case MenteClara is fictional and used only to teach Gemini multimodal apps, Level 0 concepts and production patterns across all 6 official Google Gen AI SDK languages (Python, Node.js/TypeScript, Go, Java, C#/.NET, Kotlin) plus REST (owner's answer, 2026-12-04). | Antigravity | Module 06 deck | confirmed |
| 2026-12-04 | Module 06 discards deprecated Vertex AI and Cloud Run patterns (`vertexai.generative_models`, `google-generativeai`, Gemini 1.0/1.5, PaLM `text-bison`, `gcr.io`, `--platform=managed`, static keys in code) in favor of the unified Google Gen AI SDK, ADC, Artifact Registry and Secret Manager. | Antigravity | Module 06 deck | confirmed |
