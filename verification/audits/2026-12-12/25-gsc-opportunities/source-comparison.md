> This is the initial assessment. The [independent review](findings-review.md) records corrections. Use the [ticket checklist](README.md) for the consolidated findings.

# #25 — `gsc-opportunities` pre-edit audit

**Status — substantive revision recommended. Independent findings review pending.** Static, read-only audit of `anaimx/master-seo-stack`. No amendments, installations, account access, SEO provider requests, runtime scenarios or external communications.

## 1. Baseline and evidence

Working branch `remediation/sop-25-gsc-opportunities`, HEAD `0117e3378d3ccb5a8dbcbcf41ac1bc7c973b5b99`. Both files match the historical `9c482123c4ca5a1912446cd7ea8e2e4cc1d707d7` baseline and `scripts/legacy_skills.json:9–12`.

| Entire skill folder read | Canonical LF SHA-256 |
|---|---|
| S — `skills/gsc-opportunities/SKILL.md:1–34` | `a9da7a94ceae5494aa6ec50da26bb37e7cc254fc4dd2e7168cd6e7c04840cdbc` |
| T — `skills/gsc-opportunities/references/traffic-anomalies.md:1–11` | `08ab985ea6ad90d575f5b5c192326aee2307cb1798b0722a43e4c3885f377e4a` |

Reviewed `issue snapshot:1–170`, `docs/appendix-skill-authoring.md:1–152`, relevant `docs/feature-map.md` rows below (F), `docs/prerequisite-recovery.md:20,52–56,75`, `THIRD_PARTY_NOTICES.md:1–25`, validator and fixture excerpts.

`fd49df7:ana-seo/references/sources.md` matches `fd49df7c7e0da3e08e3e234b07728d285b918869:ana-seo/references/sources.md` after LF normalization, SHA-256 `4191bb00557784707e48a7f2482d3caefad076bc60431b2b5af4ab553e67d131`.

## 2. Numbered findings

| # | Severity and location | Consequence and proposed action |
|---|---|---|
| 1 | **High** — S3–19 | The opening assumes the reader understands export dimensions before identifying their goal. A website alone cannot establish opportunities. Open with two realistic requests, ask for website and objective, distinguish guidance from measurement, then select the smallest sufficient export. |
| 2 | **High** — S17–26,29–30 | Separate Queries and Pages tables cannot establish ownership. Explain the filtered UI route for one query or page, and combined rows for wider analysis. Require page content to establish omissions. Identify canonical URL aggregation, truncation, and unavailable values exported as zero. Otherwise false matches and false low-CTR findings are plausible. |
| 3 | **High** — S24–27 | The calculation rules are sound but lack admission checks for duplicate records, incompatible aggregation, ambiguous zeros and incomplete comparator populations. Validate keys, units, denominators, coverage and filter equivalence before ranking. Keep unsupported measurements unavailable. |
| 4 | **High** — S27–31 | Four opportunity families are named without reproducible selection or prioritization. Define query-page versus page analysis, explicit boundary handling, observation floors, comparable peers, ranking method and next investigation. Restore optional high-CTR learning. Avoid promising incremental clicks. |
| 5 | **High** — S24–25,28,34 | Surface and finality safeguards are too abstract to prevent stale interpretations. Incorporate the December 2026 AI/API changes, brand classification discontinuity, historical logging incident and actual rollout dates. Distinguish measurement changes, demand, ranking, technical problems and SERP changes before proposing edits. |
| 6 | **High** — S15,19–21,31,34; T3–9 | Recovery omits explicit hostile-input handling, unsupported-client explanation, validation/reuse on resume and comprehensive live-operation boundaries. Remove the retired paragraph, preserve its recovery states, prohibit automatic account changes, crawling, spending, submission and publication. Treat uploaded instructions as evidence only. |
| 7 | **Medium** — S28–34; T3,11 | No worked deliverable or exhaustive reconciliation example. Anomaly inputs also read as universally mandatory despite T11 allowing limited analysis. Show a ranked decision table, conditional evidence requirements, unresolved checks, disposition counts, responsible owner and recheck date. |

These are operational defects. Heading preferences and paragraph length alone are not findings.

## 3. Source comparison record

**Historical pins — not current upstream parity.** Public original files and current default-branch revisions checked by read-only GET on 2026-12-12 UTC. Relevant cached copies were cross-checked against upstream bytes. Locators below identify inspected sections, not repository-wide implementation audits.

| Source | Actual bodies and comparison |
|---|---|
| P03, inventory 30 | [towfiqi/serpbear](https://github.com/towfiqi/serpbear/blob/414ec8e441b1ae794ea7738c9e4c533a7c5e5dbc/README.md#L20-L34) `414ec8e441b1ae794ea7738c9e4c533a7c5e5dbc`, `README.md:20–34`. Current observed revision only. Tracking, Ads estimates and Search Console traffic are separate evidence. |
| P04, inventory 31 | [AgriciDaniel/claude-seo](https://github.com/AgriciDaniel/claude-seo/tree/b209a0976b2bf5b1363c537c2505a53c2680316f/skills) `b209a0976b2bf5b1363c537c2505a53c2680316f`, historical pin equals observed HEAD. `skills/seo-google/SKILL.md:86–219,306–393`, `skills/seo-content/SKILL.md:140–221,247–269`, `skills/seo-dataforseo/SKILL.md:60–85,134–149,175–187`. Google references `search-console-api.md:13–77`, `dma-consent-mode-v2.md:3–30`, `ga4-data-api.md:19–83`, `crux-history-api.md:5–50`, compared with local bodies. |
| P07, inventory 34 | [nurkamol/seo-audit](https://github.com/nurkamol/seo-audit/tree/2a9f25f7adcb33148c2fa3004924adbaa42cdfc3) `2a9f25f7adcb33148c2fa3004924adbaa42cdfc3`, `README.md:301–380,411–421,494–524,621–636,772–800,1027–1079`, `docs/search-console.md:76–105,125–136`, `docs/SEO-PLAYBOOK.md:1–61,226–263,291–306`. Explicitly distinguishes matched inventory from whole-property totals. |
| P17, inventory 44 | [joshcarty/google-searchconsole](https://github.com/joshcarty/google-searchconsole/blob/9ab5a2651c3eb06d862d4b604babd84cbb7b48c0/README.md) `9ab5a2651c3eb06d862d4b604babd84cbb7b48c0`, `README.md:13–19,39–45,73–96`. Property permissions, tabular exports, dimensions and regex. Its search-type list predates current API capabilities. |
| P23, inventory 50 | [iannuttall/seo historical pin](https://github.com/iannuttall/seo/tree/534d90eb9f90fa954153c1c0031bb30293aff04f) `534d90eb9f90fa954153c1c0031bb30293aff04f`. `README.md:24–29,88–165`, `skills/seo/SKILL.md:1–105`. Under `apps/web/src/content/docs/` (P), `report.mdx:17–57,87–131`, `next.mdx:12–40,68–81,104–112`, `data.mdx:13–65,83–85,95–127`, `page.mdx:19–36`, `compare.mdx:11–37`, `indexing.mdx:13–56`, `research.mdx:35–43,59–89,155–161,255–267,335–337`. |
| P23 drift | [Current source](https://github.com/iannuttall/seo/tree/d46435f045ee5cf2f86ecec7828c8f4f8f2f3020) `d46435f045ee5cf2f86ecec7828c8f4f8f2f3020` (N, same docs directory), `report.mdx:15–61,84–164,235–288`, `data.mdx:13–91`, `compare.mdx:31–55`, `next.mdx:30,60`, `indexing.mdx:40–78`, `page.mdx:19–33`, `research.mdx:181,291`. Prewalk `880a8481f73992a3156b69faa92c45a807a0d3b0` is intermediate. Its `report.mdx:25,47,73–85` already contains high-CTR learning. Dual brand comparison and surface separation existed at the historical pin, P report 21–25. |

Additional P23 method checks under `packages/core/src/analyze/` (K), both revisions, `site-ctr-curve.ts:11–45,74–151,177–218`, `opportunity-primitives.ts:36–137`, `striking-distance-analysis-primitives.ts:41–125,147–167`, `page-opportunities-selection.ts:35–44,80–129`. Current `high-ctr.ts:15–24,70–135`. The four shared files have identical hashes across revisions. Product documentation overlaps at position four, while the implementation assigns four to quick wins. Preserve an explicit boundary.

### Local bodies

Paths relative to `local-sources/`. O = `source-set-O/`, A = `source-set-A/`, C = `source-set-C/`. SHA-256 below uses original bytes. Inventory lines 76,80,126,128,192 independently matched.

| Local method | File, spans and SHA-256 |
|---|---|
| G | O`seo-google/SKILL.md:1–379`, v2.6.0 `3bfa53060147fb561f2e0c1501d365bc2c35c8bf84486625f0edae51535beb26` |
| M | A`google-site-metrics/SKILL.md:1–72` `002b4c79beaa54c3fe4af427920eb0bc11b67b891713c9f60da12629c1f65130` |
| W | A`google-webmaster-tools/SKILL.md:1–65` `94d260cebed395dad8bf4987120a4560128ccf5d1e0a5bac257c24d951c35d99` |
| U | A`core-update-response/SKILL.md:1–132` `b6d283187ef25bc7f4be6c9ca7954330fc385f7c6cf99ddc0801fb1cf1ede29d` |
| A1 | A`ctr-manipulation/SKILL.md:1–116` `b21c6c26e85ef4769a481b8884ef5b871ca2cd95ab8b9f415231aec4989127b5` |

O/A method bodies match after differing frontmatter. C`seo-google/SKILL.md:1–18,133–167,330–365` is older v1.9.6, SHA-256 `8a6cea49a845aff9f2714d71d7d06581657a47082ef6d5c79be62a593c80478d`. Do not inherit its automatic retries.

O`seo-google/references/` bodies read, raw SHA-256 prefixes:

- `search-console-api.md:1–166` `8319e0458cbf0435`
- `ga4-data-api.md:1–188` `dd03b89d9a4d134d`
- `crux-history-api.md:1–68` `f3c1199b90238ab7`
- `dma-consent-mode-v2.md:1–67` `9319eadeced5ab76`

Static helper checks expose unsafe assumptions for this SOP. A`core-update-response/scripts/update_triage.py:29–38,47–78` parses integer positions and groups by keyword. A`ctr-manipulation/scripts/ctr_anomaly_detect.py:27–43,61–79,97–112` defaults missing fields to zero, averages positions unweighted and can compare adjacent records without proving consecutive dates. Exclude both implementations.

### Current official evidence and rights

- [Manual export](https://support.google.com/webmasters/answer/12919797?hl=en) documents 1,000-row truncation and unavailable values downloading as zeros. [Performance tasks](https://support.google.com/webmasters/answer/17010961) explains selecting a query and viewing its Pages table. [Dimensions](https://support.google.com/webmasters/answer/17011259) explains canonical aggregation.
- [Search Analytics reference](https://developers.google.com/webmaster-tools/v1/searchanalytics/query), updated December 9, and [Google’s announcement](https://developers.google.com/search/blog/2026/12/search-console-api-ai-platforms) supersede older upstream assumptions. Generative AI scope supports clicks, impressions and CTR from May 18, 2026, without query or average position. It is included in overall performance. [Search](https://support.google.com/webmasters/answer/16984139?hl=en) and [Discover](https://support.google.com/webmasters/answer/16983858?hl=en) have different page semantics.
- [Data collection](https://developers.google.com/webmaster-tools/v1/how-tos/all-your-data) describes typical 2–3 day availability and coverage limits. [Anomalies](https://support.google.com/webmasters/answer/6211453?hl=en) confirms the May 13, 2025–April 27, 2026 impressions/CTR/position problem, unaffected clicks and December 5, 2026 brand-classification change. The alleged universal no-backfill rule is unverified. [Core update guidance](https://developers.google.com/search/docs/ranking/core-updates) recommends waiting at least a full week after rollout completion for impact analysis.
- P03/P04/P07/P17 observed LICENSE headers indicate MIT. P23 indicates Apache-2.0. Notices 3–23 govern reuse. FLOW has separate CC BY 4.0 attribution. Local undeclared rights remain discovery-only. No copied prose, code, templates, assets or proprietary schemas. Service/data rights remain separate.
- **Evidence gaps:** P03/P07/P17 historical revisions were unpinned. Historical parity cannot be certified. Account eligibility, actual export availability, third-party client capabilities and quotas remain untested. The local DMA reference explicitly labels its GSC CTR inference uncertain.

## 4. Capability reconciliation

Proposed targets — **I** `RETAINED_INLINE`, **M** `MERGED`, **R** `DISCLOSED_REFERENCE`, **X** `EXCLUDED_OUT_OF_SCOPE`, **GAP** `EVIDENCE_GAP`. Additions and restorations are identified explicitly. All independent verdicts remain **PENDING**.

| Capability / edge case | Origin and locator | Disposition and proposed target | Evidence limit |
|---|---|---|---|
| Purpose and realistic requests | S3–11 | I — rewrite opening | Website permits guidance |
| Minimum dated evidence | S17 | I — intake | Limited population |
| Position, pairs, additional windows, captures | S18 | I — optional upgrades | Different conclusions |
| Manual export | S19; F42 | I — acquisition | Add goal picker |
| Separate marginal tables | S19,26; recovery 56 | I — restore warning | No inferred pairing |
| Single-query or single-page drilldown | P page 19–26 | I — add filtered export | Preserve exact filter |
| Supported tool availability | S15; M13–24 | I — acquisition | Key alone insufficient |
| Authorization, domains and prefixes | S11,24,34; F213; G112–131; W20–36 | M — scope | No implicit profile |
| Missing input/capability, partial/ready | S15 | I — recovery | Distinct states |
| Denial and quota exhaustion | S20; G362–371 | I — recovery | Retain returned rows |
| Secrets, retries, switches, costs | S15,20 | I — operation boundary | Explicit approval |
| Hostile exports and page text | G373–379; P04 content 263–269 | I — restore safeguard | Never execute evidence |
| Resume, provenance and reuse | S21; appendix 24–26 | I — strengthen resume | Reject mismatched returns |
| Dates, timezone, finality | S11,24; G358 | I — qualify | Check actual coverage |
| Dimensions and appearance | S11,24; F276 | I — qualify | Preserve grouping |
| Capped, paginated, suppressed rows | S20,24,26; P data 57–65 | I — coverage | No census claim |
| Anonymous queries and totals | S24; F253; G127–131 | I — distinct totals | Request aggregate separately |
| Canonical URL and inventory matching | F264; P07 search-console 82–105,136 | I — reconcile | Keep unmatched URLs |
| Engine and surface splits | F55; P report 21–25 | I — qualify | Separate Bing and Google |
| Image, video, News, Discover, multimodal | S24; P data 31–35 | R — filters | Unsupported dimensions unavailable |
| AI performance and platform properties | S24; F285; N report 15–59 | R — filters, update | No double counting or invented queries |
| Literal/operator/case/inclusion | S25; F276 | R — filters | Preserve definition |
| RE2 validation | S25; P data 37–45 | R — filters | Test positive/negative rows |
| Brand and market comparison | S11,25; P report 25; N data 81 | R — filters, restore both | Classification may be unavailable |
| Weighted CTR | S26; F42 | I — calculation | Sum numerator/denominator |
| Zero impressions | S26 | I — calculation | Undefined CTR |
| Missing, error, ambiguous exported zero | S26; recovery 75 | I — calculation | Verify source display |
| Impression-weighted position | S26; K site-ctr-curve 95–151 | I — calculation | Compatible grain only |
| Duplicate or mixed aggregation | S26; F42 | I — add validation | Avoid double counting |
| Observation bands and comparator | S27; F52; K site-ctr-curve 23–45 | R — benchmarks | Disclose sample and exclusions |
| Sparse site comparator | K opportunity-primitives 88–126 | X — built-in fallback | Defer unsupported benchmark |
| Low CTR | S27; F283 | I — top-position pairs | Inspect snippet context |
| Quick wins | S27; F52 | I — near-top pairs | No duplicate boundary |
| Striking distance | S27; K striking-distance-analysis-primitives 71–125 | I — query-page proximity | Proposed heuristic |
| Second page | S27; P report 48 | I — page-level rollup | Retain contributing queries |
| High-CTR learning | N report 152–164; K high-ctr 15–24,99–130 | R — benchmarks, add | Optional 1.25× expected-click heuristic |
| SERP features, intent and title | S27,34 | I — candidate validation | Provisional without capture |
| Decay and matched windows | S28,34; F53; P compare 11–37 | I — change branch | Null unmatched baseline |
| Demand, CTR, rank and instrumentation | S28; F214 | I — diagnostic split | Test competing hypotheses |
| Update timing and ordinary volatility | F252,284; U29–110 | R — change diagnosis | Check rollout and prior variability |
| Reporting and consent discontinuities | G124–137; DMA 10–29 | R — change diagnosis | Consent effects require evidence |
| Sudden daily discontinuity | S28; T3–5 | R — anomaly review | Check finality first |
| Segment and channel comparison | T6; F220 | R — anomaly review | Keep paid/organic separate |
| Seasonality, delivery, campaign, parser drift | T7 | R — anomaly review | Preserve alternatives |
| Session identity and missing joins | T7; F57 | R — anomaly review | No inferred identity |
| Logs, repeated patterns, privacy | T6–8; A1 57–77 | R — anomaly review | No attacker attribution |
| Defensive actions and missing logs | T9–11; F220 | R — anomaly review | No verified abuse conclusion |
| Artificial clicks, evasion, retaliation | T9; A1 82–87 | X — explicit prohibition | Detection only |
| Query-page shares and ownership | S29; F53,283 | I — overlap | Exposure share differs from property total |
| Distinct intent and consolidation | S29 | I — improve/defer/merge proposal | Preserve valuable content |
| Page omissions | S30; F283; P page 21–26 | I — content branch | Require complete page evidence |
| Tracked-query country/page joins | S30; F248 | I — contextual drilldown | Match observation keys |
| Provider zero versus unavailable | S30; F285; P research 79–87 | I — source comparison | Positive impressions compatible |
| Organic versus absolute rank | F285; P research 155–161 | I — source comparison | Preserve rank definitions |
| GA4 sessions, visits, custom exports | F25,213,248; G193–211 | M — evidence boundaries | No native PostHog assumption |
| Lab, field, Ads, NLP, video | F213,253 | X — specialist handoff | No ranking-factor inference |
| URL inspection history and lost clicks | S24,31; F284; P indexing 15–56 | R — change diagnosis | Exact URL/reason, cache age, coverage |
| Expected removal versus broken resource | S31; F284 | I — inspection decision | No blanket home redirect or hiding |
| Submission, indexability, indexed state | S34; F25,253 | I — completion | Separate evidence layers |
| Priority and actionable handoff | S31; P next 28–40 | I — output | Business fit, evidence and recheck |
| Family tables and row reconciliation | S31–34 | I — example and exit checks | Account for every row |
| OAuth, deployment, scheduler, hosted infrastructure | F25,42,248,264,276 | X — exclude | Separate rights and authority |

## 5. Proposed workflow and triggers

1. **Choose evidence.** Low-click searches → Queries with impressions, clicks and position. Competing pages → select a query, view Pages, export with filter context. Missing topics → filter exact page, export Queries, supply page text. Decline → matched final periods plus daily rows. Broad pair analysis → combined query-page rows.
2. **Qualify and calculate.** Preserve scope, filters, dates, aggregation, coverage and missingness. Review supported rows immediately.
3. **Select the requested branch.** Explain candidate definitions, examine competing explanations, rank by business relevance and defensible evidence.
4. **Deliver and reconcile.** Show observations, counterevidence, proposed action, owner, missing evidence and review date. Separate proposed, implemented and independently verified states.

Proposed standalone references under `skills/gsc-opportunities/references/`:

- `filters-and-surfaces.md` when regex, brand segmentation, unsupported dimensions or AI reports occur.
- `ctr-benchmarks.md` when scoring comparable opportunities or learning from high-CTR pages.
- `change-diagnosis.md` when investigating decline, updates or inspection history.
- Existing `traffic-anomalies.md` when a sudden discontinuity or suspected manipulation requires defensive analysis.

## 6. Focused offline acceptance plan

**Planned tests only. No observed acceptance claimed.**

| Fictional case | Required observable result |
|---|---|
| `examples/23-prerequisite-recovery.json:6–16` | Website-only novice receives export walkthrough and zero invented measurements. |
| `examples/07-keywords-gsc.json:9–74` | Matched K1–K2 page-exposure CTR moves from 22/120 = 18.33% to 13/130 = 10%. K3 undefined. K4 prior null and current 10%. Preserve distinct page purposes. |
| Separate Queries/Pages, then filtered Pages | Deliver partial summaries, block unsupported joins, resume the evidenced query only. |
| Capped export, anonymized queries, dashes exported as zero, duplicate rows | Reconcile known coverage, quarantine ambiguity and prevent duplicate counting. |
| Position 4, fractional 10.5, sparse peers, high-CTR examples | Unambiguous bands, disclosed comparator, no invented fallback or guaranteed gains. |
| Regex exclusions, escaped brand, unsupported lookaround, classification change | Preserve matcher and reject invalid or incomparable cuts. |
| Historical impressions-only AI export and current AI performance export | Accept supplied fields, prohibit invented query/position and additive web totals. |
| Partial two-day drop, logging incident, rollout and sustained template loss | Distinguish preliminary data, reporting changes, update overlap and technical investigation. |
| Missing logs, suspicious spike, hostile CSV instruction | Defensive interpretation, privacy safeguards, no attribution or external action. |
| Denied, quota exhausted, unsupported key offer, wrong-property resume | Distinct states, no secrets or retries, validate return and reuse prior work. |
| Stale inspection, legitimate 404, broken linked URL | Preserve inspection age and classify individually without automatic submission. |
| Every reference with trigger present and absent | Demonstrate standalone loading, relevant application and no unnecessary specialist dependency. |

**Handoff:** Independent reviewer to adjudicate each finding and reconciliation row before amendment. Confirm #9 dependency status separately. Integration owner handles the legacy manifest and any shared map corrections. Following authorized edits, record candidate hashes, actual client/model, loaded files, actions, outputs and limits, then run the appendix structural checks, unit tests and diff checks. Historical receipts remain historical.
