> This decision concerns the initial findings only. Implementation is paused. See the [ticket checklist](README.md) for the current scope.

READY_FOR_AMENDMENT

# Independent pre-edit findings review — #37 organic-analytics

**Overall verdict — ACCEPTED_WITH_MODIFICATION**

The proposed amendment addresses the ticket’s business outcome and preserves the principal measurement capabilities. The corrections below are required to prevent inaccurate attribution, misleading funnel calculations and silent capability loss. This verdict concerns amendment scope only. Final acceptance remains outstanding.

## 1. Evidence independently verified

I confirmed worktree HEAD `0117e3378d3ccb5a8dbcbcf41ac1bc7c973b5b99`. All three canonical-LF hashes in the audit match the working files, HEAD and historical baseline `9c482123`. The historical inventory matches `fd49df7` with SHA-256 `4191bb00557784707e48a7f2482d3caefad076bc60431b2b5af4ab553e67d131`.

I inspected the complete baseline folder, ticket, authoring appendix, recovery guidance, rights notices, relevant feature-map rows and selected validator logic. The nine historical local skill hashes were independently corroborated, including the differently packaged copies. Local method bodies and supporting references were inspected selectively.

Key upstream evidence includes P04 `b209a097`, `skills/seo-google/SKILL.md:117–221` and its API references, P04 DataForSEO traffic estimation, P23 `534d90eb`, `README.md:146–164` and `apps/web/src/content/docs/{report,analytics,bing,data,compare}.mdx`, and P11 cached `readme.txt:186–199,328–400`. Current P04, P23 and P11 blobs checked against the audit agree. P11 historical parity remains unavailable.

## 2. Numbered findings

| Finding | Verdict | Independent assessment |
|---|---|---|
| 1 — Intake | ACCEPTED | S3–11 and S17 assume technical evidence before helping obtain it. A business question alone supports acquisition guidance. Request only missing facts necessary for the selected answer. |
| 2 — Recovery | ACCEPTED_WITH_MODIFICATION | S15 contains 178 whitespace-delimited words. S19 provides limited GA4 assistance. Preserve all recovery states, exact safe return material and resume validation. Offer existing evidence first. Distinguish session acquisition from first-user acquisition and establish the named outcome before interpreting key-event totals. |
| 3 — Reporting coverage | ACCEPTED_WITH_MODIFICATION | S24–26 and E7–16 need explicit export limitations. Google confirms [placeholder zeros and truncation](https://support.google.com/webmasters/answer/12919797?hl=en). Its [anomaly record](https://support.google.com/webmasters/answer/6211453?hl=en) supports the cited impressions incident and December classification change. It does not establish the claimed absence of backfill. Check applicable incidents by report and date. |
| 4 — Scroll | ACCEPTED_WITH_MODIFICATION | The local `ga4_scroll_depth.py:88–119,148–159` divides event counts by sessions. That cannot establish distinct-session reach. Google documents [default 90% collection](https://support.google.com/analytics/answer/9216061?hl=en) and a [built-in percent-scrolled dimension](https://developers.google.com/analytics/devguides/reporting/data/v1/api-schema). Require custom registration evidence only where the chosen dimension depends on it. |
| 5 — Ads | ACCEPTED_WITH_MODIFICATION | Retain the ordered checks. Add auto-tagging evidence, effective import date, exact event/action mapping, counting method and campaign-specific goal selection. Google documents [import delay and reporting differences](https://support.google.com/google-ads/answer/2375435?hl=en) and [custom-goal exceptions](https://support.google.com/google-ads/answer/11461796?hl=en). Reject universal lag guarantees and automatic replacement. |
| 6 — Specialist placement | ACCEPTED_WITH_MODIFICATION | S27 and F3–12 support conditional disclosure. Preserve deposit versus realized commission, form-field parity and isolated delivery verification. Reject deterministic bot, storage and propagation claims. |
| 7 — Output and completion | ACCEPTED_WITH_MODIFICATION | S30–33 lack an executable completion checklist and example. The proposed example needs explicit attribution evidence, as detailed below. |

## 3. Capability reconciliation verdicts

Row numbers follow the audit table in order. **A** means `ACCEPTED`. **M** means `ACCEPTED_WITH_MODIFICATION`.

| Rows | Verdict | Required preservation or correction |
|---|---|---|
| 1–2 | A | Preserve minimum intake, six acquisition states, unresolved errors, hostile-input handling, secure integration boundaries, permission checks and valid-work reuse. |
| 3–4 | M | Retain explicit resource identity, permissions, report grain, finality, daily traffic, pageviews, engagement and bounce definitions. Keep estimated traffic and planner volumes separate. Preserve ambiguous 403 diagnosis. |
| 5 | A | Ancillary inspection, submission, field/lab, enrichment and report-production exclusions match task ownership. No runtime dependency on another folder. |
| 6 | M | Preserve separate brand dictionaries, classification availability, hidden queries, market/device splits and overlapping surfaces. Distinguish News tab from Google News. Avoid averaging row CTRs or positions indiscriminately. |
| 7 | M | Preserve P23 `bing.mdx:68–70` actual weekly boundaries and top-row limitations. Its `analytics.mdx:52–74` distinguishes all-source Clicky landing visits and Simple Analytics visitor semantics. These are product-specific export behaviors. |
| 8–9 | M | Require actual channel, referrer or tag evidence. Preserve unresolved Direct traffic. Current [Search reporting](https://support.google.com/webmasters/answer/16984139?hl=en) includes clicks, impressions and CTR. The [API](https://developers.google.com/webmaster-tools/v1/searchanalytics/query) confirms overlapping overall and generative coverage and May 18 availability. Never add overlapping totals or infer individual AI queries. |
| 10 | A | Retain raw values, source-row provenance, consent, blocking, caps, cardinality and unmatched records. Regional consent effects require evidence. |
| 11–12 | M | Retain permission-based CTA, per-post source, capture, meeting, subscriber, qualification, returning-reader and realized-value stages. Preserve supplied-only custom/PostHog interpretation and separately approved Favorites verification. Reject fabricated engagement. |
| 13 | A | Interpret supplied Rank Math measurements separately. Preserve paid-module and external-transmission distinctions. Exclude automation and account changes. |
| 14 | M | Preserve independent dispatch, processing and historical readback. Local lead-tracking lines 117–123 support zero PDF events on load, one per intended click, actual delivery, sanitized URLs and isolated verification. |
| 15–16 | M | Apply findings 4–5. Preserve campaign/device/template comparisons, repeated-event detection, sample uncertainty and deployment timing. Calculate adjacent retention only for compatible nested populations with observable denominators. |
| 17–18 | M | Preserve every F stage, stable deduplication, timeouts, challenge denominators, privacy-safe correlation and qualification. Verify both initial and follow-up notification destinations. Decode timestamps only with documented encoding. |
| 19 | M | Include feature-map line 54 and P23 `compare.mdx:19–34`. Match actual deployment boundaries, final periods, populations and URL-filter semantics. Undefined relative change stays undefined. |

### Missing current-source dispositions

Add explicit reconciliation entries for [P23 current report](https://github.com/iannuttall/seo/blob/main/apps/web/src/content/docs/report.mdx), inspected blob `fbb8cd745236d716f38efab209f78c2c7c87bd0d`.

- **Lines 86–103 — MERGED.** Document page-group precedence, unmatched pages and coverage limits when grouping exports.
- **Lines 182–205 — DISCLOSED_REFERENCE.** Preserve provider-specific conversion definitions and distinguish organic-only from all-source outcomes.
- **Lines 257–278 — EXCLUDED_OUT_OF_SCOPE for automatic filtering.** Retain suspicious-segment investigation as a hypothesis. Preserve original totals and disclose exclusions.

## 4. Output and verification requirements

The fictional seven matched leads require a permitted matching dataset and documented cardinality. Aggregate GA4 landing-page and GSC exports cannot establish those matches. Show dates, timezone, organic rule, event definition, eligible population and unmatched records. Without matching evidence, report nine backend leads separately and mark organic lead attribution `NOT CHECKED`.

**Test design — ACCEPTED_WITH_MODIFICATION.** Retain the proposed matrix and add aggregate-only versus valid-join cases, zero-baseline comparisons, built-in versus custom scroll dimensions, repeated milestones, custom Ads goals, mismatched Bing weeks and PDF preview contamination. Require paired reference-loading runs, hostile evidence, denied/quota recovery, wrong-property resume and unsupported-key handling. Record actual outputs and per-criterion verdicts against the final candidate.

## 5. Rights, dependencies and limits

Use original English guidance under `THIRD_PARTY_NOTICES.md:7–25`. Preserve separate FLOW, Apache, GPL, local-rights and hosted-service boundaries. No copied implementation, fixtures, proprietary schemas or provisioning instructions.

The structured-data pilot rewrite exists in ancestry at `02b6282`. Its formal acceptance status was not independently established. The integration owner retains manifest removal responsibility under `scripts/legacy_skills.json:49–53` and `scripts/check_library.py:271–289,439–460`.

This was a read-only findings review. Public documentation was inspected on December 12, 2026 UTC. Native Bing/Clicky menus, account-specific availability and runtime behavior remain unverified. No tests, installation, provider operations, mutations or publication were performed. No final acceptance or publication approval is granted.
