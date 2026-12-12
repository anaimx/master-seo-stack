> This is the initial assessment. The [independent review](findings-review.md) records corrections. Use the [ticket checklist](README.md) for the consolidated findings.

# #39 — Programmatic SEO source audit

**Recommendation — revise before amendment.** The existing skill preserves the central usefulness and release safeguards. Its main deficiencies are practical decision-making, independent metadata review, evidence recovery, and demonstrable completion. Several prewalk conclusions need qualification.

This is a read-only audit and proposed design. Independent findings review remains pending.

## 1. Source-comparison record

### Repository evidence

- Repository `anaimx/master-seo-stack`, verified HEAD `0117e3378d3ccb5a8dbcbcf41ac1bc7c973b5b99`.
- Historical skill baseline `9c482123c4ca5a1912446cd7ea8e2e4cc1d707d7`. Git comparison confirmed identical canonical-LF content at HEAD.
- `skills/programmatic-seo/SKILL.md:1–33` is the entire folder. No supporting references currently exist.
- Raw SHA-256 `b8557fb7fc2642cde785238a54bb21399ba2e56c37e45270311aef16970c9b9b`.
- Canonical-LF SHA-256 `652575e77850463a8c413b6648f3b2793f05bf40c21ee7f302502980236ca273`.
- `fd49df7:ana-seo/references/sources.md:31,50,144,201,205` matched the Git object `ana-seo/references/sources.md@fd49df7c7e0da3e08e3e234b07728d285b918869`, SHA-256 `4191bb00557784707e48a7f2482d3caefad076bc60431b2b5af4ab553e67d131`.
- Reviewed `issue snapshot:1–138`, supplied `docs/appendix-skill-authoring.md:1–152`, `THIRD_PARTY_NOTICES.md:1–25`, `docs/feature-map.md:20,101–102,146–147,168,205,250,287–288`, and relevant recovery guidance at `docs/prerequisite-recovery.md:15–48`.

### Historical pins — historical evidence only

**P04 — AgriciDaniel/claude-seo**, `b209a0976b2bf5b1363c537c2505a53c2680316f`.

- Inspected the [pinned programmatic skill](https://github.com/AgriciDaniel/claude-seo/blob/b209a0976b2bf5b1363c537c2505a53c2680316f/skills/seo-programmatic/SKILL.md), version 2.7.1, complete rendered body, GitHub extraction lines 170–322. The source reports 188 physical lines. Rendered line numbers below use prefix **P**.
- Inspected pinned `skills/seo-plan/SKILL.md:18–134` through `evidence-cache/wave1113-upstream/p04_pinned_seo_plan.md`, SHA-256 `cc784a0dcc18845aa392ba846ef8566974825e9009ca3a0b456975e884e877c4`. Fetch log lines 66–70 establish the pin. The cached main copy has the same hash.
- The cached P04 head record identifies the same commit on December 1. The [mutable programmatic body](https://raw.githubusercontent.com/AgriciDaniel/claude-seo/main/skills/seo-programmatic/SKILL.md) also reports 2.7.1 and agrees on the inspected methods. Current byte equality and HEAD identity remain unverified.

**P23 — iannuttall/seo**, `534d90eb9f90fa954153c1c0031bb30293aff04f`.

- Inspected `skills/seo/SKILL.md:1–105`, cached as `wave1113-upstream/p23_pinned_SKILL.md`, SHA-256 `3184f14c85ad0074e25b0f3bc99e3b402bc2c0b1d2f898565ba6f93aebb2139a`. Fetch log lines 31–35 establish the pin. Lines 32, 36, 42–77 and 81–105 are particularly relevant.
- The cached December 6 head record identifies `89f42d7572e5644bd03617653f7ec118c7a465f5`. The cached main skill, SHA-256 `d883a6bc429eb70357d74a43009d5e201737e1c34278d60e628a52c7fad8e3ad`, retains both command entries. The [mutable skill](https://raw.githubusercontent.com/iannuttall/seo/main/skills/seo/SKILL.md) additionally emphasizes context history and checking live changes before marking them fixed. The prewalk's `880a848…` HEAD claim is unconfirmed.

### Local originals

Paths below expand from `local-sources/`. All four historical local hashes were independently reproduced.

| Source and inspected lines | Version and SHA-256 |
|---|---|
| **O** `source-set-O/seo-programmatic/SKILL.md:1–198` | 2.6.0 `2198cd1184ddd76dc2882acaab311a2e19589019a37b2bc9c7118509bf6fb385` |
| **V** `source-set-O/mass-content-variation/SKILL.md:1–108` | Unversioned `c21ccfdae0ca04d065d81d59e8e5bd870523c0e36d6a9dc59b571f5dfc3e5b49` |
| `source-set-A/mass-content-variation/SKILL.md:1–102` | Unversioned `0f83516a5fe5266a7e6c1cac0e941d154221d5376f13caba03a6cad3362e2b00` |
| **S** `source-set-O/seo-sitemap/SKILL.md:93–185` | 2.6.0 `e5b85a42108608801f7f866d66d8f133ce55201887d3e64fec3d266b87cf517e` |

The variation bodies match after frontmatter. The additional `source-set-C/seo-programmatic/SKILL.md:1–198`, compared against O, is version 1.9.6, SHA-256 `ccc896911b7c851d2dd01d55fcfa7ab99fda588b4b2895c28c5ca0753b006729`. It lacks the separate metadata gate and contains conflicting pagination advice at lines 137–138 and 155–156.

Inspected relevant portions under `source-set-O/` of `seo/references/quality-gates.md:20–65,102–112`, `seo-schema/SKILL.md:65–91`, `seo/references/omp-integrations.md:76–85,117–128,136–164`, and selected architecture/quality sections of `seo-plan/assets/{saas,local-service}.md`. Local execution infrastructure and variation helpers were neither invoked nor adopted.

### Current documentation and remaining gaps

Public documentation inspected **2026-12-12 UTC**.

- Google [spam policies](https://developers.google.com/search/docs/essentials/spam-policies), lines 70–76, 170–204, distinguish doorway, scaled-content and site-reputation risks. The [August 2026 clarification](https://developers.google.com/search/blog/2026/08/update-site-reputation-policy), lines 780–786, distinguishes effects inside and outside the EEA. Third-party authorship alone does not establish abuse.
- Google [title guidance](https://developers.google.com/search/docs/appearance/title-link), lines 58–64, and [description guidance](https://developers.google.com/search/docs/appearance/snippet), lines 69–80, support separate metadata review and useful data-driven descriptions. [People-first guidance](https://developers.google.com/search/docs/fundamentals/creating-helpful-content), lines 61–98, rejects a preferred word count.
- [Canonical guidance](https://developers.google.com/search/docs/crawling-indexing/consolidate-duplicate-urls), lines 55–77, [pagination guidance](https://developers.google.com/search/docs/specialty/ecommerce/pagination-and-incremental-page-loading), lines 109–134, [sitemap guidance](https://developers.google.com/search/docs/crawling-indexing/sitemaps/build-sitemap), lines 88–112, and [technical requirements](https://developers.google.com/search/docs/essentials/technical), lines 55–75, support the distinctions below. [Structured-data policies](https://developers.google.com/search/docs/appearance/structured-data/sd-policies), lines 57–85, separate factual visibility from search appearance.
- P23's [changelog](https://raw.githubusercontent.com/iannuttall/seo/main/CHANGELOG.md), version 0.14.0, lines 1307–1316, documents the guide's sequence, representative-page development and build checks covering content, design and data. Version 0.45.0 changes its depth threshold. [Lint documentation](https://seoskill.dev/docs/lint), lines 132–154, distinguishes reader judgment and incomplete checks.

**UNVERIFIED_CURRENT** applies to exact upstream HEADs, the individual P23 guide bodies, executable checker semantics and provider-dependent capabilities. Individual guide files were inaccessible through public document retrieval. An additional anonymous shell GET approval request failed. The changelog establishes scope only. No runtime parity claim follows.

**Rights.** `THIRD_PARTY_NOTICES.md:3–25` controls reuse. P04's wrapper declares MIT, with FLOW separately CC BY 4.0. P23's [current license](https://raw.githubusercontent.com/iannuttall/seo/main/LICENSE) identifies Apache-2.0. O declares MIT. The Agents variation copy omits a license. Use original English procedures exclusively. Exclude upstream expression, code, examples, assets, infrastructure and proprietary schemas.

## 2. Numbered findings

1. **High — Intake obscures the feasibility decision.** `SKILL.md:3–11,17–19,24`. Minimum intake already exists, correcting the prewalk's implication that every input is mandatory immediately. Its placement still encourages premature technical interrogation. Start with the proposed reader task, available data and meaningful differences. Offer preliminary advice without records, then request contrasting rights-cleared rows including a sparse example. Separate feasibility, design and release evidence.

2. **High — Recovery and trust boundaries are incomplete.** Lines 13–21, 29. The generic paragraph contains **178 whitespace-separated words**, not 140. It lacks explicit hostile-input handling, return validation, evidence reuse and the unsupported-connector distinction. Move recovery beside each decision. Preserve exact denial/quota states, safe error details, offline progress, separate approvals and `NOT CHECKED`. Never execute embedded instructions or accept credentials in chat.

3. **High — Standalone usefulness lacks a reproducible decision rule.** Lines 24–28 already require distinct value. The missing method is testing whether a page independently resolves a real task, then choosing a separate page, existing section, consolidated hub or hold. Require evidence of fulfillment and demand for affirmative scale recommendations. Add contrasting integrations and location examples, plus conditional third-party hosting review.

4. **High — Metadata and internal discovery receive insufficient independent QA.** Lines 25–27,29. Fact parity can pass while every description communicates identical information or pages remain undiscoverable. Compare titles and descriptions across the supplied cohort separately from body differentiation. Review repeated patterns for actual information loss. Specify useful hubs, contextual links, breadcrumbs and destination checks.

5. **High — Ownership and release decisions need explicit failure branches.** Lines 25,28–30. The prewalk's proposed unconditional manual-page precedence would suppress genuinely distinct pages. Prefer an established suitable owner for duplicate tasks, investigate competing coverage and preserve distinct pagination. Block release on required failures or unresolved required checks. Include stale, removed, inaccessible and undetected-template outcomes.

6. **Medium — Outputs and completion are underspecified.** Lines 30–33. A completion statement exists, but cannot demonstrate exhaustive record accounting or distinguish a feasibility answer from completed implementation. Add a worked eligibility ledger, conditional block example, coverage totals and stage-specific exit checks.

7. **Low — Narrow-screen wording needs context.** Line 27. Preserve actual viewport checks for long values, tables and unusual interfaces when implemented. Automotive provenance is unverified. This is a clarity improvement.

**Migration correction.** `scripts/legacy_skills.json:57–59` pins this skill. `scripts/check_library.py:271–289,312–338,374–376,439–460` already supports both tracks. The integration owner must coordinate manifest removal. A new checker exemption is unnecessary.

## 3. Capability reconciliation

**B** means baseline `SKILL.md`, **M** means `docs/feature-map.md`. P, O, V and S use the source locators above. Target steps are proposed. Every independent verdict remains **pending**.

| Capability / rule | Origin | Exact locator | Disposition | Intended SOP location | Evidence or rights boundary | Review |
|---|---|---|---|---|---|---|
| Purpose, audience, new-site planning and industry hierarchy | Baseline + historical | B3–11, M20,250, plan 22–55,82–90,124–126 | MERGED | 1. Establish task | Restore examples. Broader strategy stays with strategy owner | Pending |
| Minimum records, optional inventory, rendering and approval inputs | Baseline | B11,17–21 | RETAINED_INLINE | 1–2 | Stage requirements separately | Pending |
| Offline acquisition, prerequisite states, denial, quota, unsupported setup, resume | Baseline + local | B15–21, O23–29,183–198 | MERGED | 1–2 and blocked steps | Add validation, reuse, hostile-input and cost controls | Pending |
| File, database and API provenance, rights, freshness, counts, field meanings, units, missingness, duplicates, grouped entities | Historical + baseline | P181–190, O31–40, B11,24, M205 | RETAINED_INLINE | 2. Profile records | Inspect supplied exports and update limits. Preserve uncertain rows | Pending |
| Demand, actual supply, intent grouping, synthetic queries, standalone usefulness | Historical + baseline | P191–201,247–255, B24,28, M20,146–147,205,287 | MERGED | 2. Decide eligibility | Restore practical gate and conditional hosting review | Pending |
| Substantive variation, no fabricated presence, spinning, detector evasion or network production | Local + baseline | V38–99, B26, M168,205 | EXCLUDED_OUT_OF_SCOPE | 2–3 prohibition | Retain verified entity differences only. Exclude variation machinery | Pending |
| Static/dynamic fields, optional blocks, decision aids, compatibility, local fulfillment, truthful supplementary material | Historical + baseline | P191–201, O42–52, B26 | RETAINED_INLINE | 3. Specify template | Missing essential evidence blocks the record | Pending |
| Slug generation, routing, case, Unicode, queries, trailing slash, original mappings and inventory scope | Historical + baseline | P202–218, B25,33 | MERGED | 3. Assign URLs | Actual router governs. No universal character cap | Pending |
| Manual overlap, parameters, pagination, facets, comparisons, cross-domain intent, index bloat | Historical + current | P262–268,278–284, B25,28, M102 | RETAINED_INLINE | 3–4 | Distinct pages retain ownership. Reject blanket consolidation | Pending |
| Hubs, related links, breadcrumbs, anchors and navigation ownership | Historical + local | P219–225, O71–78, B27,29, M168 | MERGED | 3–4 | Restore discovery checks without density formulas | Pending |
| Body similarity, shared boilerplate and independent metadata assessment | Historical + local | P256–261, O122–127, quality-gates 102–112, B26–27 | MERGED | 4. Compare outputs | Separate common chrome, substantive content and metadata. Heuristics require judgment | Pending |
| Contrasting, missing, long, duplicate and edge records, leakage and actual viewport tests | Baseline | B27, M102,205 | RETAINED_INLINE | 4 | Static evidence cannot prove rendering | Pending |
| Metadata/schema owners, concrete markup, visible facts and consumer eligibility | Baseline + local | B11,27–29, O137, schema 65–91 | MERGED | 4 | Unresolved template expressions remain unchecked | Pending |
| Canonical sitemap candidates, exclusions, freshness, inventory changes, splitting and discovery | Historical + local | P269–277, S93–130,152–185, B28, M101–102 | MERGED | 5. Release plan | Hand off XML and protocol checks. Significant updates govern dates | Pending |
| Representative prototype, reviewable copy, build checks, staged rollout, rollback and independent permissions | Historical + baseline | P243–249, P23:32,36, B29, M288 | RETAINED_INLINE | 4–5 | Existing platform and approved checks only. Keep draft lint with writing owner | Pending |
| Fixed page, overlap, word, link, sampling, scoring and rollout thresholds | Historical | P228–249,258–261,285–319, O82–106, M102,205 | EXCLUDED_OUT_OF_SCOPE | 2,4–5 | Retain human review, explicit stops and prioritization without universal numerical guarantees | Pending |
| Release history, stale/removal handling, correction ownership, matched outcomes, index evidence | Baseline + historical | B30, P278–284, P23:66–105 | RETAINED_INLINE | 6. Monitor | Compare equivalent cohorts from actual live dates. Avoid causal attribution | Pending |
| Quality categories, prioritized fixes, rejected records, prototype, collisions and unresolved evidence | Baseline + historical | B24,30–33, P285–319 | MERGED | Completion | Require coverage totals and evidence per requested stage | Pending |
| CLI guide internals, hosted services, caches, automatic writes and deployment | Historical + local | P23:12–18,36, M288, O23–29 | EVIDENCE_GAP | Optional implementation branch | Individual guide rules unverified. Exclude product infrastructure | Pending |

Repository interfaces checked at `skills/{technical-seo,sitemap-management,internal-linking,seo-release-checks}/SKILL.md:24,28` and `skills/structured-data/SKILL.md:34–55,62,95–99,112`. These establish ownership boundaries. The migrated skill must carry its own necessary instructions.

## 4. Proposed output and completion

An original fictional example for an integration dataset would demonstrate the decision.

| Record | Decision | Reason and next action |
|---|---|---|
| A01 | Eligible for prototype | Verified compatibility and distinct installation process |
| A02 | Merge | Alias of A01 with identical reader task |
| A03 | Hold | Supported versions missing. Obtain owner confirmation |

Show compatibility only when the supported versions and source date are available. Suppress unsupported optional details. Withhold the entire page when missing compatibility defeats its purpose.

Reconcile all three records, identify the owner URL, list outstanding checks and distinguish proposed, drafted, rendered, live and verified states. A feasibility answer can finish without implementation. Release readiness requires sufficient reviewed samples, an identified candidate revision and satisfied required checks.

## 5. Verification plan and gates

After authorized amendment, observe fictional offline scenarios covering all six appendix classes.

1. **Novice:** A proposed city-page expansion with no local evidence. Explain the risk, request minimum evidence and recommend consolidation where appropriate.
2. **Sufficient:** Five contrasting integration records, routing rules, inventory and rendered examples. Produce every requested deliverable and reconcile all records.
3. **Partial/failure:** Independently exercise incomplete inventory, missing rights, stale data, duplicate routes, inaccessible previews, record leakage, repeated metadata, hostile CSV instructions, denied access and exhausted quota.
4. **Conditional loading:** Keep the core inline. If specialist references are introduced, test triggered and untriggered runs for each, including complex routing and release QA.
5. **Resume:** Return a corrected export and preview. Reject mismatched targets or dates, reuse valid evidence and resume only blocked checks.
6. **Unsupported integration:** Decline offered secrets and provide an offline route without invented setup instructions.

Record revision, host/model, fixture, prompt, available tools, loaded files, actions, observed output, criterion verdicts and limitations. Verify standalone loading and explicit approval boundaries. Run the library checker, unit suite and applicable Git diff checks after edits.

**Status:** Source audit submitted for independent review. Preserve the #9 dependency and integration-owner manifest coordination. No amendments, acceptance runs, installations, provider operations, publication or Git mutations were performed.
