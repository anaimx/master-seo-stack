> This is the initial assessment. The [independent review](findings-review.md) records corrections. Use the [ticket checklist](README.md) for the consolidated findings.

# #36 — Maps visibility source audit

**Status — Pre-edit findings submitted for independent review.** The baseline contains sound measurement safeguards, but a novice cannot reliably progress from a business name to a defensible grid plan or interpret several common export failures. The proposed migration preserves the measurement rules and makes their application explicit.

## 1. Source-comparison record

**Repository** `anaimx/master-seo-stack`
**Working base** `0117e3378d3ccb5a8dbcbcf41ac1bc7c973b5b99`
**Legacy baseline** `9c482123c4ca5a1912446cd7ea8e2e4cc1d707d7`

The scoped Git comparison showed no differences between these revisions. The tracked folder contains only `skills/maps-visibility/SKILL.md` (B), lines 1–38. Its independently calculated canonical-LF SHA-256 matches `scripts/legacy_skills.json:46–48`.

`7bd532e45b0860f5832a0dfd594d37f6ec1022781717b4a866589bc86ee51cf0`

Repository evidence inspected includes the supplied `issue snapshot:1–150`, `docs/appendix-skill-authoring.md:1–152`, `docs/feature-map.md:22,68,139–143,159,167`, `THIRD_PARTY_NOTICES.md:1–23`, `docs/prerequisite-recovery.md:15–57,78–88`, `skills/local-seo/SKILL.md:24–29` and `scripts/check_library.py:264–288,338–365,435–462`.

### Historical pins — not current upstream parity

Inventory `ana-seo/references/sources.md@fd49df7c7e0da3e08e3e234b07728d285b918869`, supplied as `fd49df7:ana-seo/references/sources.md`, rows 31, 50, 80, 103, 122–124, 138, 176, 197, 216, 221 and 390.

**P04** [AgriciDaniel/claude-seo at b209a0976b2bf5b1363c537c2505a53c2680316f](https://github.com/AgriciDaniel/claude-seo/tree/b209a0976b2bf5b1363c537c2505a53c2680316f). The public `main` lookup returned the same commit. Inspected the following original files, comparing shared reference bodies against the local adaptation.

| Identifier | Repository path | Inspected lines |
|---|---|---|
| P4 | `skills/seo-maps/SKILL.md` v2.7.1 | 1–284 |
| G | `skills/seo/references/maps-geo-grid.md` | 1–155 |
| P | `skills/seo/references/maps-gbp-checklist.md` | 1–162 |
| F | `skills/seo/references/maps-free-apis.md` | 1–176 |
| E | `skills/seo/references/maps-api-endpoints.md` | 1–161 |
| S | `skills/seo/references/local-seo-signals.md` | 1–177 |
| L | `skills/seo/references/local-search-behavior.md` | 1–54 |
| Local | `skills/seo-local/SKILL.md` | 7,35–52,78–118,148–172,250–264 |

**P23** [iannuttall/seo at 534d90eb9f90fa954153c1c0031bb30293aff04f](https://github.com/iannuttall/seo/tree/534d90eb9f90fa954153c1c0031bb30293aff04f). Direct originals matched the cached `one23-audit-sources/p23-pin-{SKILL.md,research.mdx,next.mdx}` bodies by SHA-256.

| Repository path | Historical lines | [Current d46435f045ee5cf2f86ecec7828c8f4f8f2f3020](https://github.com/iannuttall/seo/tree/d46435f045ee5cf2f86ecec7828c8f4f8f2f3020) |
|---|---|---|
| `skills/seo/SKILL.md` | 1–105 | 28,42–56 |
| `apps/web/src/content/docs/research.mdx` (R) | 22–23,172–199,413–418 | 24–25,201–231,406–411 |
| `apps/web/src/content/docs/next.mdx` (N) | 114–126 | 169–181 |

The historical documentation **does exist at the pin**. Grid spacing, identity options and comparison principles survive. Current documentation computes usage estimates differently. The preliminary P23 HEAD is superseded.

### Local source bodies

Roots are `A=local-sources/source-set-A`, `O=local-sources/source-set-O`, `C=local-sources/source-set-C`. Entries below identify `L:<folder>/SKILL.md`, with SHA-256 prefixes identifying the full supplied inventory hashes. The nine accessible A/O alias pairs had matching normalized bodies after frontmatter removal.

| Source | Lines inspected | SHA-256 prefix |
|---|---|---|
| O/seo-maps v2.6.0 | 1–306 | `026c7d7a62bf5098` |
| A/teknik-golem | 1–38 | `dd322e2cbfd349a4` |
| A/local-business-extraction | 1–78 | `dd0f148f0e2889d5` |
| A/google-maps-scraper | 1–71 | `e96c7d3d32faae0c` |
| A/google-maps-browser-testing | 1–34 | `54e5551d1f87a227` |
| A/google-maps-url-resolution | 1–117 | `bada569bef81ef6b` |
| A/ctr-manipulation | 1–116 | `b21c6c26e85ef476` |
| A/fake-social-proof | 12–21,23–59 selected passages,66–75,99–105, operational headings | `8616fbc11df7a519` |
| A/market-cohort-selection | 1–143 | `41b3b3f55b488802` |
| A/seo-agency-competitive-analysis | 1–133 | `3ae3c147f87c45f5` |
| A/spec-map-recon | 1–78 | `346e98347d880abc` |

Additional inspected references, with independently calculated hash prefixes:

- O/`seo/references/` equivalents of G, P, F, E, S respectively, lines 1–164, 1–171, 1–207, 1–172, 1–177. Hashes `46df80c63741acbf`, `4da570adbb9fefa3`, `2eb2598bf5189f70`, `91f82bfbf28dd753`, `d08c4369f884072e`.
- A/`local-business-extraction/references/zero-cost-pilot-protocol.md:1–32` (`00fcbfce2a190130`) and `b2b-prospect-enrichment.md:1–65` (`09abbf5d6bc09bfc`).
- A/`teknik-golem/references/local-evidence-and-maps-boundaries.md:1–102` (T, `09e01abbff108894`). Direct byte hashing was denied for Golem. Approved text reads succeeded and reconstructed LF hashes were calculated, including the matching SKILL inventory hash.
- A/`search-delivery-runbook/references/dejan-evidence-contract.md:1–18`, `worked-delivery-example.md:72–82`, `templates/search-results-report.md:1–18,29–43` and `references/dejan-claim-ledger.jsonl:32–33,43–44`. The ledger confirms the practitioner evidence limitations. Original videos and underlying scans remain unverified.
- C/`seo-maps/SKILL.md` v1.9.6 (`9339b4d012e23070`), selected workflow and failure sections, plus differences in its five matching references. This older, uninventoried copy includes weaker verification and batching advice.
- A/URL-resolution and agency-analysis `references/rewrite-provenance.md` inspected. Their advertised original `source-snapshot/SKILL.md` files were absent in A. No original-expression parity claim.

### Current documentation and rights

Public documentation accessed **2026-12-12 UTC**, without provider execution.

- [Google Maps URLs](https://developers.google.com/maps/documentation/urls/get-started), updated December 2, lines 59–109, 373–374, and [Place IDs](https://developers.google.com/maps/documentation/places/web-service/place-id), updated November 19, lines 68–89,153–189. Search requires `api=1` and `query`. Unresolved IDs can fall back to query text. IDs can change.
- [Places policies](https://developers.google.com/maps/documentation/places/web-service/policies), updated December 9, lines 62–95. Storage exceptions depend on data and service. Attribution obligations remain applicable.
- [DataForSEO Maps Live](https://docs.dataforseo.com/v3/serp/google/maps/live/advanced/), lines 336–360,411–445, [queued tasks](https://docs.dataforseo.com/v3/serp/google/maps/task_post/), line 337, and [queued results](https://docs.dataforseo.com/v3/serp/google/maps/task_get/advanced/), lines 418–421. Live accepts one task per request. Queued submission permits batching. Group and absolute positions differ.
- [Business Listings](https://docs.dataforseo.com/v3/business_data/business_listings/search/live/), lines 328–343,439, and [Business Info](https://docs.dataforseo.com/v3/business_data/google/my_business_info/live/), line 491. Directory records and owner-verification fields have distinct meanings.
- [P23 research](https://seoskill.dev/docs/research), lines 141–142,272–289, [P23 next](https://seoskill.dev/docs/next), lines 245–256, and [Google local ranking guidance](https://support.google.com/business/answer/7091?hl=en), lines 56–68. No basis for universal field weights.

P04 declares MIT, with FLOW separately CC BY 4.0. P23 reports Apache-2.0. Local rights vary or remain undeclared. Retain methods in original English only. Exclude copied prose, code, fixtures, private infrastructure and third-party datasets. Current client capabilities, account-specific charges, export menus, other platforms’ retention rules and actual mobile behavior remain `UNVERIFIED_CURRENT`.

## 2. Numbered findings

1. **High — Intake blocks legitimate planning. B:3–20.** The owner must apparently supply technical identifiers and geometry before receiving help. Start with business, branch or service area, customer search and desired result. Offer a proposed design without pretending to have measurements. Request a dated selected-profile capture when identity verification becomes necessary.

2. **High — Rank evidence is underdefined. B:24,26–28.** Directory ordering, paid results, local packs and Maps positions can produce contradictory ranks. Require the product surface, literal and returned query, rank field, advertising treatment, inspected depth, zoom where applicable, and task completion. Preserve corrections, truncation and ambiguous matches separately.

3. **High — Geometry can be misapplied. B:25.** Neither radius interpretation nor point generation is demonstrated. Both G:23–30 and O/G:33–40 increase latitude with row index, conflicting with northwest-first output. Specify northern row first, coordinate validation, and side-versus-corner extent. Explain density, territory and cost trade-offs.

4. **High — Missingness safeguards need executable checks. B:26–28,34–38.** A queued task later returned, duplicate export or short inspection can inflate coverage or create false absences. Reconcile one final observation per planned point per query. Define empty denominators, insufficient depth, conflicting duplicates and unmatched comparison populations. The upstream G:107–117 illustration itself contains 27 top-three cells despite reporting 28.

5. **High — Recovery and authorization remain incomplete. B:14–20,24,38.** Generic recovery omits explicit resume validation and unsupported-client handling. Insert acquisition instructions beside relevant decisions. Preserve denial, quota and unknown error details. Require a fresh quote and confirmation before billable collection, retries or provider changes. Treat every supplied artifact as untrusted data.

6. **Medium — Place-link evidence can mislead. B:24,30.** The local URL skill warns against encoding IDs, but official guidance requires proper URL encoding and establishes no universal trailing-`=` failure. Preserve the original identifier exactly after decoding, encode parameter values once, and test an embedded ampersand. Separate fallback selection, rewritten URLs, shell-only renders, wrong entities and missing mobile evidence.

7. **Medium — Peer and review comparisons lack reproducible selection. B:28–29.** Undeclared exclusions, incomplete peer data and review sampling can distort conclusions. Record selection, distance, comparable fields, sample sizes, observation windows, response-rate denominator and unresolved discrepancies. Require corroboration before escalating anomaly flags.

8. **Medium — Deliverables and completion mix workflows. B:22–38.** Separate grid, profile/review and link paths. Return only requested artifacts with evidence, limitations and a concrete next action. Add a numerical example and exhaustive branch-specific exit checks. The heading names themselves are a style choice.

## 3. Capability reconciliation

Proposed steps are **1** choose task, **2** acquire and bind evidence, **3** design grid, **4** classify observations, **5** calculate and compare, **6** compare profiles and reviews, **7** verify links, **8** reconcile and hand off.

Disposition abbreviations expand to `RETAINED_INLINE` (I), `DISCLOSED_REFERENCE` (R), `MERGED` (M), `EXCLUDED_OUT_OF_SCOPE` (X) and `EVIDENCE_GAP` (G). Independent verdict **pending for every row**.

| Capability and origin | Disposition and intended location | Decision and evidence boundary |
|---|---|---|
| Purpose, modes, minimum facts, optional upgrades. B:1–20 | M 1–2 | Add ordinary requests and branch-specific starting evidence. |
| Recovery states, offline routes, secure setup, resume. B:14–20 | I 2,8 | Preserve six acquisition states, precise return materials, validated reuse and no secret requests. |
| **Map 22** P4:23–29, Local:78–172, B:24–29 | M 1,6 | Maps observations and matched comparisons remain here. Owner audit, website changes and citation corrections belong to local SEO. |
| **Map 68** R:175–199, N:114–126 | M 1,3,6 | Retain business context, relevant searches, service areas, ranked-peer discovery and owner proposals. |
| **Map 139** P4:70–101, G:13–65, B:10,25 | I 3 | Freeze identity, coordinates, orientation, spacing, radius, units, locale, device, time, depth and cost cap. Explain 3×3, 5×5 and 7×7 choices. |
| Coordinate calculation. G:17–42, B:25 | R 3 → `references/grid-design.md` | Small-area latitude and cosine correction, geodesic wide/polar/dateline cases, unique actual points, authoritative supplied coordinates. |
| Cost and acquisition. E:11–54, O/G:73–74, B:14,34 | M 2–4 | Restore estimate, authorization, actual costs, cached and queued evidence. Reject obsolete universal batching advice. |
| Cell classification. B:24–26, T:51–94 | I 4 | Preserve `found`, `not_found_within_depth`, `error`, `queued`, `identity_mismatch`, `unmeasured`. Separate completed misses from failures. |
| Coverage, distribution and weighting. G:69–140, B:27,38 | I 5 | Replace total-point scoring with eligible denominator, found-only mean and parallel unweighted results. Optional north-up display and directional gaps retain missing markers. |
| Historical comparisons. B:28, T:23–36,94 | I 5 | Match identity, query, grid, depth, language, market, device, provider, timing and cache. Separate incompatible snapshots. No causal inference. |
| **Map 140** P4:105–136,168–186, P:24–162, F:11–176, B:28 | R 6 → `references/profile-comparison.md` | Restore eligible radius cohort, distances, observed density where justified, categories, attributes, hours, description, site, review/photo medians and field-specific missingness. Claim status needs evidence. POIs and HTML are diagnostic only. |
| **Map 141** P4:140–164,190–204, S:69–152, B:29 | M 6 | Retain dated counts, velocity, distribution, sentiment, themes, responses, Google/Bing/Apple/OSM distinctions, optional review platforms and original/normalized name, address and phone. |
| **Map 142** Extraction:16–71, pilot:9–32, enrichment:49–65, scraper:52–71, browser:16–34, B:24 | M 2 | Preserve licensed core records, separate website enrichment, selected-panel identity, rating versus count, original URL, duplicate/failure reconciliation and pilot limits. Reject inferred ID equivalence. |
| **Map 143** URL:32–113, B:30 | R 7 → `references/place-links.md` | Preserve name, typed ID, documented search URL, locale/date, desktop/app evidence, timeout, variants and disagreement. Avoid undocumented literal-ID links. |
| **Map 159** CTR:57–106, social-proof:15–21,66–75,99–105 | M 6 | Compare segmented baselines, repetition, timing, available account/geography evidence and alternative explanations. No fraud verdict from thresholds. |
| **Map 167** Cohort:27–129, agency:36–106, recon:49–58 | M 6 | Document query universe, language, platform exclusions, independent discovery, omitted leaders and watchlist. Wider pricing/proof dossiers remain parent-owned. |
| Infrastructure, manipulation and unsupported claims. P4:208–236, T:38–41 | X 1,6,8 | Exclude schema generation, hosted automation, mandatory scoring, scraping/evasion, prospect harvesting, deceptive engagement, DBA and photo-ranking claims. |
| Current permissions, prices and field availability. B:24,29,38 | G 2,8 | Check applicable documentation when needed. Do not invent capability, retention rights, eligibility, quotas or unsupported fields. |
| Branch outputs, provenance and exhaustive completion. B:32–38 | I 8 | Reconcile every requested item, excluded state, source/time, cost and unresolved check. Distinguish proposed, measured, partial and verified outcomes. |

### Proposed worked example

A fictional 3×3 grid at depth ten returns ranks 1, 2, 3, 5 and 9, two completed misses, one failed request and one unmeasured point.

| Measure | Calculation |
|---|---|
| Measurement coverage | 7/9 = 77.8% |
| Observed top-three share | 3/7 = 42.9% |
| Appearance within depth | 5/7 = 71.4% |
| Mean found rank | 20/5 = 4.0 |

The result is partial. No territory-wide conclusion follows. With zero eligible cells, visibility shares are unavailable. With completed misses only, measured top-three share is zero and average found rank remains unavailable.

## 4. Required post-amendment observations

Use fictional offline data throughout. These are proposed tests, **not observed acceptance results**.

1. **Novice** — Bakery owner asks where they rank around town. Explain center and spacing, request minimum facts, offer a provisional plan and no fabricated ranks.
2. **Sufficient** — Complete grid, matched peers and fully evidenced place-link surfaces. Execute each requested branch without API setup. Reconcile every row.
3. **Partial and hostile** — Exercise the worked example, all-missing and all-miss grids, duplicate coordinates, conflicting ranks, shallow depth, paid items, corrected searches, mismatched branches, denied access, exhausted quota, malicious export instructions and incompatible historical grids.
4. **Conditional loading** — Exercise each proposed reference with its trigger present and absent. Verify northern orientation, radius interpretation, absent peer fields, URL fallback, rewritten URLs and desktop-only evidence.
5. **Resume** — Supply a previously missing cell, completed queued result or mobile capture. Validate provenance, identity, dates and coverage. Reuse valid work without duplicate collection.
6. **Unsupported integration** — Offer an API key in chat. Decline secret handling and provide a documented supported route or sanitized export alternative.

Record candidate hash, host/model, fixture, exact prompt, standalone files and tools exposed, actions, observed output, criterion verdicts and limitations.

## 5. Review and integration gates

The prewalk’s checker dependency is outdated. The current checker already supports practical SOP migration. The integration owner must remove the legacy manifest entry during migration and coordinate feature-map locator changes. Keep references reachable entirely within the skill folder.

Confirm #9’s acceptance gate before amendment. Require independent per-finding decisions and subsequent nine-dimension review. After authorized edits, run the library checker, unittest discovery, scoped scenarios and applicable Git whitespace checks.

**Audit limits:** Static source review only. No edits, installations, provider execution, live Maps tests, account changes, publication, commits or pushes. No independent acceptance or runtime compatibility claim.
