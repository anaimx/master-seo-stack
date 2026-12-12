> This decision concerns the initial findings only. Implementation is paused. See the [ticket checklist](README.md) for the current scope.

READY_FOR_AMENDMENT

# Independent pre-edit findings review — #43

**Verdict — ACCEPTED_WITH_MODIFICATION**

The proposed amendment preserves the essential monitoring workflow and addresses substantive usability and evidence defects. The corrections below are required for source fidelity and reliable comparisons. This clearance covers the findings and amendment design only.

## 1. Independent evidence verification

Confirmed worktree HEAD `0117e3378d3ccb5a8dbcbcf41ac1bc7c973b5b99` on `remediation/sop-43-seo-change-monitoring`.

- The complete skill consists of `skills/seo-change-monitoring/SKILL.md:1–33` (B). Its raw and canonical-LF hashes match the audit. Both Git revisions have canonical-LF SHA-256 `1aaf5be2b39496727f9f74def195c916bda0779f930ac5e92b0b8b7149a52833`.
- `fd49df7:ana-seo/references/sources.md` matches the historical `fd49df7` inventory byte-for-byte. Relevant entries are lines 31, 34, 41, 50 and 187.
- Verified the six direct mapping rows in `docs/feature-map.md:18,224,262,264,272,284`, adjacent ownership boundaries, recovery guidance and `THIRD_PARTY_NOTICES.md:3–25`.
- Verified both local drift skill and comparison-rule hashes reported in the audit. The `.omp` v2.6.0 body matches the historical inventory. The `.codex` v1.9.6 variant has distinct cache and integration behavior.

The audit correctly identifies 178 words at B15. The checker detects an opening-text fingerprint, rather than enforcing a particular paragraph length (`scripts/check_library.py:19–22,371–377`).

## 2. Numbered findings

| Finding | Verdict | Independent assessment |
|---|---|---|
| 1. Novice intake | ACCEPTED | B10–21 mixes eventual requirements with starting facts. B17 already establishes a useful minimum. Preserve it and distinguish URL-only preparation, one-capture baseline creation, comparison, history and recheck. |
| 2. Safeguards and recovery | ACCEPTED | B15–21 lacks explicit hostile-content handling, redaction and return validation. Preserve all six acquisition states, separate approvals and exact resume requirements. [Chrome’s HAR guidance](https://developer.chrome.com/docs/devtools/network/reference/) supports sanitized export. Require additional review of URLs, payloads and identifiers. |
| 3. Identity and eligibility | ACCEPTED_WITH_MODIFICATION | B24–26 states eligibility principles without reproducible matching. Preserve original URLs and reject ambiguous merges. Add explicitly mapped cross-deployment comparisons where authorized. |
| 4. Regression mechanics | ACCEPTED_WITH_MODIFICATION | B25–28 omits material deterministic methods. Restore all 17 conditionally, incorporating the implementation distinctions below. Preserve investigation priorities independently of predicted traffic effects. |
| 5. Inventory reconciliation | ACCEPTED | B26–27 lacks sufficient rules for disappearing findings. Require stable check identity, eligibility, coverage and positive evidence of resolution. |
| 6. Inspection and timing | ACCEPTED_WITH_MODIFICATION | B27 contains useful inspection safeguards but insufficient sampling and temporal mechanics. Preserve separate inspection and update-analysis branches without creating a general reporting workflow. |
| 7. Output and closure | ACCEPTED_WITH_MODIFICATION | B29–33 already preserves failed rechecks. Add complete worked evidence, explicit unverified outcomes and independently reconcilable totals. |

## 3. Capability reconciliation

Row numbers follow the submitted audit table at `source audit:79–97`. **A** means ACCEPTED and **M** means ACCEPTED_WITH_MODIFICATION.

| Row | Verdict | Required preservation or correction |
|---|---|---|
| 1. Purpose/history | M | Honor explicit baseline selection. Otherwise identify the latest compatible baseline and disclose skipped newer observations. Preserve dated history and comparison summaries. |
| 2. Intake/recovery | A | Retain safe return material, validated reuse and distinct denial, quota and unresolved-error states. |
| 3. Safety | A | Preserve untrusted-data, validated destination/redirect, TLS, secret-handling and operation-approval boundaries. |
| 4. Snapshot fields | M | Explicitly retain HTML and schema fingerprints, algorithm, input representation, raw evidence and normalization provenance. |
| 5. URL normalization | A | Conservative keys and evidenced equivalences prevent destructive matching. Preserve query multiplicity and path distinctions. |
| 6. Scope/rendering | M | Permit explicitly mapped rebuild comparisons across hosts. Separate production and staging evidence, expected differences and unmapped URLs. P07 README:214,684 supports this capability. |
| 7. Rules 1–8 | M | Preserve first-H1 `SequenceMatcher` ratio below 0.5, removal separately, applicable robots directives and HTTP error transitions described below. |
| 8. Rules 9–14 | M | Retain case-sensitive title comparison, trimmed descriptions, performance boundaries and schema comparison semantics below. |
| 9. Rules 15–17 | M | Retain schema additions, ordered H2 differences and comparable HTML hashes. Place block-order mechanics under rule 14. |
| 10. Impact | A | Preserve factual damage, delivery, ownership and policy exceptions. Require affected URLs, counterevidence and actionable response priority. |
| 11. Across-page/site evidence | M | Preserve graph sufficiency, fragment target availability, duplicate-content exclusions, sweep denominators and caps. Robots blocking cannot establish deindexing or secure staging. A failed DNS observation alone cannot establish takeover. |
| 12. Reader/platform/migration | M | Preserve observed reader differences, missing GSC joins and platform restrictions. Include expected versus actual destinations, status, hops, unresolved patterns and unanswered requests. Keep portfolio histories separate. |
| 13. Reports/scores | A | Retain check-level passes, skipped checks, backlog and new failures. Findings-only artifacts cannot establish complete coverage. |
| 14. Tabular workflows | M | Include log conversion errors, stopped/resumed coverage, URL membership and numeric absolute/relative differences. [Crawlytics](https://advertools.readthedocs.io/en/master/advertools.crawlytics.html) can omit unchanged rows by default. Reconstruct coverage independently. |
| 15. Weekly inspections | M | Retain lost-click priority, exact repeated URLs, reason transitions, inspection age and sample churn. Distinguish [indexed and live evidence](https://support.google.com/webmasters/answer/9012289?hl=en). Preserve justified removals without blanket redirects. |
| 16. Update windows | M | Preserve matched weekdays, actual rollout dates, final data and confounders. P23’s eight preceding comparisons are a product method. [Google’s guidance](https://developers.google.com/search/docs/ranking/core-updates) recommends waiting at least one full week after rollout completion. |
| 17. Fix decisions | A | Preserve deployment time, independent verification, unresolved failures, reversible decisions and approved rebaselining. |
| 18. Deliverable | M | Reconcile URL, field and finding totals separately. Show partial coverage without counting a URL twice within one classification. |
| 19. Infrastructure/gaps | A | Exclude hosted execution, automatic persistence and universal scoring. Retain portable equivalents and explicit evidence gaps. |

### Additional technical corrections

The [pinned P04 rules](https://raw.githubusercontent.com/AgriciDaniel/claude-seo/b209a0976b2bf5b1363c537c2505a53c2680316f/skills/seo-drift/references/comparison-rules.md) and [comparison implementation](https://raw.githubusercontent.com/AgriciDaniel/claude-seo/b209a0976b2bf5b1363c537c2505a53c2680316f/scripts/drift_compare.py) differ materially.

- Lines 170–180 recognize standalone `none` and `noindex`. Exclude parameter values such as `max-image-preview: none`. Preserve applicable header and agent scope. [Google directive specifications](https://developers.google.com/search/docs/crawling-indexing/robots-meta-tag) confirm the distinction.
- Lines 229–235 include prior 3xx responses. Retain the documented 2xx regression and separately flag redirect-to-error transitions. An access challenge can establish an observed response while leaving page contents unchecked.
- Lines 272–329 require matched field populations. Compare p75 deterioration strictly above 20% using a positive denominator. Report absolute change from zero. Keep Lighthouse declines of at least ten points separate.
- Lines 344–366 normalize object keys and separate-block ordering while preserving array order and duplicate blocks. Local rules:106–110 use the older hash comparison. Label that fallback explicitly.

## 4. Acceptance design and limits

**ACCEPTED_WITH_MODIFICATION.** Retain all six proposed scenario classes. Add successful single-capture baseline creation, explicit baseline selection, successful and inconclusive rechecks, cross-host mapping, changed rule exclusions, threshold equality, zero denominators, directive false positives and internal-array versus separate-block reordering. Exercise each conditional reference with and without its trigger. Record actual standalone loading and observed results after amendment.

P07 `2a9f25f…` and P14 `59dc2be…` are cached observations with unavailable historical pins. P23 `534d90e…` was verified through matching cached bodies. Its [mutable current skill](https://raw.githubusercontent.com/iannuttall/seo/main/skills/seo/SKILL.md) adds live verification absent from the cached comparison edition. Exact current HEAD remains unverified. Public documentation was inspected on 2026-12-12 UTC.

Retain original English explanations only. Preserve the separate FLOW attribution boundary, reported license qualifications and service restrictions.

The integration owner controls manifest removal. The pilot rewrite exists, but its tracked acceptance plan explicitly disclaims observed proof. Confirm #9 acceptance separately before amendment.

**Review limits:** Static independent review only. No mutations, tests, live SEO activity, provider operations or publication. Final SOP acceptance remains outstanding.
