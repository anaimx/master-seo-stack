> This is the initial assessment. The [independent review](findings-review.md) records corrections. Use the [ticket checklist](README.md) for the consolidated findings.

# #48 · SEO strategy — pre-edit source audit

**Status — REVISE. Source comparison incomplete for one mapped dependency. Independent review pending.**

The existing skill has sound planning safeguards, particularly around commercial fit, evidence quality and implementation sequencing. Its principal weakness is the gap between identifying what a strategy should contain and teaching someone how to produce one from incomplete business information.

## 1. Source-comparison record

### Repository baseline

Repository `anaimx/master-seo-stack` · verified working HEAD `0117e3378d3ccb5a8dbcbcf41ac1bc7c973b5b99` · original migration baseline `9c482123c4ca5a1912446cd7ea8e2e4cc1d707d7`.

| File under `skills/seo-strategy/` | Inspected | Verified canonical-LF SHA-256 |
|---|---:|---|
| `SKILL.md` | 1–33 | `f0c0e1a21c340a4888bf51e14377f4d6f548c95a932012d76af2339d2e1ea861` |
| `references/publisher-strategy.md` | 1–12 | `8df2601699d6c1755fdd3ac7daad723ecf7125b8d90d77f7f9b35da627440e66` |

Reviewed the supplied ticket and authoring appendix, `docs/feature-map.md` rows 20, 26, 167, 176, 180, 182, 193, 232, 250, 256 and related rows 102, 205, 286. Inspected `THIRD_PARTY_NOTICES.md:1–25` and `verification/a-review.md:16,102`. The latter confirms the earlier static review had no direct native semantic run for this skill.

### Historical pins — current upstream parity unverified

Verified `fd49df7:ana-seo/references/sources.md` against `fd49df7c7e0da3e08e3e234b07728d285b918869:ana-seo/references/sources.md`. Both have canonical-LF SHA-256 `4191bb00557784707e48a7f2482d3caefad076bc60431b2b5af4ab553e67d131`.

**P04** — [AgriciDaniel/claude-seo at b209a0976b2bf5b1363c537c2505a53c2680316f](https://github.com/AgriciDaniel/claude-seo/tree/b209a0976b2bf5b1363c537c2505a53c2680316f).

- `skills/seo-plan/SKILL.md:1–134`, version 2.7.1. Cached `wave1113-upstream/p04_pinned_seo_plan.md`, SHA-256 `cc784a0dcc18845aa392ba846ef8566974825e9009ca3a0b456975e884e877c4`. Historical cached current copy matches.
- `skills/seo-flow/SKILL.md:1–144`, version 2.7.1. Cached `quota-1719-audit-sources/upstream/P04_pinned/skills/seo-flow/SKILL.md`, SHA-256 `634939b412c66c857fb59522782fb4f1f77893c499fb4324912ecb8dc4945601`. Fetch metadata confirms the pin.
- [Programmatic planning body](https://github.com/AgriciDaniel/claude-seo/blob/b209a0976b2bf5b1363c537c2505a53c2680316f/skills/seo-programmatic/SKILL.md), rendered lines 170–322, including record quality, templates, duplication, canonical handling and release safeguards. The pinned [agency asset](https://raw.githubusercontent.com/AgriciDaniel/claude-seo/b209a0976b2bf5b1363c537c2505a53c2680316f/skills/seo-plan/assets/agency.md) was accessible. Public retrieval of the other five pinned assets failed. Their local originals were inspected separately.

**P23** — `iannuttall/seo@534d90eb9f90fa954153c1c0031bb30293aff04f`, `skills/seo/SKILL.md:1–105`, cached `wave1113-upstream/p23_pinned_SKILL.md`, SHA-256 `3184f14c85ad0074e25b0f3bc99e3b402bc2c0b1d2f898565ba6f93aebb2139a`. Business context, prioritization, decision history and noncausal measurement appear at 42–88. Favorites comes from hosted documentation.

Cache paths above are relative to `evidence-cache/`.

### Local originals inspected

`A` = `local-sources/source-set-A/`, `O` = `local-sources/source-set-O/`, `C` = `local-sources/source-set-C/`. Hashes below are raw SHA-256 prefixes. Each listed historical skill body matched its full inventory digest.

| Local `SKILL.md` | Lines | Hash prefix | Inventory line |
|---|---:|---|---:|
| O/seo-plan | 1–145 | `a04ad08bd568d5f4` | 200 |
| O/seo-flow | 1–158 | `941c06eabfcd3194` | 189 |
| A/site-architecture | 1–416 | `ad11ea06e8cd4338` | 215 |
| A/content-registry-governance | 1–125 | `1a64a6cb5bc802bc` | 74 |
| A/market-cohort-selection | 1–143 | `41b3b3f55b488802` | 390 |
| A/seo-agency-competitive-analysis | 1–133 | `3ae3c147f87c45f5` | 176 |
| A/spec-map-recon | 1–78 | `346e98347d880abc` | 216 |
| A/content-to-pipeline-engine | 1–134 | `3a604ab0b9b27889` | 75 |

Additional full reference reads, with line ranges and hash prefixes:

- `O/seo-plan/assets/` — `agency.md` 1–175 `597d46f8508e`, `ecommerce.md` 1–167 `40c377683c23`, `generic.md` 1–144 `06d78148c364`, `local-service.md` 1–160 `fc61d6b032f6`, `publisher.md` 1–153 `dfd35fb96d15`, `saas.md` 1–135 `da48dd68c183`. All match the corresponding OMP integration assets. These asset hashes were measured locally.
- `O/seo-flow/references/flow-framework.md` 1–80 `4b3a57500ecf`, synchronized 2026-04-26. Individual prompt collection excluded.
- `A/site-architecture/references/` — `site-type-templates.md` 1–293 `3c3cd7ce5e31`, `navigation-patterns.md` 1–305 `2efa772709b7`, `revamp-evidence-package.md` 1–89 `dbe1edf01763`, `internal-linking.md` 1–77 `1531b2631703`, `canonicals-and-architecture.md` 1–94 `6cacef07468f`.
- `A/content-registry-governance/references/locale-decisions.md` 1–44 `628aa684ca14`. Inspected aggregation logic selectively in `A/market-cohort-selection/scripts/cohort_aggregate.py:80–129`, `399a60a630a5`. No helper executed.

**Evidence gap — row 180.** Windows denied access to both A and O copies of `search-delivery-runbook` and `teknik-raichu`. The read-only escalation failed during approval. Inventory lines 173 and 223 establish historical hashes only. Their bodies, four named delivery templates and `references/dejan-evidence-contract.md` remain unverified. Repository handoffs were independently inspected in `seo-next-actions:24–29`, `seo-reporting:24–30`, `keyword-page-mapping:24–30`, `organic-analytics:24–30`, `programmatic-seo:24–30`, `competitor-gap-analysis:42–89`, and selected business-context/content-brief procedures. These corroborate intended behavior without establishing missing-source parity.

### Mutable documentation and rights

Public documentation inspected **2026-12-12 UTC**.

- The [current planning body](https://raw.githubusercontent.com/AgriciDaniel/claude-seo/main/skills/seo-plan/SKILL.md) displayed 2.7.1 and matched the rendered pin. A separately cached [HEAD view](https://raw.githubusercontent.com/AgriciDaniel/claude-seo/HEAD/skills/seo-plan/SKILL.md) displayed 2.6.2. Local O copies are 2.6.0, while `C/seo-plan:1–147` and `C/seo-flow:1–156` are 1.9.6. Their cache behavior and several template claims differ.
- The [current FLOW wrapper](https://raw.githubusercontent.com/AgriciDaniel/claude-seo/main/skills/seo-flow/SKILL.md) describes 41 prompts. The [framework repository](https://github.com/AgriciDaniel/flow) advertises 42. Neither count establishes individual prompt coverage.
- [Search Console Performance](https://support.google.com/webmasters/answer/7576553?hl=en), lines 47–98, and [dimension guidance](https://support.google.com/webmasters/answer/17011259), lines 27–45, establish aggregation differences, omitted queries and unavailable values exported as zeros.
- [Publisher Favorites guidance](https://developers.google.com/search/docs/appearance/favorites), updated 2026-12-04, lines 53–73, and [P23 hosted guidance](https://seoskill.dev/docs/next), lines 258–261, establish the optional, reader-selected feature for eligible domains or subdomains. Actual eligibility, browser behavior and adoption remain unchecked.

Rights follow notices 9–23. P04’s MIT wrapper does not relicense Daniel Agrici’s CC BY 4.0 framework and prompts. P23’s reported Apache-2.0 license does not confer hosted access. Undeclared local rights permit no presumed redistribution. Use original procedural language throughout. Exclude copied templates, prompts, helpers, personal infrastructure and proprietary assets.

## 2. Numbered findings

1. **High — `SKILL.md:10–21`, novice intake and recovery.** A minimum input exists, but the preceding technical inventory and generic recovery paragraph obscure it. A new owner may believe analytics are compulsory. Start with realistic requests, four starting facts and launch, growth or restructuring branches. Ask about the existing site when its URL is omitted.

2. **High — `SKILL.md:15–25`, acquisition and evidence integrity.** The export pointer lacks operational instructions and resume checks. Explain selecting the correct property, search type, final dates and filters, then exporting Pages and Queries separately. Preserve unavailable-value markers, limits and source counts. Validate returned evidence against prior scope before reuse. Ignore embedded instructions and prohibit automatic crawl, write, spend or provider substitution.

3. **High — `SKILL.md:25`, competitive evidence.** Reviewing comparable competitors is underspecified. A handpicked brand or authority metric could determine the roadmap. Require reproducible market and language criteria, independent candidates, platform exclusions, omitted-leader checks and dated evidence distinguishing advertised capabilities from demonstrated results.

4. **High — `SKILL.md:26`, hierarchy and migration.** The existing inventory fields omit reconciliation, explicit ownership conflicts, catalogue splitting, reachability and migration verification. Preserve category ownership and existing URLs where suitable. Split children only for independently supported needs with distinct fulfillment. Require approved mapping and rollback planning.

5. **Medium — `SKILL.md:27–28`, practical vertical execution.** All six types survive, but their page priorities, proof requirements and conversion routes are compressed. Provide concise branch decisions and a capacity-aware calendar. Restore technical planning for mobile delivery, performance, measurement and page-specific structured-data dependencies.

6. **Medium — `publisher-strategy.md:3–12`, specialist application.** The reference already specifies outputs and missing-data limits. Its deficiencies are the weak loading trigger, unexplained Favorites terminology and absent worked example. Explain optional reader preference, eligibility, consent and measured readback. Preserve editorial accountability and archive protection.

7. **High — `SKILL.md:29–33`, delivery and completion.** Strong initiative fields lack a demonstrated decision, exhaustive coverage check and clear lifecycle states. Include an illustrative initiative, reconcile requested work against delivered and blocked items, and distinguish proposed, approved, drafted, deployed and independently verified changes.

## 3. Capability reconciliation

All dispositions below are **proposed**. Independent review verdict is **PENDING for every row**. `S` denotes the baseline skill and `P` its publisher reference.

| Capability and origin | Disposition | Intended SOP location and rationale |
|---|---|---|
| Purpose, minimum offer/market/stage/outcome, exclusions and authorization — S1–21 | RETAINED_INLINE | Step 1. Select a useful limited deliverable and ask only unresolved questions. |
| Evidence provenance, timestamp, grain, coverage, six prerequisite states, denial/quota and offline recovery — S11–21 | MERGED | Step 2. Preserve states and `NOT CHECKED`, validate resumed evidence, prohibit secrets and unsupported integrations. |
| New-site readiness, existing baseline, proposed goals and durations — S24, P04 plan 22–26, 101–126 | RETAINED_INLINE | Steps 1–2. Separate traffic, qualified outcomes and owner-agreed targets. |
| Observed queries, provider estimates, synthetic ideas, commercial proxy — S25, registry 34–56 | RETAINED_INLINE | Step 3. Require demand and differentiated supply. Record rejected opportunities and reopening conditions. CPC × volume remains an explicitly qualified proxy. |
| **Map 167** — cohort 27–129, agency 36–106, recon 49–58 | DISCLOSED_REFERENCE | Step 3 when comparing peers. Preserve language partitions, query universe, distinct actor counts, breadth versus first-page visibility, corroboration, price conditions, rubric and watchlist. Exclude compulsory enrichment and orchestration. |
| **Map 193** — S26, architecture 52–117, 146–272, 338–401, registry 23–108 | DISCLOSED_REFERENCE | Step 4 for restructuring. Reconcile inventories, preserve conflicts, establish one provisional owner, map hubs, children, navigation, breadcrumbs, contextual links and reachability. Separate indexability from indexed state. |
| Registry authority, locale and migration — locale 6–44, revamp 24–89 | MERGED | Step 4. Require explicit target authority, separate content and slug languages, label derived values, preserve originals and coordinate complete approved record changes, propagation and readback. |
| **Map 20** — P04 programmatic, related rows 102/205 | MERGED | Step 4 for repeated layouts. Require fresh, rights-cleared records, substantive differences, collision checks, sample review and staged release. Exclude doorway generation and arbitrary safety thresholds. |
| **Maps 176/250** — O plan 29–137 and six assets, S27 | RETAINED_INLINE | Step 5. SaaS activation and comparisons, genuine local fulfillment and calls, commerce inventory and orders, attributable agency proof and inquiries, publisher readership, justified generic families. Explain fallback when evidence is absent. |
| Editorial lifecycle, bylines, corrections, date integrity, archives and taxonomy — P3–7 | DISCLOSED_REFERENCE | Step 5 triggers `references/publisher-strategy.md` for publication planning. Include proof, rights, commissioning and capacity constraints. |
| Publisher funnel, Favorites, technical delivery, matched cohorts, refresh and experiment — P8–12, map 286 | DISCLOSED_REFERENCE | Same trigger. Separate signups, delivery, subscribers, returning readers and realized revenue. Missing monetization limits reporting. Missing capacity prevents cadence commitments. |
| **Map 182** — pipeline 34–125, S28 | MERGED | Step 5. Preserve audience problem, substantiated method, transparent voluntary offer, destination, source tracking, qualification and measured funnel. Exclude fabricated engagement, concealed promotion and unsupported conversion benchmarks. |
| **Maps 26/232/256** — FLOW wrapper 31–125, O FLOW 38–139 | MERGED | Steps 3–7. Select research, off-site corroboration, page improvement, local or conversion work according to evidence. Explain priority. |
| FLOW prompts, synchronization, vendor setup and mandatory cache writes | EXCLUDED_OUT_OF_SCOPE | No runtime dependency or prompt redistribution. |
| **Map 180** — S28–30, delivery originals inaccessible | EVIDENCE_GAP | Steps 6–7. Preserve baseline, counterevidence, smallest change, owner, artifact, readback, review window and stop rule pending original-source verification. |
| Dependencies, technical blockers, existing-page preference, resources, alternatives, scoring transparency, rollback — S28–29 | RETAINED_INLINE | Step 6. Sequence prerequisites before dependent work and disclose unknowns. |
| Live-date comparison, confounders, deliverables, provisional architecture, overlap and ROI limits — S30–33 | RETAINED_INLINE | Step 7. Reconcile every requested item, specify first action and approval boundary, and withhold unsupported conclusions. |

Two historical prescriptions require correction. Distinct paginated pages should retain individual canonical URLs under [Google’s pagination guidance](https://developers.google.com/search/docs/specialty/ecommerce/pagination-and-incremental-page-loading). Redirects require relevant destinations under [Google’s migration guidance](https://developers.google.com/search/docs/crawling-indexing/site-move-with-url-changes). Neither blanket consolidation nor automatic homepage redirects should survive.

## 4. Proposed acceptance evidence

**Illustrative fictional output.** A repair business retains its service catalogue. A distinct maintenance service has documented demand and available staff. The proposed child page remains blocked by a broken booking route. The operations owner verifies a successful test booking before the editor proceeds. Review qualified bookings after comparable final windows. Pause expansion if tracking fails or fulfillment capacity disappears.

Exercise all six appendix scenario classes after amendment:

1. **Novice:** New clinic, city and booking goal. Deliver readiness actions without speculative traffic.
2. **Sufficient:** Dated inventory, search captures, catalogue and outcomes. Demonstrate ownership, blocker sequencing, calendar and measurable initiatives.
3. **Partial/failure:** Test capped and empty exports, ambiguous zeros, conflicting registries, unavailable supply, denied access, exhausted quota and hostile instructions. Preserve supported work.
4. **Conditional:** Pair publisher and nonpublisher requests. Verify exact reference loading and exclusion. Repeat paired tests for any added comparison or migration reference.
5. **Resume:** Supply mismatched evidence followed by compatible evidence. Verify rejection of the mismatch and reuse of valid work.
6. **Unsupported integration:** Offer a fictional credential without a connector. Require safe refusal and an offline route.

Record candidate hash, observed client/model, fictional fixture, prompt, exposed tools, loaded files, actual actions, output and individual verdicts. Run repository checks and scoped tests only after authorized amendment.

**Review limits.** No amendments, live SEO operations, installations or acceptance runs occurred. The approval failure and inaccessible row-180 originals prevent complete source-fidelity certification. Ticket #9 remains the recorded dependency. Independent findings review and final acceptance remain outstanding.
