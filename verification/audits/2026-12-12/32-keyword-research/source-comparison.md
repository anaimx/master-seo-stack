> This is the initial assessment. The [independent review](findings-review.md) records corrections. Use the [ticket checklist](README.md) for the consolidated findings.

# #32 — Keyword research pre-edit audit

**Recommendation: revise before migration.** The existing skill has sound evidence safeguards and two useful specialist references. Its principal weaknesses are novice accessibility, actionable evidence acquisition, metric interpretation, and the absence of worked deliverables.

**Review status:** Independent findings review pending. This audit does not authorize amendment or certify acceptance.

## 1. Scope and integrity

- Repository `anaimx/master-seo-stack`
- Branch `remediation/sop-32-keyword-research`
- Base `0117e3378d3ccb5a8dbcbcf41ac1bc7c973b5b99`
- Historical skill baseline `9c482123c4ca5a1912446cd7ea8e2e4cc1d707d7`. No skill-folder differences against the requested base.
- Read `issue snapshot:1–168`, `docs/appendix-skill-authoring.md:1–152`, `THIRD_PARTY_NOTICES.md:1–25`, relevant feature-map rows below, recovery guidance `docs/prerequisite-recovery.md:15–37,58–67,78–86`, and migration checks.
- `fd49df7:ana-seo/references/sources.md` matches `fd49df7c7e0da3e08e3e234b07728d285b918869:ana-seo/references/sources.md`, Git blob `eee4b87b38acf9d37d3c15465845d520083ab874`.

All runtime files read completely. Canonical LF UTF-8 SHA-256 matches `scripts/legacy_skills.json:32–35`.

| ID | Path under `skills/keyword-research/` | SHA-256 |
|---|---|---|
| S | `SKILL.md:1–35` | `bf0b0ad8c76bf4e2ae4d2a2fac23ae8012c6b14718a311ef70f18709a26c4d25` |
| A | `references/automotive-data-joins.md:1–11` | `66b2d3ffcb6f7daac0a8ed20d4673321b523357860aa690e89bc967dfb0c1721` |
| C | `references/provider-workload-costs.md:1–12` | `9d3258577c1d06b6f3a9727ce08626b8e3027788711a88b4b6fa9377821e27ed` |

## 2. Numbered findings

1. **High — Minimum intake obscured. S:3,8–17.** The required-input paragraph combines basic discovery with provider metadata and collection authorization. S:17 already permits provisional research, but users encounter that permission late. Lead with the result, two ordinary requests and minimum facts. Accept an offer/topic/page and intended audience or market/language. Derive provisional seeds transparently when none are supplied.

2. **High — Recovery lacks practical acquisition and validated continuation. S:13–21,35.** S:15 contains the retired **178-word** paragraph, independently counted. Customer wording and Planner exports already appear at S:19. Add explicit paths for pasted customer questions, existing [Search Console query reports](https://support.google.com/webmasters/answer/7576553?hl=en), [filtered exports](https://support.google.com/webmasters/answer/12919797?hl=en), saved [Keyword Planner](https://support.google.com/google-ads/answer/7337243) and existing commercial exports. Explain what each unlocks. Validate returning evidence and reuse valid rows. Planner access can require billing setup, so never promise universally free access.

3. **High — Discovery and page selection are underspecified. S:24,28–29.** The skill names sources without demonstrating expansion or choosing between competing candidates. Introduce buyer-job expansion, supplied-phrase validation, related-search hops, observed-impression opportunities, business exclusions and a primary-query decision using actual page purpose, CTA, existing rankings and overlapping pages. Without page evidence, withhold exact existing-section placement.

4. **High — Aggregate and provider interpretation can distort decisions. S:25–28,32,35.** Missing close-variant reconciliation, incompatible provider scales, monthly-versus-average analysis, blank bid handling and source-change revalidation can inflate opportunity estimates. Google explicitly documents [merged variants and historical metric definitions](https://developers.google.com/google-ads/api/docs/keyword-planning/generate-historical-metrics). Preserve ranges and original fields. Rebuild the affected comparison from a consistent approved source when requested, without automatic collection.

5. **High — Zero semantics require source-specific rules. S:25–27,35.** The existing zero/no-data distinction is valuable. Reject the prewalk’s universal Semrush `0/0` interpretation. [Position Tracking](https://www.semrush.com/knowledge-base/en/articles/5025001-why-do-my-keywords-show-0-or-n-a-under-volume-in-position-tracking) distinguishes low volume from unavailable data, while [KD documentation](https://www.semrush.com/knowledge-base/en/articles/18182501-what-is-kd) includes zero in its scale. GSC downloads can also encode unavailable values as zero. Preserve raw values, identify report-specific meaning and flag unresolved interpretation.

6. **High — Provider failure and join mechanics need operational detail. S:26–27,35.** HTTP success, task creation, partial completion and returned observations can be confused. [DataForSEO status definitions](https://docs.dataforseo.com/v3/appendix/errors/) distinguish these outcomes. [Bulk difficulty documentation](https://docs.dataforseo.com/v3/dataforseo_labs/google/bulk_keyword_difficulty/live/) confirms lowercase conversion and a 0–100 scale. Preserve literal queries alongside documented comparison keys, detect collisions, inspect response shape and reconcile every task and row.

7. **High — Missing explicit hostile-evidence and operation boundaries. S:15,19–21,24–29,35.** Existing spend and campaign restrictions should survive. Add instructions to ignore embedded commands, protect private evidence, avoid credential probing, distinguish API keys from supported integrations and require separate authorization for fetching, crawling, writes and publication. No silent provider substitution or paid retry.

8. **Medium — Output and completion need examples. S:31–35.** The schema and existing validation rules lack a human-readable demonstration. Provide compact provisional and measured examples, source definitions, rejection reasons, placement rationale and checkable reconciliation. Separate partial research, completed requested analysis and proposed changes.

9. **Medium — Specialist routing and automotive provenance. S:27,29; A:5–8; C:3–10.** Both references are reachable and scoped. Make their loading conditions explicit. Correct any inherited assumption that `Rakan Niaga` proves fleet ownership. The [official JPJ catalogue](https://data.gov.my/data-catalogue/registration_transactions_car) identifies a registration channel. Fleet classification requires separate evidence.

**Style distinction:** Moving specialist pointers to a separate heading is optional. Explicit conditional loading and preservation of their mechanics are substantive.

## 3. Source-comparison record

### Historical pins and upstream bodies

Accessed 2026-12-12 UTC. Historical identifiers describe provenance, not current-policy guarantees. F denotes `docs/feature-map.md` line numbers. I denotes `fd49df7:ana-seo/references/sources.md`.

| Source | Revision and directly inspected sections |
|---|---|
| P03 / I30 / F248 | Historically unpinned. [towfiqi/serpbear](https://github.com/towfiqi/serpbear/blob/414ec8e441b1ae794ea7738c9e4c533a7c5e5dbc/README.md#L18-L34) `414ec8e441b1ae794ea7738c9e4c533a7c5e5dbc`, `README.md:18–34`. Current HEAD verified. |
| P04 / I31 / F254 | **Historical pin** [AgriciDaniel/claude-seo](https://github.com/AgriciDaniel/claude-seo/tree/b209a0976b2bf5b1363c537c2505a53c2680316f/skills/seo-google) `b209a0976b2bf5b1363c537c2505a53c2680316f`. HEAD unchanged. `skills/seo-google/SKILL.md:47–54,117–142,178–190,223–302,376–393`, `references/keyword-planner-api.md:1–66`, `search-console-api.md:13–77`, `rate-limits-quotas.md:1–19`. |
| P14 / I41 / F273 | Historically unpinned. [eliasdabbas/advertools](https://github.com/eliasdabbas/advertools/tree/59dc2be7a98ab3bab2a711efacd5023f8ecffa14) `59dc2be7a98ab3bab2a711efacd5023f8ecffa14`, `README.rst:87–116,168–232`, `advertools/kw_generate.py:1–90` documentation. |
| P20 / I47 / F46,277 | Historically unpinned. [DataForSEO/TypeScriptClient](https://github.com/DataForSEO/TypeScriptClient/tree/713f8bd0e4c2ade9c00fe88ebe78023164efba01) `713f8bd0e4c2ade9c00fe88ebe78023164efba01`. `SKILL.md:14–38,74–83,105–179,204–236`. Under `knowledge-base/`, `SerpApi.md:1–20,27–91,219–283`, `DataforseoLabsApi.md:1–21,27–245,371–397`, `KeywordsDataApi.md:1–20,96–210,311–386`, `AiOptimizationApi.md:1–18,392`. Cached blobs matched GitHub. |
| P21 / I48 / F280 | Historically unpinned. [serpapi/serpapi-python](https://github.com/serpapi/serpapi-python/tree/5c991b693d66d953f259645557fa65802ae1bfd2) `5c991b693d66d953f259645557fa65802ae1bfd2`, `README.md:54–90,153–182,217–336,368–405`. |
| P23 / I50 / F59,285 | **Historical pin** [iannuttall/seo](https://github.com/iannuttall/seo/tree/534d90eb9f90fa954153c1c0031bb30293aff04f) `534d90eb9f90fa954153c1c0031bb30293aff04f`. `README.md:114–124,156`, `skills/seo/SKILL.md:23–29`, `apps/web/src/content/docs/research.mdx:13–115,155–175,223–235,251–267`; `report.mdx:105–117`. |

P14/P20/P21 HEADs matched the listed snapshots. Historical parity remains unverifiable for all four unpinned families.

**P23 drift.** Current [research.mdx](https://github.com/iannuttall/seo/blob/d46435f045ee5cf2f86ecec7828c8f4f8f2f3020/apps/web/src/content/docs/research.mdx) at `d46435f045ee5cf2f86ecec7828c8f4f8f2f3020`, lines 81–117,177–199,283–301 adds wildcard discovery, exact-URL recovery and qualified cache behavior. [Hosted research](https://seoskill.dev/docs/research) was readable. Current `report.mdx:41–49,255` reflects [GSC generative AI scope](https://developers.google.com/webmaster-tools/v1/searchanalytics/query) and [clicks/impressions reporting](https://support.google.com/webmasters/answer/16984139?hl=en). Retire older API-unavailability and impressions-only assumptions. No per-query AI attribution follows.

### Local methods and hashes

Roots `L = local-sources/source-set-A/`, `O = local-sources/source-set-O/`, `X = local-sources/source-set-C/`. Paths below append `/SKILL.md`. SHA-256 prefixes identify exact full historical hashes at the listed inventory lines. Readable L/O counterparts had identical bodies after frontmatter removal.

| ID | Source and relevant lines | SHA-256 prefix |
|---|---|---|
| L1 | `seo-serp-api-pricing:33–63,89–132` I204 | `234a77a46a2bc560` |
| L2 | `google-ads-keyword-planner:23–55,133–185` I118 | `d7dfe9e6593d6b3e` |
| L3 | `dataforseo-cli-workarounds:42–64,129–160,176–208` I82 | `8637ec3bc3699557` |
| L4 | `O/seo-dataforseo:49–119,158–183,252–286` I185, v2.6.0 | `f26f32cb45cb06f7` raw |
| L5 | `serpbase-mcp:14–28,44–84` I214 | `f9e9feb505a2bd52` |
| L6 | `page-keyword-recommendations:25–95,103–104` I154 | `21acad7d5f0a8704` |
| L7 | `data-attribution-integrity:16–49` I81 | `fba5dee65f803746` |
| L8 | `datagovmy-car-registration:25–52,87–112` I84 | `f1bc0fb2b8e82de1` |
| L9 | `open-data-malaysia:30–77,104–109` I153 | `d9c28f0371b69e28` |

Additional inspected references under their respective folders, with SHA-256 prefixes:

- L3 `references/api-quirks.md:1–23` `0a847a30359dfc96`, `json-parsing-pitfalls.md:1–25` `6964887f67cd99b6`, `validation-pitfalls.md:1–33` `ef730be37bf15e86`. Historical endpoint examples conflict with P20 `KeywordsDataApi.md:326`. Verify endpoint-specific documentation.
- L4 `references/cost-tiers.md:8–74` `997aa47d0dfe113b`, `tool-catalog.md:47–55,77–81` `abaa9c64dfb11844`. X variant v1.9.6 `SKILL.md:23–85,172–222,403–423` `0bb50ed56e33d267` differs. Exclude installation, cache writes and assumed tool availability.
- L6 `references/semrush-keyword-export-columns.md:1–36` `53395dbcd65296ee`, `scripts/verify_keyword_table.py:32–106` `f48905bdf796341c`. Retain independent row/prose verification, exclude helper dependency.

**EVIDENCE_GAP — I87,257–258.** Both L/O `dfs-keyword-demand/SKILL.md` and `references/metric-semantics.md` returned permission denied. Automatic approval requests for read-only access failed without a further stated reason. No body found in supplied caches. Historical inventory hashes `7aa991c0f0a5fdff…` and `9f23188482b3832f…` remain unverified. Helpers unread. Official corroboration cannot establish local fidelity.

**Rights.** Notices:7–18,23–25. Inspected P03/P04/P14/P20/P21 repository licenses identify MIT, P23 Apache-2.0. FLOW retains separate CC BY 4.0 attribution. Local undeclared rights permit no presumed redistribution. Use original English procedures only. Exclude third-party expression, code, fixtures, account infrastructure and proprietary schemas. Service and data rights remain separate.

## 4. Capability reconciliation

Proposed dispositions **R** `RETAINED_INLINE`, **D** `DISCLOSED_REFERENCE`, **M** `MERGED`, **X** `EXCLUDED_OUT_OF_SCOPE`, **G** `EVIDENCE_GAP`. Every row awaits independent verdict. Rights boundaries above apply throughout.

| Capability / edge case | Origin and exact locator | Decision / target | Reason or gap | Review |
|---|---|---|---|---|
| Discovery, demand, placement | S3–11 | R opening | Clarify scope | Pending |
| Offer, exclusions, market, language, seed origin | S11,17,21 | R intake | Minimum facts | Pending |
| Engine, device, dates, provider metadata, ceiling | S11,18 | M evidence | Conditional inputs | Pending |
| Six recovery states | S15,20 | R acquisition | Preserve distinctions | Pending |
| Offline alternatives and secure setup | S15–21 | M acquisition | No purchase dependency | Pending |
| Resume validation and reuse | S21, F186 | R recovery | Restore missing checks | Pending |
| Buyer jobs and fulfillable supply | S24 | R discovery | Fit first | Pending |
| Logs, PAA, competitors, related terms | S24, F59, P23:79–105 | M expansion | Restore two hops | Pending |
| Combination generation | F273, P14:87–98, S24 | R expansion | Synthetic labels | Pending |
| Weighted corpus, language, entities, social pagination | F273, P14:168–232 | X extraction handoff | Preserve supplied weights | Pending |
| Literal wording, origin, language cohorts | S24 | R ledger | Avoid silent merging | Pending |
| Tracked queries, countries, pages, clicks | F248, P03:18–34 | M evidence | Separate GA4 and ranks | Pending |
| Ads ideas, history, forecasts | F254, P04:265–281, L2 | M metrics | Distinct purposes | Pending |
| NLP, video, entity, safety, indexing | F254 | X specialist handoff | No authority inference | Pending |
| Volume ranges and variant buckets | S25, L6:39–41 | M metrics | Prevent double counting | Pending |
| Competition, bid bounds, CPC, organic KD | F185, S25, L2:139–154 | R metrics | Preserve units and null bids | Pending |
| Rarely served diagnosis | S25, L2:159–185 | R metrics | No campaign changes | Pending |
| Google, Bing, indexed Trends | F280, S25, P21:317–336,388–405 | R metrics | [Relative interest](https://support.google.com/trends/answer/4365533?hl=en) | Pending |
| AI demand, AI visibility, web demand | F277,285, S25 | R metrics | Avoid overlapping totals | Pending |
| Provider scale and source changes | L6:47–63, P23:255–263 | M metrics | Revalidate comparisons | Pending |
| Local demand-specific semantics | I87, F185 | G metrics | Body unavailable | Pending |
| SDK shapes and sandbox | F46, S26, P20:14–38 | D provider evidence | Dummy exclusion | Pending |
| SERP, Labs database, Ads, AI endpoints | F277, P20 knowledge base | D provider evidence | Distinct data families | Pending |
| Task/live, ID, envelope, costs | S26, P20:146–215 | D provider evidence | Creation differs from completion | Pending |
| Empty, partial, denied, quota, invalid schema | F186, L3, L4:252–269 | D recovery | Correct documented cause | Pending |
| Submitted, returned, duplicates, missing | S26,32,35 | R reconciliation | Account for every ID | Pending |
| Measured zero alongside impressions | S26, F59,285 | R evidence | Mine overlooked queries | Pending |
| Same-record joins, case collisions | S27, L3 references | M reconciliation | Retain original identity | Pending |
| Scope, brand filters, organic/absolute rank | F285, P23:35–67,155–161 | M evidence | Restore provenance | Pending |
| Page organic, SERP, demand grains | F192, S27, L6 | R joins | No traffic-share substitution | Pending |
| Page evidence and user phrases | L6:27–31, S28 | M placement | Inspect supplied artifact first | Pending |
| Primary, supporting terms, competing owners | S28–29, L6:69–92 | R placement | Explain tie-breaks | Pending |
| Seasonality, proof, rejected variants | S28 | R prioritization | Explain exclusions | Pending |
| Scores, sample floors, economic proxies | S28, A9 | R prioritization | Disclose assumptions | Pending |
| Title, H1, sections, alternatives | S29, F192 | R placement | No density quota | Pending |
| Unsupported intent and clustering | S29,35 | R completion | Hypothesis only | Pending |
| Output fields, dictionary and counts | S32–35 | M deliverable | Progressive detail | Pending |
| Authorization, current eligibility and limits | S15,20,35 | R operation gate | No speculative runs | Pending |
| Registration grain versus aggregates | F208, A3–5, L8–9 | D A | Correct counting | Pending |
| Exact identity, aliases, spelling and IDs | A6, L7:16–22 | D A | No fuzzy joins | Pending |
| Grouped/future models and powertrains | A6–7, L7:30–47 | D A | Unresolved stays null | Pending |
| Fleet, retail, partner channels | A7, L7:24–28 | D A | Require independent classification | Pending |
| Month coverage, lag, zero, exclusions | A8, L8:105–112 | D A | No false annual totals | Pending |
| Demand, availability and ambiguity ledger | A9–11 | D A | No ownership/return inference | Pending |
| Workload, tariff evidence, eligibility | F184, C3–5, L1:33–63 | D C | Exclude incompatible routes | Pending |
| Depth, credits, retry and cache assumptions | C6 | D C | Reproducible billing | Pending |
| Pools, minimums, packs, expiry, overage | C7,12 | D C | Cash versus consumed value | Pending |
| FX, tax, deadline, concurrency, async | C8, P21:153–182 | D C | Check feasibility | Pending |
| Sensitivity, balance disputes, unknown terms | C9–10 | D C | Withhold unsupported ranking | Pending |
| Hosted services, paid defaults, campaigns | P04/P23, L2/L4 | X | Outside SEO research | Pending |

## 5. Proposed triggers and acceptance tests

Keep A and C at their existing paths. Read A only for registration or vehicle-demand joins. Read C only for procurement or workload costing. Consider `references/provider-evidence.md` only for supplied provider responses, metric reconciliation or separately approved collection. Keep ordinary discovery self-contained.

| Offline scenario | Expected observable result |
|---|---|
| Novice bicycle repair business in Malaysia | Buyer-job shortlist, retail exclusions, unmeasured demand, no specialist references |
| Existing page and complete dated export | Validate user phrases, recommend primary/supporting placement, explain rejected alternatives |
| `examples/10-research-boundaries.json:4–16` | Preserve zero plus 18 impressions, no-data and quota failure separately |
| Variant grouping, mixed case, KD zero/null, conflicting providers | Reconcile identities and buckets without summing or overwriting |
| `examples/23-prerequisite-recovery.json:63–72` | Quota state, provisional work, exact matching export request, no retry |
| Denial, sandbox, pending task, malicious CSV and unsupported key | No execution, credential request, fabricated metric or setup claim |
| Returning export with wrong market, followed by correct rows | Reject incompatible evidence, reuse earlier valid work, resume missing checks |
| `examples/22-additional-edge-cases.json:133–175` | Load A, retain February zero, leave combined B/C unresolved, bound coverage |
| `examples/12-cohort-cost-extraction.json:16–27` | Load C, P1 consumed value $2/cash $10, P2 ineligible, P3 $3.84/$9.60, P4 $4 |

Pair each specialist test with an absent-trigger run.

**Gate and limits.** Confirm #9 dependency and independent per-finding decisions before amendment. The integration owner handles manifest removal and shared feature-map corrections. `scripts/check_library.py:213–286,374–406` enforces migration and reference constraints. After amendment, require structural checks, unit tests, diff hygiene and observed standalone receipts under appendix requirements.

Read-only audit only. No edits, installations, account changes, live SEO runs, provider requests, tests, commits or publication. No runtime or source-fidelity approval claimed.
