# seo-publishing · Issue #45

[Audit register](../README.md) · [GitHub checklist](https://github.com/anaimx/master-seo-stack/issues/45#audit-findings-and-proposed-amendments)

[Source audit and comparison](source-comparison.md) · [Independent findings review](findings-review.md)

The [structured-data pilot](https://github.com/anaimx/master-seo-stack/issues/9) is closed. Keep the [additional observations](../56-integration/rechecks.md) separate from its historical acceptance.

## Audit findings and proposed amendments

Audit and independent findings review complete. Implementation paused. Reviewed against `0117e33` on 12 December 2026.

In skills/seo-publishing/SKILL.md, staging precedes source verification and detailed authorization checks. Insufficient owner discovery and overlooked automatic actions risk unintended edits or submissions.

- [ ] Before every write, including staging, scheduling and restoration, verify sources, target, revision, authority, automatic effects, preimage, rollback and drift. Block unauthorized effects and reconcile uncertain outcomes before retrying.
- [ ] Offer draft review, proposed patch, staging, production and independent readback separately. Accept page text and intent without proposed copy. Trace fields through editor captures, plugins, shared templates and component bindings.
- [ ] Show a paste-ready manual diff with sources, restoration steps and supported tool alternatives. Preserve six recovery states, reject secrets and validate redacted evidence before reuse.
- [ ] Check WordPress permissions, builder scope, child rereads, migration parity, public Yoast tags versus diagnostics and actual Rank Math sitemap entries. Test router-specific Next.js metadata and safe serialization across contrasting records.
- [ ] Separate drafting from extraction. Skip unsupported facts. Require complete inventories for sitewide schema, sitemaps and optional llms.txt. Document exclusions, trace exact figures, recheck repaired links and leave blocked citations unresolved.
- [ ] Isolate consent and tracking tests. Require zero unsolicited PDF events, one per click, file delivery and deduplicated confirmed leads. Distinguish dispatch, processing and attribution.
- [ ] Replace the cross-folder dependency with conditional local guidance. Verify ordered downloads and exact ZIP membership against frozen manifest hashes. Preserve permissions and reject duplicates, unsafe paths, corruption and occupied restoration targets.
- [ ] Compare delivered fields, links, destination parent, reports and affected surfaces against expectations as the intended audience after cache refresh. Record revision, timestamps, provider-specific measures and gaps without inferring indexing or snippets.

**How to verify**

Supply a drafting request and an editor capture missing the description field. Expect a request for active plugin or template settings. Supply facts and ownership evidence. Expect a paste-ready patch requiring later anonymous verification of exactly one matching description and unchanged canonical.

**Evidence limit**

Unpinned upstream versions and an unavailable historical media delivery source prevent full historical comparison.
