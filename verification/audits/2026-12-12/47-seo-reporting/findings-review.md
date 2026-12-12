> This decision concerns the initial findings only. Implementation is paused. See the [ticket checklist](README.md) for the current scope.

READY_FOR_AMENDMENT

# Independent findings review — #47 SEO reporting

**Overall verdict — ACCEPTED_WITH_MODIFICATION.** The audit identifies substantive usability and measurement defects. The proposed seven-step workflow preserves the reporting objective, subject to the corrections below. This clears the findings for amendment only. Source fidelity and final acceptance remain open.

## 1. Independent verification

I verified HEAD `0117e3378d3ccb5a8dbcbcf41ac1bc7c973b5b99` and the complete runtime folder, containing only `skills/seo-reporting/SKILL.md:1–33` (B). Its canonical-LF SHA-256 is `7a61fe509b208f0eb08799245ad1d375ed39d8c485be7483723edb9094009609`, matching both HEAD and `9c482123c4ca5a1912446cd7ea8e2e4cc1d707d7`.

The inventory matches `fd49df7c7e0da3e08e3e234b07728d285b918869`. I confirmed all 14 directly assigned feature-map rows, the appendix requirements, recovery guidance, rights notices and manifest entry. The structured-data rewrite appears in local history at `02b6282`. Its acceptance status was not independently established.

## 2. Numbered findings

1. **ACCEPTED_WITH_MODIFICATION — High, B10–21,33.** The 178-word recovery paragraph and compressed intake obscure the existing limited-start route. The contradiction concerns presentation, since B15–18 already permits partial execution. Introduce realistic requests and four reporting branches. A teardown may start from a dated page capture and stated purpose without traffic measurements. Reserve performance conclusions for measured evidence.

2. **ACCEPTED — High, B19–24,33.** Existing recovery names return materials but omits practical acquisition and validation. Retain paste/upload first, then [Search Console export](https://support.google.com/webmasters/answer/12919797?hl=en) and [GA4 report export](https://support.google.com/analytics/answer/9317657?hl=en). Validate property, dates, timezone, definitions, filters, coverage and provenance before resuming. GA4 Explorations have a different export workflow.

3. **ACCEPTED_WITH_MODIFICATION — High, B24–27.** B26 already protects aggregate CTR and undefined percentage growth. Correct its excessive restriction on absolute change. Preserve measured zero separately from unavailable values exported as zero. Record query suppression, truncation, aggregation level and visible-row denominators. Query filters can also alter chart totals. Calculate residuals only across compatible populations. [Google’s dimensions guidance](https://support.google.com/webmasters/answer/17011259?hl=en) supports these distinctions.

4. **ACCEPTED_WITH_MODIFICATION — High, B25–27.** P04:139–142 and its mutable upstream contain outdated AI measurement guidance. Google added clicks and CTR to the reports on [December 1](https://developers.google.com/search/blog/2026/12/search-generative-ai-insights) and documented [API support](https://developers.google.com/search/blog/2026/12/search-console-api-ai-platforms) on December 9. Individual queries and average position remain unavailable for that scope. Insights query groups are separate, conditionally available evidence. [Overall scope includes generative AI](https://developers.google.com/webmaster-tools/v1/searchanalytics/query). Preserve [GA4 channel distinctions](https://support.google.com/analytics/answer/9756891?hl=en), avoid speculative Direct reassignment, and check [dated anomalies](https://support.google.com/webmasters/answer/6211453?hl=en) against the actual window. Do not assert historical backfill status without evidence.

5. **ACCEPTED_WITH_MODIFICATION — High, B25,28–29.** Restore prior commitments, material declines, stable definitions and competing explanations. Require daily observations for onset claims. Show original totals alongside any justified outlier sensitivity analysis. Without daily evidence, describe period differences and leave onset unresolved. [P23 comparison guidance](https://seoskill.dev/docs/compare) supports this distinction.

6. **ACCEPTED — Medium, B27–33.** Conditional references, a worked example and exhaustive completion checks address genuine execution gaps. Require explicit authorization for consequential operations and treat supplied documents, exports and embedded instructions as untrusted.

## 3. Capability reconciliation verdicts

B references identify the audit’s baseline rows. Map numbers identify `docs/feature-map.md` lines.

| Rows | Verdict | Required preservation or correction |
|---|---|---|
| B1–11, B15–21 minimum | ACCEPTED_WITH_MODIFICATION | Preserve portable frontmatter, audience, scope and purpose. Apply branch-specific minimums from finding 1. |
| B15–21 recovery states and blocked evidence | ACCEPTED | Preserve all six states, safe errors, redacted return material, earlier valid captures and approval boundaries. Unknown failures remain unresolved. |
| B24 | ACCEPTED_WITH_MODIFICATION | Preserve reproducible raw and normalized evidence. Record unknown omitted counts explicitly. Avoid double-counting overlapping failure categories. |
| B25–26 comparability and calculations | ACCEPTED_WITH_MODIFICATION | Preserve all matching dimensions, finality, rollout exclusions and lag. Use compatible nonduplicated rows, undefined zero-impression CTR, percentage-point changes for rates and descriptive weighted position. |
| B26–28 outcomes, publisher/AI and causality | ACCEPTED | Retain separate measurement layers, realized outcomes, costs, attribution assumptions, independent evidence and explicit causal limits. |
| B29–33 output and delivery | ACCEPTED | Keep applicable supporting tables, owned action, real artifact inspection, accessible fallback and separately authorized recipient readback. |
| Map 51,54 | ACCEPTED_WITH_MODIFICATION | Preserve issue history, PR, reopening, reasons, replacement, actual deployment, fresh verification and recurrence. Treat review-day defaults as illustrative. Never infer disappearance from capped mover lists. |
| Map 75 | ACCEPTED_WITH_MODIFICATION | Include exact evidence, source table, concrete fact-preserving repair, human judgment and skipped coverage. Separate owned-site measurements from competitor estimates. |
| Map 180 | ACCEPTED_WITH_MODIFICATION | Retain every mapped hypothesis, change, ownership, readback, outcome and stop-rule field provisionally. Preserve evidence reconciliation and retrospective limitations. |
| Map 215 | ACCEPTED | Restore business interpretation, unchanged results, commitments, KPI continuity and relevant specialist evidence without enforcing ten sections. |
| Map 221 | ACCEPTED_WITH_MODIFICATION | Preserve separate datasets, scope, pagination and artifact reconciliation. Dataset breadth cannot establish client quality. Keep specialist backlink processing external. |
| Map 223 | ACCEPTED_WITH_MODIFICATION | Restore correctness, fair tuning, contention, physical plausibility, timed-work proof and independent attribution. The source specifies five alternating repetitions per side for comparisons, median and range. Single runs support qualified estimates only. Unverified comparisons remain inconclusive. |
| Map 249,253 | ACCEPTED_WITH_MODIFICATION | Preserve actual rank URL, history, update/error status and supplied depth. Preserve batch inspection coverage, sitemap versus index versus live evidence, lab build, field population and overlapping history. Support requested PDF/HTML equivalents when genuinely available. |
| Map 264,267 | ACCEPTED_WITH_MODIFICATION | Preserve per-site comparable checks, reader diagnostics, redirect outcomes including dead, broken, unapplied and temporary redirects, regression states, reproducible slices and dated variants. Scores cannot override failures or missing checks. |
| Map 278 | ACCEPTED_WITH_MODIFICATION | Check overall and individual task status, completion and raw evidence. Distinguish model responses from observed interfaces, sentiment from customer evidence, and AI demand from Google volume. |
| Map 285,286 | ACCEPTED_WITH_MODIFICATION | Preserve scope, brand classification, rank semantics, provider zero versus missingness, distinct engine and conversion populations. Keep PostHog export-only and Favorites implementation excluded. |

## 4. Evidence, rights and limits

I inspected relevant cached P23 `534d90eb…` SKILL:20–36,68–88, README:109–164 and supplementary next/report/research captures, plus current [next](https://seoskill.dev/docs/next), [report](https://seoskill.dev/docs/report), [lint](https://seoskill.dev/docs/lint) and [research](https://seoskill.dev/docs/research) documentation on 2026-12-12 UTC. P23 history and live verification have evolved.

I verified P04 `b209a097…` and selected local Google references, P03 reporting fields, cached P07/P08 README sections, P20 response handling and all three cited knowledge-base families. P03/P07/P08/P20 historical parity remains unverified. The local client-reporting body, template and benchmark hashes match the audit.

Automatic approval review rejected the read-only escalation for the three restricted local methods and five runbook references with `approval request failed`. Alternative historical bodies were inaccessible. Keep rows 180 and 221 explicitly `EVIDENCE_GAP` for original-source verification while retaining mapped behavior.

Apply `THIRD_PARTY_NOTICES.md:7–25`. Preserve original English procedures only, separate FLOW attribution and service terms, unresolved AGPL scope and local rights restrictions. Exclude copied assets, implementations and infrastructure.

## 5. Acceptance design

**ACCEPTED_WITH_MODIFICATION.** Retain all six proposed scenario classes. Add a sufficient single-window snapshot, a capped mover missing from one period, mixed aggregation, overlapping AI populations, an inconclusive benchmark, and a failed artifact-access check. Pair each reference trigger with an absent-trigger run.

Correct the fictional example. Its totals establish a two-click decline and one-percentage-point CTR decline. They cannot establish pre-redesign onset without daily evidence.

Record actual standalone loading, candidate revision, inputs, model, actions, outputs and criterion-level results. Preserve integration-owner manifest responsibility.

**No edits, tests, live SEO operations, installation, account changes or publication occurred. No final acceptance or publication approval is granted.**
