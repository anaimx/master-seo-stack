> This decision concerns the initial findings only. Implementation is paused. See the [ticket checklist](README.md) for the current scope.

READY_FOR_AMENDMENT

# Independent pre-edit findings review — #32 Keyword research

**Overall verdict — ACCEPTED_WITH_MODIFICATION**

The proposed amendment preserves the essential research capabilities and appropriately prioritizes useful offline discovery. The corrections below are conditions of this findings review. Final SOP acceptance remains outstanding.

## 1. Independent verification

Verified branch `remediation/sop-32-keyword-research`, HEAD `0117e3378d3ccb5a8dbcbcf41ac1bc7c973b5b99`, and no skill-folder differences from `9c482123`. All three canonical-LF hashes match the audit and `scripts/legacy_skills.json:32–35`. The historical inventory matches blob `eee4b87b38acf9d37d3c15465845d520083ab874`.

Read the complete runtime folder, ticket, authoring requirements, relevant feature-map rows, rights notices, selected recovery and validator sections, local method bodies, cached upstream documents and public documentation. The structured-data pilot commit `02b6282` is an ancestor of this base. Issue #9's administrative closure was not independently checked.

Below, S denotes `SKILL.md`, A denotes `references/automotive-data-joins.md`, C denotes `references/provider-workload-costs.md`, and F denotes `docs/feature-map.md`.

## 2. Numbered findings

1. **ACCEPTED — High.** S:8–17 obscures the inexpensive starting route. Preserve offer exclusions, market and language where needed. A topic alone can support provisional ideas, with business fit explicitly unresolved. Never require prepared seeds when transparent derivation suffices.

2. **ACCEPTED — High.** S:15 independently counts to 178 words. S:19 already offers two alternatives. Replace the boilerplate with practical acquisition steps, required fields and validated continuation. Explain [Planner billing prerequisites](https://support.google.com/google-ads/answer/7337243?hl=en) and [Search Console export limitations](https://support.google.com/webmasters/answer/12919797?hl=en), including representative-row truncation.

3. **ACCEPTED_WITH_MODIFICATION — High.** S:24,28–29 provides sound principles but insufficient execution detail. Demonstrate expansion, exclusions, competing ownership and page-purpose tie-breaks. Two-hop discovery is conditional on available evidence or approved collection. Preserve observed, derived and synthetic origins throughout.

4. **ACCEPTED — High.** The missing aggregation safeguards are substantive. [Google historical metrics](https://developers.google.com/google-ads/api/docs/keyword-planning/generate-historical-metrics) confirms merged close variants. Preserve bucket membership, monthly history versus averages, normalized trends, unknown bids and provider-specific scales. Revalidate affected prose as well as figures after source replacement.

5. **ACCEPTED_WITH_MODIFICATION — High.** Reject universal `0/0` interpretation. [Semrush Position Tracking](https://www.semrush.com/knowledge-base/en/articles/5025001-why-do-my-keywords-show-0-or-n-a-under-volume-in-position-tracking) distinguishes low volume from unavailable estimates. Its [difficulty scale](https://www.semrush.com/knowledge-base/en/articles/18182501-what-is-kd) includes zero. Neither establishes every export's encoding. Search Console downloads may encode unavailable values as zero. Retain originals and unresolved meanings.

6. **ACCEPTED_WITH_MODIFICATION — High.** S:26–27 needs operational reconciliation. [DataForSEO errors](https://docs.dataforseo.com/v3/appendix/errors/) distinguish creation from successful completion. [Bulk difficulty](https://docs.dataforseo.com/v3/dataforseo_labs/google/bulk_keyword_difficulty/live/) confirms lowercasing and a logarithmic 0–100 scale. Apply documented normalization only to compatible fields. Preserve collisions, unexpected returns and grouped variants.

7. **ACCEPTED — High.** Existing cost restrictions survive. Add hostile-input handling, redaction, supported-integration verification and explicit authorization boundaries. Avoid credential probing, automatic provider substitution, retries, account changes and unapproved collection.

8. **ACCEPTED — Medium.** S:32–35 already requires validation and query dispositions. The deficiency is usability and demonstrability. Include provisional and measured examples, actionable recommendations, evidence limitations and exhaustive completion checks.

9. **ACCEPTED_WITH_MODIFICATION — Medium.** Both references already have meaningful contextual pointers. Strengthen loading triggers without requiring another heading. A:7 contains no explicit partner-channel error. The erroneous inference occurs in local sources. The [JPJ catalogue](https://data.gov.my/data-catalogue/registration_transactions_car) confirms partner-portal registration, which cannot establish fleet ownership.

## 3. Capability reconciliation verdicts

Row numbers follow the audit's 50 capability rows, beginning with discovery as row 1.

| Rows | Verdict | Required treatment |
|---|---|---|
| 1–6 | ACCEPTED | Retain conditional intake, six recovery states, exact return material and validated reuse. |
| 7–9, 11 | ACCEPTED_WITH_MODIFICATION | Preserve buyer jobs, literal wording, language cohorts, combinations and related-search lineage. Add optional pattern-based discovery with database coverage limits. |
| 10, 14, 50 | ACCEPTED | Specialist extraction, NLP, indexing, hosted infrastructure and campaign execution remain outside this skill. Retain supplied evidence semantics and applicable weighting denominators. |
| 12–13, 15–18 | ACCEPTED | Separate tracked observations, Ads discovery/history/forecasts, variant groups, paid metrics, organic difficulty, serving status, engines and indexed interest. |
| 19–20 | ACCEPTED_WITH_MODIFICATION | Separate AI demand, visibility and web observations. Revalidate all source-dependent comparisons and claims. |
| 21 | ACCEPTED | Explicit provenance gap. Preserve independently evidenced safeguards without claiming local-method parity. |
| 22–25 | ACCEPTED_WITH_MODIFICATION | Make provider-reference loading explicit if introduced. Inspect every task, response shape, status, cost, result count and requested versus returned context. |
| 26–30 | ACCEPTED_WITH_MODIFICATION | Reconcile submitted IDs separately from returned observations. Preserve zero, missingness, duplicate identities, brand scope, report grain and rank definitions. Unresolved redirects cannot establish exact pages. |
| 31–36 | ACCEPTED | Preserve page evidence, alternatives, competing owners, seasonality, proof, proxy assumptions, concrete placements and hypothetical intent. F62 assigns full clustering elsewhere. |
| 37–38 | ACCEPTED | Preserve the complete evidence dictionary, disposition accounting and current eligibility, quota and permission checks. |
| 39–44 | ACCEPTED_WITH_MODIFICATION | Keep A intact in substance. Separate partner channel, evidenced fleets and retail proxies. Preserve unresolved identity, null derived ratios, month coverage and count reconciliation. |
| 45–49 | ACCEPTED_WITH_MODIFICATION | Preserve C's eligibility, billing pools, minimums, expiry, FX, tax, concurrency, sensitivity and balance reconciliation. Include reproducible period and per-1,000 workload costs where meaningful. |

## 4. Source corrections and limits

- P23 historical `534d90eb`, `research.mdx:79–105,155–175,215–231,251–267` supports overlooked-query discovery, related searches and qualified overlap. Historical `report.mdx:117` **already includes clicks and impressions**. Correct the audit's implied historical impressions-only characterization. [Current reporting documentation](https://seoskill.dev/docs/report) and [Google's API reference](https://developers.google.com/webmaster-tools/v1/searchanalytics/query) support generative scope. Avoid double counting or per-query AI attribution.
- P04 pinned `seo-google/SKILL.md:117–142,265–302`, P20 `SKILL.md:204–236` and API knowledge bases, P14 `README.rst:87–116,168–232`, P21 `README.md:153–182,317–336,388–405`, and [P03 README](https://github.com/towfiqi/serpbear/blob/414ec8e441b1ae794ea7738c9e4c533a7c5e5dbc/README.md#L18-L34) substantiate the principal dispositions. P03/P14/P20/P21 remain historically unpinned.
- Local `page-keyword-recommendations:27–63,83–95`, its column reference, Planner:133–185, CLI workaround references, pricing:33–63,95–132 and automotive bodies support the corrections. Reject fixed repetition counts, unsupported zero interpretations and inherited fleet assumptions.
- Automatic approval review rejected the read-only demand-source request with no further reason. Inventory lines 87,257–258 remain evidence gaps. The exact P23 `d46435f` bodies and every claimed current HEAD were not independently reproduced. Public documentation was inspected on 2026-12-12 UTC.

## 5. Test design and rights

**ACCEPTED_WITH_MODIFICATION.** Retain all proposed scenarios. Add topic-only intake, truncated exports, conflicting variant buckets, flat versus nested results, unresolved redirect destinations and source-replacement prose verification. Exercise the doubled workload in fixture 12 as well as its baseline. Treat fixture 10 as mixed evidence, with a separate genuinely sufficient case. Pair every specialist trigger with an absent-trigger run and record standalone loading, actual actions, revision, model and criterion-level outcomes.

`THIRD_PARTY_NOTICES.md:7–25` governs original wording, separate FLOW attribution, uncertain local rights and independent service/data permissions. Exclude copied implementations, proprietary schemas and personal infrastructure. The integration owner retains manifest and shared-map responsibility.

**Review boundary:** Read-only independent findings review. No mutations, tests, live SEO operations, installation, runtime acceptance or publication approval.
