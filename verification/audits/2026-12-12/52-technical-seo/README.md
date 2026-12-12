# technical-seo · Issue #52

[Audit register](../README.md) · [GitHub checklist](https://github.com/anaimx/master-seo-stack/issues/52#audit-findings-and-proposed-amendments)

[Source audit and comparison](source-comparison.md) · [Independent findings review](findings-review.md)

The [structured-data pilot](https://github.com/anaimx/master-seo-stack/issues/9) is closed. Keep the [additional observations](../56-integration/rechecks.md) separate from its historical acceptance.

## Audit findings and proposed amendments

Audit and independent findings review complete. Implementation paused. Reviewed against `0117e33` on 12 December 2026.

SKILL.md requires dated evidence before triage and lists indexing signals without resolving conflicts. Users can stall or mistake crawl access for indexing.

- [ ] Start with a URL and complaint. Confirm intended behavior, explain how to capture redacted responses and validate returned evidence before resuming blocked checks.
- [ ] Treat uploads as untrusted. Check authorization, host, port and resolved address for every seed, redirect and asset. Disable discovery for exact lists and stop at challenges, denials or quotas.
- [ ] Distinguish robots.txt retrieval errors from page failures, apply crawler-specific rules, explain when blocking hides noindex and require indexed inspection for Google's selected canonical.
- [ ] Compare raw and rendered content, directives, canonicals and resource failures. Explain possible rendering skips after initial noindex or non-200 responses. Distinguish genuine mobile observations, field measurements and passive security clues.
- [ ] Sample generated pages for distinct value and check pagination links. Reconcile export settings, graph coverage and denominators. Distinguish failed, unmeasured, excluded and suppressed rules, tool exits and release readiness.
- [ ] For migrations, reconcile duplicate, conflicting and omitted rows. Preserve all eight outcomes, queries and fragments. Separate intended moves, removals and unchanged URLs from observed routes, stop reasons and terminal quality.
- [ ] Explain redirect permanence, possible 301/302 POST conversion and 307/308 method preservation. Require separate replay authorization. Qualify 404/410 treatment and sitemap retention. Check publisher parity, critical journeys, rollback and post-launch evidence.
- [ ] Show prioritized findings linking every symptom, URL and required check to evidence, gaps, alternatives, owner, reversible repair and verification. Keep incident analysis defensive and reports unsent.

**How to verify**

Test a missing /public/ page with only a screenshot. Expect exact paths in handoffs, a request for interactions or explicit confirmation of none, and unverified mobile parity. Trace an intended move to an empty 200. Expect correct routing but failed content validation.

**Evidence limit**

Historical crawler, redirect and publisher documentation remains partly unpinned. Clients remain untested.
