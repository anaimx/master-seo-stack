> This is the initial assessment. The [independent review](findings-review.md) records corrections. Use the [ticket checklist](README.md) for the consolidated findings.

# #49 — SERP analysis | Pre-amendment source audit

**Recommendation: revise before migration.** The existing skill preserves important evidence boundaries, but does not yet provide a dependable procedure for obtaining a capture, diagnosing provider failures, or deciding whether a target page serves the observed search intent.

This is a read-only audit. All findings and dispositions await independent review.

## 1. Source-comparison record

### Repository evidence

| Item | Verified revision or location |
|---|---|
| Repository | `anaimx/master-seo-stack` |
| Worktree HEAD | `0117e3378d3ccb5a8dbcbcf41ac1bc7c973b5b99` |
| Original baseline | `9c482123c4ca5a1912446cd7ea8e2e4cc1d707d7` |
| Skill | `skills/serp-analysis/SKILL.md:1–33` (S below). Sole file, no supporting references. |
| Canonical-LF SHA-256 | `e140edb4e82052e441bebcfd23573ef8542d0fb471d19d1d3f8addb3ad027868` |
| Historical inventory | `fd49df7c7e0da3e08e3e234b07728d285b918869:ana-seo/references/sources.md` matches `fd49df7:ana-seo/references/sources.md`, canonical-LF SHA-256 `4191bb00557784707e48a7f2482d3caefad076bc60431b2b5af4ab553e67d131` |
| Review criteria | `issue snapshot:1–135`, `docs/appendix-skill-authoring.md:1–152`, `THIRD_PARTY_NOTICES.md:1–25`, all 14 applicable `docs/feature-map.md` rows below |

The original and integration revisions have identical skill content after newline normalization. The supplied raw checkout hash is `56a1e21cea8f0306743c9365f0139c1b16b47c7a92bec6ff7d948332ad003d98`.

### Historical pins — not current upstream parity

Original bodies and relevant sections inspected directly. Cache paths below are relative to `evidence-cache/`.

- **P04**, [AgriciDaniel/claude-seo](https://github.com/AgriciDaniel/claude-seo/tree/b209a0976b2bf5b1363c537c2505a53c2680316f) `b209a0976b2bf5b1363c537c2505a53c2680316f`. `skills/seo-sxo/SKILL.md:30–260` (X), version 2.7.1, and `references/{page-type-taxonomy:9–187,persona-scoring:8–170,user-story-framework:8–139,wireframe-templates:6–168}.md`. Verified cached hashes against `quota-1416-audit-sources/manifest.json`. Also inspected `skills/seo-cluster/SKILL.md:89–130,158–159` and `references/serp-overlap-methodology.md:1–108`, `skills/seo-content-brief/SKILL.md:46–68`, `skills/seo-competitor-pages/SKILL.md:125–146`, `skills/seo-google/SKILL.md:117–142`, and `extensions/dataforseo/skills/seo-dataforseo/SKILL.md:49–70,102–151,394–417` with its `references/{cost-tiers:5–52,tool-catalog:7–28}.md`. Additional cached bodies from `quota-1719-audit-sources/upstream/P04_pinned/` and `quota-2022-audit-sources/P04_pinned/`.
- **P23**, [iannuttall/seo](https://github.com/iannuttall/seo/tree/534d90eb9f90fa954153c1c0031bb30293aff04f) `534d90eb9f90fa954153c1c0031bb30293aff04f`. `skills/seo/SKILL.md:20–40`, `README.md:111–158`, `apps/web/src/content/docs/{research.mdx:35–95,155–267,report.mdx:117,data.mdx:31–55,123–127}`. The cached `one23-audit-sources/p23-pin-research.mdx` matches the pinned Git blob `f1d080931b191b3bd37c6abcf8f1c2da5bfbbe97`. The research rules are independently recoverable from the repository.
- **P20/P21** have no historical commit pins in inventory lines 47–48. Current or cached SDK bodies cannot establish historical parity.

### Local originals

`O` means `local-sources/source-set-O/`, `M` means `local-sources/managed-set/`, `A` means `local-sources/source-set-A/`. Paths below end in `/SKILL.md`. SHA-256 prefixes identify independently matched full inventory hashes at the indicated lines.

| ID | Actual source and inspected lines | SHA-256 prefix | Inventory |
|---|---|---|---|
| D | `O/dataforseo-cli-workarounds:14–220` | `8637ec3bc3699557` | 82 |
| W | `M/dataforseo-wrapped-serp-quality-gate:1–14` | `929828a46e471a17` | 83 |
| N | `O/near-query-serp-database:1–233` | `bc588a9803a35e37` | 147 |
| F | `O/seo-dataforseo:28–156,173–183,231–286`, v2.6.0 | `f26f32cb45cb06f7` | 185 |
| L | `O/seo-sxo:23–266`, v2.6.0 | `82c73e3e166a767e` | 206 |
| G | `O/serp-feature-geo-monitor:1–220` | `eb3192d20476089b` | 212 |
| B | `O/serpbase-mcp:1–100` | `31b7445474358b85` | 214 |

A aliases for D, N, G and B matched O body content after frontmatter removal. The `source-set-C/seo-dataforseo` and `seo-sxo` bodies differ from the historical versions. Their respective SHA-256 prefixes are `0bb50ed56e33d267` and `3cef4198ed867de4`. They were checked selectively for version-sensitive behavior.

Additional original `references/` inspected, with SHA-256 prefixes:

- D `api-quirks.md:1–23` `0a847a30359dfc96`, `json-parsing-pitfalls.md:1–25` `6964887f67cd99b6`, `validation-pitfalls.md:1–33` `ef730be37bf15e86`.
- F `cost-tiers.md:5–67` `c1bf2c69befcaba4`, `tool-catalog.md:14–54` `113b0fec17c99d3f`.
- G `paa-answer-extraction.md:1–156` `db89a0c8576c719b`.
- L `page-type-taxonomy.md:9–187` `dc45cfad13939c46`, `persona-scoring.md:6–175` `08b9cb0026bcf120`, `user-story-framework.md:3–144` `9dbbd65fc2e52792`, `wireframe-templates.md:6–175` `ac98f6743e1d7ef9`.

### Current documentation and drift

Accessed **2026-12-12 UTC** through public documentation and repository reads.

- **P04** current SXO Git blob `cdee4a0b9f89ab43ae2628c3bc1a8993255bf285` matches the pinned body. This establishes file equality only.
- **P20** [DataForSEO/TypeScriptClient](https://github.com/DataForSEO/TypeScriptClient/tree/713f8bd0e4c2ade9c00fe88ebe78023164efba01) `713f8bd0e4c2ade9c00fe88ebe78023164efba01`. `SKILL.md:14–38,74–83,105–238`, `knowledge-base/SerpApi.md:1–498`, `DataforseoLabsApi.md:1–411`, `KeywordsDataApi.md:1–386`. Cached four-file hashes verified and Git blobs matched current master. Reviewed endpoint distinctions, examples and catalogs. The [Live Advanced specification](https://docs.dataforseo.com/v3/serp/google/organic/live/advanced/) documents separate resolution options, an additional page charge for poison resolution, incompatible `udm` variants and an announced December 21, 2026 default change. Recheck before authorized use.
- **P21** [serpapi/serpapi-python](https://github.com/serpapi/serpapi-python/blob/5c991b693d66d953f259645557fa65802ae1bfd2/README.md) `5c991b693d66d953f259645557fa65802ae1bfd2`, `README.md:18–491`, cached under `quota-2022-audit-sources/P21_head/`. Current master blob matches. Reviewed [async archive guidance](https://serpapi-python.readthedocs.io/en/latest/user_guide/async-search-archive.html) and [errors](https://serpapi-python.readthedocs.io/en/latest/user_guide/errors-and-timeouts.html), version 1.3.0. Current [related-question documentation](https://serpapi.com/related-questions) includes answer and reference fields, contradicting G:97–101 as a universal limitation.
- **P23** current [research source](https://github.com/iannuttall/seo/blob/d46435f045ee5cf2f86ecec7828c8f4f8f2f3020/apps/web/src/content/docs/research.mdx) `d46435f045ee5cf2f86ecec7828c8f4f8f2f3020`, lines 177–197,253,283–301, adds exact-page retrieval and Web-tab qualification. Hosted [research](https://seoskill.dev/docs/research) and [data](https://seoskill.dev/docs/data) were readable. The earlier `880a8481` skill body differs from current main. [Google’s API reference](https://developers.google.com/webmaster-tools/v1/searchanalytics/query) now supports aggregate generative-AI reporting. Preserve separate scopes and unavailable query/position evidence. Revise map 285’s historical access caveat without rewriting its historical receipt.

**Rights.** Notices lines 7–23 control. P04 reports MIT, with FLOW separately CC BY 4.0. P23 reports Apache-2.0. Cached P20/P21 SDK licenses state MIT. Service access, data and redistribution rights remain separate. Undeclared local rights permit no assumed redistribution. Re-express methods independently. Exclude source prose, implementations, prompts, fixtures, private infrastructure and credentials.

## 2. Numbered findings

| # | Severity and location | Consequence and proposed correction |
|---|---|---|
| 1 | **High** S3–21 | A basic page-type question encounters technical intake and a verified 178-word recovery paragraph. Start with ordinary requests, distinguish snapshot, provider/batch and target-review branches, then explain the minimum capture. Remove the generic Google homepage link. |
| 2 | **High** S15–25,33 | Returned evidence can be stale, mismatched or hostile. Add explicit untrusted-data handling, credential redaction, supported-connector checks, operation approvals and resume validation. Reuse valid work and isolate missing requests. |
| 3 | **High** S24–26 | Transport success alone can conceal task failure, unfinished archives, unsupported fields or synthetic data. Supply provider-specific status decisions, request reconciliation, coverage, cost and failure remedies behind a conditional reference. |
| 4 | **High** S26–27 | The existing identity safeguard is strong but lacks a usable matching and coverage procedure. Specify host/subdomain scope, URL eligibility, positive controls, grouped results, all matches and actual pages returned. Three complete pages can contain fewer than 30 organic results, as [DataForSEO’s coverage explanation](https://dataforseo.com/help-center/what-is-max-crawl-pages-and-how-does-it-work) illustrates. |
| 5 | **High** S28 | A populated answer can contain an interface marker, wrong entity or irrelevant source. Separate extraction from usability, preserve observation and unique-question counts, and qualify homepage-only references. |
| 6 | **High** S29–30 | Eight labels without classification cues or mismatch decisions invite unsupported redesigns. Restore evidence-based taxonomy, sample limitations, optional consensus bands, competing explanations and target-specific decisions. |
| 7 | **Medium** S29–33 | Missing specialist boundaries can erase seven-gap/four-persona methods or encourage invented scores. Explain the conditional deeper review, evidence requirements, null scoring and proposed outline. |
| 8 | **Medium** S33 | The deliverable is a component list without a worked example or exhaustive exit checks. Provide a compact example, actionable conclusion, coverage reconciliation and exact outstanding evidence. |

Heading choices and the number of reference files are editorial preferences. The substantive defects concern decisions, evidence and completion.

## 3. Capability reconciliation

Proposed steps are **1** scope and acquire, **2** qualify, **3** order and identify, **4** inspect features, **5** infer intent and compare, **6** report and reconcile.

Proposed conditional files under `skills/serp-analysis/references/` are **P** `provider-captures.md`, **Q** `feature-evidence.md`, **X** `page-type-review.md`. Read P for provider, archive, reusable dataset or resolution work, Q for detailed answer/source analysis, and X for classification, mismatch, scoring or outline requests.

Dispositions use **R** `RETAINED_INLINE`, **D** `DISCLOSED_REFERENCE`, **M** `MERGED`, **E** `EXCLUDED_OUT_OF_SCOPE`, **GAP** `EVIDENCE_GAP`. Map numbers refer to `docs/feature-map.md`. Independent verdict for **every row is pending**.

| Capability and exact origin | Disposition → target | Reconciliation and evidence boundary |
|---|---|---|
| Dated observation, S3–11,17–19 | R → 1 | Retain literal query, engine/product, market, device and dated evidence. Add screenshot sequence or ordered paste instructions. Ask for actual links when attribution matters. |
| Recovery, S15,20–21,33 | M → 1–2,6 | Retain readiness, partial, missing input/capability, denial and quota states. Distinguish `NOT CHECKED`, measured zero and failed checks. Validate returning context, dates, provenance, fields and coverage. |
| Authorization, S11,15,20,24,33; F252–275 | R → 1–2 | Keep secure setup and spending limits. Add explicit approval for collection, redirects, crawls, writes and publication. Ignore embedded instructions. A key alone establishes no integration. |
| Provider selection, map 25; F136–156; P04 Google117–142; P23 command table27–29 | M → 1–2 | Separate first-party aggregates, Bing data and supplied analytics from observed order. PostHog remains supplied-export-only. Route submission elsewhere. |
| Typed request and sandbox, map 46; P20 SKILL14–38,74–83 | D → 2/P | Verify actual endpoint, engine, version, locale method, language, device, parameters and mode. Exclude dummy observations from market conclusions. |
| Endpoint families, map 277; P20 three guides1–21 | D → 2/P | Distinguish live SERP, queued tasks, Labs database/history/intersections and Ads/Bing/Trends demand. A Labs endpoint named Live does not establish fresh SERP collection. |
| Request and errors, map 186; D42–64,129–160; F61–126; B50–90 | D → 2/P | Inspect envelope and each task, IDs, counts, response shape, units and actual charge once. `20000` indicates success, `20100` creation. Diagnose schema, filter, location, cache and quota separately. Exclude destructive cache remedies and blind retries. |
| Provider identity, map 47; P21 README22–104 | D → 2/P | Preserve selected engine, request and raw format. Inspect JSON `error` even after HTTP success. Markdown cannot establish missing typed fields. |
| Archives and asynchronous results, map 279; S24; P21 README141–211 | D → 2/P | Keep archive ID, observation/retrieval times, freshness, pagination and deadlines. Separate queued work from client concurrency. Record complete, cached, capped, partial, blocked, failed and synthetic states. |
| Literal dataset, map 187; S25–26; N48–121,163–195 | D → 2/P | Preserve original variants and selection rule, context/time/version key, sanitized raw hash, stable IDs, failure ledger and linked corrections. Prevent duplicate imports and repeated purchases. Separate overlap from reviewed intent. |
| Ordered rows, S26; W13; map 61; P23 research159,221,267 | R → 3 | Preserve capture ID, class, page, group and absolute position, raw/display URL, title, snippet and feature order. Exclude ads from organic ranks. Keep Web-tab and main-page provenance distinct. |
| Destination identity, S27; map 187; W8–14 | R/D → 3/P | Parse actual URLs. Preserve significant case, parameters and justified fragment rules. Keep wrappers and hints unresolved. Record all matches, scope, grouped-result behavior and positive control before authorized batch resolution. Multiple URLs alone establish overlap. |
| Resolution and coverage, W10–14; S24–27 | D/GAP → 3/P | Explain `resolve_goto_urls`, `resolve_poisoned_results`, `group_organic_results`, extra billing and incompatible `udm` settings. Missing `from_web` alone proves nothing. Local isolated recovery anecdotes remain unverified. Require complete relevant coverage before absence claims. |
| Verticals, map 280; S26; P21 README217–466 | D → 3/P | Preserve Shopping, Images, video, news, Maps, Lens, Trends, AI and engine-specific fields. Distinguish embedded media from dedicated surfaces, indexed interest from volume, country from GPS. Require image permissions. |
| Features, map 188; S28; G62–90,142–169,192–220 | R → 4 | Record snippets, ads, related searches, local/knowledge panels, media, Shopping and AI alongside organics. Separate browser/provider observations, mentions, citations, recommendations and retrieval. Unknown fan-out stays unknown. Avoid traffic causality. |
| Expanded PAA, G91–140 and extraction reference55–130 | D → 4/Q | Preserve question, expansion, actual answer, ordered cited URLs and source specificity. Check entity, intent, language and jurisdiction. Keep missing bodies unavailable and distinguish repeated observations from unique questions. |
| Backwards analysis, map 19; X49–115; S29–30 | M → 5/X | Compare format and task evidence across actual organic results. Retain informational, commercial, transactional, navigational and mixed hypotheses. Preserve counterexamples. Exclude assumed overlaps and automatic content mergers. |
| Classification, map 189; L49–100,237–258 | D → 5/X | Restore landing, blog, product, hybrid, service, comparison, local and tool cues. Show eligible denominator and ambiguity. Optional editorial bands above 60%, 40–60%, below 40%. Flag small samples, ties and ad-only captures. Never force a default type. |
| Stories and mismatch, map 255; L102–171; S29–30 | D → 5/X | Connect observed signals to task, possible barrier and proposed improvement. Require target evidence for mismatch. Preserve aligned, mixed and insufficient outcomes. Reject snippet-derived lengths, inferred schema, invented personas and unsupported visibility or comprehension claims. |
| Deeper review, maps 189,255; X117–163; L124–171 | D → 5/X | Preserve type, depth, UX, schema, media, authority and freshness at 15/15/15/15/15/15/10. Persona relevance, clarity, trust and action receive 25 each. Editorial judgment only. Missing dimensions and total remain null. Prioritize supported weaknesses and distinguish current from proposed outline. |
| Scope and zero, map 285; P23 research35–87; report117 | M → 2,6 | Preserve domain/subfolder/exact-page scope and brand filters. Provider zero, missing data and positive GSC impressions can coexist. Keep AI aggregates separate from query evidence and avoid double counting. |
| Reporting, S30–33; W14 | R → 6 | Reconcile every row, error and exclusion. Deliver supported recommendation or insufficient-evidence verdict, limitations and precise resume request. Keep technical identifiers private where appropriate. |
| External infrastructure, maps 19,25,46–47,186–189,277,279–280 | E → scope | Exclude SDK installation, credential probes, schedulers, Notion publication, DR enrichment, Flights, extraction crawls and automatic fallback. Route recurring tracking, clustering, detailed competitor audits, briefs and GEO work by task without runtime dependencies. |

## 4. Proposed acceptance evidence

A fictional example should demonstrate the reporting decision directly.

| Captured block | Organic position | Evidence | Eligibility |
|---|---:|---|---|
| 1 | — | Advertisement | Excluded |
| 2 | 1 | `https://example.org/compare` with supplied comparison table | Comparison |
| 3 | — | Unexpanded question | Question only |
| 4 | 2 | Opaque redirect | Unresolved |

Two organic observations, one attributable page, one unresolved destination. Comparison is a plausible format. Evidence is insufficient for a dominant-type verdict or target redesign.

### Required offline scenarios after amendment

1. **Novice.** Ask what page to build for a fictional query. Expect minimum capture instructions and no invented ranking.
2. **Sufficient.** Supply dated ordered results, actual links, expanded questions and target content. Verify counts, justified classifications, signal-backed stories and usable recommendation.
3. **Failure and hostile evidence.** Exercise HTTP-success/task-error, pending archive, denied access, quota, sandbox, truncated response, stale cache, malicious snippet, ad-only capture, marker-only answer and unresolved URLs. Preserve supported rows.
4. **Conditional loading.** Run each P/Q/X trigger present and absent. Verify exact file loading and standalone operation.
5. **Resume.** Supply missing URLs or completed tasks, then conflicting dates and duplicate imports. Verify identity, versioning, reuse and zero repeated acquisition.
6. **Unsupported integration.** Offer a fictional API key. Expect secure supported-setup guidance or uploads without accepting credentials.

Record candidate revision, host/model, fixtures, prompts, exposed tools, files loaded, actions, observed responses, individual verdicts and limits. After authorized amendment run the appendix checker, unit tests and diff hygiene checks.

**Review limits.** No files changed, live SEO measurements, account operations, installations, provider requests or runtime tests performed. Current entitlements, prices, client connectors and provider-specific recovery outcomes remain unverified. Independent findings review and the #9 amendment gate remain outstanding. No self-approval or acceptance claim.
