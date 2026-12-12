> This is the initial assessment. The [independent review](findings-review.md) records corrections. Use the [ticket checklist](README.md) for the consolidated findings.

# Ticket #55 — Web-performance source audit

**Recommendation — REVISE before amendment.** The existing skill has a sound diagnostic foundation. Its principal weaknesses are evidence acquisition, interpretation of incomplete measurements, reproducible comparisons and guidance for users who cannot already produce a performance trace.

This is a read-only pre-edit submission. Independent findings review remains pending.

## 1. Scope and provenance

| Item | Verified evidence |
|---|---|
| Repository | `anaimx/master-seo-stack` |
| Working revision | `0117e3378d3ccb5a8dbcbcf41ac1bc7c973b5b99`, confirmed locally |
| Legacy baseline | `9c482123c4ca5a1912446cd7ea8e2e4cc1d707d7` |
| Complete runtime folder | `skills/web-performance/SKILL.md:1–33`. No supporting files or cross-folder runtime references |
| Raw SHA-256 | `982f25ee7c8a96bfd7ae62abf1e4cad44331650710bea1f181e826b750ef30a2` |
| Canonical-LF SHA-256 | `d1f2d339701eb256990e8e0497daa454d05dcaf0eefb5cb48afc14cfc084999f` |
| Review requirements | Supplied `issue snapshot`, `docs/appendix-skill-authoring.md`, mapped rows below and `THIRD_PARTY_NOTICES.md:1–25` |
| Historical verification | `verification/a-review.md:32,102` confirms static acceptance with no direct native semantic exercise of this skill in that review |

### Historical pins and actual source reads

**HISTORICAL PIN — current upstream parity remains a separate question.** Inventory `fd49df7c7e0da3e08e3e234b07728d285b918869:ana-seo/references/sources.md`, supplied locally as `fd49df7:ana-seo/references/sources.md`.

- **P04**, inventory line 31. [AgriciDaniel/claude-seo at b209a0976b2bf5b1363c537c2505a53c2680316f](https://github.com/AgriciDaniel/claude-seo/blob/b209a0976b2bf5b1363c537c2505a53c2680316f/skills/seo-google/SKILL.md), `skills/seo-google/SKILL.md:1–393`, version 2.7.1. Read cached pinned original under `evidence-cache/quota-2022-audit-sources/P04_pinned/`. Its cached `P04_head` counterpart and the `quota-1719-audit-sources/upstream/P04_pinned` copy share SHA-256 `7039b8435302bd6304837548966a3b85b8975d66d11016cfab9cc368deaa9d2c`. Relevant sections 86–113, 306–335, 359–393.
- **P05**, inventory line 32. Historical README unpinned. The prewalk’s `076105716b4aeb39f602661c4d3b1ba122430a20` snapshot was inaccessible through public documentation retrieval. Current README and supporting guides inspected separately.
- **P08**, inventory line 35. Historical README unpinned. Read cached `quota-2022-audit-sources/P08_head/README.md:1–290`, relevant sections 19–97, 153–233, 268–290, and `LICENSE:1–6`. Cached metadata lines 16–20 identify [68121fce12176905fa74b2b763c765ad11a74948](https://github.com/viasite/site-audit-seo/blob/68121fce12176905fa74b2b763c765ad11a74948/README.md). README SHA-256 `6c595fbfb4412603b4520b82d9eafa56213e070192007c0a1318faf0b83e3dd0`.

Cache paths above are relative to `repository/`.

### Local method evidence

`A` = `local-sources/source-set-A/`, `O` = `local-sources/source-set-O/`, `C` = `local-sources/source-set-C/`. Each row identifies `<root>/<name>/SKILL.md`. Independently computed hashes match the indicated historical inventory entries.

| Local method | Inspected lines | Inventory line and SHA-256 |
|---|---:|---|
| A/benchmark-checklist | 1–49 | 60 `e9ce71c8e5912d1f84e49a65b9ec5a00d00cd224cbb3d862019f13d36b39fa6d` |
| A/browser-skill | 1–125 | 64 `5ffa45598b44cc43756b666c4f90efca96ba2cc5f9942a5009a694d262cf1bd1` |
| A/cloudflare-web-perf | 1–209 | 71 `9100e0b35fb282e8ced534fc5dacd119afc5c67e7d570f5e59bad1bbbc18f12c` |
| A/core-web-vitals | 1–136 | 77 `b68d1f4358fe09d3251e91c3488cdb418bd42385b8a572a3c4c397a2c2300c5b` |
| A/core-web-vitals-perf | 1–117 | 78 `56b6809e5c308a545b9beb6d05bc3025f72e40bf289f529ab690a1764e8f87b5` |
| A/google-site-metrics | 1–72 | 126 `002b4c79beaa54c3fe4af427920eb0bc11b67b891713c9f60da12629c1f65130` |
| A/google-webmaster-tools | 1–65 | 128 `94d260cebed395dad8bf4987120a4560128ccf5d1e0a5bac257c24d951c35d99` |
| A/local-web-quality-audit | 1–55 | 140 `44aa7db4d044afeb124fcc93a184431a642f87a51688c47bf403afbe9533ce8f` |
| O/seo-google | 1–379 | 192 `3bfa53060147fb561f2e0c1501d365bc2c35c8bf84486625f0edae51535beb26` |

The four duplicated A/O methods have matching bodies after frontmatter removal. `C/seo-google` is a different version, 1.9.6, SHA-256 `8a6cea49a845aff9f2714d71d7d06581657a47082ef6d5c79be62a593c80478d`. Relevant sections 15–38, 103–132, 334–365 were compared with the inventory’s O version 2.6.0.

**Supporting references inspected** below use SHA-256 prefixes for identification. Their individual historical hashes were absent from the inventory.

| Directory under local roots | Files, lines and hash prefixes |
|---|---|
| A/core-web-vitals/references | `LCP.md:1–229` `7b2ffbb94f47`, `INP.md:1–137` `8490e6bad09f`, `CLS.md:1–132` `7d1508052add`, `MEASUREMENT.md:1–118` `86c63772ff71`, `RUM.md:1–93` `be221fde6bf5` |
| A/browser-skill/references | `debugging.md:1–148` `0e68029247c3`, `extraction.md:1–50` `29dea6ef2e43` |
| O/seo-google/references | `pagespeed-crux-api.md:1–154` `97118f6407a9`, `crux-history-api.md:1–68` `f3c1199b9023`, `search-console-api.md:1–166` `8319e0458cbf`, `ga4-data-api.md:1–188` `dd03b89d9a4d`. Last two reviewed for relevant prose and scope, excluding fenced examples |
| C/seo-google/references | `pagespeed-crux-api.md:1–204` `14d3fa5cbe7d` |

`A/core-web-vitals/upstream.json:1–65` additionally identifies [Addy Osmani’s pinned 2.0 original](https://github.com/addyosmani/web-quality-skills/blob/afa8da942115f2961fdbfa80807ea0b232ff6c00/skills/core-web-vitals/SKILL.md). Inspected its metric, navigation and framework sections, associated [LCP](https://github.com/addyosmani/web-quality-skills/blob/afa8da942115f2961fdbfa80807ea0b232ff6c00/skills/core-web-vitals/references/LCP.md), [INP](https://github.com/addyosmani/web-quality-skills/blob/afa8da942115f2961fdbfa80807ea0b232ff6c00/skills/core-web-vitals/references/INP.md), [CLS](https://github.com/addyosmani/web-quality-skills/blob/afa8da942115f2961fdbfa80807ea0b232ff6c00/skills/core-web-vitals/references/CLS.md), [measurement](https://github.com/addyosmani/web-quality-skills/blob/afa8da942115f2961fdbfa80807ea0b232ff6c00/skills/performance/references/MEASUREMENT.md) and [RUM](https://github.com/addyosmani/web-quality-skills/blob/afa8da942115f2961fdbfa80807ea0b232ff6c00/skills/performance/references/RUM.md) methods. Local adaptations strengthen capability and permission checks.

### Current documentation and rights

Public documentation inspected **2026-12-12 UTC**. Mutable sources establish documented behavior only.

- P04 [current skill](https://github.com/AgriciDaniel/claude-seo/blob/main/skills/seo-google/SKILL.md), PageSpeed and technical notes, [daily reference](https://github.com/AgriciDaniel/claude-seo/blob/main/skills/seo-google/references/pagespeed-crux-api.md) and [history reference](https://github.com/AgriciDaniel/claude-seo/blob/main/skills/seo-google/references/crux-history-api.md). Pinned reference bodies were inaccessible. Current HEAD identity remains `UNVERIFIED_CURRENT`.
- P05 [README](https://github.com/GoogleChrome/lighthouse/blob/main/readme.md), CLI, lifecycle, reporting and FAQ sections, [programmatic operation](https://github.com/GoogleChrome/lighthouse/blob/main/docs/readme.md), [variability](https://github.com/GoogleChrome/lighthouse/blob/main/docs/variability.md) and [throttling](https://github.com/GoogleChrome/lighthouse/blob/main/docs/throttling.md). The programmatic instructions reside in the linked documentation.
- P08 [mutable README](https://github.com/viasite/site-audit-seo/blob/master/README.md) confirms the optional preset and historical field list. Exact current revision remains unverified.

`THIRD_PARTY_NOTICES.md:7–18,21–25` governs reuse. P04 reports MIT with separate FLOW CC BY 4.0 material. P05’s [current license](https://github.com/GoogleChrome/lighthouse/blob/main/LICENSE) identifies Apache-2.0. P08’s cached license identifies AGPLv3, while individual file scope remains unverified. Local MIT declarations and absent declarations confer no blanket redistribution permission. Retain methods in original English only. Exclude third-party prose, code, configurations, templates, fixtures, assets and infrastructure.

## 2. Numbered findings

### 1. High — Novices cannot reliably select the evidence route

**Location:** `SKILL.md:3,8–21`.

The opening requires numerous technical parameters before explaining which evidence answers the question. Line 15 contains 178 whitespace-separated words, correcting the prewalk’s 144-word estimate. The minimum-input paragraph simultaneously requires an audit and permits proceeding without one.

**Impact:** Someone reporting a slow mobile homepage can receive an unnecessary engineering questionnaire.

**Correction:** Start with the affected page or build, symptom, device and relevant state. Offer realistic loading and delayed-click requests. Route slow content, unresponsive controls, unexpected movement, report interpretation and regression verification separately. Without measurements, deliver a capture plan.

### 2. High — Capture and recovery safeguards are incomplete

**Location:** `SKILL.md:15–25,33`.

The baseline permits uploads and acknowledges private pages, but omits capture timing, sensitive artifact handling, hostile instructions, incomplete recordings and resume validation.

**Impact:** An assistant could misread a truncated request log, disclose private data or reload an unsaved workflow.

**Correction:** Prefer existing sanitized reports. For authorized collection, explain [recording load versus runtime performance](https://developer.chrome.com/docs/devtools/performance/reference) and [saving traces](https://developer.chrome.com/docs/devtools/performance/save-trace). Record before reproduction, inspect coverage and exclude unnecessary source content. Preserve unfinished forms and consent. Require actual recording capability. Validate returning evidence and reuse earlier valid work.

### 3. High — Field interpretation needs explicit decision rules

**Location:** `SKILL.md:18–25,30`.

The scope and thresholds are sound. Missing details can still produce incorrect route-level or deployment claims.

**Correction:** Preserve URL, origin, grouped URLs, form factor, population, collection dates and retrieval time separately. [Google’s CrUX error guide](https://developer.chrome.com/docs/crux/guides/crux-api) identifies wrong origin, discoverability and insufficient samples as possible explanations for a data-not-found 404. A traffic-only diagnosis is unjustified.

[PSI documentation](https://developers.google.com/speed/docs/insights/v5/about) permits an overall pass with insufficient INP when LCP and CLS qualify. Preserve that displayed assessment while marking INP unavailable. Missing LCP or CLS prevents assessment.

[CrUX History](https://developer.chrome.com/docs/crux/history-api) currently documents 25 default weekly periods, up to 40, overlapping 28-day windows and missing-value markers. Historical references describe a 25-period ceiling and Sunday ending, which should be superseded by returned dates. [PSI API documentation](https://developers.google.com/speed/docs/insights/v5/get-started) announces planned removal of field data. Inspect actual responses.

### 4. High — Comparisons can produce false improvement claims

**Location:** `SKILL.md:25,30,33`.

Requiring identical revisions across a code-change comparison is ambiguous. Simulated Lighthouse metrics can also differ from their underlying unthrottled trace.

**Impact:** A favorable run, changed workload or failed interaction could appear to establish a successful repair.

**Correction:** Pin each condition’s revision separately. Match every other material condition. Use three or more equivalent runs per condition for descriptive lab comparisons and five alternating runs per side for formal benchmark decisions, following `MEASUREMENT.md:68–81` and `benchmark-checklist:31–45`. Report median, range, failures and noise. Verify completed work, component contribution and plausible end-to-end savings. Keep separate profiling runs outside reported timings.

### 5. Medium — Specialist decisions lack sufficient conditions

**Location:** `SKILL.md:26–30`.

The metric phases are useful. Framework compatibility, post-load scenarios and speculative navigation safeguards need clearer triggers.

**Correction:** Require version, router and implementation evidence before framework-specific advice. For subsequent journeys, distinguish actual [bfcache restoration](https://web.dev/articles/bfcache) from eligibility. Exclude sensitive, expensive, checkout, logout and state-changing destinations. Verify browser support, prediction accuracy, transferred bytes, server load, freshness and [prerender activation behavior](https://developer.chrome.com/docs/web-platform/prerender-pages).

### 6. Medium — Delivery and completion are underspecified

**Location:** `SKILL.md:30–33`.

The output paragraph names components without demonstrating a usable decision or exhaustive accounting.

**Correction:** Include a fictional worked example and exit checks covering every requested target, measurement, limitation, proposed repair, authorization and verification state.

## 3. Capability reconciliation

All dispositions below are **proposed**. Independent verdicts remain pending for every row. `B` denotes baseline skill lines and `M` denotes feature-map lines.

| Capability and exact origin | Disposition | Intended SOP step and rationale |
|---|---|---|
| Purpose, scope and objective, B3–11 | RETAINED_INLINE | 1. Start with symptom and affected journey. Separate advice, diagnosis and authorized changes. |
| Minimum facts, optional evidence, B11–21 | MERGED | 1–2. Accept incomplete requests. Collect detailed environment only for dependent conclusions. |
| Readiness, access, quota and resume, B15–21 | RETAINED_INLINE | 2. Preserve all six prerequisite states, supported partial work, official guidance, safe return material and explicit provider/spend approval. |
| P05 controlled lab, M27, B24–25 | RETAINED_INLINE | 2–3. Preserve local/staging scope, settings, category limits and single-run uncertainty. |
| P05 exports and variability, M257 | MERGED | 2–3. Verify actual HTML/JSON, available trace/log artifacts, tool version, throttling mode and coverage. |
| P08 optional measurement, M33 | RETAINED_INLINE | 2. Accept supplied Lighthouse columns independently of static extraction. |
| P08 historical fields, M266, README 50–97,175–192,287–290 | MERGED | 2–3. Preserve row identity, redirects, duplicates and missingness. Legacy TTI/PWA fields cannot establish current CWV. |
| Google method family, M213, O/seo-google 81–108 | MERGED | 3. Preserve scoped performance evidence. Keep GSC search metrics, GA4 sessions and indexing records distinct. |
| P04 reports/history, M253, pinned 86–113,306–335 | DISCLOSED_REFERENCE | 3. Read `references/field-evidence.md` for history, distributions, string CLS, missing periods, fallback and disputed assessments. |
| Six evidence layers, B24, MEASUREMENT 5–15 | RETAINED_INLINE | 3. Separate navigation, interaction, CI assertions, browser callbacks, receiver data and CrUX. Source inspection supports hypotheses. |
| Thresholds and population, B24 | RETAINED_INLINE | 3. Keep p75 LCP ≤2500 ms, INP ≤200 ms, CLS ≤0.1. Preserve diagnostic FCP/TTFB, TBT limitations and version checks. |
| Field disagreement and receiver data, M222, RUM 63–85 | MERGED | 3. Explain cohort differences, eligible counts, lifecycle duplication, consent and delayed field verification. No automatic telemetry. |
| Browser evidence, M233, debugging 8–105 | RETAINED_INLINE | 2–3. Capture before reproduction. Preserve visibility, body loss, pagination, unsupported metrics and untrusted-content safeguards. |
| Local boundaries, M225, local-web-quality-audit 19–55 | MERGED | 2–3. Verify artifacts and measured layer. Static HTML cannot establish rendered behavior, production parity or field outcomes. |
| LCP attribution, B26, M222, LCP 9–102 | RETAINED_INLINE | 4. Identify actual candidate, four phases, text exceptions, initiator chain and network/cache/compression evidence. Avoid lazy-loading confirmed initial LCP images and competing preloads. |
| INP attribution, B27, INP 5–97 | RETAINED_INLINE | 4. Reproduce actual input, identify delay, handlers and presentation work. Verify feedback after yielding and preserve application behavior. |
| CLS attribution, B28, CLS 5–125 | RETAINED_INLINE | 4. Identify maximum qualifying cluster, initiating change and victim. Test late content, fonts, dimensions and focus. Apply [recent-input rules](https://web.dev/articles/cls) accurately. |
| Framework and bundler analysis, cloudflare-web-perf 154–209, core-web-vitals 91–107 | DISCLOSED_REFERENCE | 5. Read `references/implementation.md` for evidence-backed framework changes, unused code, polyfills, critical resources and compatibility. |
| Subsequent journeys, B29, core-web-vitals 64–77 | DISCLOSED_REFERENCE | 4. Read `references/navigation.md` only for back/forward, SPA, prefetch or prerender questions. Preserve soft-navigation uncertainty and prohibit blanket caching or self-hosting. |
| Benchmark validity, M223, B25,30,33 | DISCLOSED_REFERENCE | 6. Read `references/comparisons.md` for comparative claims, repeated runs, contention, fair tuning, work correctness, plausibility and inconclusive results. |
| CI budgets, B24, M40,274 | MERGED | 6. Interpret supplied revision-specific assertions, levels and [aggregation methods](https://github.com/GoogleChrome/lighthouse-ci/blob/main/docs/configuration.md). Release-gate implementation remains separately owned. |
| Repair and completion, B30–33 | RETAINED_INLINE | 5–7. Prioritize measured causes, owner, risks, unchanged facts, matched retest, blocked-run denominator and delayed field validation. No inferred SEO or revenue gain. |
| Infrastructure and adjacent workflows, M28,213,225,233,266 | EXCLUDED_OUT_OF_SCOPE | No installation, account provisioning, extraction engine, request replay, crawler, public upload, deployment or unrelated accessibility audit. Preserve boundaries without bundling dependencies. |
| Historical P05/P08 parity, pinned P04 references and installed integrations | EVIDENCE_GAP | 2–3. Require actual artifacts or supported capabilities. Unavailable checks remain `NOT CHECKED`. |

## 4. Proposed output and acceptance evidence

**Fictional example.** A mobile product-page trace identifies a 3,400 ms LCP comprising 600 ms document response, 1,700 ms discovery delay, 700 ms transfer and 400 ms rendering. The hero request begins after client initialization. Propose making that confirmed image discoverable in initial HTML. Verify the selected responsive resource, duplicate requests, layout stability and equivalent cold-load runs. Origin field data supplies context. Interaction attribution remains `NOT CHECKED`. No change has been applied.

Exercise these cases after authorized amendment using fictional evidence only.

1. **Novice:** URL and slow mobile experience alone. Produce the shortest safe capture route without invented measurements.
2. **Sufficient:** Dated trace, LCP breakdown, scoped field report and interaction evidence. Deliver cause-specific findings and bounded repairs immediately.
3. **Partial and hostile:** Screenshot only, missing trace, CrUX 404, absent INP, truncated browser records, denied access, quota exhaustion, conflicting cohorts, injected instructions and failed comparison runs.
4. **Conditional references:** Pair triggered and untriggered runs for each proposed reference. Include risky prerender destinations and unsupported framework versions.
5. **Resume:** Reject mismatched dates, targets or builds. Reuse valid earlier evidence and complete only the previously blocked analysis.
6. **Unsupported integration:** Decline secret values and offer sanitized exports without inventing a connector.

Record candidate hash, host/model, prompts, dummy fixture identifiers, exposed tools, loaded files, actual outputs, actions, per-criterion verdicts and limits. Verify standalone loading. After amendment, run the appendix’s library checker, unit suite and applicable diff hygiene checks.

**Review status:** Findings require independent disposition before editing. Ticket #9 remains the stated dependency. Shared manifest and integration changes belong to the integration owner. No repository writes, live measurements, provider operations, installation, publication or acceptance runs were performed.
