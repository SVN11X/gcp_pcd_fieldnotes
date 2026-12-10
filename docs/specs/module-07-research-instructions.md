# Module 07 research, common instructions

You research facts for a writer brief of the gcp_pcd_fieldnotes study decks (Google Cloud Professional Cloud Developer exam, Spanish slides for beginners). You write NO deck content and edit NO repository file. You write one Markdown file at the output path your task names.

Repository (read only): C:\my_drive\Portafolio\gcp_pcd_fieldnotes
- Read first: docs/specs/module-07-brief.md. Its "Chapter 2 verified facts (GSP100)" sections are the exact format to copy: numbered facts, each with a quote of at most 25 words and the official URL. Chapter 2 already owns the terms listed under "Chapter 2 analogies and term ownership": do not redefine them, only recall them.
- Course lab text (read only): C:\my_drive\Portafolio\google_skills_pde_extractor\certifications\pcd_path_82\ai_library\by_path\path_82\07_deploy-kubernetes-applications-on-google-cloud\ (files 01 to 04 are the four labs). Its ERRATA.md shows the errata table format.
- Bank questions: `python scripts/qb_query.py --ids Q14,Q194 --format verbatim` from the repository folder. Never read content/question-bank/preguntas.json or .jsonl in full.
- Older decks, to find overlap and slide numbers to recall: `python scripts/inspect_deck.py --deck <name> --grep "regex"` (deck names like 04-containers, 05-cloud-run, 01-foundations, 07-kubernetes), and `python scripts/build_decks.py --where N` style tools in scripts/. Grep content/ JSON for terms.

Rules for facts:
- Verify every fact against the live official page today (docs.cloud.google.com, cloud.google.com, kubernetes.io, docs.docker.com, istio.io). Note that cloud.google.com/kubernetes-engine/docs redirects to docs.cloud.google.com. Quote at most 25 words per quote. Give the URL for each fact.
- Teach only the current way. When the lab uses an old command, flag, image path or product (Container Registry gcr.io, --zone, old API versions, deprecated features), write an errata row: course says, current fact, URL.
- Anything you could not confirm in an official page goes in an "UNVERIFIED" list at the end and never in the facts.
- Product names exactly as Google writes them today. Do not merge distinct products.
- For each bank question: bank letter, the letter the current docs support, quotes that prove it, why each wrong option is wrong (one short reason per wrong letter, 5 to 8 words, Spanish is fine), and OCR typos in the stem or options to fix. When the current docs make the question obsolete or no option is right today, say so: the owner discards questions that no longer fit.
- Origin facts for each technology the chapter introduces for the first time in the whole guide (year, creator, the problem, 1 to 3 real cases from Google Cloud customer pages or official blogs). Check older decks first: when module 04 or 07 chapter 2 already has the origin, say so and skip it.
- Candidate images: only open licenses (Wikimedia Commons, Openverse, CC BY official docs screenshots). Give the URL, author and license. Do not download.
- Analogies: propose one everyday image per new concept, ideally from the LigaBarrio world (amateur football league), never reusing the chapter 2 images (helmsman, thermostat, club squad versus paying per minute, match day checklist, stadium gates with accredited list, key ring).

Output file sections, in this order:
1. Origin facts (or "covered in deck X slide N").
2. Core concepts at beginner level (facts with quotes and URLs).
3. Current commands and manifests, each exactly as the official docs show them (no invented flags, real regions like us-central1, multi-line commands end every non-final line with a backslash).
4. Errata for the lab (table: #, course says, current fact, URL).
5. Bank questions, one subsection each.
6. Overlap with earlier decks (deck, slide number, what to recall in one line).
7. Proposed analogies and term ownership for this chapter.
8. Candidate images.
9. UNVERIFIED items.
10. Proposed block plan (5 to 7 blocks, each with Pasada 1 or Pasada 2, the slides it needs, and where each bank question goes).

Keep the file factual and compact. Finish with a three-line report: the output path, the number of facts, and the questions whose verified answer differs from the bank or that should be discarded.
