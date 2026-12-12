# robots-analysis · Issue #42

[Audit register](../README.md) · [GitHub checklist](https://github.com/anaimx/master-seo-stack/issues/42#audit-findings-and-proposed-amendments)

[Source audit and comparison](source-comparison.md) · [Independent findings review](findings-review.md)

The [structured-data pilot](https://github.com/anaimx/master-seo-stack/issues/9) is closed. Keep the [additional observations](../56-integration/rechecks.md) separate from its historical acceptance.

## Audit findings and proposed amendments

Audit and independent findings review complete. Implementation paused. Reviewed against `0117e33` on 12 December 2026.

Procedure steps 4 and 5 in skills/robots-analysis/SKILL.md mix encoding conventions and miscalculate pattern specificity, potentially reversing offline crawl decisions.

- [ ] Score Google parser matches by processed pattern bytes including * and terminal $, excluding wildcard expansion. Favor Allow on ties and distinguish RFC 9309's recommendation for equivalent rules.
- [ ] Preserve original bytes, URL, prepared path and query, transformed rules and parser version. Strip fragments, decode RFC unreserved URI escapes, preserve encoded separators and retain Google's unreserved rule escapes.
- [ ] Validate dated crawler-attributed responses, headers, redirects, body identity, outage duration and cache history. Preserve initial authority, flag potentially parseable HTML challenges and leave unproven live policy unknown.
- [ ] Compare RFC 9309 with current Google guidance for 4xx, 429, 5xx and network failures. Verify pause periods, cached rules and recovery behavior for the relevant crawler before documenting them.
- [ ] Accept complete rules, exact URL and crawler offline. Retain six recovery states, validate sanitized root-file evidence for origin, freshness, completeness and altered matching data, distinguish reconstructed hashes and require separate operational permissions.
- [ ] Ignore pre-group rules, merge repeated specific groups and suppress wildcard fallback for empty selections. Distinguish product fallback from single-token parsing, separate line and file limits and honor RFC permission for /robots.txt.
- [ ] Separate owner choices for search, training, user fetches and downstream uses. Date vendor guidance and verify precedence, rollout and inheritance for each supported crawler.
- [ ] Demonstrate all fourteen evidence fields, explain unmatched defaults without inventing winners and compare identical pairs including failures. Require independent crawl attribution and preserve visibility of noindex and removal responses.

**How to verify**

Test `/cart.pdf` against Allow `/cart` and Disallow `/*.pdf` with the reviewed parser. Expect denial by a six-byte pattern over a five-byte pattern. For a private crawler, request its own versioned matcher evidence. Distinguish announced support from verified implementation.

**Evidence limit**

The historical Google parser version remains unpinned.
