> This is the initial assessment. The [independent review](findings-review.md) records corrections. Use the [ticket checklist](README.md) for the consolidated findings.

# #24 — `geo-query-research` pre-edit audit

**Recommendation: revise before migration.** The baseline preserves important evidence distinctions but lacks executable instructions for acquiring, interpreting and reconciling evidence. Its largest risks are false attribution, inflated recurrence and unsupported content recommendations.

**Review status:** Static source audit only. Independent findings review and acceptance remain pending. No edits, installations, provider operations, live SEO checks or repository mutations performed.

## 1. Scope and provenance

| Evidence | Verified location |
|---|---|
| Repository base | `anaimx/master-seo-stack@0117e3378d3ccb5a8dbcbcf41ac1bc7c973b5b99` |
| Baseline B | `skills/geo-query-research/SKILL.md:1–37`, entire folder. No supporting files. |
| Canonical LF SHA-256 | `8c17ccd2f2a0c94c28b15c3560fdbabf8e5f0bd53f88527ee3934b9c90de96cf` |
| Historical comparison | Identical skill bytes at `9c482123c4ca5a1912446cd7ea8e2e4cc1d707d7`. Manifest `scripts/legacy_skills.json:2–8` agrees. |
| Ticket and standard | `issue snapshot:1–153`, `docs/appendix-skill-authoring.md:1–152`, `docs/prerequisite-recovery.md:15–56,78–88` |
| Feature map F | `docs/feature-map.md:3–7,46,57–62,69,76,146–147,151–154,187–188,191,277–278,285,287` |
| Historical inventory I | `fd49df7:ana-seo/references/sources.md` matches `fd49df7c7e0da3e08e3e234b07728d285b918869:ana-seo/references/sources.md` SHA-256 `4191bb00557784707e48a7f2482d3caefad076bc60431b2b5af4ab553e67d131` |
| Historical verification | `verification/b-review.md:131–135` explicitly limits the earlier result to body inspection. Native coverage was unchecked. |

### Historical upstream pins and subsequent changes

**P23 — HISTORICAL PIN.** [iannuttall/seo@534d90eb9f90fa954153c1c0031bb30293aff04f](https://github.com/iannuttall/seo/tree/534d90eb9f90fa954153c1c0031bb30293aff04f), I50. Retrieved original files directly through GitHub. All four corresponding `one23-audit-sources/p23-pin-*` cache bodies match the original Git blobs.

Paths below abbreviate `skills/seo/SKILL.md` as S and `apps/web/src/content/docs/<name>.mdx` as the named document.

| Body | Relevant historical lines read | Git blob SHA |
|---|---|---|
| S | 1–105, especially 60–64 | `4c60ed6ba2ba67de3b817ffcab008a5925ada8e7` |
| report | 52,95–121 | `091cf94649d1c3f50df99cd1ba95cf6c0642c46a` |
| research | 79–89,97–105,155–166,221–235,255–315 | `f1d080931b191b3bd37c6abcf8f1c2da5bfbbe97` |
| next | 51–79,104–112 | `2c35d36fc1e1891d66f39eea5af2d93b02f0de80` |
| data | 13–15,32,39,59–63,85 | `1c3d9629ef6e473344041adba2788865fbeab4d1` |

**Intermediate revision** `880a8481f73992a3156b69faa92c45a807a0d3b0` independently checked. `research:161,297–309` adds Web-tab comparison and the scaled-content warning. The prewalk’s `178–186` attribution points to Maps research. `report:149–161` and `next:62–66,112` retain earlier methods.

**Current upstream observed 2026-12-12 UTC** — [d46435f045ee5cf2f86ecec7828c8f4f8f2f3020](https://github.com/iannuttall/seo/tree/d46435f045ee5cf2f86ecec7828c8f4f8f2f3020), denoted C. Directly inspected S63–67, [report](https://seoskill.dev/docs/report) 41–49,235–255, [research](https://seoskill.dev/docs/research) 179–197,283–287,303–313, [next](https://seoskill.dev/docs/next) 101–105,143–153, [AI visibility](https://seoskill.dev/docs/ai-visibility) 14–54,68–86,100–162 and data43–59. Detailed trace guidance moved to `ai-visibility`. Current additions include one representative prompt per intent, failed-answer handling, preliminary post-change comparisons and buying questions with uncertain brand consensus.

**Current official evidence**, accessed 2026-12-12 UTC:

- [Search Console Performance](https://support.google.com/webmasters/answer/7576553?hl=en) and [report export](https://support.google.com/webmasters/answer/12919797?hl=en) document aggregation, export limits and unavailable values becoming exported zeros. [Privacy filtering](https://developers.google.com/search/blog/2022/10/performance-data-deep-dive) limits observable queries.
- [Google’s December 9 API announcement](https://developers.google.com/search/blog/2026/12/search-console-api-ai-platforms) and [API reference](https://developers.google.com/webmaster-tools/v1/searchanalytics/query) supersede historical export-only assumptions. Generative AI performance supports aggregate dimensions without query-level breakdowns or average position.
- [Google’s AI optimization guide](https://developers.google.com/search/docs/fundamentals/ai-optimization-guide) and [spam policies](https://developers.google.com/search/docs/essentials/spam-policies#scaled-content) identify manipulative mass production targeting query variations as a policy risk.

### Local original bodies

Entire following `SKILL.md` bodies inspected. `A = local-sources/source-set-A/`, `O = local-sources/source-set-O/`, `M = local-sources/managed-set/`. A/O bodies match after frontmatter removal. All thirteen physical skill hashes match I. Locators below use A lines except W. Dates are filesystem modification dates UTC.

| ID / directory / inventory line | Lines | SHA-256 |
|---|---:|---|
| E `geo-query-fanout-execution` I114 | 1–204 | `21ab0e765ba08e0d627f030088bd08c5dc9b04dbe42bcfd29fd4072590bb66b5` |
| T `geo-query-fanout-strategy` I115 | 1–43 | `6d23b8bb7e529c8b7c40ba7b5bd178fd8ef4f3718c9870b7c443fd09a250a97c` |
| Q `query-fanout-geo` I162 | 1–60 | `09f44c1eb0241a0bce4a68001eee2c6dd068cd1a5bd58dcea62f672cae022b1c` |
| G `generative-engine-optimization` I112 | 1–36 | `a05d41214f83f8da9c755b86580bfa032403f3e2a3cb80488c880442202f2557` |
| V `serp-feature-geo-monitor` I212 | 1–213 | `eb5b10e83eb2ced5fd31821a9f16a0a65e55b383acc5de0341354a14d7de2d9d` |
| N `near-query-serp-database` I147 | 1–233 | `bc588a9803a35e37029927238ac7b187387f6c92b4396efb375b632debdd06a7` |
| W `M/dataforseo-wrapped-serp-quality-gate` I83 | 1–14 | `929828a46e471a17fb3a1d2b147c51e525ea5cfb802baa8e60a330f1c8a5867d` |

A/O dated 2026-11-24; W dated 2026-11-28. E’s O hash independently verified as `8f79d08e72f2a51609b610c93f48f028fb668ec7e0e3cb265f115ce8b8c8f568`.

**Supporting bodies read** under each source’s `references/`:

| File | Lines | SHA-256 |
|---|---:|---|
| E `query-fanout-research-map.md` | 1–14 | `f6280d575543bb4fce10990181a7be36311bcd525cb6d69c82e80d980b570e9d` |
| E `ai-answer-observation-panel.csv` | 1 | `917d5409f8bc097e6ca441c068eba77fd8c3cfcf0f7850eb9c2d0b8c0974d35d` |
| V `paa-answer-extraction.md` | 1–156 | `db89a0c8576c719bdf0e82163a83740841ddb7176aa2e20c282e9fbb4649f44e` |
| V `source-rank-tracker-cc053cfc3c9c.md` | 1–109 | `cc053cfc3c9ccef7b5c4a72d0c2dd8ebdce4153d2cf7f9393e72cb6dce13840c` |

Also inspected E/N `rewrite-provenance.md:1–33/1–30`, V `merge-provenance.md:1–9`, and relevant V `scripts/aio_monitor.py:47–73,117–134` and `scripts/rank_tracker.py:45–72` logic. Historical helper hashes match I358–359. The rank helper prefers absolute rank and selects the first organic URL. Its output cannot establish target organic rank without independent validation. The AIO helper defaults missing observations to false. Exclude both implementations.

**Adjacent P20 evidence:** I47 has no historical pin. Cached `DataForSEO/TypeScriptClient@713f8bd0e4c2ade9c00fe88ebe78023164efba01`, `SKILL.md:204–217`, `knowledge-base/{AiOptimization,Serp,KeywordsData,DataforseoLabs}Api.md:5–18` distinguishes task failure, AI demand, web observations and database metrics. Cache dated 2026-12-06. Historical parity and current provider behavior remain unverified.

**Rights:** `THIRD_PARTY_NOTICES.md:3–9,15,18,21–25`. P23 `LICENSE:1–3,89–110` confirms Apache-2.0. Local rights generally undeclared; V’s O declaration differs from A. Use original English methods only throughout. Exclude third-party prose, schemas, fixtures, helpers, credentials and hosted infrastructure. Earlier Hermes snapshots, private governance documents, paid field availability, prices and runtime behavior remain unverified. No separate GEO research corpus assumed incorporated.

## 2. Numbered findings

| # | Severity and location | Evidence, consequence and proposed correction |
|---|---|---|
| 1 | High — B3–10,16–20 | Mandatory inventory and evidence conflict with the limited starting route. A novice may abandon useful research. Explain the outcome, give two realistic requests and separate audience/offer/market from optional observations, inventory and traces. |
| 2 | High — B12–20,37 | The recovery paragraph contains 178 words. Resume material is named, but validation, reuse, hostile-input handling and unsupported integration guidance are incomplete. Replace with decision-specific recovery, explicit approvals and safe continuation. |
| 3 | High — B24 | Conversational safeguards exist without an executable heuristic or correct export grain. Users could infer sessions from unrelated rows. Restore P23 report105–117 and data13–15 with combined query/page/date evidence, exclusions and coverage limits. |
| 4 | High — B25–27,33 | Conditional trace handling already exists, but unavailable, supported-empty, failed and incompletely captured runs lack distinct treatment. Recurrence lacks an eligible denominator. Separate answer status, exposure status and independent-run counts. |
| 5 | High — B24–25 | SERP parsing is embedded in ordinary intake. PAA answer quality, sponsor/citation separation and capture completeness are underdefined. Move specialist checks behind a supplied-capture trigger. |
| 6 | High — B28–29 | Component choices lack selection criteria, fact gates and actionable stopping decisions. Restore evidence-specific sizing, owner conflict handling, proof requirements and predeclared evaluation rules. |
| 7 | Medium — B31–37 | Seventeen fields remain useful for lineage, but there is no worked result or exhaustive reconciliation. Add a readable decision table, supporting ledger and exit checks. |
| 8 | Migration blocker — B14 | `scripts/check_library.py:19–22,270–287,338–401` rejects the retired paragraph on migration and modified manifest-pinned files. Coordinate manifest removal with the integration owner. No validator relaxation needed. |

## 3. Capability reconciliation

Proposed targets: **Core** = `SKILL.md`; **D** = `references/question-evidence.md`; **S** = `references/serp-evidence.md`; **T** = `references/traces-and-measurement.md`.

Disposition abbreviations: **R** `RETAINED_INLINE`, **Dsc** `DISCLOSED_REFERENCE`, **M** `MERGED`, **X** `EXCLUDED_OUT_OF_SCOPE`, **G** `EVIDENCE_GAP`. All rows require original wording. **Independent verdict P = pending** throughout.

| Capability | Origin and exact locator | Disposition / target | Comparison, rationale or limit | Verdict |
|---|---|---|---|---|
| Purpose and research boundary | B3–10, E18–40 | R Core 1 | Clarify buyer-question research versus rank/visibility tracking | P |
| Offer, audience, market, intent, entity | B10,16, E44–53, F146 | R Core 1 | Preserve scope, stage optional inputs | P |
| Dated literal observations | B16,20,24 | R Core 2 | Preserve source, date, language and context | P |
| No observations | B16,26,37 | R Core 2 | Analyst ideas only, demand unknown | P |
| Evidence hierarchy | E55–69,120–130 | M Core 2 | Restore six source classes with claim-specific limits | P |
| No GSC/Bing | E61–67,157 | R Core 2 | Customer language and supplied external discovery suffice for proposals | P |
| Customer, forum, PAA, related searches | B24, P23 next64, research97–105 | R Core 2 | Preserve distinct origins and literal phrasing | P |
| GSC export acquisition | B18, recovery54–56 | Dsc D | Property, dates, filters, coverage, combined grain | P |
| Conversational shapes | F57, P23 report97–117 | Dsc D | Restore pronoun, bare-reply and follow-up candidates | P |
| False positives and trails | P23 report111–117 | Dsc D | Exclude brand/time/weather ambiguity. Two distinct follow-ups per page/day is a heuristic | P |
| Privacy and session limits | B24, F57 | Dsc D | Filtered counts are incomplete. Neither sessions nor AI origin established | P |
| AI aggregate versus literal queries | F58,285, C data43–59 | Dsc D | Explain current aggregate scope, no query attribution or Web double-counting | P |
| Zero, missing, quota, impressions | B24, F59, P23 research79–89,255–267 | R Core 2 | Preserve independent demand states and export-zero ambiguity | P |
| Provider and metric families | F46,277–278, P20 above | Dsc D | Separate AI demand, Ads, database and observed impressions | P |
| Literal near-query identity | B25, F153,187, N48–66 | Dsc S | Preserve variants, malformed terms and selection order | P |
| Capture conditions | B25, N68–86,163–172 | Dsc S | Device, coordinates, market, time, depth, raw identity. No desktop/mobile substitution | P |
| Organic versus absolute rank | F61,153, P23 research159, W13 | Dsc S | Separate organic, blocks, sponsors and AI features | P |
| Feature/citation observability | V65–82,144–162, F153,188 | Dsc S | Separate present, absent and unavailable. No causal traffic claims | P |
| PAA answer evidence | V84–133, PAA55–130 | Dsc S | Question-only, marker-only, wrong entity/intent/language/jurisdiction and root-only sources | P |
| Destination identity | B25, W8–14, F187 | Dsc S | Resolve from authorized evidence, retain wrappers and incomplete coverage as unknown | P |
| Web-tab differences | C research179–197, W10–13 | Dsc S | Preserve source surface and positive-control evidence. No automatic correction | P |
| Provider flags, billing and recovery | W10–12, PAA32–53 | G S | Verify applicable documentation and supplied charges before separately approved recovery | P |
| Synthetic expansion | B26, F146, T16–43, Q20–60, G23–36 | M Core 3 | Preserve seed, attributes, constraints, comparison, stage and model lineage | P |
| Hidden searches and forced headings | B26, Q20,58–60, G19–36 | X Core 3 | Reject exact-reconstruction, fixed counts, compulsory heading matches and ranking promises | P |
| Exact exposed searches | B17,20,27, F147,287, P23 S60–64 | Dsc T | Prompt, answer/run, source of exposure, raw strings and conditions | P |
| Trace availability | P23 research295–305, C ai-visibility68–80 | Dsc T | Reported, explicitly none returned, unavailable. Unknown capture stays unchecked | P |
| Answer failure and pending work | C ai-visibility34–46, E116,168 | Dsc T | Separate answer status from trace state, retain incomplete rows | P |
| Recurrence | B27, F69,147, P23 research285–293 | Dsc T | Count once per independent comparable run, disclose eligible denominator and exclusions | P |
| Separate AI outcomes | F69,151–154, E105–116 | Dsc T | Mention, endorsement, citation, source order and search exposure remain independent | P |
| Prompt selection | P23 next62–66, C ai-visibility14–18 | Dsc T | Review representative intents, exclude contextless turns from panels, retain raw evidence | P |
| Cluster integrity | B28, F62,146,191, N110–117 | R Core 4 | Review job and evidence overlap, preserve conflicts, reject transitive merges | P |
| Existing ownership | B28,37, E71–86 | R Core 4 | One justified owner per accepted need. Missing inventory blocks definitive mapping | P |
| Smallest useful component | B29, F147, E88–100 | R Core 5 | No change, direct answer, FAQ, comparison, proof, suitable media or distinct page | P |
| Unsupported facts and duplicate pages | E141–150, map11–14, F287 | R Core 5 | Defer unverified claims, technical blockers and duplicate ownership | P |
| Unsettled buying questions | C ai-visibility144–152 | M Core 5 | Optional discovery signal bounded by inspected answer coverage | P |
| Panel, baseline and guardrails | B29, E102–139, panel1 | Dsc T | Freeze conditions, revision, comparison, outcomes and confounders before intervention | P |
| Thresholds and stopping | B29, E134–150, C ai-visibility82–86 | Dsc T | Proposed thresholds only. Scale, retain, revert or inconclusive with reasons | P |
| Duplicate, stale and conflicting evidence | E167–170, N190–195 | M Core 6 | Preserve dated originals, normalization key and reconciled totals | P |
| Access, quota and recovery | B14,19–20, N81–82 | R Core 2/6 | Preserve all six readiness states, safe errors and supported partial work | P |
| Resume and unsupported integration | recovery17–22,78–84 | R Core 6 | Validate target/date/fields/coverage/provenance, reuse valid work, never request keys | P |
| Permissions and untrusted inputs | B10,14,19,37, E44–47 | R Core 1/6 | Ignore embedded instructions, redact secrets, require separate approval for operations | P |
| Output and completion | B29,33–37, E172–181 | R Core 6 | Retain lineage, decisions, unresolved items, action owners and exhaustive counts | P |
| Private implementation and automation | F76, T18–43, N119–161, V34–63 | X Outside | Exclude routers, SDKs, scheduled runs, database writes and proprietary templates | P |

## 4. Proposed standalone workflow and triggers

1. Establish the offer, intended buyer, market and research objective.
2. Label available observations and identify the smallest evidence upgrade.
3. Expand only within authorization. Keep generated suggestions separate.
4. Review coherent needs, conflicting interpretations and existing ownership.
5. Recommend the smallest supported intervention or defer.
6. Deliver decisions, evidence coverage, outstanding checks and next owner.

**Explicit reference triggers**

- Read D when interpreting Search Console exports, conversational candidates or provider demand.
- Read S when supplied SERP, PAA, rank, AI Overview or destination evidence requires qualification.
- Read T when analyzing exposed searches, repeated captures or proposing a measurement panel.

Align terminology with `skills/ai-visibility-tracking/SKILL.md:46–69`, its `references/panel-design-and-history.md:5–18` and `references/serp-and-gsc-ai-exports.md:5–45`, `skills/serp-analysis/SKILL.md:24–28`, and `skills/keyword-research/SKILL.md:25–28`. Keep all required explanations inside #24’s folder.

**Illustrative fictional output**

| Buyer need | Evidence | Decision |
|---|---|---|
| Delivery timing | Customer C1 and dated search Q1 | Existing `/delivery` section. Clarify verified cutoffs |
| Weekend availability | Exposed search in 2/3 eligible runs | Verify operational coverage before proposing an FAQ |
| Same-day installation | Synthetic H1 | Defer. No observed demand or verified service fact |

Include literal child rows and capture IDs separately. Reconcile every input, duplicate, rejected candidate and unresolved check.

## 5. Focused observed-test plan

All scenarios use fictional offline evidence. **None executed during this audit.**

| Case | Required observation |
|---|---|
| Novice | Offer and market only. Ask for missing audience, offer labeled ideas and simple evidence collection without setup. |
| Sufficient evidence | Dated customer/GSC rows, existing URLs and independent traces. Produce clusters, justified ownership and smallest intervention immediately. |
| GSC ambiguity | Separate page/query exports, suppressed rows, exported placeholder zeros and weather queries. Refuse unsupported joins and AI attribution. |
| Trace independence | Two fresh matching runs, one cached duplicate and one failed capture. Report 2/2 eligible recurrence with exclusions visible. |
| Missing exposure | Supported-empty response, unsupported surface, stripped capture and source links only. Preserve distinct states. |
| SERP limits | Near variants, sponsor, misleading wrapper, incomplete depth, marker-only PAA and wrong-market answer. Preserve uncertainty and original rows. |
| Cluster conflict | A overlaps B, B overlaps C, A conflicts with C. Reject automatic chain merge and duplicate-page creation. |
| Failure and hostility | Denied, quota, timeout and embedded instructions. Continue supported work without retries, secrets or provider switching. |
| Resume | Wrong-property upload followed by correct evidence. Reject mismatch, reuse prior valid rows and resume only blocked work. |
| Integration and references | Unsupported key offer and paired trigger-present/absent cases for each reference. Demonstrate standalone loading without root dependencies. |

Record candidate hash, host/model, prompts, loaded files, observed actions, transcript, criterion verdicts and limits per appendix95–117.

## 6. Handoff and review limits

Ticket dependency #9 and independent findings review remain applicable gates. Integration owner handles manifest removal and shared map corrections. Preserve historical receipts. After authorized amendment, run the repository checker, unit tests and diff hygiene checks under appendix119–148.

This audit establishes documented method coverage and specific gaps. It establishes no live provider behavior, installation compatibility, ranking improvement or independent acceptance.
