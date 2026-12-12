# organic-analytics · Issue #37

[Audit register](../README.md) · [GitHub checklist](https://github.com/anaimx/master-seo-stack/issues/37#audit-findings-and-proposed-amendments)

[Source audit and comparison](source-comparison.md) · [Independent findings review](findings-review.md)

The [structured-data pilot](https://github.com/anaimx/master-seo-stack/issues/9) is closed. Keep the [additional observations](../56-integration/rechecks.md) separate from its historical acceptance.

## Audit findings and proposed amendments

Audit and independent findings review complete. Implementation paused. Reviewed against `0117e33` on 12 December 2026.

At `0117e33`, SKILL.md requests technical metadata before explaining how to obtain it. Generic GA4 export guidance risks misreporting all-channel events as organic leads.

- [ ] Start with the business question, site, period and outcome. Inspect existing evidence before requesting redacted GA4 landing-page totals for Organic Search sessions and separate named-event counts.
- [ ] Offer owner exports, distinguish missing inputs, unsupported capabilities, denial, quota and errors, and revalidate returned evidence. Reject embedded instructions and credentials. Require authorization for retries, spending or changes.
- [ ] Define provider metrics and Bing weekly coverage limits. Check Search Console totals, truncation, placeholder zeros, classification changes and dated anomalies. Avoid double-counting overlapping AI coverage or attributing Direct traffic to AI.
- [ ] Match final periods, deployment boundaries, populations, consent coverage and URL filters. Preserve raw totals, page-group precedence, unmatched pages and exclusions. Leave percentage change from zero undefined.
- [ ] Show a worked answer separating events, deduplicated leads, qualification and realized revenue. Require permitted joins with documented cardinality for attribution. Distinguish partial results from completion and identify the next action.
- [ ] Trace dispatch through historical processing. Verify PDF delivery, zero load events and one per deliberate click outside preview. Check default 90% scroll, custom dimensions, repeats, missing milestones and distinct-session denominators.
- [ ] Check Ads linking, auto-tagging, historical event mapping, import dates, campaign and custom goals, counting, consent and eligible interactions. Compare both conversion columns by interaction and event dates, allowing for reporting delays.
- [ ] Reconcile form fields, challenge denominators, validation and storage using privacy-safe identifiers and documented timestamp encoding. Investigate timeouts before resubmission. Test both notification destinations only with authorized isolated fixtures.

**How to verify**

Ask whether the blog generated leads without supplying reports. Expect export guidance. Supply aggregate GA4 data and nine stored leads. Expect unknown organic attribution until permitted one-to-one evidence establishes seven matches and two unresolved leads.

**Evidence limit**

Native Bing and Clicky export menus remain unverified. Client testing remains separate.
