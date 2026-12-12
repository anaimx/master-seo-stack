> This decision concerns the initial findings only. Implementation is paused. See the [ticket checklist](README.md) for the current scope.

READY_FOR_AMENDMENT

# Independent findings review — #51 sitemap-management

**Overall verdict — ACCEPTED_WITH_MODIFICATION**

The proposed six-step workflow preserves the intended scope. Amendment may proceed subject to the corrections below and the existing #9 dependency. This verdict covers pre-edit findings only.

## 1. Independently verified evidence

- Confirmed HEAD `0117e3378d3ccb5a8dbcbcf41ac1bc7c973b5b99`. The complete skill comprises `SKILL.md:1–37` (B). Its canonical-LF SHA-256 is `0f6b86d140d8a55d500dfb65f510af5af57d6ddebed56e29d41f0948865e6707`, matching `9c482123`. The working-byte hash also matches the audit.
- Read `issue snapshot`, `docs/appendix-skill-authoring.md`, relevant `docs/feature-map.md` rows (M), and `THIRD_PARTY_NOTICES.md`. Confirmed `fd49df7:ana-seo/references/sources.md` matches the historical `fd49df7` inventory after LF normalization. All seven principal local source hashes match their inventory entries.
- Compared the [P04 historical sitemap body](https://raw.githubusercontent.com/AgriciDaniel/claude-seo/b209a0976b2bf5b1363c537c2505a53c2680316f/skills/seo-sitemap/SKILL.md) with [current main](https://raw.githubusercontent.com/AgriciDaniel/claude-seo/main/skills/seo-sitemap/SKILL.md). All 170 extracted lines agree. Inspected the [pinned discovery implementation](https://raw.githubusercontent.com/AgriciDaniel/claude-seo/b209a0976b2bf5b1363c537c2505a53c2680316f/scripts/sitemap_discovery.py), local sitemap and programmatic bodies, planning, brief, cluster, variation and supporting references.
- Verified the later P11 and P14 cache metadata, selected current Rank Math PHP bodies and advertools implementation. Public documentation was reviewed on 2026-12-12 UTC. Historical pins remain distinct from mutable observations.

## 2. Findings

| Finding | Verdict | Independent assessment and required correction |
|---|---|---|
| 1. Nested indexes, B24 | ACCEPTED_WITH_MODIFICATION | High severity justified. [Google’s index guide](https://developers.google.com/search/docs/crawling-indexing/sitemaps/large-sitemaps) and [Search Console errors](https://support.google.com/webmasters/answer/7451001?hl=en) explicitly reject nesting and self-reference. Fail the offending relationship, retain both file records and stop that branch. A child might independently serve as a valid top-level index. The [protocol](https://www.sitemaps.org/protocol.html) permits feed and text children. |
| 2. Unsafe evidence, B10–24,29,37 | ACCEPTED_WITH_MODIFICATION | Existing external-entity and gzip safeguards deserve retention. Add explicit untrusted-input handling, sensitive-value suppression, bounded streaming decompression, DTD rejection and disabled external resolution. Require safe destination validation and finite authorization across declarations, redirects and page samples. Fall back to uploads when protections are unavailable. |
| 3. Reconciliation, B26–27,33 | ACCEPTED_WITH_MODIFICATION | Existing comparison and counts are useful but underspecified. Preserve occurrences before flattening. Distinguish exact duplicates from normalized comparison candidates. P04 discovery lines 431–455 collapse repeated slashes and remove selected parameters, potentially conflating distinct resources. Document comparison rules and retain original identities securely. |
| 4. Generation, B10,16–20,28,37 | ACCEPTED_WITH_MODIFICATION | Modification evidence is required when emitting `lastmod`. Its absence alone must not block otherwise eligible output. Permit an explicitly illustrative XML preview from owner-supplied intended URLs. Withhold release files for partial or unsupported inventory. This preserves local sitemap lines 155–171,239–242 and [Google’s guidance](https://developers.google.com/search/docs/crawling-indexing/sitemaps/build-sitemap). |
| 5. Discovery and validation, B24–25 | ACCEPTED | Restore bounded fallback candidates, encoding, malformed-location diagnostics, namespace and scope checks, date distribution and rate-limit recovery. Uniform dates are investigative evidence. HTTPS consistency depends on intended deployment. |
| 6. Specialist handling, B28 | ACCEPTED_WITH_MODIFICATION | A triggered extension reference is appropriate. Keep generated-page eligibility accessible inline as M102 specifies. Include conditional content, representative human review and genuine business evidence. |
| 7. Intake and handoff, B3–20,31–37 | ACCEPTED | Independently counted 178 whitespace-separated words in B14. The substantive defect is conflicting prerequisites and insufficient actionable recovery. Provide plain-language requests, branch-specific minimums, a worked deliverable and exhaustive exit checks. |

## 3. Capability dispositions

Row numbers follow the submitted reconciliation table in order.

| Rows | Verdict | Conditions |
|---|---|---|
| 1 | ACCEPTED | Preserve standalone frontmatter and all four practical entry points, including locating files. |
| 2–3 | ACCEPTED | Preserve distinct recovery states, safe re-entry, evidence reuse, integration limits and operation approvals. |
| 4–5 | ACCEPTED_WITH_MODIFICATION | Preserve index-only inspection, declared failures, deduplicated file processing and parent relationships. Report absence only within checked candidates. Retain explicit total retrieval and sampling bounds. |
| 6–7 | ACCEPTED_WITH_MODIFICATION | Enforce both inclusive per-file ceilings. Apply the protocol’s under-2,048-character rule to page locations. Distinguish directory and cross-site requirements by submission route. |
| 8 | ACCEPTED | Retain page versus child-file timestamps, missing dates, supported timezone formats and Google’s treatment of priority/frequency. |
| 9–10 | ACCEPTED_WITH_MODIFICATION | Compare both directions with coverage qualifiers. Separate file references from page counts. Count each repeat once. Keep invalid, distinct, excluded and unknown populations reconcilable. |
| 11–12 | ACCEPTED_WITH_MODIFICATION | Preserve evidenced intent and hierarchy handoffs, distinct pagination, facet review and consolidation. Include inventory refresh after source changes. Avoid automatic canonical reassignment or noindex instructions. |
| 13,18 | ACCEPTED | Exclusion of manipulation methods, arbitrary thresholds and personal execution infrastructure is justified. |
| 14 | ACCEPTED_WITH_MODIFICATION | Preserve structure documentation, actual versus proposed inventory, source-to-output mapping, flat indexes and final serialized-byte verification. Apply finding 4. |
| 15 | ACCEPTED_WITH_MODIFICATION | Trigger the reference for existing and requested extensions. Cover [images](https://developers.google.com/search/docs/crawling-indexing/sitemaps/image-sitemaps), [video](https://developers.google.com/search/docs/crawling-indexing/sitemaps/video-sitemaps), [news](https://developers.google.com/search/docs/crawling-indexing/sitemaps/news-sitemap) and [localized variants](https://developers.google.com/search/docs/specialty/international/localized-versions). Preserve repeated media fields, applicable host verification, reciprocal alternates and independent extension ceilings. |
| 16–17 | ACCEPTED | Preserve actual publisher readback, ownership, coverage, repair priorities and separate publication, submission, processing and indexing states. |
| 19 | ACCEPTED | Historical retrieval gaps are legitimate. Record P14’s missing historical pin explicitly alongside P11. |

## 4. Additional source reconciliation and safeguards

Add **M262–263, P07** to the review record. The historically unpinned cached `nurkamol/seo-audit@2a9f25f7adcb33148c2fa3004924adbaa42cdfc3`, `README.md:663,949–950,961–969,1004`, and [current README](https://github.com/nurkamol/seo-audit/blob/main/README.md) support withholding generated release files on incomplete discovery and qualifying orphan findings. Exclude its automatic crawling and tool-specific HTML-only selection.

The [P14 snapshot parser](https://raw.githubusercontent.com/eliasdabbas/advertools/59dc2be7a98ab3bab2a711efacd5023f8ecffa14/advertools/sitemaps.py) lines 420–442 and [API documentation](https://advertools.readthedocs.io/en/master/advertools.sitemaps.html) substantiate repeated-value loss. [Rank Math’s generator](https://github.com/rankmath/seo-by-rank-math/blob/master/includes/modules/sitemap/class-generator.php) supports checking delivered output independently of configuration.

## 5. Acceptance design and limits

**ACCEPTED_WITH_MODIFICATION.** Retain all proposed fictional scenarios. Add repeated child references, meaningful query variants, duplicate extension fields, wrong namespaces, 429 responses, unsafe redirects, legitimately identical dates, unsupported parsing capability and byte overflow caused by XML escaping. Exercise both indexes and URL sets at their boundaries. Verify incomplete coverage prevents release and that measured zero remains distinguishable from missing evidence.

Record standalone loading and actual observed outcomes under appendix lines 95–117. Shared manifest and map changes remain integration-owner work.

Rights restrictions in notices 7–25 apply throughout. Use original English explanations and fictional examples. Preserve separate FLOW, GPL and local-source boundaries.

**Review limits.** Static independent review only. Historical P11 PHP and pinned P04 planning assets remained inaccessible through the public reader. Exact current upstream HEADs and #9 acceptance status were not established. No tests, installations, provider operations, live SEO runs or repository mutations occurred. Final acceptance and publication remain outside this verdict.
