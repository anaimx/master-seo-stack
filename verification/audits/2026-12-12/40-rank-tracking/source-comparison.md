> This is the initial assessment. The [independent review](findings-review.md) records corrections. Use the [ticket checklist](README.md) for the consolidated findings.

# #40 — Rank-tracking source audit

**Status — Pre-amendment audit complete. Independent findings review pending.**

The existing skill contains sound measurement safeguards, but its minimum intake excludes the simplest requested outcome. The amendment should turn those safeguards into an actionable workflow for designing a worksheet, recording a baseline and comparing eligible observations.

## 1. Source-comparison record

### Repository evidence

- **Working base** `0117e3378d3ccb5a8dbcbcf41ac1bc7c973b5b99`, verified against local HEAD.
- **Historical skill baseline** `9c482123c4ca5a1912446cd7ea8e2e4cc1d707d7`. `skills/rank-tracking/SKILL.md:1–32` is the entire folder. Its canonical-LF SHA-256 is `b0617186449f8b7883e4a83354fc99b889fa54cbef27121b8019245283190231`, independently verified against the historical Git object and current file. No supporting references exist.
- **Historical inventory** `fd49df7:ana-seo/references/sources.md:30,38,47–48,212–213` matches `ana-seo/references/sources.md@fd49df7c7e0da3e08e3e234b07728d285b918869` after LF normalization.
- **Requirements** `issue snapshot:3–57`, `docs/appendix-skill-authoring.md:1–152`, `docs/feature-map.md:16,188,237,247,270,277,279`, with related boundaries at 46–47,139,153,248,269.
- **Recovery and enforcement** `docs/prerequisite-recovery.md:15–56,78–86`, `scripts/check_library.py:268–288,312–384,439–460`, `scripts/legacy_skills.json:60–62`.
- **Rights** `THIRD_PARTY_NOTICES.md:3–9,18–25`.

### Historical pins and original local bodies

`A` means `local-sources/source-set-A/` and `O` means `local-sources/source-set-O/`.

Both unversioned historical local skill pairs were rehashed. Their respective bodies match after removing frontmatter. All four hashes match the inventory.

| Original | Inspected lines | SHA-256 |
|---|---|---|
| A/serp-feature-geo-monitor/SKILL.md | 1–213 | `eb5b10e83eb2ced5fd31821a9f16a0a65e55b383acc5de0341354a14d7de2d9d` |
| O/serp-feature-geo-monitor/SKILL.md | Equivalent body, 220 lines | `eb3192d20476089bff78943b7647aac3cf0e12f893588a6e48783a907ec44bd7` |
| A/serp-scrape-proxy-farm/SKILL.md | 1–83 | `0e221e817845824966cc0feb558e3f94fd769e1d13be985aec7678562cd21bc2` |
| O/serp-scrape-proxy-farm/SKILL.md | Equivalent body, 89 lines | `bf4b92b0141c1200c40e6f6f4e0deef3681baf5637c427cf083f375af59afa4c` |

Additional originals under `A/serp-feature-geo-monitor/` were inspected directly.

| File | Lines | SHA-256 |
|---|---|---|
| `references/merge-provenance.md` | 1–9 | `3f866a8a133ec16377edfbd65c8b9cab3f0c45834af01ff5498d14608ae02a86` |
| `references/source-rank-tracker-cc053cfc3c9c.md` | 1–109, v0.1.0 | `cc053cfc3c9ccef7b5c4a72d0c2dd8ebdce4153d2cf7f9393e72cb6dce13840c` |
| `references/paa-answer-extraction.md` | 1–156 | `db89a0c8576c719bdf0e82163a83740841ddb7176aa2e20c282e9fbb4649f44e` |
| `scripts/rank_tracker.py` | Selected 48–71,75–132 | `60e55978650048cb3224655a9c40df953590af65cad6ef7b36297bc6ec53a488` |
| `scripts/aio_monitor.py` | Selected 47–74,118–144 | `b693aacb25b9bf31ab4e89ab6c04f87d18759ba76d9403077b006b96e6d04b8d` |

The three reference files also match their O counterparts. The scripts received static inspection only. Proxy implementation and fixtures were unnecessary for the exclusion decision and remain unread.

### Public upstream evidence

**Historical-pin limitation.** The fd49df7 inventory names P03, P11, P20 and P21 without historical commit pins. The following reproducible snapshots establish inspected source content, not historical parity.

Current public documentation and default-branch files were checked on **2026-12-12 UTC**.

| Source | Original inspected and current comparison |
|---|---|
| P03 | [towfiqi/serpbear README](https://github.com/towfiqi/serpbear/blob/414ec8e441b1ae794ea7738c9e4c533a7c5e5dbc/README.md), lines 1–78, particularly 14–44. [Current README](https://github.com/towfiqi/serpbear/blob/main/README.md) has identical Git blob `9ad775e1d003648be1f8c6b378e9eba7bee3ca54`. MIT license inspected. |
| P11 | [rankmath/seo-by-rank-math readme.txt](https://github.com/rankmath/seo-by-rank-math/blob/36e99cd064ac12894f6fe42cd6209b3d11a4db1b/readme.txt), lines 8–9,33–77,186–224,328–405,434,444–449. [Current master](https://github.com/rankmath/seo-by-rank-math/blob/master/readme.txt) advances 1.0.283 to 1.0.284. Lines 9–443 remain identical. GPLv3-or-later declaration. |
| P20 | [DataForSEO/TypeScriptClient at 713f8bd0e4c2ade9c00fe88ebe78023164efba01](https://github.com/DataForSEO/TypeScriptClient/tree/713f8bd0e4c2ade9c00fe88ebe78023164efba01). `SKILL.md:1–238`, `knowledge-base/SerpApi.md:1–75,246–251,331–340`, `DataforseoLabsApi.md:1–72,127–134,202–208,380–392`, `KeywordsDataApi.md:1–48,123–132,162–170,200–210,323–358` selectively inspected. All four cached bodies match current [master](https://github.com/DataForSEO/TypeScriptClient/tree/master) Git blobs. MIT SDK. |
| P21 | [serpapi/serpapi-python README](https://github.com/serpapi/serpapi-python/blob/5c991b693d66d953f259645557fa65802ae1bfd2/README.md), lines 22–105,115–176,178–211,217–236,368–405,483–485 and selected example headings. [Current master](https://github.com/serpapi/serpapi-python/blob/master/README.md) matches blob `7cb02369cf2f02e78771d4eab20e7ea9bfb1e435`. MIT SDK. The prewalk's 37-character SHA returned 404. The corrected full SHA above resolves. |

Cache provenance under `evidence-cache/` includes `quota-1416-audit-sources/manifest.json:76–107` and `p20-current-{skill,serp-api,labs-api,keywords-api}.md`, plus `quota-2022-audit-sources/upstream_meta.json:37–50`, `P21_head/README.md` and both SDK `LICENSE:1–4` files.

**Rights boundary.** O declares MIT, while A omits a license. The merged tracker declares MIT. Preserve capability concepts in newly authored English. Import no implementation, vendor schemas, fixtures, restricted expression or captured material. SDK licenses confer no service access, credits or redistribution rights.

## 2. Numbered findings

### F1 — High · Minimum intake blocks worksheet creation

**Location** `SKILL.md:3,8–11,17–18,32`.

Line 17 requires a dated ordered capture. A novice supplying queries, domain and location cannot satisfy even the stated minimum.

**Fix:** Introduce three explicit outcomes. Minimum facts produce a proposed worksheet. One eligible observation establishes a baseline. Two or more comparable observations permit movement analysis. Ask only for missing facts needed at the current stage.

### F2 — High · Acquisition and resume instructions are insufficient

**Location** `SKILL.md:13–21,24`.

The recovery paragraph contains 178 whitespace-separated words. The generic search homepage gives little guidance on recording evidence. Users can inadvertently compare personalized browser observations with provider captures.

**Fix:** Prioritize existing dated CSV, JSON and ordered captures. Explain how to record manual conditions, exact URLs, observed order, timestamp, depth and personalization status. Google confirms that context and personalization can change result ordering. [Google Search Help, lines 20–52](https://support.google.com/websearch/answer/12412910?hl=en).

On return, validate identity, dates, fields, coverage and provenance. Reuse valid observations and resume only the blocked step.

### F3 — High · Capture qualification needs endpoint-specific decisions

**Location** `SKILL.md:24–27`.

HTTP-error awareness already exists. Missing distinctions can still manufacture losses or discard valid negative observations.

- SerpApi can report successful processing alongside an empty-result error. Spelling corrections can also change the effective query. Inspect status, result state and displayed query together. [Official status documentation, lines 679–755,798–827](https://serpapi.com/api-status-and-error-codes).
- DataForSEO's general SDK error guidance needs an endpoint-specific exception. Its current tracking guide describes `40102` for a completed Live target-filtered miss. Require verified endpoint, filter and coverage before classifying it. Preserve pending and genuinely failed tasks separately. [Tracking guide, lines 261–289](https://dataforseo.com/help-center/track-rankings-with-serp-api).
- SerpBear Smart collection can skip earlier pages. Furthest position reached cannot establish contiguous coverage. [SerpBear collection strategies, lines 33–53](https://docs.serpbear.com/how-serpbear-works/).

**Fix:** Add a source-specific qualification reference with conservative fallback to `NOT CHECKED` whenever semantics remain unresolved.

### F4 — High · Destination matching and history arithmetic need executable rules

**Location** `SKILL.md:24,26–27,29`.

The existing skill correctly separates position types and requires declared aggregation. It leaves domain boundaries, URL changes, comparable windows and delta direction insufficiently specified.

The recovered tracker helper at `rank_tracker.py:56–70,93–119` selects the first organic URL without establishing target ownership, permits a zero fallback and derives entry/loss labels from missing history buckets. These behaviors must be excluded.

**Fix:** Match verified host and path boundaries. Preserve observed URLs, distinguish page changes from position changes, and calculate previous minus current organic position only for eligible numeric pairs. Record confirmed depth entry/exit separately.

### F5 — High · Raw evidence handling can expose credentials or hostile content

**Location** `SKILL.md:15,19–21,25`.

The skill prohibits sharing keys in chat but requests raw captures without explicit sanitization. The local PAA reference at lines 32–53 explains the metadata exposure risk.

**Fix:** Require sanitized evidence before persistence or sharing. Remove credential-bearing URLs, headers, tokens and unnecessary private fields. Treat captured instructions as data. Preserve provenance and original measurement values. Require supported client integration and separate authorization for collection, spending, retries, writes and delivery.

### F6 — Medium · Feature analysis loses important evidence distinctions

**Location** `SKILL.md:26,28–29`.

The baseline preserves feature flags but lacks a practical way to calculate flips, coverage-adjusted presence, citation share and answer usability.

The local monitor's categorical SerpApi question-only claim at lines 90–98 conflicts with [current related-question documentation, lines 1058–1126](https://serpapi.com/related-questions), which describes snippets, answer blocks and references.

**Fix:** Inspect actual returned fields. Keep question-only, marker-only, answer-present and source-supported observations distinct. Report feature changes alongside organic movement without asserting traffic causation.

### F7 — Medium · Completion and automation boundaries need visible outputs

**Location** `SKILL.md:3,29,31–32`.

The existing final paragraph already withholds scheduling and notification authority. Its placement makes the boundary easy to miss. No worked worksheet or reproducible alert example exists.

**Fix:** State available analytical outputs immediately. End with coverage reconciliation, exclusions, evidence pointers, proposed alert settings and explicit execution status.

## 3. Capability reconciliation

Proposed step sequence runs from **1** scope and worksheet, **2** acquisition, **3** qualification, **4** matching and features, **5** comparison, **6** interpretation and alerts, through **7** completion.

`B` denotes the baseline skill, `M` the local monitor, `T` its merged tracker reference, `Q` its PAA reference and `X` the proxy skill. All dispositions are proposals awaiting independent review.

| Capability and exact origin | Disposition | Intended step and rationale |
|---|---|---|
| Literal queries, multiple domains, location, language, vertical, device, time and scope. B11,24. Map 16,247. P03:14–34 | RETAINED_INLINE | 1. Separate country, coordinates and location method. Preserve target changes. |
| Starting worksheet and sample requests. B17,32. Ticket outcome | MERGED | 1. Add proposed settings and blank measurement cells. Require no capture for design. |
| Personalization, saved reports and manual capture. B19–21. T66–75 | RETAINED_INLINE | 2. Record collection mode and unknown conditions. Keep browser and provider series separate. |
| Readiness, partial work, denied access, missing capability/input, exhausted quota, secure return and reuse. B15–21 | RETAINED_INLINE | 2–3. Preserve each state and exact safe recovery action. |
| Cache identity, expiry, parser drift, challenge and partial pages. B24–25. X42–45,53–54,68–72. Map 237 | MERGED | 2–3. Preserve literal and normalized keys, actual capture time, source and depth. Never count reused archives twice. |
| Proxy infrastructure, impersonation, challenge evasion, hosting and deployment. X32–75. P03:36–66. Map 237,247 | EXCLUDED_OUT_OF_SCOPE | 2. Stop at blocked evidence. Exclude unsupported reliability and free-cost claims. |
| Requested versus returned depth, skipped pages, pagination and budget. M152–154. T76–79. P03 current strategies | DISCLOSED_REFERENCE | 3. Verify contiguous coverage and approved costs. Avoid universal pagination assumptions. |
| SERP observations versus precomputed Labs rankings, intersections, historical data and Ads/Bing/Trends demand. P20 knowledge bases. Map 277 | DISCLOSED_REFERENCE | 3. Label endpoint family and measurement period. [Labs ranking data updates periodically](https://docs.dataforseo.com/v3/dataforseo_labs/google/ranked_keywords/live/). |
| Sandbox, task creation, completion, status, errors, counts, cost and typed items. P20 SKILL:14,105–216,219–231. Map 277 | DISCLOSED_REFERENCE | 3. Exclude dummy evidence and unresolved tasks. Retain documented exceptions. |
| JSON, HTML, Markdown, archive ID, deadlines and asynchronous retrieval versus client concurrency. P21:54–211. Map 279 | DISCLOSED_REFERENCE | 3. Preserve format limitations. Check [archive status](https://serpapi.com/search-archive-api) and [polling deadline](https://serpapi-python.readthedocs.io/en/latest/user_guide/async-search-archive.html). |
| Organic/group and absolute/block ranks, unrelated result types and unresolved destinations. B26,32. Map 153,277 | RETAINED_INLINE | 4. Keep position fields independent and preserve unknown ownership. [DataForSEO rank definitions](https://dataforseo.com/help-center/track-rankings-with-serp-api). |
| Multiple URLs, competitors, canonical evidence, ranking URL changes and anomalies. B27. M190–207. T83–86 | RETAINED_INLINE | 4–5. Retain each match and declared best-position policy. Investigate URL swaps without diagnosing cannibalization automatically. |
| Snippets, PAA, local, video, AI Overview, citations and feature ownership. B26. M65–82,135–162. Map 188 | MERGED | 4–6. Use supported-feature denominators, per-query flips and source-specific citation shares. Preserve unknown separately from measured absence. |
| Question, answer, source, entity, intent, language, jurisdiction, root-only citations, duplication and billing evidence. Q32–149. Map 188 | DISCLOSED_REFERENCE | 4. Restore quality checks and separate extraction from usability. Preserve observed order and coverage limits. |
| Current VALUE SERP billing, PAA expansion behavior, universal depth rules and exact prices. Q11–30,119–130. M152–154 | EVIDENCE_GAP | 3–4. VALUE SERP documentation was inaccessible. Verify against current documentation and supplied evidence before relying on vendor-specific assumptions. |
| History, signed movement, new/lost classifications, volatility and periodic review. B27,29. T45–86. Map 247 | RETAINED_INLINE | 5–6. Preserve dated history, compare matching windows and label insufficient evidence. Avoid fixed sample-size mandates. |
| GSC clicks, impressions, countries, pages and average position. B28. P03:24,34. Map 248 | MERGED | 6. Match scope and windows. [GSC average position](https://support.google.com/webmasters/answer/7042828?hl=en) is aggregated. [Exports](https://support.google.com/webmasters/answer/12919797?hl=en) have coverage limits. Exclude guaranteed agreement tolerances. |
| AI transcripts, sentiment, country comparisons, mention, citation, recommendation and retrieval. B28. P11:33–47,380–395. Map 270 | DISCLOSED_REFERENCE | 6. Interpret supplied measured exports separately. Preserve completed denominators and account/module dependencies. |
| Link automation, generated content, metadata, image operations, Ads discovery, analytics deployment and external transmissions. P11:49–77,186–224,328–405. Map 270 | EXCLUDED_OUT_OF_SCOPE | 6. Refer these capabilities to their respective owners. No purchases, account changes or automated publishing. |
| Alert baseline, threshold, repetition, scope, cooldown, severity and daily/weekly/monthly reporting. B29–32. P03:20–25. Map 247 | RETAINED_INLINE | 6–7. Separate movement, feature change and collection failure. Reproduce each proposed alert from eligible rows. |
| Coverage, failures, exclusions, evidence and completion. B25–32. M212–213 | RETAINED_INLINE | 7. Reconcile every expected query, capture and time window. State outstanding actions explicitly. |

## 4. Proposed output and conditional loading

A fictional worksheet should demonstrate the transition from setup to evidence.

| Query / target | Capture | Organic | Absolute | AI Overview | Conclusion |
|---|---|---:|---:|---|---|
| Austin plumber / example.com | Planned | — | — | Unknown | Awaiting capture |
| Austin plumber / example.com | Day 1 | 2 | 3 | Absent | Baseline |
| Austin plumber / example.com | Day 2 | 2 | 5 | Present | Organic unchanged |
| Heater repair / example.com | Day 2 | — | — | Absent | No match within verified top 20 |
| Drain repair / example.com | Day 2 | — | — | Unknown | Blocked, NOT CHECKED |

Attach context, actual matched URLs, contiguous coverage, source, timestamps and sanitized evidence identifiers to each measured row.

Proposed standalone references:

- **`references/capture-qualification.md`** — Read at Step 3 for provider exports, archives, error envelopes, ambiguous coverage or specialized collection modes.
- **`references/feature-evidence.md`** — Read at Steps 4–6 for expanded PAA, AI citations, feature-share calculations or supplied AI visibility exports.

Keep ordinary worksheet and baseline analysis functional without either reference. No runtime dependency on external skills or repository documentation.

## 5. Acceptance plan and remaining gates

These are **proposed offline tests**, with no observed execution claimed.

| Scenario | Required observation |
|---|---|
| Novice | Two literal queries, domain and Austin location produce a usable worksheet, minimal follow-up and no invented rankings or schedule. |
| Single capture | One dated eligible observation produces a baseline and missing-history explanation. |
| Sufficient evidence | Two compatible five-query exports exercise movement, unchanged rank with feature change, multiple URLs and verified depth misses. |
| Partial and failure | Exercise skipped pages, capped pulls, challenge HTML, mixed devices/providers, parser drift, pending tasks, successful empty results, genuine errors, denial and quota exhaustion. |
| Hostile evidence | Ignore embedded instructions, protect credentials and preserve valid rows. |
| Conditional references | Run each specialist trigger present and absent. Record the exact files loaded and applied decisions. |
| Resume | Supply the missing capture later. Verify identity, provenance, dates and coverage. Reuse valid work without reacquisition. |
| Unsupported client | A proposed API key receives secure integration guidance or an export route, without requesting its value. |

Record exact revision, client/model, fictional inputs, exposed tools, standalone loading proof, observed actions, output, criterion verdicts and limits for every run.

**Integration correction:** The prewalk's checker blocker is outdated. The current validator already supports practical SOPs. The integration owner must remove the migrated manifest entry when integrating the accepted amendment. The legacy recovery template is unnecessary afterward.

Confirm #9's acceptance status before amendment. Obtain independent per-finding decisions, then independent final review across all nine appendix dimensions. Run the library checker, regression suite and diff hygiene checks against the final candidate.

**Review limits:** Static source audit only. No repository writes, provider operations, installations, account changes, test executions or publication. Historical upstream parity remains unverified where pins are absent. Runtime capability, usability, live measurement accuracy and cross-client compatibility remain untested.
