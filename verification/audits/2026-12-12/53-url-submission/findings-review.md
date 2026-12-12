> This decision concerns the initial findings only. Implementation is paused. See the [ticket checklist](README.md) for the current scope.

READY_FOR_AMENDMENT

# Independent findings review — #53 URL submission

**Overall verdict — ACCEPTED_WITH_MODIFICATION**

The proposed scope preserves the essential submission, authorization and reconciliation capabilities. The corrections below are required during amendment. This verdict clears the findings-review stage only. Ticket #9 remains the stated amendment dependency.

## 1. Independent evidence review

Confirmed working base `0117e3378d3ccb5a8dbcbcf41ac1bc7c973b5b99` and ticket baseline `9c482123c4ca5a1912446cd7ea8e2e4cc1d707d7` contain the same single-file skill, Git blob `11cdf73784d105087592dc5162375f09e69e132f`. Its canonical-LF SHA-256 is `60c1bfbc786b8028ff07e74e785c6efefe194d4475302c011a13f37aa1e70a96`.

The historical inventory matches `fd49df7c7e0da3e08e3e234b07728d285b918869`. Independently confirmed the audit’s V/S/R/T hashes, equivalent O/A indexer and verification bodies, and the differing Codex technical variant. Reviewed the cited local procedures and provenance with sensitive material suppressed.

Confirmed both reported upstream HEADs through GitHub. Inspected relevant pinned P04 Google, technical and DataForSEO bodies and references, plus [P04’s notification implementation](https://github.com/AgriciDaniel/claude-seo/blob/b209a0976b2bf5b1363c537c2505a53c2680316f/scripts/indexing_notify.py#L239-L305). Compared [P23 pinned submission guidance](https://github.com/iannuttall/seo/blob/534d90eb9f90fa954153c1c0031bb30293aff04f/apps/web/src/content/docs/submit.mdx) with [the observed current revision](https://github.com/iannuttall/seo/blob/d46435f045ee5cf2f86ecec7828c8f4f8f2f3020/apps/web/src/content/docs/submit.mdx), including relevant CLI, inspection and research sections.

## 2. Numbered findings

1. **ACCEPTED — High.** B18,24 leave novices without actionable route selection. Preserve ordinary Search Console requests, sitemap discovery, restricted notifications, IndexNow and separately approved paid routes. Google restricts notifications to eligible job postings or livestream events. The 100-call multipart ceiling and default 200 daily project publishes are distinct. [Google API guidance](https://developers.google.com/search/apis/indexing-api/v3/using-api) and [quotas](https://developers.google.com/search/apis/indexing-api/v3/quota-pricing).

2. **ACCEPTED_WITH_MODIFICATION — High.** B24–25 need action-specific eligibility. Require evidence that a removed Google target belonged to an eligible content class. Current removal guidance permits 404, 410 or the specified robots meta noindex. The crawler must be able to observe that directive. IndexNow accepts changed redirects and deletions. Preserve the original affected URL and separately evaluate any destination. [Google removal guidance](https://developers.google.com/search/apis/indexing-api/v3/using-api), [noindex guidance](https://developers.google.com/search/docs/crawling-indexing/block-indexing), [IndexNow FAQ](https://www.indexnow.org/faq).

3. **ACCEPTED_WITH_MODIFICATION — High.** V41–97 conflates HTML verification with subsequent Domain registration. Require DNS for Domain verification and exact URL-prefix coverage where applicable. Individual UI requests require owner/full-user permissions, while the Sitemaps report requires owner permissions. Verify the actual credential grant separately. Preserve T245–252’s read-only assessment boundary. [Ownership](https://support.google.com/webmasters/answer/9008080?hl=en), [recrawl requests](https://developers.google.com/search/docs/crawling-indexing/ask-google-to-recrawl), [Sitemaps report](https://support.google.com/webmasters/answer/7451001?hl=en).

4. **ACCEPTED_WITH_MODIFICATION — High.** [SpeedyIndex v2](https://en.speedyindex.com/api.php) confirms Google result-based billing, 100 tokens per URL, Bing checker-only support and plural identifiers for status lookup. The full-report operation still uses a singular identifier. Preserve that distinction. [Index My Site](https://indexmysite.app/docs/api) distinguishes free rechecking from subsequent chargeable sending. Its [credit rules](https://indexmysite.app/docs/credits) also permit automatic reload and delayed sending when funds arrive. Require explicit exposure approval before creating such jobs. RalfyIndex’s current premium and polling details remain unverified.

5. **ACCEPTED_WITH_MODIFICATION — High.** B27–29 already separates three state dimensions. Preserve this strength while correcting evidence granularity. [IndexNow](https://www.indexnow.org/documentation) distinguishes receipt from pending key validation. [Sitemap submission](https://developers.google.com/webmaster-tools/v1/sitemaps/submit) permits an empty successful response. Google notification metadata establishes notification history only. Refer M109’s ambiguous counting language to the integration owner.

6. **ACCEPTED — Medium.** B3,8–20 overstate starting requirements and omit execution from the description. Independently counted 178 words in B14. Replace the retired paragraph with task-specific intake, evidence acquisition, safe recovery and explicit untrusted-input handling.

7. **ACCEPTED_WITH_MODIFICATION — Medium.** B31–37 need readable, joined examples. The proposed `/b` processing classification overinterprets fixture 14. Its raw `pending` label lacks documented stage semantics. Preserve that label and leave both inferred dimensions unknown unless additional evidence establishes the stage.

## 3. Capability reconciliation

Row numbers correspond to `source audit:105–127`.

| Rows | Verdict | Required preservation or correction |
|---|---|---|
| 105–108 | ACCEPTED | Preserve three modes, all recovery states, minimum evidence, conflict retention, safe uploads and validated reuse. |
| 109–110 | ACCEPTED_WITH_MODIFICATION | Preserve provider context and first-party inspection. Explicitly distinguish inspection API reads from UI indexing requests. Check sitemap membership, coverage, last processing, errors and warnings. |
| 111 | ACCEPTED_WITH_MODIFICATION | Preserve eligibility, scope and individual quota accounting. P04’s implementation truncates oversized batches and estimates remaining quota from successes. Exclude both assumptions. Require approved partitions and current capacity. |
| 112–114 | ACCEPTED_WITH_MODIFICATION | Preserve role, host, directory, protocol and rendering checks. Distinguish P23’s root-file requirement from broader protocol options. Its hosted IndexNow sending restriction survives at `submit.mdx:52`. |
| 115 | ACCEPTED | Preserve exact originals, approved normalization, distinct parameters and exclusion reasons. |
| 116–118 | ACCEPTED_WITH_MODIFICATION | Preserve campaign constraints, selection rationale, credit type, maximum exposure, skipped/review/funded states, add-ons and refunds. Keep R34–35,72–95 historical. Never infer current premium pricing or a polling endpoint. |
| 119 | ACCEPTED_WITH_MODIFICATION | Preserve P23 `research.mdx:237–248` site-query and exact-phrase methods, device, locale, depth, cache and exact returned URLs. Failed searches remain unknown. |
| 120–122 | ACCEPTED | Preserve exact authorization, one dispatch per approved partition, sanitized fingerprint, task correlation and unresolved-resend prohibition. |
| 123–124 | ACCEPTED_WITH_MODIFICATION | Retain universal polling limits inline, including elapsed time, count and cost. Keep vendor details conditional. Reconcile mutually exclusive acceptance categories against dispatched unique targets, separately accounting for unsent targets and unreported processing. |
| 125–126 | ACCEPTED_WITH_MODIFICATION | Preserve independently dated before/after observations, non-causal interpretation, actual versus quoted costs, readable summaries and machine-usable linked records. |
| 127 | ACCEPTED | Exclude personal priorities, automatic schedules, blind blasts, account provisioning and inherited verification infrastructure. |

Both proposed references are appropriate. Trigger protocol guidance during receipt-only reconciliation too. Keep approval, missingness and uncertain-dispatch safeguards available without specialist files.

## 4. Acceptance design and limits

**ACCEPTED_WITH_MODIFICATION.** Retain all six proposed scenario groups. Add IndexNow 400, 10,000 versus 10,001 URLs, mixed Google multipart results, halted partitions, insufficient remaining quota, automatic reload exposure, queued jobs resuming after funding, and vendor-reported indexing contradicted by independent inspection. Exercise a complete sanitized receipt reconciliation alongside preparation. Verify denied operations, zero unauthorized actions, bounded polling and exact resume evidence.

Use fictional inputs and actual observed responses under appendix lines 95–117. Preserve standalone loading proof and independent final review.

**Rights and limits.** Apply `THIRD_PARTY_NOTICES.md:7–23`. Retain original English synthesis and attribution without copying upstream expression, implementation, fixtures or credentials. The adjacent `index_check.py` was unavailable in all three local roots. Credential-bearing snapshots, authenticated interfaces, effective account quotas and live behavior remain unverified. Public documentation was reviewed on 2026-12-12 UTC. No mutations, tests, submissions, provider operations or publication were performed.
