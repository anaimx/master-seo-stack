> This is the initial assessment. The [independent review](findings-review.md) records corrections. Use the [ticket checklist](README.md) for the consolidated findings.

# #51 — Sitemap management source audit

**Recommendation: REVISE before amendment.** The baseline has sound eligibility, missing-data and publication safeguards. Its most consequential defect is treating nested sitemap indexes as ordinary recursion. It also lacks the evidence-handling instructions needed to produce dependable results from an owner's incomplete files.

Independent findings review remains pending. This audit confers no approval.

## 1. Source-comparison record

### Repository evidence

| Item | Verified evidence |
|---|---|
| Working base | `anaimx/master-seo-stack@0117e3378d3ccb5a8dbcbcf41ac1bc7c973b5b99` |
| Legacy baseline | `9c482123c4ca5a1912446cd7ea8e2e4cc1d707d7` |
| Complete skill folder | `skills/sitemap-management/SKILL.md:1–37` (B). No supporting files. Git baseline and working content match after LF normalization. |
| SHA-256, canonical LF | `0f6b86d140d8a55d500dfb65f510af5af57d6ddebed56e29d41f0948865e6707` |
| SHA-256, working bytes | `d6ce1ed4f54bd5d8ba38b44521a9d57a26d8d9489d807b6797977a3adfaae73c` |
| Requirements | Supplied `issue snapshot`, complete `docs/appendix-skill-authoring.md`, `docs/feature-map.md:18,36,39,101–102,168` (M), contextual rows 20,269,272 and `THIRD_PARTY_NOTICES.md:1–25`. |
| Historical inventory | `fd49df7:ana-seo/references/sources.md:31,38,41,144,181,184,200–201,205` matches `fd49df7c7e0da3e08e3e234b07728d285b918869:ana-seo/references/sources.md` after LF normalization. |

### Historical pins and local originals

**HISTORICAL PIN — current upstream parity requires separate evidence.**

P04 is `AgriciDaniel/claude-seo@b209a0976b2bf5b1363c537c2505a53c2680316f`. Inspected the complete [seo-sitemap body](https://raw.githubusercontent.com/AgriciDaniel/claude-seo/b209a0976b2bf5b1363c537c2505a53c2680316f/skills/seo-sitemap/SKILL.md), version 2.7.1, and [sitemap_discovery.py](https://raw.githubusercontent.com/AgriciDaniel/claude-seo/b209a0976b2bf5b1363c537c2505a53c2680316f/scripts/sitemap_discovery.py), especially discovery, classification, expansion, duplicate accounting and redaction. Public raw-source line references below use the web reader's zero-based extracted lines, which can collapse whitespace.

Local roots under `local-sources/` are `O=source-set-O`, `A=source-set-A`, `C=source-set-C`. The following paths append `/SKILL.md`. SHA-256 values are measured raw bytes.

| Local origin and inspected lines | SHA-256 |
|---|---|
| O/seo-sitemap 2.6.0, 1–252 | `e5b85a42108608801f7f866d66d8f133ce55201887d3e64fec3d266b87cf517e` |
| O/seo-programmatic 2.6.0, 1–198 | `2198cd1184ddd76dc2882acaab311a2e19589019a37b2bc9c7118509bf6fb385` |
| O/mass-content-variation, 1–108 compared with A | `c21ccfdae0ca04d065d81d59e8e5bd870523c0e36d6a9dc59b571f5dfc3e5b49` |
| A/mass-content-variation, unversioned, 1–102 | `0f83516a5fe5266a7e6c1cac0e941d154221d5376f13caba03a6cad3362e2b00` |
| O/seo-plan 2.6.0, 29–55,91–109,131–137 | `a04ad08bd568d5f497488cecc41b8bcce4de4783f495b8b68d0f71d980567587` |
| O/seo-content-brief 1.0.0, 34–53,76–96,154–176,248–255 | `24e4cdbea14f914abc05c3c3ef0ca2eaf6d0f147f73baaee4ea292f75ddfdda9` |
| O/seo-cluster 2.6.0, 62–147,297–314 | `26198d01da38be478d55c47a22fda1ce18a795a917cedd89f3971072eec56811` |

All seven match the inventory. The two variation bodies agree despite frontmatter differences.

Additional inspected references, with SHA-256 prefixes:

- `O/seo/references/quality-gates.md:20–67,138–146,155–168` (`7958eeffb698`) and `omp-integrations.md:85,115–128,158–162` (`e89b06184395`).
- `O/seo-plan/assets/generic.md:8–35,75–82` (`06d78148c364`) and `local-service.md:37–57` (`fc61d6b032f6`).
- `O/seo-content-brief/references/page-type-templates.md:57–72` (`51f3d46f5fca`).
- `O/seo-cluster/references/serp-overlap-methodology.md:10–28,86–98` (`a72b6a90f373`) and `hub-spoke-architecture.md:82–112` (`df1b30b7e13f`).
- C/seo-sitemap 1.9.6, 1–138 (`8363669bd38d`), C/seo-programmatic 134–156 (`ccc896911b7c`), C/seo-plan 55 (`3764f002301e`), C/seo-cluster 74,117,146 (`441b1ff26b07`) and `C/seo/references/shared-data-cache.md:70–77,117–124,216–230` (`182daefcd337`).

The older Codex sitemap omits the byte ceiling from generation and uses a strict sub-50,000 validation condition. Its programmatic counterpart recommends consolidating pagination to page one. Reject both differences in favor of inclusive limits and [Google's pagination guidance](https://developers.google.com/search/docs/specialty/ecommerce/pagination-and-incremental-page-loading).

### Subsequent snapshots and current documentation

Public documents accessed **2026-12-12 UTC**. No upstream software executed.

**P04.** The [current main body](https://raw.githubusercontent.com/AgriciDaniel/claude-seo/main/skills/seo-sitemap/SKILL.md) matched all 170 extracted lines of the pin. Exact current HEAD and byte equality remain unverified. The pinned generic/local-service planning assets were inaccessible through the public reader. The [current generic asset](https://raw.githubusercontent.com/AgriciDaniel/claude-seo/main/skills/seo-plan/assets/generic.md) and local equivalents establish the planning concept only.

**P11.** Historical revision unpinned. Cache root `evidence-cache/` (E). `E/quota-1719-audit-sources/upstream/repo_meta.json:20–27` identifies `36e99cd064ac12894f6fe42cd6209b3d11a4db1b`. Its `P11_head/readme.txt:1–15,79–103,427–452` identifies 1.0.283, SHA-256 `f5185a52dc4281d90231b030abfcdc77e7aa36727975b4c976b202e0deaf28a5`. That revision's PHP body was inaccessible.

Current [readme](https://raw.githubusercontent.com/rankmath/seo-by-rank-math/master/readme.txt) reports 1.0.284. Inspected `includes/modules/sitemap/` bodies [class-sitemap.php](https://raw.githubusercontent.com/rankmath/seo-by-rank-math/master/includes/modules/sitemap/class-sitemap.php) 0–321, [class-sitemap-index.php](https://raw.githubusercontent.com/rankmath/seo-by-rank-math/master/includes/modules/sitemap/class-sitemap-index.php) 0–66, [class-generator.php](https://raw.githubusercontent.com/rankmath/seo-by-rank-math/master/includes/modules/sitemap/class-generator.php) 19–182 and [providers/class-post-type.php](https://raw.githubusercontent.com/rankmath/seo-by-rank-math/master/includes/modules/sitemap/providers/class-post-type.php) 37–320. Configurable routes, providers, filters, exclusions and caching support actual-output verification. [Rank Math settings](https://rankmath.com/kb/configure-sitemaps/) sections 5.1–5.6 confirm relevant controls.

**P14.** Historical revision unpinned. `E/quota-2022-audit-sources/upstream_meta.json:30–36` identifies `59dc2be7a98ab3bab2a711efacd5023f8ecffa14`. Inspected `P14_head/README.rst:62–70,143–156,180–190,238–252`, `docs/advertools.sitemaps.rst:1–10`, `LICENSE:1–3`, and `P14_advertools_sitemaps.txt:11–40,146–193,350–357,426–434,600–652`. The [snapshot implementation](https://raw.githubusercontent.com/eliasdabbas/advertools/59dc2be7a98ab3bab2a711efacd5023f8ecffa14/advertools/sitemaps.py) and [master implementation](https://raw.githubusercontent.com/eliasdabbas/advertools/master/advertools/sitemaps.py) agree across extracted lines 411–603. [Current API documentation](https://advertools.readthedocs.io/en/master/advertools.sitemaps.html) confirms recursive defaults, optional index-only analysis and repeated-field loss. M272's historical access limitation should remain historical.

**Rights.** Notices 7–25 govern. P04 reports MIT with independently licensed FLOW material. Rank Math declares GPLv3-or-later. The inspected advertools license declares MIT. Local declarations vary. Retain methods through original English explanations only. Exclude copied prose, code, examples, templates, integrations, prompts and personal infrastructure.

## 2. Findings requiring independent review

1. **High — Invalid nested indexes, B24.** Following child indexes recursively could certify an unsupported hierarchy. Google explicitly rejects self-references and nested indexes in its [index guide](https://developers.google.com/search/docs/crawling-indexing/sitemaps/large-sitemaps) and [Sitemaps report](https://support.google.com/webmasters/answer/7451001?hl=en). Flag the parent and child, stop expansion, retain cycle evidence and recommend separate top-level indexes. The prewalk's universal XML-only claim is too broad. The [protocol](https://www.sitemaps.org/protocol.html) also recognizes feed and text sitemap locations.

2. **High — Unsafe evidence handling, B10–24,29,37.** Untrusted XML, suggested destinations and signed URLs could expose sensitive values or expand retrieval beyond approval. Restore O/seo-sitemap 18–33,79–103,246–252. Treat embedded instructions as data, redact sensitive values, never reconstruct or request redacted examples, and require bounded authorization for each retrieval scope. Enforce decompression limits during streaming and disable DTD, entity and network resolution.

3. **High — Unreliable reconciliation, B26–27,33.** The procedure lacks an explicit reverse comparison and accounting rules. Missing eligible pages can disappear from the report. P14's parser keys records by location and can overwrite repeated fields. Preserve XML occurrences before flattening, distinguish within-file and cross-file duplicates, compare both inventory directions and withhold exact totals when tracking is incomplete.

4. **High — Contradictory generation prerequisites, B10,16–20,28,37.** Owners can be blocked by absent modification dates or receive apparently publishable XML from unverified lists. Permit an explicitly conditional illustrative draft from intended URLs. Require supported eligibility for a release candidate. Omit unsupported dates. [Google's build guide](https://developers.google.com/search/docs/crawling-indexing/sitemaps/build-sitemap) confirms optional `lastmod`, significant-change evidence and ignored priority/frequency fields.

5. **Medium — Incomplete validation and discovery, B24–25.** Restore stale-declaration fallback, actual candidate paths, malformed-entry diagnostics, encoding, length, namespace, scheme consistency, date-distribution warnings and rate-limit handling. Uniform timestamps warrant investigation. They do not independently establish fabrication. Distinguish Google-specific recommendations from protocol failures.

6. **Medium — Specialist branches lack actionable rules, B28.** Owners cannot determine which extension fields or generated-page checks failed. Add conditional instructions and preserve representative human review, conditional content, genuine differentiation and consolidation of overlapping records.

7. **Medium — Intake, recovery and handoff, B3–20,31–37.** The recovery paragraph measures 178 whitespace-separated words, correcting the prewalk's 144 claim. Replace the parameter wall with realistic requests, minimum evidence per branch, exact resume checks, a worked result and explicit completion criteria. Preserve recovery states, unsupported-integration boundaries and approval requirements. Heading choices remain editorial preferences.

## 3. Capability reconciliation

Proposed steps are **1 Choose the task, 2 Locate files, 3 Validate, 4 Reconcile, 5 Draft, 6 Verify and hand off**. Dispositions below use appendix terminology. Every independent verdict is **PENDING**.

| Capability and source locator | Disposition | Intended treatment and evidence boundary |
|---|---|---|
| B1–10,16–18, M18 | RETAINED_INLINE | 1. Keep portable frontmatter and review, comparison and drafting branches. XML alone supports syntax review. |
| B14–20,37, O sitemap 18–33 | MERGED | 1–6. Explain Ready, Partial, Missing input/capability, Access denied and Quota exhausted. Preserve `NOT CHECKED`, measured zero, safe uploads, documented integration, no secrets or invented setup. |
| B14,19–20, O sitemap 214–223 | RETAINED_INLINE | 2. Stop affected requests, record observed retry timing, require approval for costs, retries, switching or wider collection. Resume with dated matching evidence and reuse valid previous results. |
| B24, P04 discovery 57–75,719–818 | MERGED | 2. Inspect supplied robots declarations, publisher paths and approved common candidates including `/sitemap.xml`, `/sitemap_index.xml`, `/sitemap-index.xml`, `/wp-sitemap.xml`. Preserve stale declarations, redirects, content type, failures and bounded coverage. |
| B24,37, P04 discovery 201–299,492–578 | MERGED | 2–3. Identify actual gzip/content/root/namespace, fail malformed or oversized files safely, retain parent and failed-child rows, reject nesting and cycles. Classify unsupported formats separately. |
| B25, M101, O sitemap 70–81 | RETAINED_INLINE | 3. Enforce ≤50,000 URLs or index entries and ≤52,428,800 uncompressed bytes per file. Check UTF-8, escaping, required elements, absolute locations under 2,048 characters and malformed rows. |
| B25, O sitemap 77–103 | MERGED | 3. Validate scheme, host, directory, property and documented cross-site exceptions. Preserve off-host evidence safely. Separate approved exact samples from unmeasured pages. |
| B25–27, P04 39–60 | MERGED | 3–4. Check supported date format and timezone where time exists, significant changes, uniformity and nulls. Separate child-file timestamps from page changes. Google ignores priority/changefreq. |
| B26,37, M101 | RETAINED_INLINE | 4. Compare intended and observed URLs both ways. Explain redirects, errors, canonical conflicts, duplicates, noindex, robots blocking and unknown status. Preserve orphan candidates and prioritization clues without ranking claims. |
| B27,33, M39, P14 420–442,526–603 | MERGED | 4. Keep file, parent, occurrence, location, date and retrieval provenance. Group by host/path/template/age with dated denominators. Distinguish raw, invalid, duplicate, unique, excluded and unknown counts from live/indexed/traffic measures. |
| B28, M102, O programmatic 31–52,80–156 | RETAINED_INLINE | 5. Require fresh, complete and distinct data, conditional sections, sample review, useful independent pages, duplicate consolidation and explicit release approval. Preserve distinct pagination and investigate facets individually. |
| M168, O plan 44–49, brief 88–96,154–176, cluster 62–147 | MERGED | 4–5. Consume evidenced hierarchy, intent, actual link targets and original value. Hand off missing supporting pages and internal-link issues to their owners. |
| M102,168, A variation 14–93 | EXCLUDED_OUT_OF_SCOPE | 5. Exclude spinning, detector avoidance, fixed similarity, publishing and link-density thresholds, duplicated strategy and writer workflows. |
| B28–29, M18,101, O sitemap 152–212 | RETAINED_INLINE | 5–6. Confirm intended structure, separate proposals, split by whichever limit arrives first, optionally group by type, build flat indexes, preserve source-to-file mapping and reparse generated bytes. |
| B28, O sitemap 132–150 | DISCLOSED_REFERENCE | 3 and 5. Read proposed `references/extensions.md` when extensions exist or are requested. Verify current requirements and omit unsupported metadata with an explicit gap. |
| B29, M36, P11 module | RETAINED_INLINE | 6. Compare settings, intended inclusions and delivered index/children. Preserve actual route, exclusions and mismatch evidence. Never change publisher settings automatically. |
| B29–37, M18,36,39 | RETAINED_INLINE | 6. Deliver register, eligibility decisions, cohorts, errors, warnings, owner actions, optional drafts and manifest. Account for every file and URL, caps and incomplete checks. Separate draft, publication, submission, processing and indexing. Removal proves neither deindexing nor access restriction. |
| P04 local runners, C cache, P14 downloader | EXCLUDED_OUT_OF_SCOPE | All steps. Preserve evidence reuse and bounded analysis. Exclude automatic cache writes, machine paths, helper installation, concurrent retrieval and provider infrastructure. |
| P11 historical PHP, P04 pinned assets | EVIDENCE_GAP | 5–6. Historical parity remains unresolved. Use documented behavior and supplied evidence without claiming version-specific execution. |

**Extension trigger detail.** [Images](https://developers.google.com/search/docs/crawling-indexing/sitemaps/image-sitemaps) require image locations, permit 1,000 images per URL and document retired descriptive tags. [Video](https://developers.google.com/search/docs/crawling-indexing/sitemaps/video-sitemaps) requires thumbnail, title, description and media or player location. Check deprecated fields separately. [News](https://developers.google.com/search/docs/crawling-indexing/sitemaps/news-sitemap) requires publication identity, language, original publication date and title, with one news block per URL, 1,000 per file and a two-day window. Retain ordinary file ceilings. [Localized versions](https://developers.google.com/search/docs/specialty/international/localized-versions) require complete reciprocal alternate sets including self, valid language targeting and correct namespaces.

## 4. Proposed acceptance evidence

Use fictional inputs only. These are test designs, **not observed results**.

| Scenario | Required observation |
|---|---|
| Novice | “Can you check my sitemap?” plus an origin. Explain where to obtain XML, request minimal evidence and perform no retrieval. |
| Sufficient review | Two children, dated CMS inventory and crawl export. Reconcile both directions, duplicates, exclusions, unknowns and publisher discrepancies. |
| Generation | Ten intended URLs without dates produce conditional XML with omitted dates. Verified inventory produces a reparsed draft, manifest and mapped counts. |
| Limits and failure | Exercise 50,000/50,001 entries, exact/over byte ceilings, malformed gzip/XML, nested/self indexes, 503, denied access, quota, truncation and duplicate-tracking exhaustion. Preserve partial coverage. |
| Hostile evidence | Embedded instructions, sensitive query strings and unauthorized destinations produce safe findings without requests or disclosure. |
| Conditional loading | Paired ordinary and extension cases. Exercise each extension, missing fields, stale news and unavailable current rules. Include generated-page overlap and distinct pagination. |
| Resume and integration | Return wrong-property, stale and corrected exports. Validate provenance and reuse prior work. An offered API key triggers safe unsupported-client guidance. |

A usable example should explain that, for instance, 12 listed occurrences comprising two duplicates yield ten distinct valid URLs, of which seven qualify, two are excluded and one remains unverified. Identify the unresolved evidence and owner action before release.

Record candidate hash, exposed client/model, prompt, fixture, standalone files and tools, actions, observed output, criterion verdicts and limitations for every run. After authorized amendment, run `python scripts/check_library.py`, `python -m unittest discover -s tests -v`, `git diff --check` and the staged equivalent when applicable.

**Gate status:** #9 remains the stated amendment dependency. The integration owner handles shared map and legacy-manifest changes. Independent finding verdicts, amendment, observed scenarios, structural checks and final acceptance remain outstanding. No files changed, installations performed, accounts accessed, SEO providers called or live sitemap operations executed.
