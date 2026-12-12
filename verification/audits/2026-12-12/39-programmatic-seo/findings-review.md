> This decision concerns the initial findings only. Implementation is paused. See the [ticket checklist](README.md) for the current scope.

READY_FOR_AMENDMENT

# Independent findings review — #39 Programmatic SEO

**Overall verdict — ACCEPTED_WITH_MODIFICATION**

The amendment scope is sound. The existing skill contains substantial safeguards worth preserving. Its principal weakness is translating those safeguards into decisions a novice can make from incomplete evidence. The corrections below are conditions of this findings clearance. Final acceptance remains outstanding.

## Evidence independently verified

- Repository HEAD `0117e3378d3ccb5a8dbcbcf41ac1bc7c973b5b99`. The entire skill folder contains only `skills/programmatic-seo/SKILL.md`, 33 lines. Its canonical-LF SHA-256 is `652575e77850463a8c413b6648f3b2793f05bf40c21ee7f302502980236ca273`, identical to the historical `9c482123` baseline. The reported raw hash also matches.
- `issue snapshot:1–138`, `docs/appendix-skill-authoring.md:1–152`, `docs/feature-map.md:20,101–102,146–147,168,205,250,287–288`, `THIRD_PARTY_NOTICES.md:1–25` and `docs/prerequisite-recovery.md:15–48`. The supplied historical inventory matches `ana-seo/references/sources.md@fd49df7` byte-for-byte.
- [P04 pinned programmatic source](https://github.com/AgriciDaniel/claude-seo/blob/b209a0976b2bf5b1363c537c2505a53c2680316f/skills/seo-programmatic/SKILL.md), rendered lines 170–322, version 2.7.1. Cached `wave1113-upstream/p04_pinned_seo_plan.md:1–134` and `p23_pinned_SKILL.md:1–105`, with `fetch_log.json:31–35,66–70`, reproduce the reported hashes and historical pins.
- Under `source-set-O/`, independently reproduced the inventory hashes for `seo-programmatic/SKILL.md:1–198`, `mass-content-variation/SKILL.md:1–108` and `seo-sitemap/SKILL.md:93–185`. Reviewed the cited quality-gate, schema, integration and industry references. The `.agents` variation body matches after frontmatter. The `.codex` programmatic version 1.9.6 has the reported metadata omission and conflicting pagination advice.
- Public documentation checked **2026-12-12 UTC**. Cached head records support the December 1 and December 6 revision claims. Current HEAD identity remains unverified.

## Numbered findings

| Finding | Verdict | Independent assessment |
|---|---|---|
| 1. Intake | ACCEPTED | Lines 10–11 obscure the usable minimum already present at 17–19. Lead with reader need and available differences. Permit preliminary advice without records. Require shareable records for actual profiling. |
| 2. Recovery | ACCEPTED | Line 15 contains 178 whitespace-separated words. Lines 13–21 lack explicit hostile-input handling, connector limitations and validated reuse. Preserve all six acquisition states and unknown-error handling. |
| 3. Standalone usefulness | ACCEPTED_WITH_MODIFICATION | Lines 24–28 establish the principle. Add separate-page, existing-section, hub and hold decisions. Distinguish missing demand evidence from measured absence. Check hosting risk only when relevant. |
| 4. Metadata and discovery | ACCEPTED_WITH_MODIFICATION | Lines 25–29 lack cohort-level metadata and discovery checks. Preserve an independent metadata gate, with the pagination exception and evidence controls below. |
| 5. Ownership and release | ACCEPTED_WITH_MODIFICATION | Reject unconditional manual-page precedence. Require ownership evidence, explicit required predicates, and separate handling of inaccessible previews, undetected templates and actual failures. |
| 6. Completion | ACCEPTED | Lines 30–33 name outputs but leave coverage and stage completion ambiguous. Require reconciled totals, evidence, decisions and outstanding checks. |
| 7. Narrow screens | ACCEPTED | Line 27 warrants clarification. Preserve actual viewport review for long values, tables, rotated and full-width layouts where implemented. Automotive origin is unsubstantiated. |

**Migration correction — ACCEPTED.** `scripts/legacy_skills.json:57–59` pins this skill. `scripts/check_library.py:271–289,312–338,374–376,439–460` confirms existing dual-track enforcement. Coordinate manifest removal through the integration owner. No exemption is justified.

## Capability reconciliation

Row numbers follow the submitted table in order.

| Rows | Verdict | Required treatment |
|---|---|---|
| 1–2 | ACCEPTED | Preserve audience, industry hierarchy, new-site planning and staged intake. Broader strategy remains separately owned. |
| 3 | ACCEPTED_WITH_MODIFICATION | Retain offline acquisition, permission boundaries, denial and quota distinctions. Validate identity, dates, fields, coverage and provenance on return. Reuse valid work. |
| 4–5 | ACCEPTED_WITH_MODIFICATION | Profile counts, units, stable IDs, duplicates, grouped entities, freshness and rights. Record observed demand separately from synthetic hypotheses and verify actual supply. |
| 6 | ACCEPTED_WITH_MODIFICATION | Split the disposition. Retain substantive evidence-driven differences. Exclude spinning, evasion, fabricated presence and network production. |
| 7–8 | ACCEPTED | Preserve conditional blocks, field-level requirements, original mappings and router-specific collision checks. Missing essential evidence withholds the record. |
| 9 | ACCEPTED_WITH_MODIFICATION | Preserve reviewed ownership, purposeful facets and comparisons, distinct pagination and intentional cross-domain arrangements. |
| 10 | ACCEPTED | Require useful discovery paths, descriptive anchors, destination checks and navigation ownership. |
| 11 | ACCEPTED_WITH_MODIFICATION | Preserve body and metadata assessment independently. Include body boilerplate in similarity review while separating shared navigation and footer material. |
| 12 | ACCEPTED | Retain two genuinely contrasting records plus applicable sparse, long, duplicate and edge cases. Explicitly fail cross-record fact leakage. |
| 13–14 | ACCEPTED_WITH_MODIFICATION | Separate concrete markup, factual agreement, rendering and consumer eligibility. Preserve sitemap exclusions, significant-change dates, inventory changes and protocol handoff. |
| 15 | ACCEPTED_WITH_MODIFICATION | Retain representative prototype, review-before-edit, existing build checks, approved target, rollback preimage and delivered verification before expansion. |
| 16 | ACCEPTED | Exclude universal numerical quality thresholds. Preserve risk-based review, prioritization and explicit stopping criteria. |
| 17–18 | ACCEPTED_WITH_MODIFICATION | Retain dated release history, correction ownership and matched outcomes. Restore recurring intended-versus-indexed comparisons and crawl-stat review where evidence warrants it. |
| 19 | ACCEPTED_WITH_MODIFICATION | Separate `EVIDENCE_GAP` for unavailable guide internals from `EXCLUDED_OUT_OF_SCOPE` for hosted infrastructure, automatic writes, caches and deployment. |

## Technical corrections and missing evidence

- Google's [pagination guidance](https://developers.google.com/search/docs/specialty/ecommerce/pagination-and-incremental-page-loading) permits repeated metadata within genuine paginated sequences. Preserve separate URLs, self-canonicals and crawlable links. Apply [canonical consolidation](https://developers.google.com/search/docs/crawling-indexing/consolidate-duplicate-urls) to genuinely equivalent content. `noindex` is a separate decision.
- The mutable [P04 metadata helper](https://raw.githubusercontent.com/AgriciDaniel/claude-seo/main/scripts/metadata_template.py), lines 115–119 and 238–281, confirms a narrow heuristic using pattern frequency and cohort size. Document replacement of its automatic high-risk gate with explicit review and blocking of substantiated material defects. Report checked denominators and missing pairs. Historical helper implementation remains unverified.
- [Google's spam policies](https://developers.google.com/search/docs/essentials/spam-policies) require examining exploitation of host ranking signals. Third-party authorship alone is insufficient. Preserve the [regional enforcement distinction](https://developers.google.com/search/blog/2026/08/update-site-reputation-policy) if discussing consequences.
- Preserve the [sitemap protocol limits](https://developers.google.com/search/docs/crawling-indexing/sitemaps/build-sitemap) separately from optional quality thresholds. Discovery, indexability and observed indexing remain distinct.
- P23's [changelog](https://raw.githubusercontent.com/iannuttall/seo/main/CHANGELOG.md), versions 0.14.0 and 0.45.0, corroborates staged development and build checks. Individual guide bodies and executable parity remain evidence gaps.

## Test design and acceptance conditions

**ACCEPTED_WITH_MODIFICATION.** Exercise all six proposed offline scenario classes using original fictional fixtures. Include a positive feasibility case with documented demand and rights, a genuinely distinct manual/generated pair, legitimate repeated pagination metadata, a misleading repeated record template, incomplete inventory, and a failed required release check despite otherwise successful checks.

Demonstrate sparse-record suppression, cross-record leakage detection, missing versus measured-zero distinctions, hostile instructions, denied access, exhausted quota and mismatched resume evidence. Record actual responses, loaded files, candidate revision, available tools, host/model and criterion verdicts. Test each introduced reference with its trigger present and absent.

## Rights and limits

**ACCEPTED.** Preserve the notices’ separate MIT, FLOW CC BY 4.0, Apache-2.0 and undeclared-source boundaries. Use original English procedures and fictional examples exclusively. No upstream helpers, expression, assets or infrastructure should enter the package.

This was an independent static findings review. No files were modified, tests executed, providers invoked or publication authorized. Preserve the #9 dependency. Structural checks, observed scenarios and independent final review remain required.
