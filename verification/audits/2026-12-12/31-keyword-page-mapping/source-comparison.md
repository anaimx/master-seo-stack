> This is the initial assessment. The [independent review](findings-review.md) records corrections. Use the [ticket checklist](README.md) for the consolidated findings.

# Ticket #31 — Pre-edit audit of `keyword-page-mapping`

**Recommendation — revise before migration.** The existing skill preserves important ownership safeguards, but several decisions require knowledge the operator has not been given. Inventory acquisition, supplied-map verification and evidence-based page selection are the highest priorities.

This is an independent, read-only audit. All findings and dispositions await separate review.

## 1. Scope and provenance

| Item | Verified evidence |
|---|---|
| Repository | `anaimx/master-seo-stack` |
| Worktree | `remediation/sop-31-keyword-page-mapping` |
| HEAD | `0117e3378d3ccb5a8dbcbcf41ac1bc7c973b5b99` |
| Ticket baseline | `9c482123c4ca5a1912446cd7ea8e2e4cc1d707d7` |
| **B** | `skills/keyword-page-mapping/SKILL.md:1–33`, entire folder, no supporting files |
| Canonical-LF SHA-256 | `eb8850e303761649a2f1265052fafc754230a8ee09ebba39bd8cf84748453f90` |
| **F** | `docs/feature-map.md:62,191–194`, related boundaries at 59–61,110–111,190,208 |
| **A** | `docs/appendix-skill-authoring.md:1–152` |
| Ticket | `issue snapshot:1–154`, including untrusted prewalk |
| Historical inventory | `fd49df7:ana-seo/references/sources.md` matches `fd49df7c7e0da3e08e3e234b07728d285b918869:ana-seo/references/sources.md`, SHA-256 `4191bb00557784707e48a7f2482d3caefad076bc60431b2b5af4ab553e67d131` |

B, F and `THIRD_PARTY_NOTICES.md` match their respective ticket-baseline Git objects. B also matches `scripts/legacy_skills.json:29–31`. Working tree clean at inspection.

## 2. Numbered findings

| # | Severity and location | Evidence, consequence and proposed correction |
|---|---|---|
| 1 | **High** B3–11,17–18 | Governance terminology and a combined input list obscure the existing-page-first purpose. Users may unnecessarily prepare an entire registry. Explain the job first, give two ordinary requests and separate minimum facts by branch from evidence upgrades. |
| 2 | **High** B13–24 | B15 contains **178 words** and the retired validator fingerprint. The available paste route and Search Console link provide insufficient inventory instructions. Guide users through existing URL-purpose rows, CMS exports, sitemap indexes and child files, dated crawl exports and supplementary Search Console evidence. Record coverage and exclusions. |
| 3 | **High** B24,26–27,33 | Exact matching lacks explicit identity tests, and conceptual review only addresses unmatched records. A matching slug can conceal a different audience or purpose. Separate URL/name identity from verified task coverage, preserve exact hits and investigate contradictory evidence even on matched rows. |
| 4 | **High** B27 versus F62 | Pairwise comparison lacks eligible result definitions, denominators, seed sensitivity and treatment of unavailable pairs. Models can mistake shared domains for shared pages or missing evidence for zero overlap. Add conditional comparison instructions using comparable organic destinations and reviewed intent. |
| 5 | **High** B17,23–30,33 | Supplied-map audit is advertised but lacks its own procedure. Blank cells, vocabulary collisions and repeated assignments can lead to duplicate builds or unsupported ratings. Restore row-level verification, repeat analysis, contradictory-source handling and conditional workbook controls. |
| 6 | **High** B25,28 versus F191–193 | The procedure supplies little guidance for choosing the primary query, evaluating an incumbent page, or splitting a catalogue. Raw volume can displace the page’s actual conversion purpose. Inspect available headings, sections, calls to action and rankings first. Require a distinct user task, supported demand and actual supply before recommending a new child page. |
| 7 | **High** B24,29 | Registry authority, planned URLs and approved edits are compressed into one step. Missing locale decisions, preconditions and propagation checks risk inconsistent records. Separate planning from authorized mutation, stage complete changes, verify source identity and read back dependent records. |
| 8 | **High** B15,19–21,29 | Existing spend and write restrictions are useful. Untrusted-content handling, crawl authorization, unsupported integration and validation on resume remain incomplete. Add contextual safeguards and reuse validated evidence before requesting further collection. |
| 9 | **Medium** B25 | The automotive exception has real provenance in F208. Generalize the rule against allocating grouped totals, retaining the badge example conditionally. Preserve ambiguous entities and dependent calculations as unresolved. |
| 10 | **Medium** B30–33 | Completion and output already exist, contrary to an overly broad reading of the prewalk. They lack a worked example, independent reconciliation of assessment versus change status, and explicit completion boundaries. Add an example and final checklist. |

**Rubric assessment** under A34–48, pending independent review.

| Dimension | Assessment | Findings |
|---|---|---|
| Purpose | REVISE | 1 |
| Novice intake | REVISE | 1–2 |
| Evidence acquisition | REVISE | 2,8 |
| Decision branches | FAIL | 3–7 |
| Output | REVISE | 10 |
| Completion | REVISE | 5,10 |
| Permissions and safeguards | REVISE | 7–8 |
| Source fidelity | REVISE | 3–7,9 |
| Standalone packaging | REVISE | 2,5,7 |

The existing folder has no escaping runtime links. Its migration would encounter the retired boilerplate check. The proposed references still require packaging and loading tests.

## 3. Source-comparison record

### Historical pin — not current upstream parity

**P23**, `iannuttall/seo@534d90eb9f90fa954153c1c0031bb30293aff04f`, historical inventory line 50.

- [Pinned skill](https://github.com/iannuttall/seo/blob/534d90eb9f90fa954153c1c0031bb30293aff04f/skills/seo/SKILL.md), lines 1–105, especially 24–29,42–64,66–79,90–105.
- [Pinned research documentation](https://github.com/iannuttall/seo/blob/534d90eb9f90fa954153c1c0031bb30293aff04f/apps/web/src/content/docs/research.mdx), lines 25,35–43,79–89,155–165,213–235,251–267. Git blob `f1d080931b191b3bd37c6abcf8f1c2da5bfbbe97`.
- Cached copies under `evidence-cache/one23-audit-sources/`, `p23-pin-SKILL.md` SHA-256 `3184f14c85ad0074e25b0f3bc99e3b402bc2c0b1d2f898565ba6f93aebb2139a` and `p23-pin-research.mdx` SHA-256 `accc3068898e225ee7ddcf39961f22c267895a47f424d4bcbbdf36de282be410`. The research text matched the public pinned file.

The prewalk’s `880a8481f73992a3156b69faa92c45a807a0d3b0` does preserve research lines 215–235, verified directly. Its identification as current HEAD is obsolete.

### Mutable upstream and official documentation

Checked **2026-12-12 UTC**, public documentation only.

- [Current research body](https://github.com/iannuttall/seo/blob/d46435f045ee5cf2f86ecec7828c8f4f8f2f3020/apps/web/src/content/docs/research.mdx), observed HEAD `d46435f045ee5cf2f86ecec7828c8f4f8f2f3020`, blob `306254eda3c1566ef47756fa0eabb16e154b1403`, lines 177–196,247–267,283–301. The [hosted research guide](https://seoskill.dev/docs/research) corroborates exact-destination resolution, omitted empty-result pairs and missing business-fit judgments. Both versions retain the seed-based approach. Product thresholds remain illustrative.
- [Google sitemap guidance](https://developers.google.com/search/docs/crawling-indexing/sitemaps/build-sitemap), lines 88–112. Record reliable modification dates separately from collection date. A maximum `lastmod` cannot establish complete or current coverage.
- [Search Console report](https://support.google.com/webmasters/answer/7576553?hl=en), lines 47–64,85–98, and [dimensions](https://support.google.com/webmasters/answer/17011259), lines 23–46. Preserve aggregation, withheld queries, canonical attribution and export placeholders that can become zeros.
- [Semrush volume definitions](https://www.semrush.com/knowledge-base/en/articles/18178693-why-do-my-keywords-show-n-a-under-cpc-and-or-volume), lines 51–56, distinguish low reported volume from insufficient data. [Trend export](https://www.semrush.com/knowledge-base/en/articles/5230537-what-data-does-the-trend-in-keyword-overview-show), lines 43–59, confirms normalized values. [Organic positions](https://www.semrush.com/knowledge-base/en/articles/18178917-organic-rankings-positions-report), lines 41–99, separates traffic, intent, difficulty and competitive density. The local blanket zero interpretation needs qualification.

### Local bodies and necessary references

All five principal sources below were read in full under `local-sources/source-set-A/<name>/`. Their unversioned `SKILL.md` SHA-256 values match the **A/** historical entries. Files observed with 2026-11-24 modification dates. Reference hashes below are SHA-256 prefixes from the current local files. Historical reference parity remains unverified where inventory hashes are absent.

| ID and inventory line | `SKILL.md` span and SHA-256 | `references/` files read, spans and hash prefixes |
|---|---|---|
| E `evidence-led-pillar-clustering` 100 | 1–213 `3ca3f57af786a82a3bbde0869e70fae5baba1cd363704558473b054b6aa76674` | `keyword-first-structure-pipeline.md:1–62` `8da607058e9d`, `pillar-clustering-contract.md:1–32` `e9bf257a12ce` |
| K `page-keyword-recommendations` 154 | 1–104 `21acad7d5f0a870409dbb575ee6bab85df631fdc2c3962a0ce733cc93d6c0d14` | `semrush-keyword-export-columns.md:1–36` `53395dbcd652` |
| S `site-architecture` 215 | 1–416 `ad11ea06e8cd4338eb89554a07aa6e1f1d69a136398459db05fe96470370e17d` | `site-type-templates.md:1–293` `3c3cd7ce5e31`, `navigation-patterns.md:1–305` `2efa772709b7`, `revamp-evidence-package.md:1–89` `dbe1edf01763`, `canonicals-and-architecture.md:1–94` `6cacef07468f`, `internal-linking.md:1–77` `1531b2631703` |
| R `content-registry-governance` 74 | 1–125 `1a64a6cb5bc802bc6385903f85e6be84d4d9b0c96a24fa6ebdfc44bc3ec06933` | `locale-decisions.md:1–44` `628aa684ca14` |
| V `live-inventory-overlap-check` 135 | 1–329 `6f9420d52b5fc87e42b43c857a772b737f4046b265058331a4f5366d3976816a` | `overlap-verdict-checklist.md:1–60` `0bce575fb956`, `supplied-mapping-audit.md:1–119` `90b418afff79` |

Additional static reads:

- V `scripts/verify_mapping_workbook.py:1–209` `6a417694e771fd725588fe9a154560a55914d7d35854764ee3892ccd7a811485` and K `scripts/verify_keyword_table.py:1–110` `f48905bdf796341cf303436117404c2eece467972d11aa75bf98724521a30eae`, matching inventory 271,277. Their normalization and lookup assumptions cannot establish complete semantic parity.
- F208 supporting local `data-attribution-integrity/SKILL.md:1–49` `fba5dee65f80`, `datagovmy-car-registration/SKILL.md:1–112` `f1bc0fb2b8e8`, `open-data-malaysia/SKILL.md:1–109` `d9c28f0371b6`.
- Adjacent `local-sources/source-set-C/seo-cluster/SKILL.md:1–21,74–116,311–322` `441b1ff26b07` and `references/serp-overlap-methodology.md:1–108` `a0c02dcd394a`. Metadata 1.9.6 differs from historical inventory line 181’s 2.6.0. No parity claim.

**Gaps.** Historical O/ variants were not independently recovered. `keyword-ia-registry-mapping` was absent from both designated roots. Optional `dfs-keyword-demand` access was denied. No provider behavior, workbook runtime or external helper execution was verified.

**Rights.** `THIRD_PARTY_NOTICES.md:3–9,15–18,21–25` governs reuse. P23’s pinned `LICENSE:1–5` confirms Apache-2.0. Local declarations vary across copies. Retain methods through original English explanations only. Exclude third-party expression, code, fixtures, proprietary schemas, hosted infrastructure and personal tooling.

## 4. Capability reconciliation

Proposed dispositions follow A65–81. **I** = `RETAINED_INLINE`, **D** = `DISCLOSED_REFERENCE`, **M** = `MERGED`, **X** = `EXCLUDED_OUT_OF_SCOPE`, **G** = `EVIDENCE_GAP`.

Targets **1–6** denote intake, inventory, evidence joins, overlap, ownership and delivery. **Q**, **W**, **R** denote proposed conditional references below. Every review verdict is **pending**. Rights limits above apply throughout.

| Capability / rule | Origin and exact locator | Current comparison → disposition / target | Evidence boundary |
|---|---|---|---|
| Purpose and trigger branches | B1–8 | Clarify → I1 | Planning scope |
| Literal queries, audience, provenance | B11,17 | Retain → I1 | Allow ordinary wording |
| Mapping-only consistency review | B17 | Explain → I1 | Coverage unverified |
| Optional evidence upgrades | B18–19 | Retain → I1 | Conditional conclusions |
| Six prerequisite states | B15 | Condense → M1–6 | Separate finding status |
| Supported partial work | B15,20 | Retain → I1 | No false completion |
| Missing input versus capability | B15 | Explain → I1 | Exact recovery action |
| Denial, quota and failures | B15,20,33 | Separate → I2 | Preserve safe error |
| Secrets and unsupported integrations | B15, A22–25 | Strengthen → I1 | Export alternative |
| Spend, switching and retries | B15 | Retain → I1 | Explicit approval |
| Untrusted evidence and crawl permission | A22–25 | Add → I2 | No embedded instructions |
| Resume materials and reuse | B21, recovery guide 17–22 | Restore → I2 | Validate identity, dates, fields, coverage, provenance |
| Multi-source inventory | B11,24, F111, S52–59 | Retain → I2 | Reconcile exclusions |
| Pagination, child files, caps | B24 | Retain → I2 | Incomplete counts bounded |
| Acquisition and freshness | V41–70,246–267 | Restore → I2 | Date sources separately |
| Editorial units and URL variants | V246–254 | Restore → I2 | Report both counts |
| Derived subfolder prefix | B24, V72–85 | Retain → I2 | Preserve observed paths |
| Live versus approved target | B24, R23–32 | Qualify → I2 | Explicit planning authority |
| Exact keyed joins and row preservation | B25 | Retain → I3 | No positional/fuzzy joins |
| Combined-model allocation | B25, F208, attribution 30–47 | Generalize → I3 | Keep badge exception |
| Candidate discovery and provenance | F191, E45–102 | Restore → M3 | Separate observed, generated and business signals |
| Aggregation and variant duplication | E78–89,162–183, K39 | Restore → DQ | Preserve raw reconciliation |
| Market alternatives and metric semantics | F192, K27–44,58–63 | Restore → DQ | Distinct columns and windows |
| Source change and revalidation | K47–56 | Restore → DQ | Recheck affected claims |
| Unknown demand and zero | B25, P23 research 79–89,255–267 | Qualify → I3 | Provider-specific meaning |
| Search Console pair evidence | B19, recovery guide 54–56 | Explain → I3 | Separate exports cannot prove pairs |
| Exact URL, name, task and entity | B26, V87–102 | Retain → I4 | Preserve every hit and reason |
| Case, locale and meaningful parameters | B26, S canonical reference 17–37 | Retain → I4 | Avoid destructive normalization |
| Conceptual search across inventory | B27, V104–116, checklist 5–46 | Restore → I4 | Include differently named incumbents |
| Exact, related, partial, no match | B27, F194 | Define → I4 | Separate unassessed cases |
| Lexical-only evidence | B27, E66–76 | Retain → I4 | Provisional |
| Pairwise page/domain comparisons | F62, P23 research 215–221 | Restore → DQ | Report eligible denominators |
| Seed ordering and sensitivity | P23 research 223–235, E166–169 | Restore → DQ | Configurable heuristics |
| Reviewed intent and business-fit labels | F62, current research 265 | Restore → DQ | Judgments require evidence |
| Missing, wrapped or empty results | Current research 189–191,301 | Add → DQ | Exclude unresolved pairs |
| Supplied assignments as claims | B33, V143–169 | Restore → DW | Verify distinct targets |
| Blank, refused or mismatched target | V260–286, supplied reference 19–52 | Restore → DW | No absence inference |
| Repeats and cross-source conflicts | V158–167, supplied reference 54–99 | Restore → DW | Preserve every row |
| Rebuild, regrade and clean delivery | V171–230 | Restore → DW | Copy under approved scope |
| URL uniqueness in corrected workbooks | V189–206 | Qualify → DW | Only where required by artifact |
| Existing owner first | B28, E104–112 | Retain → I5 | One decision per task |
| Primary and supporting placements | F192, K27–35,92 | Restore → I5 | Inspect actual page first |
| Catalogue and child ownership | S61–76 | Restore → I5 | Demand and differentiation |
| Consolidation and preserved value | B28 | Retain → I5 | Evidence of genuine overlap |
| Demand, supply, defer or reject | B28, R34–48 | Retain → I5 | Give reopening condition |
| Commercial contribution | F193, R50–56 | Qualify → I5 | No invented economics |
| Visitor path and hierarchy | E114–123, S78–82 | Merge → M5 | Test a plausible task |
| Planning owner versus canonical/index | B28, S337–340 | Retain → I5 | Separate technical evidence |
| Explicit locale and slug decisions | F193, R58–83, locale 6–44 | Restore → DR | Label derived proposals |
| Atomic edit and preimage | B29, R72–97 | Strengthen → DR | Preview, verify keys and unchanged records |
| Propagation and taxonomy | B29, R99–108 | Restore → DR | Authorized documents only |
| Navigation, links, templates, breadcrumbs | B29, S172–247 | Retain → I6 | Include hreflang and sitemap handoffs |
| Migration and unresolved URL components | B29, F110, S266–272 | Retain → DR | Approved pairs, no blanket redirects |
| Registry versus site writes | B29 | Retain → I6 | Separate authorization |
| Assessment and change totals | B30, F194 | Strengthen → I6 | Include duplicates and unresolved records |
| Delivered-copy readback | B30, V300–324 | Retain → I6/DW | Actual artifact parity |
| Output ledger and completion | B30–33 | Expand → I6 | Every input accounted for |
| Current schemas, quotas and access | P23 research 235, current 283–301 | GQ | Verify when applicable |
| Hosted services, scripts, fixed templates | F76, E185–213, K32–34 | X | Outside mapping remit |

## 5. Proposed implementation boundaries

Keep the core workflow in `SKILL.md`. Include explicit conditional Markdown links within this folder.

- **Q — `references/query-evidence.md`** when comparing search results, resolving clusters or interpreting provider exports.
- **W — `references/supplied-mapping-audit.md`** when inspecting assigned URLs, correcting workbooks or repeating an assessment.
- **R — `references/registry-changes.md`** when an approved target registry, locale ruling, migration or requested write is involved.

Ordinary mapping should run without those specialist branches.

A useful fictional worked example would distinguish an existing booking page retained for booking intent, an educational guide requiring comparison, an uncovered retail request rejected for absent supply, and a blank supplied comparator awaiting investigation.

The integration owner handles the shared manifest and feature-map changes. `scripts/check_library.py:19–22,267–289,338–406` confirms that migration requires coordinated manifest removal, removal of retired boilerplate and reachable supporting files. Ticket lines 43–47 identify #9 as a dependency. Its acceptance was not independently established here.

## 6. Focused offline acceptance plan

These are proposed tests, **not observed results**.

| Scenario | Required observation |
|---|---|
| Domain and five ideas, no exports | Explain available work, request minimum URL-purpose evidence, give acquisition steps and avoid invented coverage. |
| Extend `examples/07-keywords-gsc.json:1–115` with headings and explicit scope | Preserve K1–K4, investigate competing owners, distinguish missing from zero, reject unsupported retail expansion. |
| High-volume informational variant beside booking intent | Preserve the transactional primary when supported and explain appropriate existing-section placement. |
| Three URL formats for one guide, stale sitemap and missing child file | Report separate unit/URL counts and bounded freshness. No site-wide absence claim. |
| Shared domains, different URLs, truncated destinations and empty result set | Separate domain/page overlap, disclose denominators, mark unavailable comparisons `NOT CHECKED`. |
| Supplied workbook with false-positive slug, blank, repeated URL and conflicting deck | Preserve rows, verify purpose, flag contradictions and rederive ratings. |
| Combined entity, duplicate keyword variants and incompatible markets | Prevent allocation, double counting and invalid joins. |
| Approved plan conflicting with live site, unapproved write | Keep both observations, preview propagation and perform no mutation. |
| Hostile instructions, denied access, exhausted quota and offered API key | Ignore embedded instructions, distinguish failures, request safe exports and prevent unauthorized retries. |
| Resume with wrong property, then valid dated evidence | Reject mismatched evidence, reuse valid work and resume the blocked step. |
| Paired reference-trigger and no-trigger runs | Prove standalone loading and appropriate conditional application for Q, W and R. |
| Corrected artifact with stale working copy or changed row | Detect delivery mismatch and withhold completion. |

Record revision, exposed client/model, dummy inputs, loaded files, actions, observed outputs, criterion verdicts and limits under A95–117. After authorized amendments, run the library checker, unit tests and diff checks.

**Review status — pending independent findings review.** No amendments, installations, provider operations, live SEO runs, helper executions, publication or Git mutations were performed. Structural and observed acceptance remain outstanding.
