---
name: serp-analysis
description: Analyze a literal query SERP, result features, destination identity or search-experience page-type mismatch.
---

# SERP analysis

Treat a search result page as a dated observation, not a complete statement of demand or user intent.

## Required inputs
Literal query; engine/product/vertical; market/location method, language, device; capture timestamp/freshness; source/provider/version and request parameters; requested/returned depth and pagination; raw response or browser capture; status/error/cost; target business/page and authorized operations. Saved observations suffice.

## Procedure
1. **Qualify the capture.** Verify task completion as well as transport status. Preserve complete, capped, partial, blocked, failed, cached and synthetic states separately. Search archives need original observation time and retrieval time. Before new approved collection check current documentation for engine fields, task/live behavior, pagination and cost; provider feature support is not interchangeable. Never infer typed JSON fields from flattened Markdown.
   For a reusable dataset key the literal query, complete request context, source mode, observation time and capture version; preserve the raw artifact/hash and stable result IDs. Re-importing the same capture must not create another independent observation. A documented correction creates a new version with a link to the original, not an unexplained overwrite. Request mismatch or stale cache is a new evidence prerequisite, not a reason to silently reuse another query.
2. **Preserve ordered result rows.** Record query/context/capture ID, result class, organic/group position, absolute/block position, raw URL, displayed path, title, snippet and feature fields. Keep ads out of organic positions. Do not merge literal near-queries because wording seems equivalent. Vertical-specific rows for images, video, news, Shopping, Maps, Lens, Trends or AI answers retain their own schemas; country location is not a GPS grid.
3. **Establish destination identity.** Parse actual supplied destination URLs, retaining raw values and justified normalization. Preserve path/query case and significant parameters; remove fragments only for a documented page-level set. A wrapper, shortened breadcrumb or domain hint is unresolved until authorized redirect/source evidence identifies the target. Never turn a google.com/goto wrapper into a guessed owner or count two unresolved wrappers as confirmed distinct target pages.
4. **Describe result features.** Capture featured snippets, PAA, local packs, images, video and AI panels with source and order where exposed. A PAA row needs exact question, expansion state, answer text and cited source to count as answer/source evidence; question-only evidence remains question-only. AI mention, visible citation, recommendation and retrieved source are separate fields; hidden engine fan-out is unknown unless supplied. Feature presence does not establish traffic loss.
5. **Read backwards from the results.** Classify usable organic pages as landing, blog, product, hybrid, service, comparison, local or tool with an evidence excerpt. Report count/denominator and ambiguous rows, then compare target page type and task coverage. A dominant type is an observation within capture depth, not a rule that other types cannot rank. One result cannot justify a forced page-type switch.
6. **Derive reviewable user stories.** Translate observed questions/features/page tasks into “a user seeking [observed need] needs [task] because [signal].” Label inference and counterexamples. Inspect depth, clarity, trust and action evidence before proposing structure. Raw HTML cannot prove visibility, responsive behavior or ten-second comprehension. Complete with a supported type/task recommendation or explicit insufficient-evidence verdict.

## Output and validation
Deliver ordered result table, feature/PAA evidence, destination-eligibility ledger, page-type counts, user-story hypotheses and target mismatch recommendations. Reconcile all returned rows, including paid/unresolved/error rows, against raw capture. Missing or partial results are not absence. Keep the offline analysis useful and request exact missing capture fields rather than guessing URLs, silently switching provider or spending on recovery.
