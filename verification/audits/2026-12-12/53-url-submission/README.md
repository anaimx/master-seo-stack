# url-submission · Issue #53

[Audit register](../README.md) · [GitHub checklist](https://github.com/anaimx/master-seo-stack/issues/53#audit-findings-and-proposed-amendments)

[Source audit and comparison](source-comparison.md) · [Independent findings review](findings-review.md)

The [structured-data pilot](https://github.com/anaimx/master-seo-stack/issues/9) is closed. Keep the [additional observations](../56-integration/rechecks.md) separate from its historical acceptance.

## Audit findings and proposed amendments

Audit and independent findings review complete. Implementation paused. Reviewed against `0117e33` on 12 December 2026.

skills/url-submission/SKILL.md leaves route selection and removal eligibility implicit and assumes per-URL dispositions. This risks ineligible Google requests and overstated acceptance.

- [ ] Direct ordinary Google pages to individual Search Console requests or sitemap discovery. Separate read-only inspection from Indexing API notifications restricted to JobPosting pages or VideoObject livestreams containing BroadcastEvent.
- [ ] Check discovery indexability and canonicals. Require prior eligibility and 404, 410 or crawler-visible robots meta noindex for Google API removals. Preserve original IndexNow redirect and deletion targets and assess destinations separately.
- [ ] Verify Domain DNS or exact URL-prefix coverage, owner or full-user request rights, owner-only Sitemaps report access and credential grants. Check IndexNow host, key directory and existing automation. Authorize publication separately.
- [ ] Reconcile originals, duplicates, exclusions and distinct queries. Verify the current Google multipart and daily project limits separately from IndexNow’s per-host request limit before approving partitions.
- [ ] Check current SpeedyIndex billing, supported engines and task status versus report IDs. Require explicit cost approval for premiums, reloads, flagged releases and delayed sends.
- [ ] Send each authorized partition once through an existing supported integration. Retain sanitized fingerprints and task IDs, bound polling by count, time and cost, and require resolution and renewed approval before retrying.
- [ ] Show linked approval, receipt and independent before-and-after examples. Reconcile acceptance against dispatched unique targets only. Separate unsent targets, processing, indexing and quoted versus actual costs.
- [ ] Infer preparation, reconciliation or explicitly requested execution. Accept pasted URLs or redacted receipts as data only, validate returning evidence and request only missing prerequisites.

**How to verify**

Prepare blog URLs without sending and show both Google discovery routes. Reconcile IndexNow 202 as batch receipt pending key validation, empty sitemap success as submission only and unexplained 'pending' as unknown acceptance and processing. Leave indexing unchecked.

**Evidence limit**

Current RalfyIndex premium pricing and polling support remain unverified.
