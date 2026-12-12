> This is the initial assessment. The [independent review](findings-review.md) records corrections. Use the [ticket checklist](README.md) for the consolidated findings.

# #30 — Keyword clustering | Pre-edit audit

**Repository** `anaimx/master-seo-stack`
**Reviewed base** `0117e3378d3ccb5a8dbcbcf41ac1bc7c973b5b99`
**Assessment** Substantive revision recommended. Independent findings review pending.
**Scope** Static, read-only inspection on 2026-12-12 UTC. No amendments, installations, provider operations or live SEO runs.

## 1. Evidence and provenance

### Repository baseline

`K` denotes `skills/keyword-clustering/SKILL.md:1–32`, the entire skill folder. No supporting files or cross-folder runtime references exist.

Canonical-LF SHA-256:

`b4353243ebae5b6cf75357c61a20b20b5ca2ca05f56b9b15e22da86b7621ae39`

Identical at the reviewed base, ticket baseline `9c482123c4ca5a1912446cd7ea8e2e4cc1d707d7` and `scripts/legacy_skills.json:26–28`.

Read `issue snapshot:1–152`, `docs/appendix-skill-authoring.md:1–152`, `THIRD_PARTY_NOTICES.md:1–25`, relevant `docs/feature-map.md` rows (`F` below), `docs/prerequisite-recovery.md:15–57,78–88` and `scripts/check_library.py:19–22,369–381`.

`fd49df7:ana-seo/references/sources.md:1–13,31,50,100,181` matches `fd49df7c7e0da3e08e3e234b07728d285b918869:ana-seo/references/sources.md` by canonical-LF SHA-256 `4191bb00557784707e48a7f2482d3caefad076bc60431b2b5af4ab553e67d131`.

### Historical pins — not current upstream parity

| ID | Directly inspected original bodies |
|---|---|
| P04 (`P`) | [AgriciDaniel/claude-seo](https://github.com/AgriciDaniel/claude-seo/tree/b209a0976b2bf5b1363c537c2505a53c2680316f/skills/seo-cluster) @ `b209a0976b2bf5b1363c537c2505a53c2680316f`, version 2.7.1. `skills/seo-cluster/SKILL.md:1–365`, `references/serp-overlap-methodology.md:1–108` (`PM`), `references/hub-spoke-architecture.md:1–181` (`PH`), `references/execution-workflow.md:1–180` (`PX`). |
| P23 (`R`) | [iannuttall/seo research](https://github.com/iannuttall/seo/blob/534d90eb9f90fa954153c1c0031bb30293aff04f/apps/web/src/content/docs/research.mdx) @ `534d90eb9f90fa954153c1c0031bb30293aff04f`, `apps/web/src/content/docs/research.mdx:25,79–106,155–166,209–235,251–267,420–425`, adjacent `next.mdx:38–54`. Cached `one23-audit-sources/p23-pin-research.mdx` independently matches upstream Git blob `f1d080931b191b3bd37c6abcf8f1c2da5bfbbe97`. |

### Local method bodies

Exact raw-byte SHA-256 below. Paths relative to `local-sources/`. Read the O bodies completely and compared alternate bodies and references by content/diff.

`S` = `source-set-O/seo-cluster/`, L:seo-cluster 2.6.0, 2026-11-11.
`E` = `source-set-O/evidence-led-pillar-clustering/`, L:evidence-led-pillar-clustering, unversioned, 2026-11-24.

| Locator | SHA-256 |
|---|---|
| S `SKILL.md:1–328` | `26198d01da38be478d55c47a22fda1ce18a795a917cedd89f3971072eec56811` |
| SM `references/serp-overlap-methodology.md:1–108` | `a72b6a90f3739a68016a39739228d5ddd022972af3ae726b517497382b93b721` |
| SH `references/hub-spoke-architecture.md:1–190` | `df1b30b7e13fc7c49db20f0210316e1d5650bc611ecbd61e85a240412bf47ccd` |
| SX `references/execution-workflow.md:1–188` | `a69b9e224b3f732aaee4392cfd3ef5d211723d41a5535dc50c7452e01d12d809` |
| E `SKILL.md:1–219` | `6589916cd90872235a6aa3adfca00c579d84385229971931474fbf8c9204d467` |
| EC `references/pillar-clustering-contract.md:1–32` | `e9bf257a12cead6fc2d6cebed1efdd3ae41f24b6f79afc4722b2ed51361e3cbe` |
| EP `references/keyword-first-structure-pipeline.md:1–62` | `8da607058e9d1facf16b43896381bb84eba4738d4ada151479b2aac8034d3be7` |
| E `references/rewrite-provenance.md:1–15` | `d0d1866ef81669c9a1f482a73facbc750ed4b8e45dc9b4cb743344deac01a042` |

Both O skill hashes match the historical inventory. That inventory does not independently pin these nested references.

`source-set-A/evidence-led-pillar-clustering/SKILL.md:1–213` matches its historical `3ca3f57af786a82a3bbde0869e70fae5baba1cd363704558473b054b6aa76674`. Body and three references match E. Frontmatter differs, including omitted license.

`source-set-C/seo-cluster/` is a distinct 2026-06-06 snapshot, declared 1.9.6.

| File | SHA-256 |
|---|---|
| `SKILL.md:1–342` | `441b1ff26b070c108a828c8308f7095e2d439c7caf0b0e9dbc0865134e11cc03` |
| `references/serp-overlap-methodology.md:1–108` | `a0c02dcd394a0cfe4636c02ce03da4ff58dc68b6f55ee0b3b9e36e10f20f7662` |
| `references/hub-spoke-architecture.md:1–181` | `4da7073a96a1b0b46d66d57d240180c745f07f13a49bea37b50eb5a9cdf99115` |
| `references/execution-workflow.md:1–180` | `7e5e067689a2ebe82d0a949a4b9b9c6568fc283e31a6b6e928fbb7677438f0db` |

Its overlap and execution references match P04 blobs. S provides stronger missing-evidence protections. Also inspected `source-set-C/seo/references/shared-data-cache.md:7–16,70–94,117–125,147` and `source-set-O/seo/references/omp-integrations.md:119,128,162,168` for reuse and authorization boundaries.

### Mutable upstream and official documentation

Accessed 2026-12-12 UTC through public read-only GETs.

- P04 default HEAD matched its historical pin. P04 includes bounded audit discovery at lines 40–69, absent from S.
- P23 default HEAD was [`d46435f045ee5cf2f86ecec7828c8f4f8f2f3020`](https://github.com/iannuttall/seo/blob/d46435f045ee5cf2f86ecec7828c8f4f8f2f3020/apps/web/src/content/docs/research.mdx), superseding the prewalk's claimed current revision. Inspected `research.mdx:27,81–108,177–196,239–267,283–301,413–418` (`RC`) and `next.mdx:58–75`. Seed logic remains unchanged. New guidance covers exact-page recovery, absent business context, potentially chargeable failed retries and named exclusion of empty organic sets. [Published research documentation](https://seoskill.dev/docs/research) corroborates these distinctions.
- Google documents [query-filtered page inspection](https://support.google.com/webmasters/answer/17010961?hl=en), [aggregation and omitted queries](https://support.google.com/webmasters/answer/17011259?hl=en), [export limits](https://support.google.com/webmasters/answer/12919797?hl=en) and [combined close-variant metrics](https://developers.google.com/google-ads/api/reference/rpc/v26/GenerateKeywordHistoricalMetricsResult).

**Rights.** Verified P04 [MIT header](https://github.com/AgriciDaniel/claude-seo/blob/b209a0976b2bf5b1363c537c2505a53c2680316f/LICENSE) and P23 [Apache-2.0 header](https://github.com/iannuttall/seo/blob/534d90eb9f90fa954153c1c0031bb30293aff04f/LICENSE). Notices lines 9–23 govern reuse. FLOW remains separately attributed CC BY 4.0. Local declarations do not establish every reference's redistribution rights. Use original English explanations exclusively. Exclude source prose, code, schemas, prompts and assets.

**Unverified gaps.** Provider runtime, account entitlements, current charges, client connectors, ranking efficacy and general applicability of local market thresholds remain unverified. Earlier Linux rewrite provenance supplies abbreviated hashes only.

## 2. Numbered findings

1. **High — Entry and routing, K3–21,24–29.** Technical requirements precede the practical minimum. A novice may abandon a useful provisional task or supply unnecessary data. Start with “Which searches should share a page?” Accept a plain list, business purpose and market/language. Generate stable IDs when absent. Route provisional grouping, measured comparison and plan resumption separately.

2. **High — Acquisition and safeguards, K13–21.** Line 15 contains the retired 178-word paragraph, independently counted. Its opening matches the migration rejection fingerprint. Line 19 points to a generic homepage. Replace with short capture/export instructions, untrusted-input handling, explicit operation approvals, integration limits and validated resume steps. Distinguish denial, quota and incomplete evidence.

3. **High — Discovery and candidate review, K24,28,32.** F190–191 promise seed expansion and a reviewable inventory. Existing instructions omit practical expansion, dominant/mixed intent handling, candidate fields, close-variant demand controls and visitor-path testing. Restore these methods before assigning pages. Otherwise duplicate demand and premature architecture can distort priorities.

4. **High — Comparison strategy, K25–27.** Exact math and anti-transitivity are sound. F62's seed-based option is missing. Capture reuse, boundary sampling, fluctuating results and ambiguous threshold decisions lack actionable guidance. Restore optional seed-first proposals and independent all-pair confirmation. Reject P04's invented skipped scores and EP's unrestricted transitive grouping.

5. **High — Ownership and continuity, K28–29.** The journal names fields without explaining import validation, conflicting owners, changed plans, incomplete drafts or scorecard denominators. This permits duplicate page assignments and false completion. Add evidence-based reconciliation and dependency ordering before recommending remaining work.

6. **Medium — Output and completion, K31–32.** Existing validation is meaningful but compressed. No worked decision illustrates a failed bridge, and the output list implies every branch needs execution artifacts. Supply a compact example and branch-specific exit checks covering every candidate, pair, owner and outstanding action.

**Packaging assessment.** K1–4 is flat and the folder is currently self-contained. No escaping-link defect found. Heading preferences alone warrant no finding.

## 3. Capability reconciliation and planned triggers

Proposed inline steps are **1** intake, **2** candidates, **3** evidence comparison, **4** coherence and ownership, **5** delivery.

Proposed supporting files under `skills/keyword-clustering/references/`:

- **M** `overlap-review.md` when measured results, thresholds or seed-based grouping are requested.
- **A** `architecture-and-resume.md` when reviewing ownership, planning links or importing/resuming execution.
- **D** `candidate-evidence.md` when expanding seeds, aggregating exports or evaluating demand and market-specific exceptions.

Disposition key: **I** `RETAINED_INLINE`, **R** `DISCLOSED_REFERENCE`, **Mrg** `MERGED`, **X** `EXCLUDED_OUT_OF_SCOPE`, **G** `EVIDENCE_GAP`. All are proposals. **P** in the final column means independent verdict pending.

| Capability / rule | Origin | Exact locator | Decision | Target | Evidence / rationale | Review |
|---|---|---|---|---|---|---|
| Shared-page decision and scope | Baseline | K3–8 | I | 1 | Separate research and final mapping | P |
| Minimum literal queries and context | Baseline | K11,17 | I | 1 | Assign missing IDs | P |
| Optional owners, taxonomy and journal | Baseline | K11,18 | I | 1 | Request only when needed | P |
| Inspect supplied evidence first | Baseline | K15,19 | I | 1 | Paste/upload before integrations | P |
| Six acquisition states | Baseline | K15 | I | 1,5 | Separate from check verdicts | P |
| Missing capability or unsupported key | Baseline/local | K15,S29 | I | 1 | Secure supported setup or export | P |
| Denial | Baseline | K20 | I | 3 | Preserve safe error and alternatives | P |
| Quota and billing | Baseline/local | K15,20,S85 | I | 3 | No silent switch or retry | P |
| Untrusted evidence and approvals | Historical/local | P350–361,E150–154 | I | 1,5 | No secrets, unauthorized operations or mutations | P |
| Resume return material | Baseline | K21 | I | 3 | Add vertical, source, tolerance and provenance | P |
| Resume validation and reuse | Local | SM102–108,E182–189 | I | 3 | Validate identity, dates, coverage and conflicts | P |
| Discovery before architecture | Local | F191,E51–68 | Mrg | 2 | Restore broad evidence-first intake | P |
| Seed expansion and deduplication | Historical/local | P75–87,S48–60 | R | D | Related searches, questions, modifiers, optional second pass | P |
| Observed versus synthetic evidence | Baseline/local | K24,P51–63 | I | 2 | Never infer measured demand | P |
| Stable rows, tabs and dispositions | Baseline | K24,32 | I | 2,5 | Preserve originals and reconcile counts | P |
| Semantic and lexical proposals | Baseline/local | K24,EC11–14 | I | 2 | No universal cosine or cluster count | P |
| Structured aggregation and trends | Local | E84–95 | R | D | Raw lineage, weights, comparable windows | P |
| Query-page association | Historical | R215–221 | R | D | Filtered or joined evidence only | P |
| Demand zero versus unknown | Historical | F59,R79–89 | R | D | Preserve observed impressions independently | P |
| Close-variant duplication | Local | E168–171,EP14–18 | R | D | Confirm grouping before aggregation | P |
| Nonbrand and off-fit screening | Local | EP49–57 | R | D | Separate category seeds and domain review | P |
| Intent and page format | Historical/local | P117–152,SH63–80 | I | 2 | Informational, comparison, transactional, navigation, mixed | P |
| Candidate inventory | Local | EC16–23 | I | 2 | Signal, related URLs, topic, group, type, pattern, action | P |
| Comparable capture context | Baseline | K11,25 | I | 3 | Engine, vertical, locale, language, device, depth, window | P |
| Organic eligibility | Historical/baseline | F61,K25,PM14–18 | R | M | Exclude ads and feature blocks | P |
| Wrappers and truncated paths | Baseline/current | K25–26,RC189–191,253 | R | M | Unresolved identities reduce completeness | P |
| Evidence-backed URL normalization | Baseline | K25 | R | M | Preserve meaningful URL distinctions | P |
| Page versus domain overlap | Historical/baseline | F62,K25,R215 | R | M | Separate measures and conclusions | P |
| Capture counts and completeness | Baseline | K25–26 | R | M | Report eligible unique destinations | P |
| Pair selection and caching | Local | SM49–65,108 | R | M | Reuse sets, pre-group, check boundaries | P |
| Exact intersection and set sizes | Baseline | K26 | R | M | Record shared URLs and count | P |
| Jaccard | Baseline | K26 | R | M | Intersection divided by union | P |
| Overlap coefficient | Baseline | K26 | R | M | Intersection divided by smaller set | P |
| Zero denominators | Baseline | K26 | R | M | Undefined ratio | P |
| Missing/skipped/incompatible pairs | Baseline/local | K26,SM63–84 | R | M | Null, including missing diagonals | P |
| Empty or incomplete capture | Current/local | RC301,SM19–23 | R | M | Named unresolved pair, no padding | P |
| Complete top-ten bands | Baseline | K26 | R | M | Preserve 7–10, 4–6, 2–3, 0–1 review bands | P |
| Other depth or partial captures | Baseline | K26 | R | M | Declare separate rule, suspend unsupported interpretation | P |
| Seed-first grouping | Historical | F62,R223–233 | R | M | Restore ordered seed comparison and singletons | P |
| Model labels and business fit | Current | RC263–265 | R | M | Review judgments, unknown fit stays empty | P |
| Threshold sensitivity | Baseline/local | K27,SM41–47 | R | M | Explain borderline choices and alternatives | P |
| Fragmented markets | Local | E172–175,EP28–31 | R | M | Test disclosed modifier fallback as judgment | P |
| Volatility and ubiquitous domains | Historical/local | R221,SM93–98 | R | M | Compare snapshots and disclose sensitivity | P |
| Nonadjacent coherence | Baseline | K27,32 | I | 4 | Review all co-owned pairs or split/defer | P |
| Task/entity/business compatibility | Baseline | K27 | I | 4 | High overlap cannot override conflicting tasks | P |
| Existing owner precedence | Local/baseline | K28,EC25–28 | I | 4 | Review conflicts before proposing URLs | P |
| Hub and distinct spokes | Baseline/local | K28,SH29–61 | R | A | Broad task and useful subproblems | P |
| Visitor path and scale | Local | EC30–32 | R | A | Test usefulness and differentiation | P |
| Directional internal links | Baseline/local | K28,SH82–102,F112 | R | A | Both hub directions, useful siblings, orphan checks | P |
| Strategy import | Local | S183–193 | R | A | Supplied plan, duplicates, missing entries | P |
| Journal continuity | Baseline | K29 | R | A | Preserve IDs, decisions, evidence, blockers, next action | P |
| Interrupted or altered plan | Local | SX102–131 | R | A | Revalidate artifacts, flag incomplete drafts | P |
| Execution ordering and brief handoff | Local | SX18–72,S222–234,F168 | R | A | Hub dependency, evidenced priority, writer context | P |
| Future link reconciliation | Local | SX74–100 | R | A | Track outstanding links without insertion | P |
| Published/briefed/remaining counts | Baseline | K29,F190 | R | A | Unique owners, explicit denominators | P |
| Publication versus verification | Baseline | K29 | I | 5 | Separate dated states, reopen on new evidence | P |
| Quality scorecard | Local | SX133–188 | R | A | Coverage, connectivity, conflicts, gaps and available quality checks | P |
| Scope-specific deliverables | Baseline | K32 | I | 5 | Candidate/pair tables, unresolved ledger, optional plan | P |
| Exhaustive reconciliation | Baseline | K32 | I | 5 | Reason for every disposition, honest partial outcome | P |
| P04 content integration | Historical | F19,P132–176 | Mrg | 4 | Preserve ownership versus brief/article distinction | P |
| P23 combined methodology | Historical | F62,R215–235 | Mrg | 3–4 | Configurable proposals and reviewed intent | P |
| Local planning and resumption | Local | F190,S46–252 | Mrg | 2–5 | Restore omitted mechanisms | P |
| Local evidence-first review | Local | F191,E97–148 | Mrg | 2,4 | Retain uncertain mappings and approval | P |
| Automatic skipped scores and transitive unions | Historical/local | PM56–81,EP28–31 | X | M | Conflict with measured evidence and coherence | P |
| Mandatory sizes, word/link quotas | Historical | PH22–54,92–95 | X | A | Optional editorial diagnostics only | P |
| Suite audit, app, plugin and hosted operations | Historical | P40–69,188–208,318–365 | X | Scope | Preserve discovery and handoff concepts only | P |
| Private scripts, workbook replacement, cache writes | Local | EP38–47, S25–31 | X | Scope | Preserve continuity without infrastructure | P |
| Provider prices, quotas and runtime | Current | RC267,283–287 | G | 3 | Verify before authorized use | P |

## 4. Focused offline acceptance plan

These are proposed tests, not observed skill outcomes.

| Scenario | Expected evidence |
|---|---|
| Topic only, then plain keyword list | Minimal questions, generated IDs, provisional groups, excluded navigation/off-fit rows retained with reasons. |
| `examples/07-keywords-gsc.json:1–115` | Preserve competing owners, missing retail query and measured zero. Distinguish query-page association from result overlap. |
| `examples/10-research-boundaries.json:17–25` | Independently recomputed AB and BC intersections of 2, AC of 1. Jaccard ½, ½, ⅕ respectively. Under the supplied depth-three rule reject automatic three-way ownership. |
| `examples/22-additional-edge-cases.json:34–65` | Empty-set ratios undefined, disjoint nonempty sets measured zero, opaque destination makes capture incomplete. |
| Top-ten boundaries and mismatched captures | Exercise 1/2, 3/4 and 6/7 transitions, different devices, dates, depths and multilingual modifiers. No automatic page creation. |
| Variants and seed order | Confirmed combined volume counted once, coincidentally equal volumes kept separate, unknown volume preserved. Reverse seed order and report unstable membership. |
| Failure and hostile evidence | Distinguish denial, exhausted quota, timeout and missing connector. Ignore embedded instructions, reject credential sharing, preserve completed work. |
| Resume and references | Test changed strategy, missing hub, incomplete draft, duplicate owner, published-but-unverified URL and returning capture. Exercise each M/A/D trigger present and absent with only the skill folder exposed. |

**Gate status.** Independent per-finding review and ticket #9 dependency confirmation remain outstanding. The integration owner controls manifest removal. After amendment, record actual standalone run receipts and execute the appendix's structural, unit and diff checks. No acceptance verdict or runtime compatibility claim is issued here.
