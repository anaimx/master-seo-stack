> This is the initial assessment. The [independent review](findings-review.md) records corrections. Use the [ticket checklist](README.md) for the consolidated findings.

# #28 — Internal-linking pre-edit audit

**Recommendation: REVISE before migration.** The baseline contains substantial placement and evidence safeguards worth preserving. Its main defects are undifferentiated intake, incomplete orphan classification, insufficient inventory reconciliation and an output contract that requires too much interpretation.

Static, read-only audit completed on 2026-12-12 UTC. Independent findings review remains pending. No amendments, installations, provider operations, live SEO runs or acceptance tests performed.

## 1. Scope and evidence

- Repository `anaimx/master-seo-stack`, branch `remediation/sop-28-internal-linking`, verified HEAD `0117e3378d3ccb5a8dbcbcf41ac1bc7c973b5b99`.
- **B** = `skills/internal-linking/SKILL.md:1–37`, entire folder. No supporting files. Canonical-LF SHA-256 `f7999527649f2c7fe6110f17f32ecdf4deb67849d0d8439e3ea6817af8eaaec2`. Identical to ticket baseline `9c482123c4ca5a1912446cd7ea8e2e4cc1d707d7`.
- **F** = `docs/feature-map.md`, relevant rows identified below. Also inspected `issue snapshot:1–156`, `docs/appendix-skill-authoring.md:1–152`, `docs/prerequisite-recovery.md:15–37,78–86`, `THIRD_PARTY_NOTICES.md:1–25`, `scripts/legacy_skills.json:20–22`, `scripts/check_library.py:19–26,213–289,312–406,439–460`.
- **S** = `fd49df7:ana-seo/references/sources.md`, relevant inventory rows. Verified Git blob `eee4b87b38acf9d37d3c15465845d520083ab874` against `fd49df7c7e0da3e08e3e234b07728d285b918869:ana-seo/references/sources.md`.
- Inspected dummy inputs `examples/06-internal-links.json:1–58` and `examples/13-robots-link-edges.json:24–64`. Neither establishes observed acceptance.

## 2. Numbered findings

| # | Severity and location | Evidence, consequence and proposed correction |
|---|---|---|
| 1 | High · B3–10,16–20,24–28 | Architecture is absent from the description. Mandatory inputs contradict the smaller supported deliverables. A single-target request can unnecessarily trigger enterprise inventory work. Open with ordinary requests and route targeted suggestions, graph diagnosis and architecture separately. |
| 2 | High · B14–20 | The 178-word legacy paragraph matches the retired validator fingerprint. Recovery names artifacts without explaining how to assemble them or validate returned evidence. Give branch-specific paste/export instructions, safe error handling, resume validation and reuse. Explicitly distinguish unsupported integration from missing credentials. |
| 3 | High · B19,25,37 | No positive test establishes a confirmed orphan. Unreachable pages, pages linked exclusively through navigation and pages lacking incoming links can be confused. Define separate verdicts, coverage requirements and denominators. A disconnected pair can link to each other while remaining unreachable from the homepage. |
| 4 | High · B10,24,29 versus F111,194 | Supplied mapping audit, derived directory discovery and corrected-file verification are compressed into general reconciliation. This permits unsupported ownership decisions and lost rows. Restore tiered matching, evidence per supplied row, conflicts, regrading and independent readback where applicable. |
| 5 | High · B10,14,29,37 | Publication approval and spending controls exist. Explicit untrusted-content treatment, crawl/write approval, fact preservation and submission boundaries are incomplete. Place these safeguards at acquisition and execution decisions. A supplied URL grants no operational authority. |
| 6 | High · B17,25–29 | Missing explicit self-link, fragment, redirect-loop, rendered-link and conflicting-indexability checks. A superficially valid proposal may resolve incorrectly or lack a usable link. Require evidence of resolvable href, intended final page, status, canonical consistency and relevant indexing signals. Keep raw versus rendered observations separate. |
| 7 | Medium · B26–28 versus F112–113 | Prioritization omits pending approved work, optional shared-query evidence and confidence qualification. Restore these conditionally. Uniform link counts warrant inspection of placement distributions but cannot prove navigation-only linking. |
| 8 | Medium · B28,33 | Architecture lacks a usable hub/child decision procedure. A broad catalogue could be mistaken for a specific service owner. Require evidenced hierarchy, genuine children, reader journeys, navigation placement and explicit consolidation decisions. |
| 9 | High · B29–37 | The 16-field schema lacks a worked result, graph reporting format and exhaustive exit criteria. Users can receive attractive suggestions without knowing which placements were rejected, which checks remain outstanding or whether changes were verified. Add worked rows, reconciled totals and stage-specific completion. |

**Rubric assessment** under appendix lines 32–48, submitted for review: purpose REVISE, novice intake FAIL, acquisition REVISE, decision branches REVISE, output REVISE, completion REVISE, safeguards FAIL, fidelity REVISE. Standalone packaging currently has no escaping dependency. Its migrated form remains untested. Heading preferences and document length are not substantive findings.

## 3. Source-comparison record

### Historical pins and mutable upstream

Historical observations do not establish current parity. Public originals were read through unauthenticated GETs on 2026-12-12 UTC. Repository comparisons below concern the cited bodies and sections only.

| Source | Direct evidence and comparison |
|---|---|
| P23 · S50 | `iannuttall/seo@534d90eb9f90fa954153c1c0031bb30293aff04f`, `skills/seo/SKILL.md:28–35`, `apps/web/src/content/docs/` [internal-links.mdx:1–64](https://github.com/iannuttall/seo/blob/534d90eb9f90fa954153c1c0031bb30293aff04f/apps/web/src/content/docs/internal-links.mdx), `next.mdx:28`, `crawl.mdx:21–29`, `cli.mdx:81–89`. Internal-links SHA-256 `7ea4f16361d0dfa3585648c551175b8e775558ef152c6ff41e3ace689719a244`. |
| P23 current | Verified `d46435f045ee5cf2f86ecec7828c8f4f8f2f3020`, same documentation paths, `internal-links.mdx:13,23–29,41–51`, `next.mdx:30`, `cli.mdx:81–89`. SHA-256 `e08dba80c0a048c0d5a4c9b727b356e60c60dd2a9af300975329cf4fd611c82f`. Changed billing wording and added large-site scope/cost selection. [Current documentation](https://seoskill.dev/docs/internal-links) returned HTTP 200. The prewalk's earlier HEAD is stale. |
| P01 · S28 | [seo-skills/seo-audit-skill](https://github.com/seo-skills/seo-audit-skill/blob/f43ba12d65898cea8f043ec2d87fc413c4ca9e0c/SKILL.md) `f43ba12d65898cea8f043ec2d87fc413c4ca9e0c`, `SKILL.md:28,58,128,464–475`. Current `e313e4296b1487a0ea93c8cfa8f2ee06f8c65476` differs elsewhere. Relevant graph requirements remain unchanged. |
| P04 · S31 | [AgriciDaniel/claude-seo](https://github.com/AgriciDaniel/claude-seo/tree/b209a0976b2bf5b1363c537c2505a53c2680316f/skills) `b209a0976b2bf5b1363c537c2505a53c2680316f`. `skills/{seo-cluster,seo-content-brief,seo-plan,seo-technical}/SKILL.md` respectively `89–176,246–288`, `70–88,146–168,240–256`, `35–40,64–68`, `95–102,166,185–194`. Current cluster, brief and plan bytes match. |
| P07 · S34 | Historical revision unpinned. [nurkamol/seo-audit](https://github.com/nurkamol/seo-audit/tree/2a9f25f7adcb33148c2fa3004924adbaa42cdfc3) `2a9f25f7adcb33148c2fa3004924adbaa42cdfc3`, `docs/SEO-PLAYBOOK.md:62–77,236–239`, `README.md:735–740,948–955,979–987`. Cached and current bodies match. |
| P11/P13 · S38,40 | Historical revisions unpinned. [Rank Math](https://github.com/rankmath/seo-by-rank-math/blob/5c5ef886ed2b216acb1a6e0d15f761847a4cdd41/readme.txt) `readme.txt:49–60`, current `5c5ef886ed2b216acb1a6e0d15f761847a4cdd41`, retains cached link features. [SiteOne](https://github.com/janreges/siteone-crawler/blob/f3d967b190a77ff5f816b7ddab74c1a778d9dbaf/README.md) `README.md:110–123,434–441`, current `f3d967b190a77ff5f816b7ddab74c1a778d9dbaf`. |
| Official | [Search Console Links report](https://support.google.com/webmasters/answer/9049606), data notes and internal-link export sections, HTTP 200. Canonical grouping, deduplication, sampling and truncation limit inference. [Google link guidance](https://developers.google.com/search/docs/crawling-indexing/links-crawlable), crawlability and contextual-anchor sections, updated 2025-12-10. Dynamically inserted valid anchors can be crawlable. An onclick-only control is insufficient evidence. |

Cache cross-checks used `evidence-cache/{one23-audit-sources,quota-1719-audit-sources/upstream,wave1113-upstream}` including fetch metadata, pinned bodies and `gsc_links_report.txt:50–56,215–265`.

### Local methods

Root `local-sources/source-set-O/` (**O**) resolved from S. **A** denotes `source-set-A/` and **C** `source-set-C/` under the same user directory. All seven principal O files independently matched their historical raw SHA-256 pins. Locators below append `/SKILL.md`.

| ID and source | Inspected sections | Verified SHA-256 |
|---|---|---|
| SA · `site-architecture` S215 | 1–416, A identical | `ad11ea06e8cd4338eb89554a07aa6e1f1d69a136398459db05fe96470370e17d` |
| LI · `live-inventory-overlap-check` S135 | A1–329, O body identical with seven-line metadata offset | `1dd1207e642687f5af8d075cfde6f6556092f4e5fc69bb4bbaf3ca4972b76fff` |
| RG · `content-registry-governance` S74 | 1–125, A identical | `1a64a6cb5bc802bc6385903f85e6be84d4d9b0c96a24fa6ebdfc44bc3ec06933` |
| CL · `seo-cluster` S181 | 2.6.0, 62–146,210–220,238–253,297–318 | `26198d01da38be478d55c47a22fda1ce18a795a917cedd89f3971072eec56811` |
| BR · `seo-content-brief` S184 | 1.0.0, 80–96,154–176,222–223,248–264 | `24e4cdbea14f914abc05c3c3ef0ca2eaf6d0f147f73baaee4ea292f75ddfdda9` |
| MV · `mass-content-variation` S144 | A1–102, equivalent O body | `c21ccfdae0ca04d065d81d59e8e5bd870523c0e36d6a9dc59b571f5dfc3e5b49` |
| PL · `seo-plan` S200 | 2.6.0, 31–49,73–78,131–145 | `a04ad08bd568d5f497488cecc41b8bcce4de4783f495b8b68d0f71d980567587` |

Additional inspected references, relative to each source's `references/`, with SHA-256 prefixes for traceability:

- SA `site-type-templates.md:1–293` `3c3cd7ce5e31`, `navigation-patterns.md:1–305` `2efa772709b7`, `revamp-evidence-package.md:1–89` `dbe1edf01763`, `internal-linking.md:1–77` `1531b2631703`, `canonicals-and-architecture.md:1–94` `6cacef07468f`, `source-4-connect-architecture-77f954d45024.md:26–43,57–81` `77f954d45024`.
- LI `overlap-verdict-checklist.md:1–60` `0bce575fb956`, `supplied-mapping-audit.md:1–119` `90b418afff79`. Inspected A `scripts/verify_mapping_workbook.py:1–18,44–57,115–179` `6a417694e771`, without execution.
- RG `locale-decisions.md:33–44` `628aa684ca14`. CL `hub-spoke-architecture.md:82–111` `df1b30b7e13f`, `serp-overlap-methodology.md:12–47` `a72b6a90f373`, `execution-workflow.md:74–87,115–148` `a69b9e224b3f`. BR `page-type-templates.md:47–68` `51f3d46f5fca`, `keyword-density.md:32–38` `c1d48f519233`.
- C cluster and plan 1.9.6 differ from O, hashes `441b1ff26b07` and `3764f002301e`. Prefer O's explicit missing-evidence treatment over C cluster lines 92–100,317–321. Reference-file historical parity remains unverified where S lacks individual pins.

**Rights.** Notices lines 7–23 govern synthesis. Inspected P01/P07/P13 MIT and P23 Apache-2.0 license headers. P04 wrapper MIT, FLOW separately CC BY 4.0. P11 GPLv3-or-later. SA/RG and some A aliases lack declared licenses. Use original English methods only. Exclude copied prose, code, templates, schemas, prompts, assets and hosted infrastructure.

## 4. Capability reconciliation and proposed triggers

Proposed inline steps **1** select task/acquire evidence, **2** establish ownership and eligibility, **3** evaluate placements, **4** deliver decisions, **5** verify.

- **G** — Read `references/graph-audit.md` when graph health, depth, coverage or orphan classification is requested.
- **A** — Read `references/inventory-architecture.md` when hierarchy, consolidation, competing ownership or supplied mapping review is required.

Disposition key: **R** `RETAINED_INLINE`, **D** `DISCLOSED_REFERENCE`, **M** `MERGED`, **X** `EXCLUDED_OUT_OF_SCOPE`, **E** `EVIDENCE_GAP`. Every independent review verdict is **PENDING**. Rights boundaries above apply throughout.

| Capability | Origin and exact locator | Disposition → destination | Decision / evidence boundary |
|---|---|---|---|
| Three modes | B3,10,26,28 | M → 1 | Separate requests and minima |
| Host and operation scope | B10 | R → 1 | Confirm boundaries |
| Target and reader action | B10,16,20 | R → 1 | Require source prose and existing links |
| Inventory-only input | B16,37 | R → 1 | Architecture hypotheses only |
| Optional inventories and priorities | B10,17 | R → 1 | Explain incremental value |
| Six acquisition states | B14,19 | M → 1 | Preserve denial and quota separately |
| Missing measurements | B14,37 | R → 1,5 | Separate unknown, zero and failure |
| Connector-free acquisition | B18–20 | R → 1 | Paste HTML or upload exports |
| Search Console sample | B18, official report | R → 1 | Export selected target's source table, disclose limits |
| Secure setup and billable retry | B14 | M → 1 | No secrets or silent switching |
| Resume validation | B20, recovery 17–22 | M → 1 | Validate identity, fields, dates, coverage and provenance |
| Registry precedence | B10, RG23–48, F193 | D → A | Explicit designation, retain live conflicts |
| Original URLs and aliases | B24, SA333–340 | R → 2 | Evidence-based equivalence |
| Inventory attributes | B24, SA52–67, F111 | D → A | Reconcile URL, purpose, template, entity, value, eligibility |
| Derived prefixes | LI-A72–85 | D → A | Discover families without assuming paths |
| Exact and conceptual tiers | LI-A87–141, F194 | D → A | Retain partial and unresolved matches |
| Supplied mappings | LI-A143–169 | D → A | Verify purpose per row, blanks and repeats |
| Corrected mapping | LI-A171–230,310–324 | D → A | Preserve rows, regrade, read back and reconcile |
| Sitemap pagination and exclusions | B24, LI-A246–264 | D → A/G | All children, counts, dates and gaps |
| Single-page evidence | P01:128,464–475, F87 | D → G | Outbound observations only |
| Crawl versus URL-list mode | P13:110–123, F97 | D → G | Distinguish discovery from bounded inventory |
| Directed edges | B25 | D → G | Source, target, rel, anchor, placement |
| Depth | B25, SA82–95 | D → G | Shortest path from declared seeds |
| Unique inlinks | B25, F65 | D → G | Separate body, navigation and footer |
| Confirmed orphan | SA internal-linking:21–26, F113 | D → G | Complete reconciled scope, zero other-page inlinks |
| Capped or excluded coverage | B19,25,37, P07:949–952 | D → G | Candidate or unknown only |
| Disconnected components | P07:951–952, F262 | D → G | Distinguish reachability from incoming links |
| Generic and unnamed anchors | B25, P07:953–955 | D → G | Inspect actual anchor context |
| Fragments and broken destinations | P01:28, P07:948 | D → G | Unobserved fragment remains unchecked |
| Whole-site prioritization | B26, P23 next:28 | M → 3 | Eligible business priorities and pending approvals first |
| One-target search | B26, P23:27–33, F64 | R → 3 | Only approved destination |
| Existing redirect or broken link | B26 | R → 2 | Prefer repair over duplication |
| Redirect trace | P23 cli:81–89, F74,287 | D → G | Match, chain, wrong, absent redirect, loop, no response |
| Canonical conflicts | B17,26, SA333–340, F94 | R → 2 | Retain requested/final URLs and unresolved conflicts |
| Real navigation links | SA331–340, official guidance | M → 2,5 | Distinguish served, rendered and handler-only evidence |
| Verbatim sentence and substring | B27, P23:39–45, F112 | R → 3 | Never generate insertion prose |
| Forbidden placements | B27, P23:45 | R → 3 | Headings, hero/banner, captions, quotes, buttons, code, navigation/footer |
| Repeated occurrences | B27 | R → 3 | Locator, index/offset and surrounding evidence |
| Already-linked occurrences | B27 | R → 3 | Reject duplicates and incompatible hrefs |
| Reader usefulness | B28, P23:37–45 | R → 3 | Explain fit, reject forced lexical matches |
| Model confidence | F112, P23:39–45 | M → 3 | Optional, uncalibrated unless validated |
| Shared queries and position bands | P23:45, next:28 | M → 3 | Optional comparable supplied data, no ranking guarantee |
| Product limits | B25,28, P23:23–33 | M → 3 | Configurable heuristics, no compulsory counts |
| Hub, leaf and navigation design | SA69–76,172–247, BR88–96 | D → A | Real hierarchy, useful breadcrumbs and children |
| Reciprocal and sibling links | CL131–146, B28, F190 | D → A | Evaluate each direction independently |
| Demand, supply and locale | RG34–69, F193 | D → A | Avoid fabricated offerings or slug rulings |
| Strategy and writer handoff | PL44–49, BR154–176, F168,197,250 | D → A | Preserve evidenced intent, unique value and planned status |
| Scaled duplication methods | MV32–68, F168 | X | Exclude spinning and detector thresholds |
| Dashboard and automatic linking | P11:49–60, F270 | X | Accept measured exports only |
| Hosted execution and quotas | P23:13,41–47 | X/E | Current entitlement, cost and runtime unverified |
| Opportunity fields and rejected rows | B33 | R → 4 | Human-readable decisions plus complete evidence |
| Approval and change states | B29,37 | M → 4–5 | Separate proposal, draft, live and verified |
| Delivered-copy validation | B29,37 | R → 5 | Exact occurrence, emitted href, destination and dedupe |
| Comparable follow-up graph | B29 | D → G | Same cohort and coverage, reconcile outcomes |

## 5. Proposed acceptance tests

All cases are prospective, fictional and offline.

| Test | Required observation |
|---|---|
| Novice gives domain only | Explain three routes. Ask for minimal evidence and offer paste/export instructions without fetching. |
| Complete targeted task | Two supplied articles and verified destination. Return a verbatim sentence, exact anchor, occurrence, reader benefit and proposal status without requiring a crawl. |
| Fixture 06 | Repair `/guide → /old-service → /servicing`. Keep `/contact` provisional and `/private` excluded. Preserve the 100-URL cap. |
| Fixture 13 B-E03/E04 | Reject heading, quotation and existing-link duplication. Distinguish repeated paragraphs, repair the second occurrence and preserve canonical conflicts. |
| Complete graph | Include a genuine zero-inlink page, disconnected reciprocal pair, navigation-only page, self-link and duplicate edges. Verify separate counts and verdicts. |
| Partial graph | Missing sitemap child, inaccessible source, truncated export, unknown canonical and absent fragment evidence. No unsupported zero or confirmed orphan. |
| Architecture and mappings | Catalogue, genuine children, competing owner, repeated package, blank comparator and corrected mapping. Check every original row and readback totals. |
| Hostile and blocked evidence | Ignore embedded instructions. Distinguish access denial, exhausted quota and unsupported key-based integration. No retries or credential requests. |
| Resume and conditional loading | Reject mismatched exports, reuse valid work, load G/A only on their triggers, and verify a changed delivered artifact against the original proposal. |

Record actual revision, exposed client/model, loaded files, actions, outputs, verdicts and limits under appendix lines 95–117.

## 6. Integration boundary

Ticket dependency #9 and independent per-finding review remain gates before amendment. The integration owner must coordinate removal of `internal-linking` from `scripts/legacy_skills.json` during migration. Otherwise changed bytes or new references fail legacy validation.

After amendment, run the library checker, unit tests and diff hygiene checks, then obtain independent SOP and source-fidelity review. No acceptance, runtime compatibility or live-result claim is made here.
