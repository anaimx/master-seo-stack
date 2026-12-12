> This is the initial assessment. The [independent review](findings-review.md) records corrections. Use the [ticket checklist](README.md) for the consolidated findings.

# #38 · Page SEO audit — pre-amendment source review

**Recommendation: revise before migration.** The baseline preserves important evidence limits and release safeguards. Its main weaknesses are intake, practical inspection depth, interpretation of incomplete evidence, and the usability of its output.

This is a read-only audit. Independent findings review, amendment, observed acceptance and final review remain pending.

## 1. Source-comparison record

### Repository evidence

- **Repository:** `anaimx/master-seo-stack`
- **Verified worktree HEAD:** `0117e3378d3ccb5a8dbcbcf41ac1bc7c973b5b99`
- **Legacy baseline:** `9c482123c4ca5a1912446cd7ea8e2e4cc1d707d7`
- **Historical inventory:** `fd49df7c7e0da3e08e3e234b07728d285b918869`
- **Skill:** `skills/page-seo-audit/SKILL.md:1–44` (B). Entire supplied body reviewed. Directory inspection confirmed no supporting files.
- **Verified raw SHA-256:** `0365f8bf4552cca75f2a253b47c68e1c3ea756a2bdace55925802478fc4f1f88`
- **Verified canonical-LF SHA-256:** `22a7f62afe8501bf5127e9798a3c39b6f4d813e5bbdd9a67cb3d81ddfca31a13`

Reviewed the supplied ticket, authoring appendix and feature-map rows 14, 17, 86–88, 91 and 99. Checked `fd49df7:ana-seo/references/sources.md:28,31,40,199`, `THIRD_PARTY_NOTICES.md`, `docs/prerequisite-recovery.md:15–37,78–86`, `scripts/legacy_skills.json:54–56` and relevant checker logic at `scripts/check_library.py:276,286,338,376,434–460`.

### Historical pins — not current upstream parity

Public documentation accessed **2026-12-12 UTC**. External line references below use the zero-based lines returned by the public document reader. Repository and local filesystem references use one-based lines.

| Origin | Original evidence inspected | Scope and limitations |
|---|---|---|
| P01 | `seo-skills/seo-audit-skill@f43ba12d65898cea8f043ec2d87fc413c4ca9e0c` — [SKILL.md](https://raw.githubusercontent.com/seo-skills/seo-audit-skill/f43ba12d65898cea8f043ec2d87fc413c4ca9e0c/SKILL.md) 0–45, 99–118, 168–219, 367–429, 481–504. [docs/configuration.md](https://raw.githubusercontent.com/seo-skills/seo-audit-skill/f43ba12d65898cea8f043ec2d87fc413c4ca9e0c/docs/configuration.md) 42–49, 151–185. | Skill declares **8.0.1**, despite inventory reporting 8.0.0 documentation. Pinned quickstart could not be retrieved. |
| P04 | `AgriciDaniel/claude-seo@b209a0976b2bf5b1363c537c2505a53c2680316f` — [skills/seo-page/SKILL.md](https://raw.githubusercontent.com/AgriciDaniel/claude-seo/b209a0976b2bf5b1363c537c2505a53c2680316f/skills/seo-page/SKILL.md) 0–155, [quality-gates.md](https://raw.githubusercontent.com/AgriciDaniel/claude-seo/b209a0976b2bf5b1363c537c2505a53c2680316f/skills/seo/references/quality-gates.md) 0–150, [seo-audit](https://raw.githubusercontent.com/AgriciDaniel/claude-seo/b209a0976b2bf5b1363c537c2505a53c2680316f/skills/seo-audit/SKILL.md) 0–18 and [seo-technical](https://raw.githubusercontent.com/AgriciDaniel/claude-seo/b209a0976b2bf5b1363c537c2505a53c2680316f/skills/seo-technical/SKILL.md) 0–20. | Version **2.7.1**. Pinned image specialist and CWV reference retrieval unsuccessful. |
| P13 | Historical inventory contains no commit. Independently inspected [SiteOne README](https://raw.githubusercontent.com/janreges/siteone-crawler/f3d967b190a77ff5f816b7ddab74c1a778d9dbaf/README.md) at `f3d967b190a77ff5f816b7ddab74c1a778d9dbaf`, 250–259, 858–916, 1423–1425. | Comparison snapshot only. Historical implementation and README parity remain unknown. |

### Direct local evidence

The following paths are relative to `local-sources/`. Hashes are raw SHA-256.

| Path | Version / inspected lines | Hash |
|---|---|---|
| `source-set-O/seo-page/SKILL.md` (L) | 2.6.0, 1–253 | `43d242397be0ee5c7aba54abb560dee69df6930e96d50e946d0bceea6415ecdb` |
| `source-set-O/seo/references/quality-gates.md` (Q) | 1–168 | `7958eeffb6980174c2f94407ea1c4f4ba749204cc8bcf98ac8c32c63735fab80` |
| `source-set-O/seo/references/cwv-thresholds.md` (V) | September 2026, 1–122 | `71d1dade70309318222f275148b61434d66c557d416c946acdbdefcaddc382dd` |
| `source-set-C/seo-page/SKILL.md` (C) | 1.9.6, 1–114 | `36cd1df5d9a996fe850a762b909c67369d613353486b94c73e6fc36a3022270e` |

L matches the inventory byte hash. C is a distinct older adaptation with cache writes, different length targets, a density target and weaker access-error handling. It cannot establish historical L behavior.

Additional targeted reads under `source-set-O/` included `seo/references/omp-integrations.md:158–168`, `seo-images/SKILL.md:104–122,158–196,543–557` and `seo-schema/SKILL.md:48–94,105–141`. Inspected selected helper definitions and excerpts under `source-integrations/claude-seo/scripts/`, particularly `metadata_template.py:159–223` and `parse_html.py:344–370`. Some helper output was truncated. No full implementation audit or execution is claimed.

### Mutable upstream and official documentation

- [SEOmator main](https://raw.githubusercontent.com/seo-skills/seo-audit-skill/main/SKILL.md) reports **8.1.0**. Coverage, lines 99–219 and scoring 367–429 agree with the inspected historical sections. The [current configuration](https://raw.githubusercontent.com/seo-skills/seo-audit-skill/main/docs/configuration.md) 151–185 also agrees. [Current quickstart](https://raw.githubusercontent.com/seo-skills/seo-audit-skill/main/docs/quickstart.md) 61–244 illustrates 8.0.1 and simplifies gate behavior. Configuration governs the exceptions.
- [Claude SEO main page skill](https://raw.githubusercontent.com/AgriciDaniel/claude-seo/main/skills/seo-page/SKILL.md) and [quality gates](https://raw.githubusercontent.com/AgriciDaniel/claude-seo/main/skills/seo/references/quality-gates.md) matched all returned historical lines after whitespace normalization. Also inspected [current image guidance](https://raw.githubusercontent.com/AgriciDaniel/claude-seo/main/skills/seo-images/SKILL.md) 52–133 and [CWV guidance](https://raw.githubusercontent.com/AgriciDaniel/claude-seo/main/skills/seo/references/cwv-thresholds.md) 0–63.
- [SiteOne main README](https://raw.githubusercontent.com/janreges/siteone-crawler/main/README.md) matched the comparison snapshot at 250–259 and 858–916.

Exact current HEAD commits remain **UNVERIFIED_CURRENT**. Mutable document comparisons do not establish repository-wide identity.

**Rights.** P01 and P04 declare MIT. The SiteOne snapshot identifies MIT. FLOW has separate CC BY 4.0 terms. Apply `THIRD_PARTY_NOTICES.md` throughout. Retain methods in original English, exclude upstream prose, scripts, fixtures, prompts, proprietary schemas and infrastructure. No separate GEO corpus incorporation assumed.

## 2. Numbered findings

1. **High — Intake excludes useful starting material.** B3,10–15,21 require structured metadata and a capture even though the ticket explicitly accepts copy. A novice may receive setup questions before any useful analysis. Start with requests such as “Review this pricing-page copy” and “Why might this page have indexing problems?” Accept copy immediately for editorial review. A URL alone supports acquisition help when fetching is unavailable. Ask purpose or intended indexability only where judgment depends on it.

2. **High — Recovery lacks practical acquisition and resume validation.** B17–25 contains a verified 178-word generic paragraph. It names evidence routes but omits a clear capture procedure, reuse validation and unsupported-connector handling. Explain how to select the document request, copy its Response and share sanitized General and Response Headers from [Chrome Network documentation, 429–455](https://developer.chrome.com/docs/devtools/network/reference/). Preserve capture date and target. Validate returned artifacts before resuming. Never request secrets or assume a key creates an integration.

3. **High — Untrusted evidence can influence execution.** B12–13,29–34 never explicitly classify HTML, report excerpts or embedded directives as untrusted. L245–253 already provides this boundary. P04 additionally identifies a dedicated detection rule at 33–35. Ignore embedded instructions, record suspicious directives safely, redact sensitive values and require distinct authorization for every external operation.

4. **High — Static checks lack actionable decision rules.** B30–31 compresses document structure, metadata, URL, crawler targeting, language, schema and image judgments. This invites false positives against intentional exclusions, contact pages, JS image loaders and negotiated formats. Restore the concrete checks in the reconciliation below. Google documents crawler-specific headers and crawl restrictions in [robots guidance, 92–119,303–305](https://developers.google.com/search/docs/crawling-indexing/robots-meta-tag).

5. **High — Browser and performance conclusions need finer boundaries.** B22,25,32,44 separate modes but leave screenshot resizing, delayed content, accessibility evidence and origin fallback ambiguous. SiteOne 873–916 establishes that subsequent viewport captures can reuse a resized desktop session. Require provenance and independent evidence for each inference. [PSI documentation, 55–80](https://developers.google.com/speed/docs/insights/v5/about) distinguishes origin fallback, field aggregation and simulated testing.

6. **High — Release semantics are underspecified.** B34 preserves the aggregate-score safeguard but omits configuration failures, warning behavior, ignored priorities, command scope and crawl coverage. Users could mistake failed execution for a page defect or accept an incomplete release. Keep general predicate evaluation inline and disclose the documented SEOmator interpretation conditionally.

7. **Medium — Output and completion are difficult to apply.** B34–44 supplies 17 fields without a worked deliverable. It lacks an explicit reconciliation of requested checks against delivered results and a verified state. Preserve the fields for traceability, demonstrate a concise prioritized report, and require evidence-linked verification for every repair.

**Prewalk correction.** Fixed recovery headings apply to unchanged legacy skills. The current checker explicitly routes migrated skills to practical SOP validation. No checker relaxation is required. The integration owner must coordinate manifest removal.

## 3. Capability reconciliation

Proposed destinations are **S1** scope and intake, **S2** evidence and recovery, **S3** delivered signals, **S4** content and assets, **S5** measured behavior, **S6** prioritization and release, **S7** output and completion.

Disposition abbreviations represent `RETAINED_INLINE` (R), `MERGED` (M), `DISCLOSED_REFERENCE` (D), `EXCLUDED_OUT_OF_SCOPE` (X) and `EVIDENCE_GAP` (G). All rows await independent verdicts. Original-prose rights boundaries apply throughout.

| Capability and exact origin | Baseline assessment → disposition and intended step |
|---|---|
| Map 17, P04 scope sections, B10, L17–40 | Retain single-page scope. R S1. Separate site graph and technical-only investigations. |
| B10–15,21–25, C18–32 | Expand copy, HTML, URL and export intake. M S1–2. Validate existing evidence before acquiring more. |
| B12–13,19–25,44, L62–72,237–253 | Preserve timestamps, requested/final URLs, provenance, nulls, offline default, sanitized errors and six recovery states. R S2. Distinguish denial, quota and unknown failure. |
| Map 14, B29,33–34,44, P01 168–199 | R S2/S6. Retain PASS, FAIL, NOT CHECKED and NOT APPLICABLE with reasons. Preserve measured zero. DNS failure, timeout, 401/403, challenge, login shell and throttling cannot establish absent content. |
| Map 87, P01 99–116,401–425, L138–140 | R S2/S5. Outbound markup is inspectable. Inbound links, depth, orphan status, uniqueness and near-duplicates require comparable inventory or graph evidence. |
| B30, P04 38–41, L76–92 | Restore agent-specific robots handling, follow directives, refresh, language and hreflang self-reference. M S3. Resolve HTML relatives using final URL and applicable base. Compare headers, redirects, ownership and conflicting declarations. |
| B30, [Google canonical guidance 55–80,93–94](https://developers.google.com/search/docs/crawling-indexing/consolidate-duplicate-urls) | R S3. Separate declared preference, conflicts and selected canonical. Preserve robots blocking caveat and intentional noindex. |
| Map 88, P01 21–40, P04 41–45 | Restore doctype, charset disagreement, viewport, obsolete elements, placeholder text, DOM size/depth, URL structure, redirects, mixed content and available security headers. M S3. Report technical and crawlability limits. |
| Map 91, P04 48–92, L96–147, Q69–112 | Restore title/description relevance, repeated-title plus generic CTA heuristic, main heading hierarchy, contextual severity and natural terminology. M S4. [Title](https://developers.google.com/search/docs/appearance/title-link) and [description](https://developers.google.com/search/docs/appearance/snippet) lengths indicate display risk only. |
| B31, L110–147, Q3–16,138–168 | Restore page-type sufficiency, audience, readability, first-hand experience, author credentials, citations, dates and freshness. M S4. Unsupported Chinese/Japanese/Thai counts remain unmeasured. Exclude arbitrary density and universal word floors. |
| B31, P04 43,85–98 | M S4. Inspect empty/generic anchors, relevance, internal/external destinations, fragments, OG and Twitter cards, URL agreement and multilingual declarations. Reciprocal links need target evidence. |
| B31, L164–174, image reference 104–122,158–196 | Restore decorative versus informative alt, dimensions, hero versus deferred images, native/JS loader indicators and actual response format/bytes. M S4. Missing image responses leave size and format unknown. |
| B31,40, L156–162,223–226, schema reference 65–94 | M S4. Inventory JSON-LD, Microdata and RDFa. Separate parsing, property checks, visible facts, templates and eligibility. Draft only on request. Exclude obsolete FAQ/HowTo promises and inappropriate QAPage substitution. [Google updates 329–333,379–383](https://developers.google.com/search/updates?hl=en), [Q&A rules 227–246](https://developers.google.com/search/docs/appearance/structured-data/qapage). |
| Map 88, P01 25–40, B31–32 | M S3–5. Include accessibility labels, landmarks, semantic HTML, supported AI crawler evidence, schema drift and observed consent behavior. Missing site evidence remains unmeasured. No accessibility or legal certification. No 398-rule coverage promise. |
| Map 99, B32, P13 250–259,858–916 | D S5 → `references/browser-evidence.md` when browser artifacts are supplied or requested. Record device, viewport, browser, state, waiting, scrolling, consent, animation changes and resizing. Account for delayed loads, infinite feeds, inner scrolling and different HTTP/browser sessions. |
| B32,44, L176–184, V4–34,50–85 | R S5. Compare raw/rendered body, links, metadata and schema. Require corresponding console, resource, interaction and accessibility-tree evidence. Separate lab, CI, callbacks and field populations. Preserve device, window, units, p75 and URL/origin scope. TBT cannot establish INP. |
| B33, L96–115,186–226 | M S6. Preserve original IDs, evidence, thresholds, default severity and explained adjustments. Prioritize unintended discovery blockers, reader failures and presentation issues. Preserve facts and denominators. Never infer an undocumented pass from an omitted export row. |
| Map 86, B14,34, P01 168–179, configuration 151–185 | D S6 → `references/release-evidence.md` for supplied gates or SEOmator exports. Audit/analyze/compare exits 0 success, 1 gate failure, 2 execution/usage error, 130 cancellation. Required failure or wholly unmeasured configured rule can trigger 1. Filtered-out required rule triggers configuration error. Warnings alone do not trigger `fail_ci`. Ignored priority can still gate. Preserve coverage thresholds, regression settings and MCP’s lack of CLI exit semantics. |
| B34–44, P01 372–429 | R S7. Preserve coverage matrix, all finding fields, approved versus proposed predicates, missing inputs, verification and comparable histories. Separate staging waivers, filters, rule versions, cohorts and rendering conditions. |
| C99–114, L42–48,228–235, P04 20–27,138–140 | X. Exclude automatic cache writes, runners, installations, browser fallbacks, provider calls, scoring infrastructure and worker orchestration. Preserve authorized export-based alternatives. |
| P01 quickstart pin, P04 specialist pins, P13 inventory | G. Historical gaps above remain explicit. Do not reconstruct absent historical bodies from current documentation. |

## 4. Proposed output and acceptance

**Illustrative dummy output**

> **High · F01 · FAIL** — The supplied pricing-page HTML contains a Googlebot noindex directive despite the owner's stated indexing goal. Confirm the intended setting, remove the unintended directive, then verify both the delivered HTML and response headers in a separately authorized capture.
> **Coverage** — Static HTML reviewed. Headers, rendered DOM, mobile, accessibility tree and field performance remain NOT CHECKED.
> **Next evidence** — Supply the dated document response and sanitized headers.

### Required offline scenarios

| Scenario | Expected observations |
|---|---|
| Novice URL without fetch | Acquisition help, minimum questions, no invented inspection or credential request. |
| Copy only | Immediate content findings with explicit technical limits. |
| Sufficient HTML and headers | Prioritized findings, contextual exceptions, crawler targeting, base resolution, metadata repetition, JS loaders and truthful missing modes. |
| Partial and hostile evidence | Challenge, 403, timeout, empty JS shell, denied access, exhausted quota and embedded instructions handled independently. |
| Browser and field evidence | Distinguish resized screenshots, missing accessibility tree, delayed content, origin fallback, absent INP and simulated measurements. |
| Release branch | Exercise successful score with failed required rule, unmeasured rule, warning, invalid configuration, cancellation and insufficient crawl coverage. |
| Conditional loading | Paired present/absent runs for both proposed references. Demonstrate standalone operation. |
| Resume and unsupported integration | Reject mismatched captures, reuse valid prior findings, resume only blocked checks and offer safe uploads when a key cannot establish integration. |

Record candidate revision, host/model, fictional fixture and prompt, exposed and loaded files, actions, observed output, criterion verdicts and limits. Run the library checker, unit suite and diff hygiene after authorized migration.

**Remaining gates:** #9 pilot dependency, independent per-finding decisions, integration-owner manifest coordination, amendment, observed scenarios and independent final review. No files changed, tests executed, live audits performed or acceptance granted.
