> This decision concerns the initial findings only. Implementation is paused. See the [ticket checklist](README.md) for the current scope.

READY_FOR_AMENDMENT

# Independent pre-edit review — Ticket #30

**Overall verdict — ACCEPTED_WITH_MODIFICATION**

The audit establishes substantive usability and capability gaps. The proposed three-branch workflow and conditional references are appropriate, subject to the corrections below. [Dependency #9](https://github.com/anaimx/master-seo-stack/issues/9) was independently confirmed closed as completed on 2026-12-07. Its implementation commit `02b6282` is present in the reviewed history.

## 1. Evidence and provenance

Verified repository HEAD `0117e3378d3ccb5a8dbcbcf41ac1bc7c973b5b99`. The entire skill consists of `skills/keyword-clustering/SKILL.md:1–32` (`K`). Its canonical-LF SHA-256 is `b4353243ebae5b6cf75357c61a20b20b5ca2ca05f56b9b15e22da86b7621ae39`, matching the ticket baseline and legacy manifest.

Verified `fd49df7:ana-seo/references/sources.md` against `fd49df7c7e0da3e08e3e234b07728d285b918869:ana-seo/references/sources.md`. The audit's inventory hash and listed local skill/reference hashes match independently calculated values.

The four direct feature-map entries are `docs/feature-map.md:19,62,190–191`. Lines 59, 61, 112, 168 and 199 provide relevant interfaces and boundaries.

**Historical pins and current comparison, inspected 2026-12-12 UTC**

- [P04 cluster skill](https://github.com/AgriciDaniel/claude-seo/blob/b209a0976b2bf5b1363c537c2505a53c2680316f/skills/seo-cluster/SKILL.md), including its three planning and execution references. Default HEAD matched the historical pin. The audit correctly distinguishes bounded discovery from the local adaptation.
- [P23 historical research](https://github.com/iannuttall/seo/blob/534d90eb9f90fa954153c1c0031bb30293aff04f/apps/web/src/content/docs/research.mdx#L215-L235) and [current research](https://github.com/iannuttall/seo/blob/d46435f045ee5cf2f86ecec7828c8f4f8f2f3020/apps/web/src/content/docs/research.mdx#L247-L267). Default HEAD matched `d46435f…`. The cached historical research blob matches `f1d080931b191b3bd37c6abcf8f1c2da5bfbbe97`. Seed logic is unchanged. Current lines 189–191, 265, 287 and 301 support the reported changes.
- Directly inspected the audit's `S`, `SM`, `SH`, `SX`, `E`, `EC` and `EP` local bodies and relevant alternate-version and integration material. Nested references remain independently unpinned by the historical inventory.

## 2. Numbered findings

| Finding | Verdict | Independent assessment |
|---|---|---|
| 1. Entry and routing | **ACCEPTED** | K3–21 places technical requirements before usable intake. Generate persistent IDs for supplied queries. A topic alone permits discovery hypotheses and targeted questions. Missing business context limits fit judgments. |
| 2. Acquisition and safeguards | **ACCEPTED** | K15 contains 178 words and matches `scripts/check_library.py:19–22,371–378`. K19 provides insufficient capture guidance. Preserve the six acquisition states, safe recovery and explicit approvals. |
| 3. Discovery and candidate review | **ACCEPTED_WITH_MODIFICATION** | K24 lacks usable expansion and review mechanics. Retain S48–60 and E84–148. Make demand analysis, nonbrand discovery and market-specific screening conditional. A branded query can express genuine comparison or purchasing intent. |
| 4. Comparison strategy | **ACCEPTED_WITH_MODIFICATION** | K25–27 already establishes correct core mathematics and coherence checks. Restore seed-first proposals, caching and sensitivity analysis. Distinguish comparison count from acquisition count. Require independent confirmation of every proposed shared-page pair. |
| 5. Ownership and continuity | **ACCEPTED_WITH_MODIFICATION** | K28–29 needs import reconciliation and actionable resumption. Preserve incomplete drafts for review. Reject automatic recreation based on length, automatic link insertion and unsupported publication inference. |
| 6. Output and completion | **ACCEPTED** | K32 contains useful checks but lacks a worked decision and branch-specific completion. Include the failed-bridge example, unresolved evidence and a practical next action. |

## 3. Capability reconciliation verdicts

Row numbers follow `source audit:106–173`, starting with shared-page scope as row 1.

| Rows | Verdict | Required disposition or correction |
|---|---|---|
| 1–5 | **ACCEPTED** | Preserve scoped intake, optional upgrades, supplied evidence priority and acquisition states inline. |
| 6–11 | **ACCEPTED_WITH_MODIFICATION** | Distinguish unsupported integration, denial, quota, timeout and unknown failure. Preserve sanitized errors. Validate returning evidence and reuse valid captures. Require separate authorization for provider changes, billable retries, crawling, writes, submissions and publication. |
| 12–16 | **ACCEPTED** | Preserve keyword-first discovery, source lineage, original rows and provisional semantic suggestions. |
| 17–20 | **ACCEPTED_WITH_MODIFICATION** | Retain aggregation grain, comparable periods, impression-weighted position and documented variant membership. Separate query/page exports cannot establish associations. Keep provider zero, unavailable demand and observed impressions distinct. |
| 21–23 | **ACCEPTED_WITH_MODIFICATION** | Preserve optional category discovery, dominant and mixed intent, observed formats, all candidate fields and provisional actions. Explain local filtering assumptions. |
| 24–30 | **ACCEPTED_WITH_MODIFICATION** | Record ordered organic ranks, source, context, requested depth, returned rows, unique eligible destinations and exclusions. Preserve raw URLs. Require evidence before stripping parameters, protocol or trailing slash. Declare domain grouping separately. Cache once per equivalent query context. |
| 31–38 | **ACCEPTED** | Retain K26 formulas, denominators, null handling and all four editable complete-top-ten bands. Disjoint observed nonempty sets can measure zero. Incomplete captures remain unresolved for confirmation. |
| 39–43 | **ACCEPTED_WITH_MODIFICATION** | Document P23's descending-volume seed method and three-of-ten example, deterministic ties, unknown-volume ordering and singletons. Product batch limits are contextual. Review label confidence and business fit. Preserve original scores alongside sensitivity comparisons. |
| 44–45 | **ACCEPTED** | Require all-pair coherence and compatible tasks, entities, formats and business constraints. |
| 46–49 | **ACCEPTED_WITH_MODIFICATION** | Review existing owners first. Test visitor paths, distinct usefulness, both hub-link directions and meaningful sibling links. Qualify orphan findings against inventory coverage. |
| 50–54 | **ACCEPTED_WITH_MODIFICATION** | Validate supplied strategy identity, version, duplicates, missing entries and changed artifacts. Preserve journal history, hub dependencies, brief differentiation and outstanding future links. |
| 55–57 | **ACCEPTED_WITH_MODIFICATION** | Define unique planned-page denominators and overlapping statuses explicitly. Preserve publication and verification dates separately. Retain SX133–188 diagnostics, including coverage, connectivity, conflicts, image and length checks where evidenced. Missing checks cannot pass. |
| 58–63 | **ACCEPTED** | Preserve scoped deliverables, exhaustive reconciliation and the four mapped method families with distinct ownership, briefing and writing boundaries. |
| 64–66 | **ACCEPTED** | Exclude fabricated skipped scores, unrestricted transitive unions, mandatory quotas and source-specific infrastructure. Preserve useful discovery and handoff mechanics. |
| 67 | **ACCEPTED_WITH_MODIFICATION** | Correct the cache-write locator to `source-set-C/seo-cluster/SKILL.md:339–342`. S25–31 concerns integration and output controls. |
| 68 | **ACCEPTED** | Retain the runtime, price and quota evidence gap. |

## 4. Additional safeguards and test corrections

[Google's export guidance](https://support.google.com/webmasters/answer/12919797?hl=en) documents truncation and conversion of unavailable values into exported zeros. Require provenance before interpreting ambiguous zeros. [Google Ads historical metrics](https://developers.google.com/google-ads/api/reference/rpc/v26/GenerateKeywordHistoricalMetricsResult) supports combined close variants. Equal values or token signatures alone cannot establish shared measurement buckets.

The proposed offline matrix is **ACCEPTED_WITH_MODIFICATION**.

- Fixture 07 contains two observed pages for one query, an off-fit retail query with missing results, and separate null and zero observations. Preserve these distinctions.
- Fixture 10 supports intersections `2,2,1`, Jaccard `½,½,⅕`, and overlap coefficients `⅔,⅔,⅓`. Supply explicit capture provenance and meaningful query tasks for a complete ownership scenario.
- Fixture 22 supports undefined empty-set ratios, measured disjointness and incomplete opaque destinations. Add a one-empty-set case to distinguish mathematical definitions from operational eligibility.
- Add a positive coherent group, conflicting high-overlap intents, duplicate destinations, stale returning evidence, unsupported-key intake and paired loading checks for each proposed reference. Record actual standalone observations under the appendix receipt requirements.

## 5. Rights and review limits

`THIRD_PARTY_NOTICES.md:9–23` governs reuse. Independently verified P04's MIT and P23's Apache-2.0 license headers. Preserve separate FLOW attribution and use original English explanations exclusively. Exclude third-party prose, code, templates, schemas and assets.

The ancillary lexical helper referenced at feature-map line 199 was inaccessible locally. Record this evidence gap without claiming implementation parity. Its provisional-only boundary is independently supported by K24 and EC11–14.

Static review only. No mutations, tests, installations, live SEO operations or provider execution occurred. Manifest removal remains with the integration owner. This verdict clears the corrected amendment scope only. Final acceptance and publication authorization remain outstanding.
