---
name: international-seo
description: Validate language-region URL clusters, conflicting hreflang publishers and localized experience parity.
---

# International SEO

## Required inputs

Require intended locales/audiences and page equivalents, URL inventory, supplied HTML/header/sitemap declarations with timestamps, response/canonical/indexability evidence, locale content samples and allowed operations. Generation needs an approved equivalence map and publisher choice. Optional translation reviewer and current engine language/region support documentation. Language is not a user's location; do not infer region targeting from language alone.

## Procedure

1. **Build equivalence clusters.** Group URLs by equivalent purpose/product/article, not path resemblance alone. Keep real localized differences, unavailable variants and cross-domain ownership/publishing approval. Record intended language-region tag and fallback purpose. Validate supported language and optional region codes against current consumer documentation; a region alone is not a language tag. x-default is a fallback choice, not a mandatory default for every site.
2. **Inventory all publishers.** Extract alternate links from HTML, HTTP Link headers and sitemap xhtml:link entries separately. Resolve absolute URLs and retain publisher/source/line. Duplicate tag-to-different-URL assignments, malformed tags and conflicting HTML/sitemap/header clusters are explicit defects; do not silently select a preferred version and certify the others.
3. **Validate the directed cluster.** For each page require intended self-reference and return links to equivalent members, using final reachable intended canonical/indexable targets. Compare each member's advertised set with the approved cluster. Redirects/errors/noindex/robots issues and canonicalizing one language to another need separate explanation; reciprocal links alone do not repair a conflicting canonical. Preserve unknown response/return evidence instead of assuming passes.
4. **Review content parity and locale QA.** Compare main purpose, important facts, navigation, contact/conversion path, links, metadata and schema across members. Review currency, decimal/grouping separators, dates, number/address/phone formats and units using stated locale conventions and real business facts. Check tone/imagery and translation with a qualified language reviewer where needed. Machine-translation-like phrasing is a review flag, not proof of machine authorship or abuse; no invented cultural expertise.
5. **Generate a reconciled draft.** Use the approved cluster to emit one coherent alternate set in the chosen HTML/header/sitemap publisher. Keep URLs absolute, valid tags, self and return references, and optional appropriate x-default. Document how conflicting emitters will be reconciled, without changing production. ccTLD/subfolder/server/geolocation proposals require dated evidence and owner decisions, not blanket ranking rules.
6. **Accept independently.** Compare the actual delivered declarations after a separately authorized implementation to the approved map; recheck every member, not only the English root. Separate technical cluster pass from localized-content pass and consumer display outcomes. Completion requires each cluster member/publisher and locale issue to have a disposition.

## Output

`cluster_id, locale, url, publisher, advertised_alternates, self_state, return_state, response_state, canonical, intended_indexability, conflict, content_parity, locale_issue, reviewer, repair, approval, delivery_state` plus draft markup/map when requested and unresolved locales.

## Validation and missing data

Reconcile cluster membership and edge counts; keep missing translation, reciprocal response and current-code documentation as unknown. With only one page, audit outgoing declarations and request counterpart evidence, not a cluster-wide pass. Never replace distinct useful locales with one canonical merely to remove warnings. No publication or unsupported regional/legal/cultural assertions.
