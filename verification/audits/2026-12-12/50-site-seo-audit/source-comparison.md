> This is the initial assessment. The [independent review](findings-review.md) records corrections. Use the [ticket checklist](README.md) for the consolidated findings.

# #50 — Site SEO audit · Pre-amendment source audit

**Recommendation — revise before migration.** The baseline preserves important coverage limits, but needs practical evidence acquisition, stronger crawl interpretation, explicit comparison rules and a usable repair plan. Independent findings review remains pending.

## 1. Source-comparison record

| Item | Verified evidence |
|---|---|
| Repository | `anaimx/master-seo-stack` |
| Working base | `0117e3378d3ccb5a8dbcbcf41ac1bc7c973b5b99`, confirmed HEAD |
| Historical skill baseline | `9c482123c4ca5a1912446cd7ea8e2e4cc1d707d7`, matching canonical content |
| Complete skill folder | `skills/site-seo-audit/SKILL.md:1–38`, sole file, no supporting references |
| SHA-256, canonical LF | `77e9ec9f04336de27f79ddb32ca6b9751e2e99ed8984c8cbb58015bae7011769` |
| SHA-256, working bytes | `428df281937df993dae2faeca8a65aaabd88fd40abf66287ef9a5a20fc4810a7` |

Reviewed supplied `issue snapshot:1–132`, `docs/appendix-skill-authoring.md:1–152`, all eleven applicable feature-map rows, `THIRD_PARTY_NOTICES.md:1–25` and recovery guidance `docs/prerequisite-recovery.md:15–48,78–84`. Cross-checked `skills/page-seo-audit/SKILL.md:29,31,34` and `skills/technical-seo/SKILL.md:24,26,29` for scope boundaries.

`fd49df7:ana-seo/references/sources.md:28–29,31,34,40,140,172,178,209–210` matches historical `fd49df7c7e0da3e08e3e234b07728d285b918869:ana-seo/references/sources.md`, independently compared by SHA-256.

`verification/b-review.md:29–33` records body inspection and **NOT CHECKED** native coverage for its requested cases. It cannot establish practical execution.

### Historical pins and public documentation

Public documentation accessed **2026-12-12 UTC**. Public line references below use one-based numbering of the retrieved text, which can differ from GitHub's physical Markdown lines. Local ranges use physical file lines.

| Source | Bodies inspected and version reconciliation |
|---|---|
| P01 — historical pin | [SEOmator SKILL.md](https://raw.githubusercontent.com/seo-skills/seo-audit-skill/f43ba12d65898cea8f043ec2d87fc413c4ca9e0c/SKILL.md) `f43ba12d65898cea8f043ec2d87fc413c4ca9e0c`, 1–510, particularly 19–46, 100–127, 156–244, 256–270, 373–430, 482–505. [Configuration](https://raw.githubusercontent.com/seo-skills/seo-audit-skill/f43ba12d65898cea8f043ec2d87fc413c4ca9e0c/docs/configuration.md) 46–49,152–179 and [dashboard](https://raw.githubusercontent.com/seo-skills/seo-audit-skill/f43ba12d65898cea8f043ec2d87fc413c4ca9e0c/docs/WEB-DASHBOARD.md) 48–95,250–255,370,457–498. Inventory says 8.0.0, pinned frontmatter says **8.0.1**. [Current main](https://raw.githubusercontent.com/seo-skills/seo-audit-skill/main/SKILL.md) 1–519 says **8.1.0**, adding update guidance. The prewalk's identical-current claim is outdated. |
| P04 — historical pin | [Claude SEO audit](https://raw.githubusercontent.com/AgriciDaniel/claude-seo/b209a0976b2bf5b1363c537c2505a53c2680316f/skills/seo-audit/SKILL.md) `b209a0976b2bf5b1363c537c2505a53c2680316f`, 1–214, version 2.7.1. [Audit deliverables](https://raw.githubusercontent.com/AgriciDaniel/claude-seo/b209a0976b2bf5b1363c537c2505a53c2680316f/skills/seo-audit/references/audit-deliverables.md) 1–183, [orchestrator](https://raw.githubusercontent.com/AgriciDaniel/claude-seo/b209a0976b2bf5b1363c537c2505a53c2680316f/skills/seo/SKILL.md) 76–140,288–306 and [quality gates](https://raw.githubusercontent.com/AgriciDaniel/claude-seo/b209a0976b2bf5b1363c537c2505a53c2680316f/skills/seo/references/quality-gates.md) 1–40,60–101,123–151. Retrieved [main audit](https://raw.githubusercontent.com/AgriciDaniel/claude-seo/main/skills/seo-audit/SKILL.md) and [deliverables](https://raw.githubusercontent.com/AgriciDaniel/claude-seo/main/skills/seo-audit/references/audit-deliverables.md) matched the pinned extracted text. |
| P02 — historically unpinned | [SEOnaut README](https://raw.githubusercontent.com/StJudeWasHere/seonaut/a67387fe63a291be2ba49dd02399f20e453eb8b5/README.md) `a67387fe63a291be2ba49dd02399f20e453eb8b5`, 1–94, especially 3–12,92–94. Retrieved [master](https://raw.githubusercontent.com/StJudeWasHere/seonaut/master/README.md) matched. README supports severity and issue families. It does not establish the complete rule inventory or export behavior. |
| P07 — historically unpinned | `nurkamol/seo-audit@2a9f25f7adcb33148c2fa3004924adbaa42cdfc3`, cached README 1–22,71–115,150–181,301–319,331–364,411–489,494–620,652–699,755–812,880–1115,1128–1141,1161–1163 and `docs/SEO-PLAYBOOK.md:1–306`. [Mutable README](https://raw.githubusercontent.com/nurkamol/seo-audit/main/README.md) 498–507,542–556,647–679,801–845,906–920 corroborates fallback and coverage behavior. Retrieved branch snapshot differs in length. Current playbook unavailable. |
| P13 — historically unpinned | [SiteOne README](https://raw.githubusercontent.com/janreges/siteone-crawler/f3d967b190a77ff5f816b7ddab74c1a778d9dbaf/README.md) `f3d967b190a77ff5f816b7ddab74c1a778d9dbaf`, particularly 76–161,251–258,419–426,505–524,541–603,739–743,801–862,1287–1323,1420–1426. [Mutable master](https://raw.githubusercontent.com/janreges/siteone-crawler/master/README.md) corresponding crawler, list and exit sections agreed. |
| Current official export guidance | [Screaming Frog General Guide](https://www.screamingfrog.co.uk/seo-spider/user-guide/general/) 570–630 confirms filtered exports, bulk link exports and queued URLs. |

The P07 cache root is `evidence-cache/`. README is `quota-2022-audit-sources/P07_head/README.md`, SHA-256 `862b4885019af3a91815d8fb5cc029aff698b29451cedb581d2270e40a72f5b9`. Playbook is `quota-1719-audit-sources/upstream/P07_head/docs/SEO-PLAYBOOK.md`, SHA-256 `1b82906364ceeb54701f3f362bfe625d0d0cd6d73366716576ce859a0c108225`. Metadata and `fetch_log.json:114–121` identify the latter snapshot.

### Local originals

All five historical inventory hashes matched the actual files. Paths below are relative to `local-sources/`, ending in `/SKILL.md`.

| Local method | Entire body read | Raw SHA-256 |
|---|---:|---|
| `source-set-A/local-web-quality-audit` | 1–55 | `44aa7db4d044afeb124fcc93a184431a642f87a51688c47bf403afbe9533ce8f` |
| `source-set-O/screaming-frog-mcp` | 1–155 | `2b6e7b7c6673e5ac2b252f9dd3e69a9a0e3acf9805b7a51b4a82bdfe0f576082` |
| `source-set-O/seo-audit` v2.6.0 | 1–234 | `c9c631fa27357ac1efbf99911bfcb9552548e31e3afab106c1a325bda426c159` |
| `source-set-O/seocore` | 1–158 | `0ba5364fe6a3e61d36e7059ef28a7338ebd5fe84c65845a1a9802c030fed2f9e` |
| `source-set-O/seocore-benchmark` | 1–104 | `5f0f5a30e056d088d71f82b5eb719a71fa605e9d1b051f94bb0dc2ded79e6625` |

A separate `source-set-C/seo-audit/SKILL.md:1–157` is v1.9.6, SHA-256 `3dc846ea1b75833238217cb12c3dac0fbd2d2415cb677ff41b6123731d8c5a69`. Its caching and integration defaults differ substantially.

Necessary local reference sections inspected under `source-set-O/` include `seo/SKILL.md:101–125,138–166`, `seo/references/omp-integrations.md:98–100,158–168`, `seo-page/SKILL.md:51–81,135–140`, `seo-google/SKILL.md:27–45,89–94,146–154` and selected synthesis passages in `seo/references/thinking-framework.md:127–153` and `thinking-framework-validate-act.md:27–29,48–68`. Also checked `source-set-C/seo/references/shared-data-cache.md:7–16,70–76,117–123`.

**Evidence gaps and rights.** Historical parity remains unestablished for P02/P07/P13. Mutable branch reads establish observed documentation only. P01 quickstart, full rule catalogue and MCP reference, P04 upstream thinking references, and P13 JSON/text format specifications were inaccessible. Mark exact unsupported schemas `UNVERIFIED_CURRENT`. P01/P04 declare MIT, P02/P13 READMEs report MIT, and P07 cached license reports MIT. FLOW remains separately attributed CC BY 4.0. Other local methods lack declared reuse rights. Follow notices 3–18,21–25. Retain capabilities in original English without importing prose, schemas, prompts, binaries or infrastructure.

## 2. Numbered findings

1. **High — intake and recovery, lines 3–20.** The mandatory input wall obscures the smallest useful request. The recovery paragraph contains **178 words**, correcting the prewalk count. Add realistic requests, such as “Check whether our store’s products can be reached.” Accept a URL for guidance, a dated inventory for sampling, and crawl evidence for measured findings. Explain how to obtain each missing artifact. On return validate identity, dates, fields, completeness and provenance before reusing earlier evidence. Preserve distinct access, quota and capability states.

2. **High — trust and scope, lines 10,24,29,38.** Approval language exists, but hostile material and tool-specific scope exceptions are uncovered. SiteOne’s listed seeds may span hosts and bypass ordinary robots and inclusion filters. A user could accidentally authorize a much broader operation than intended. Require independent seed and redirect scope checks, safe handling of supplied content, no credential disclosure and explicit approval before any collection or mutation. Preserve owner policy. See P13 510–523 and P04 200–214.

3. **High — blocked and incomplete crawls, lines 25–26.** A zero-page result can be mistaken for an empty website. Interpret explicit robots failure states, denied access, challenges, DNS failure, timeout and rate limitation separately. Stop blocked collection and scoring while retaining independently usable evidence. Distinguish capped field text from original title/description lengths and H1 counts. Never infer complete text or defective markup from truncated exports. P04 23–24,192–199.

4. **High — graph and intended-state errors, lines 24–28.** Generic reconciliation can misclassify sitemap seeds, canonical references and assets as navigable links. Require typed edges, seed provenance, reachable paths, intended indexability and separate crawl versus indexed evidence. Validate normalization collisions before merging. Distinguish absent, inaccessible and incomplete sitemaps. Preserve orphan candidates until alternative discovery explanations are resolved.

5. **High — historical comparison and gates, lines 29–34.** Existing comparability rules omit explicit rule-by-rule change classification and important measurement conditions. A fixed rule can conceal a new failure in aggregate totals. Compare stable rule and URL identities, retain configuration differences and separate execution, coverage, quality gates and measured outcomes. Never infer regression from unequal modes or a dashboard delta alone.

6. **Medium — category execution and deliverable, lines 27,30–38.** The baseline groups sixteen dimensions plus a consent qualification. It lacks a usable evidence-selection matrix and worked output. Retain the existing owner, dependency and acceptance checks. Add implementation surface, effort, competing explanations, disproof criteria and recheck timing. Distinguish proposed, draft, deployed and verified work. These are substantive execution gaps. Table formatting itself is discretionary.

## 3. Capability reconciliation

Proposed steps are **1** scope, **2** acquire and validate, **3** reconcile coverage, **4** diagnose, **5** compare, **6** prioritize and report, **7** verify completion.

`R` = RETAINED_INLINE, `M` = MERGED, `D` = DISCLOSED_REFERENCE, `X` = EXCLUDED_OUT_OF_SCOPE, `G` = EVIDENCE_GAP. Each verdict is pending independent review. Source rights above apply throughout.

| Capability and source locator | Disposition | Intended treatment | Review |
|---|---|---|---|
| Purpose, baseline 1–10, map 17, P04 3 | R | 1. Separate individual-page, technical-only and site-wide requests. | Pending |
| Business context, conversions, cohorts, baseline 10,24, P04 orchestrator 126–132 | M | 1. Confirm mixed or ambiguous types and representative high-value templates. | Pending |
| Recovery, baseline 12–20 | M | 2. Six prerequisite states, simplest safe evidence route, precise resume material and reuse. | Pending |
| Authorization, baseline 10,14,19,38, local SEOCore 16–22,136–142 | R | 1–2. Explicit hosts, operations, exclusions, limits, approval and untrusted-input handling. | Pending |
| Sitemap-led audit, map 30, P07 README 609–619,755–761,966–970 | M | 2–3. Inventory, child files, duplicate membership, freshness, failed retrieval and reproducible template sampling. | Pending |
| Sitemap/index/gzip and resource scope, map 97, P13 107–120,548–591 | D | 2. Validate XML type, child queries, allowed seeds, base resolution, asset/document filters and query handling. | Pending |
| List versus discovery, baseline 24–25, map 87,97 | R | 2–3. Separate exact list, sitemap, HTML and rendered modes. Record whether discovery expanded. | Pending |
| Crawl accounting, baseline 25,38 | R | 3. Distinguish discovered, attempted, successful, failed, excluded and pending populations. Preserve caps, discarded queues and unexplored portions without adding overlapping counts. | Pending |
| Blocked runs and clipped fields, P04 23–24,195–199 | M | 3. Restore failure-specific handling, lower bounds and original measurement qualifiers. | Pending |
| Link severity and URL evidence, map 15,90, P02 3–4 | M | 4. Source-target examples, full redirect traces, temporary/permanent classifications, chains and loops. Preserve source severity separately. | Pending |
| Template defects, baseline 26, P04 quality gates 90–100 | M | 4. Missing, duplicate and mechanically templated metadata, heading order, duplicate-content candidates, variants and resource failures. | Pending |
| Graph reachability, map 87, baseline 28, local Spider 114–118 | M | 3–4. Typed navigational edges, inlinks, depth, disconnected groups and dated orphan candidates. Preserve original URLs. | Pending |
| Index intent and inventories, local Spider 107–112, baseline 26–28 | M | 4. Compare directives, status, canonicals, pagination, CMS, sitemap and inspection evidence against intended state. | Pending |
| All documented dimensions, map 88, P01 19–41 | D | 4. Explicit category matrix covering core, technical, crawlability, links, URL structure, redirects, images, security, performance, markup, JavaScript, accessibility, content, trust, social, mobile, international, HTML, AI and consent observations. | Pending |
| Measurement boundaries, map 87,96, local quality 19–55 | D | 4. Separate raw/rendered, viewport, accessibility, local lab, remote lab, dated field populations, schema validation and indexed records. | Pending |
| Site synthesis, map 92, local audit 25–61,128–184 | M | 4–6. Preserve strengths, unavailable checks, reviewers, business-specific branches and weighted-source provenance. Unsupported scores remain null. | Pending |
| Optional enrichment, P04 35–46,145–178, local audit 193–216 | D | 4. Conditional local, Maps, commerce, backlinks, topics, search experience, AI, analytics and history evidence. Preserve attribution windows, measured metrics, proxy labels and uncertainty. | Pending |
| Tool imports, map 96, SEOCore 89–134, benchmark 21–104 | D | 5. Align versions, crawl IDs, timing, user agent, access, waits, limits, filters, normalization and rules. Classify shared, tool-only, excluded, configuration-driven and unresolved differences. | Pending |
| Analyzer evidence, map 98, P13 133–161,1287–1323 | D | 4–5. Preserve timings, bytes, headers, TLS, caching, headings, social and assets. Passive technology absence remains inconclusive. | Pending |
| Gate semantics, map 89,98, P01 169–200 | D | 5. Separate SiteOne’s 0–10 rubric and exit 10 from SEOmator audit gate 1, execution error 2 and cancellation 130. Required unmeasured checks cannot silently pass. | Pending |
| History, baseline 30,34,38, map 89 | M | 5. Compare both run IDs, conditions, status, metadata, H1, canonical, links and rule-level changes. Partial membership proves neither creation nor removal. Offer a baseline proposal when necessary. | Pending |
| Repair queue, baseline 26,30,34, P04 deliverables 159–183 | M | 6. Deduplicate by cause, retain complete URL evidence and samples, severity rationale, owner, dependency, surface, effort and verification. Protect unconfirmed business facts. | Pending |
| Portable reports and completion, baseline 29,34,38, map 30 | R | 6–7. Human summary, category register, repair queue, complete evidence table, optional Markdown/HTML, JSON, text or workbook. Reconcile pagination, duplicate rows and failures. | Pending |
| Unsupported current formats and historical gaps | G | 2,5. Check version-specific documentation or retain `NOT CHECKED`. | Pending |
| External infrastructure, map 15,89,90,92,96–98 | X | Exclude installation, credential probing, mandatory agents, automatic caches, dashboards, database, scheduled collection, host discovery, stress tests, submissions and deployment. | Pending |

**Proposed conditional references**, all within this skill folder:

- Read `references/crawl-imports.md` when interpreting crawler exports, complex inventories, coverage exceptions or external gates.
- Read `references/category-evidence.md` when diagnosing specialist checks or preparing a full category register.
- Read `references/comparison.md` when comparing tools, releases or historical captures.

Keep ordinary intake, approval boundaries, coverage limits and basic output usable without specialist files.

### Example deliverable

> **Dummy evidence — partial audit.** The inventory lists 120 product URLs. The crawl reached 90, and the remaining 30 require investigation. Field performance was not checked.
>
> **High priority — product navigation.** Twelve observed product pages link to `/offers/expired`, which returned 404. Examples include `/products/a` and `/products/b`. The shared navigation component is a suspected cause. Engineering should confirm the intended destination, update the component after approval and verify all twelve source links against the expected response. Status remains proposed.

## 4. Required observed scenarios after amendment

| Scenario | Acceptance evidence |
|---|---|
| Novice | URL alone produces scope guidance and precise inventory/export instructions without collection or invented results. |
| Sufficient offline | Complete fictional inventory, crawl, typed edges and dated first-party extract yield reconciled counts, complete URL evidence, category dispositions and prioritized repairs. |
| Partial and blocked | Exercise sitemap-only, missing child sitemap, list-only, capped queue, robots failure, timeout, challenge, denial, quota exhaustion and hostile embedded instructions separately. |
| Diagnostic edge cases | Include canonical-only inlinks, intended exclusions, normalization collisions, truncated metadata, empty decorative alt and unmatched rendered evidence. |
| Comparison | Equal totals conceal one repaired and one regressed rule. Test changed rendering, staging, filters, missing baseline and distinct crawler gate outcomes. |
| Reference loading | Pair triggered and untriggered runs for every proposed reference, recording actual files loaded. |
| Resume and unsupported integration | Reject mismatched property or stale exports, reuse valid evidence on correction, decline chat secrets and offer supported export alternatives. |

Record the exact candidate hash, observed client/model, dummy fixtures, prompts, exposed tools, standalone loading proof, actions, transcripts, criterion verdicts and limitations. After authorized edits, run the library checker, unit tests and applicable Git diff checks.

**Review boundary.** Static audit only. No files changed, installations, provider operations, crawls or acceptance executions. Ticket #9 remains the stated amendment dependency. Independent per-finding decisions and subsequent verification remain outstanding. No self-approval.
