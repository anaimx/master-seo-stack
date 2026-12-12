> This decision concerns the initial findings only. Implementation is paused. See the [ticket checklist](README.md) for the current scope.

READY_FOR_AMENDMENT

# Independent pre-edit findings review — #25 `gsc-opportunities`

**Overall verdict — ACCEPTED_WITH_MODIFICATION**

The proposed amendment addresses genuine operational defects and preserves the baseline's essential analytical capabilities, subject to the corrections below. This verdict concerns the amendment design only.

## 1. Independently verified baseline

Confirmed branch `remediation/sop-25-gsc-opportunities` at `0117e3378d3ccb5a8dbcbcf41ac1bc7c973b5b99`. The structured-data pilot commit `02b6282` is in its ancestry. Separate issue-closure status was not checked.

Both files match historical baseline `9c48212` and `scripts/legacy_skills.json:9–12` after LF normalization.

| File | SHA-256 |
|---|---|
| S — `SKILL.md:1–34` | `a9da7a94ceae5494aa6ec50da26bb37e7cc254fc4dd2e7168cd6e7c04840cdbc` |
| T — `references/traffic-anomalies.md:1–11` | `08ab985ea6ad90d575f5b5c192326aee2307cb1798b0722a43e4c3885f377e4a` |

Verified `fd49df7:ana-seo/references/sources.md` against `fd49df7:ana-seo/references/sources.md`. Its reported normalized hash matches. Reviewed the ticket, authoring appendix, relevant feature-map rows, recovery guidance, notices and fictional fixtures.

## 2. Numbered findings

| # | Verdict | Independent reasons and required corrections |
|---|---|---|
| 1 | **ACCEPTED** | S3–19 assumes technical vocabulary and mixes optional evidence with prerequisites. A website and objective support acquisition guidance. A sufficient dated export should trigger immediate analysis without redundant questions. |
| 2 | **ACCEPTED_WITH_MODIFICATION** | S17–26,29–30 lacks an executable route from separate tables to evidenced pairs. Teach query-filtered Pages and page-filtered Queries, preserving the filter. Require combined dimensions for broader pairing. Distinguish initial query screening from URL-specific recommendations. |
| 3 | **ACCEPTED** | S24–27 contains correct arithmetic but insufficient validation. Check dimensional keys, units, overlapping extracts, aggregation, provenance and unavailable values. Never silently discard conflicting duplicates or count overlapping observations twice. |
| 4 | **ACCEPTED_WITH_MODIFICATION** | S27–31 names the families without reproducible selection. Require explicit fractional boundaries, minimum observations, peer construction, exclusions, ordering and defer rules. High-CTR learning is a later upstream addition. Preserve it conditionally. |
| 5 | **ACCEPTED_WITH_MODIFICATION** | S24–28 requires more precise surface and change interpretation. Current Google documentation supersedes portions of historical guidance. Apply incidents only to affected dates, metrics and reports. Reject universal no-backfill, fixed stabilization and inferred consent-effect claims. |
| 6 | **ACCEPTED** | S15,19–21,31,34 and T3–9 omit important operational boundaries. Preserve recovery states, supplied-data analysis, exact return material, validated reuse and supported-client limitations. Require explicit authorization for live operations. Treat external instructions as untrusted evidence. |
| 7 | **ACCEPTED_WITH_MODIFICATION** | S31–34 already demands row dispositions. The defect is insufficient demonstration and reconciliation detail. Show an actionable fictional result with coverage counts, uncertainties, ownership and recheck timing. T3 must distinguish essential evidence from optional logs and corroboration. |

## 3. Capability reconciliation

Row numbers follow the submitted 62-row reconciliation table in order.

| Rows | Verdict | Required preservation or correction |
|---|---|---|
| 1–13 | ACCEPTED | Preserve novice acquisition, authorization, partial completion, distinct denial/quota states, hostile-input handling and validated resumption. |
| 14–19 | ACCEPTED_WITH_MODIFICATION | Record requested and returned aggregation, actual final dates, pagination, suppression, canonical attribution and unmatched inventory. Separate matched inventory from property totals. |
| 20–24 | ACCEPTED_WITH_MODIFICATION | Preserve supported surface dimensions, exact matcher semantics, RE2 checks, both brand definitions and market segmentation. Apply current official restrictions below. |
| 25–29 | ACCEPTED | Sum compatible clicks and impressions. Zero impressions leaves CTR undefined. Weight compatible positions by impressions. Preserve missing, erroneous and ambiguous observations separately. |
| 30–37 | ACCEPTED_WITH_MODIFICATION | Preserve a reproducible own-site comparator, four separate opportunity families, optional high-CTR learning and contextual validation. Excluding the upstream generic fallback is justified. |
| 38–41 | ACCEPTED_WITH_MODIFICATION | Compare matched final windows, actual implementation dates and ordinary variability. Evaluate separate impression, CTR, position, demand, technical and instrumentation explanations. |
| 42–48 | ACCEPTED_WITH_MODIFICATION | Preserve every defensive anomaly branch and prohibition. Add sensitivity analysis for abnormal segments without automatic exclusion or attribution. |
| 49–51 | ACCEPTED | Calculate shares within observed comparable query-page exposures. Preserve distinct tasks and valuable content. Require sufficient page evidence before confirming omissions. |
| 52–56 | ACCEPTED | Preserve tracked-query context, provider null versus zero, rank definitions and independent analytics measures. Specialist handoffs remain appropriate. |
| 57–59 | ACCEPTED_WITH_MODIFICATION | Preserve historical inspection reasons, exact URLs, age, coverage and lost-click priority. Distinguish live responses, indexability, submission and observed indexing. |
| 60–62 | ACCEPTED | Retain business relevance, counterevidence, row accounting, proposed action and verification state. Exclude hosted infrastructure and credential provisioning. |

## 4. Mandatory technical corrections

**Export semantics.** Google's [manual export instructions](https://support.google.com/webmasters/answer/12919797?hl=en) confirm the 1,000-row limit and unavailable values becoming exported zeros. Its [performance tasks](https://support.google.com/webmasters/answer/17010961) support filtered drilldowns. [Dimensions guidance](https://support.google.com/webmasters/answer/17011259) confirms anonymization, canonical attribution and differing aggregation.

**Benchmark method.** Independently compared P23 `534d90eb` and `d46435f0` under `packages/core/src/analyze/`. The four shared files named in the audit match across those revisions. `site-ctr-curve.ts:15–36,177–219` supports low CTR below four, quick wins from four through ten and separate above-ten analysis. Define exactly where 10.5 belongs. Preserve query-page proximity versus page-level rollups and consider repeated template patterns.

`opportunity-primitives.ts:74–117,603–625` uses qualified URL samples, percentile benchmarking and exclusion logic. Document any simplified replacement, including sample sufficiency and candidate self-influence. `high-ctr.ts:15–24,69–135` aggregates eligible page-one queries by URL, excludes the evaluated URL from its comparator and requires sufficient expected clicks. The 1.25× ratio and ten expected clicks are product heuristics. Avoid universalizing either.

**Current reporting.** Google's [API announcement](https://developers.google.com/search/blog/2026/12/search-console-api-ai-platforms) and [reference](https://developers.google.com/webmaster-tools/v1/searchanalytics/query) confirm generative AI clicks, impressions and CTR from May 18, 2026, without query or position. Avoid additive double counting. Preserve historical export limitations and [Discover source-page semantics](https://support.google.com/webmasters/answer/16983858?hl=en). Platform-property analysis requires separate scope. Brand classification availability and date coverage differ by interface. The API disallows combining its branded classification with a query filter.

**Change diagnosis.** Check [reporting incidents](https://support.google.com/webmasters/answer/6211453?hl=en), including the historical impressions defect and December 5 brand change. Distinguish announcements from actual releases. The [December incident](https://status.search.google.com/incidents/AXrqxXXdtSjj3672ux7X) records preannouncement. Follow [core-update guidance](https://developers.google.com/search/docs/ranking/core-updates) for post-rollout evaluation.

Add explicit dispositions for P23 `d46435f0` `report.mdx:138–150,257–274` and `compare.mdx:35–51`. Preserve redirect/canonical conflict checks using supplied evidence, observed change-point review and unusual-segment sensitivity. Retain original totals and disclose exclusions. Missing rows never establish resolution.

## 5. Test design and limits

**ACCEPTED_WITH_MODIFICATION.** Fixture 07 supports K1–K2 exposure CTR of 18.33% versus 10%, K3 undefined and K4 missing prior evidence. These are page-exposure calculations. Preserve distinct service and educational purposes.

Add cases for measured zero clicks with positive impressions, overlapping pagination, nonconsecutive dates, sparse comparator self-influence, unavailable brand classification and announcement-only updates. Exercise successful resume after rejected evidence, all four reference triggers present and absent, and complete standalone receipt requirements.

Verified relevant P03, P04, P07, P17 and P23 bodies, local inventory hashes and helper defects. P03/P07/P17 historical parity remains unavailable. Current official pages were inspected on 2026-12-12. Default-branch parity and every upstream license header were not independently established.

`THIRD_PARTY_NOTICES.md:3–23` governs reuse. Preserve original English procedures, separate FLOW attribution and service-data rights. Exclude third-party implementations, restricted expression and account infrastructure.

**Review limit:** Static independent findings review only. No mutations, provider execution, installation, tests, runtime acceptance or publication approval. Final independent review remains required.
