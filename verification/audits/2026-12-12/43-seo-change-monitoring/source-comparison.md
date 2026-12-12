> This is the initial assessment. The [independent review](findings-review.md) records corrections. Use the [ticket checklist](README.md) for the consolidated findings.

# #43 — SEO change monitoring source audit

**Status — Pre-edit audit submitted for independent review.** The existing skill has sound evidence-preservation principles, but needs practical acquisition instructions, reproducible comparison rules and clearer completion criteria. No amendment or acceptance is claimed.

## 1. Source-comparison record

### Repository evidence

| Item | Verified evidence |
|---|---|
| Repository | `anaimx/master-seo-stack` |
| Worktree HEAD | `0117e3378d3ccb5a8dbcbcf41ac1bc7c973b5b99` |
| Historical baseline | `9c482123c4ca5a1912446cd7ea8e2e4cc1d707d7` |
| Complete skill | `skills/seo-change-monitoring/SKILL.md:1–33` (B below). No supporting files. |
| Raw SHA-256 | `89219125d75dc9b99188401fa4f5b13d38b564bc780147ed712e5a4dd31e5fa1` |
| Canonical-LF SHA-256 | `1aaf5be2b39496727f9f74def195c916bda0779f930ac5e92b0b8b7149a52833` |

Both Git revisions contain the same skill body after LF normalization. `fd49df7:ana-seo/references/sources.md` matches `ana-seo/references/sources.md` at `fd49df7c7e0da3e08e3e234b07728d285b918869`, independently checked against the Git blob.

Reviewed the supplied ticket and appendix, particularly appendix lines 11–94 and 95–148, `docs/feature-map.md:18,224,262,264,272,284`, adjacent rows 51,54,71,106,165,214,261,265,282, `THIRD_PARTY_NOTICES.md:3–23`, `docs/prerequisite-recovery.md:15–48,78–86`, `scripts/legacy_skills.json:69–71` and relevant checker branches at `scripts/check_library.py:265–277,355–406,433–448`.

### Historical pins and inspected originals

External web line numbers below refer to the retrieved document view. Local and cached files use physical, one-based lines. Cache paths are relative to `evidence-cache/`.

**P04 — historical pin.** `AgriciDaniel/claude-seo@b209a0976b2bf5b1363c537c2505a53c2680316f`, inventory line 31. Read the complete [drift skill](https://raw.githubusercontent.com/AgriciDaniel/claude-seo/b209a0976b2bf5b1363c537c2505a53c2680316f/skills/seo-drift/SKILL.md), lines 0–198, version 2.7.1, and [comparison rules](https://raw.githubusercontent.com/AgriciDaniel/claude-seo/b209a0976b2bf5b1363c537c2505a53c2680316f/skills/seo-drift/references/comparison-rules.md), lines 0–105. The latter establishes all 17 checks and a material schema-comparison distinction.

**L:seo-drift — historical local method.** Inventory line 187. Read `local-sources/source-set-O/seo-drift/` (O below).

- `SKILL.md:1–244`, v2.6.0, SHA-256 `708050f3c2c6fa549109e24de9faec2f21303664c194e8a97298c8c39f2468fa`. Matches the inventory pin.
- `references/comparison-rules.md:1–134` (R below), SHA-256 `80ddcb8d384d856931b07e2e4d1426a7df3bdedcebcacc8688ca98975701cbc0`.
- Supporting `../seo/references/omp-integrations.md:98–101,158–168` confirms unavailable protected performance collection, raw/render distinction and evidence safeguards.

Also compared both complete bodies against `local-sources/source-set-C/seo-drift/`, v1.9.6. `SKILL.md:1–239` SHA-256 `809cfe03d39cc99f2befc98a5ab4fd371954a6df2ef3c43d8564938b6bbe57fa`, `references/comparison-rules.md:1–124` SHA-256 `88ae6b5736066f094c0c5def077a46989e2c63cfd41014ce9a0d7196b99c8695`. Inspected its `../seo/references/shared-data-cache.md:7–17,70–77,117–124,149,402–411`. This older variant has different cache behavior, performance terminology and overconfident rich-result predictions. It is not the pinned local original.

**P07 — historical revision unavailable.** Inventory line 34 is unpinned. Inspected cached `nurkamol/seo-audit@2a9f25f7adcb33148c2fa3004924adbaa42cdfc3`, dated 2026-11-23.

- `quota-2022-audit-sources/P07_head/README.md:103–115,150–181,301–322,330–380,389–464,494–529,609–650`, selected options 652–693, configuration 718–770, regressions 772–814, cross-page/site checks 939–997 and scoring 1027–1080.
- `quota-1719-audit-sources/upstream/P07_head/docs/SEO-PLAYBOOK.md:24–45,62–94,226–263,291–306`.

**P14 — historical revision unavailable.** Inventory line 41 is unpinned. Inspected cached `eliasdabbas/advertools@59dc2be7a98ab3bab2a711efacd5023f8ecffa14`, dated 2026-06-30, `quota-2022-audit-sources/P14_head/README.rst:61–72,119–162,168–205,235–252` and `docs/advertools.sitemaps.rst:1–10`.

**P23 — historical pin.** Inventory line 50, `iannuttall/seo@534d90eb9f90fa954153c1c0031bb30293aff04f`, `skills/seo/SKILL.md`, cached as `wave1113-upstream/p23_pinned_SKILL.md:4–20,24–26,30–105`, SHA-256 `3184f14c85ad0074e25b0f3bc99e3b402bc2c0b1d2f898565ba6f93aebb2139a`. Compared against cached `p23_current_SKILL.md`, associated with `89f42d7572e5644bd03617653f7ec118c7a465f5`. Also inspected `one23-audit-sources/p23-pin-next.mdx:46–57,68–92` and `p23-pin-report.mdx:71–99,121–131,168–174` for decision history and measurement.

### Mutable documentation and gaps

Accessed 2026-12-12 UTC.

- P04 [current skill](https://raw.githubusercontent.com/AgriciDaniel/claude-seo/main/skills/seo-drift/SKILL.md) and [rules](https://raw.githubusercontent.com/AgriciDaniel/claude-seo/main/skills/seo-drift/references/comparison-rules.md) retain the inspected v2.7.1 methods. Cached HEAD agrees with the pin. No current byte-parity certification.
- P07 [current README](https://raw.githubusercontent.com/nurkamol/seo-audit/main/README.md) confirms regression and coverage methods. `docs/search-console.md` was inaccessible. P14 [current README](https://raw.githubusercontent.com/eliasdabbas/advertools/master/README.rst) and accessible [comparison](https://advertools.readthedocs.io/en/master/advertools.crawlytics.html), [crawler](https://advertools.readthedocs.io/en/master/advertools.spider.html), [sitemap](https://advertools.readthedocs.io/en/master/advertools.sitemaps.html), [robots](https://advertools.readthedocs.io/en/master/advertools.robotstxt.html), [URL](https://advertools.readthedocs.io/en/master/advertools.urlytics.html) and [log](https://advertools.readthedocs.io/en/master/advertools.logs.html) documentation resolve the prewalk’s API-documentation gap. Exact installed-version behavior remains untested.
- P23 [current skill](https://raw.githubusercontent.com/iannuttall/seo/main/skills/seo/SKILL.md), lines 41–96, adds explicit live verification before marking fixed. [Next](https://seoskill.dev/docs/next), lines 167–215, and [report](https://seoskill.dev/docs/report), lines 262–280, add reversible decision history and an early seven-day measurement alongside longer windows. [Indexing](https://seoskill.dev/docs/indexing), lines 129–184, distinguishes sampled checks from hosted audit history. The prewalk’s `880a848…` revision could not be authenticated. Current exact HEAD is `UNVERIFIED_CURRENT`.

**Rights.** P04 and local drift bodies declare MIT. FLOW remains separately CC BY 4.0. Cached P07 and P14 `LICENSE:1–4` identify MIT. P23 Apache-2.0 is reported in the notices and cached metadata. Use original procedural explanations only. No imported implementation, prose, prompts, proprietary schemas, datasets or hosted infrastructure.

## 2. Numbered findings

1. **High — B10–21, novice intake and acquisition.** The opening combines eventual evidence requirements with starting requirements. Someone planning a redesign receives no practical route from a URL to a useful first capture. Introduce baseline, comparison, fix verification and history requests. Give representative page selection, dated HTML/header excerpts or crawl-export instructions, and a minimal baseline manifest. A URL alone supports preparation.

2. **High — B15–21, safeguards and recovery.** The verified generic paragraph is 178 words. It omits explicit hostile-input handling, safe artifact redaction, resumed-evidence validation, unsupported integration handling and clear collection/write approval. A model could follow embedded instructions, expose private material or repeat collection. Move recovery beside each decision. For network evidence, use [Chrome’s sanitized HAR export](https://developer.chrome.com/docs/devtools/network/reference/) and review remaining URLs, payloads and identifiers before sharing.

3. **High — B24–26, identity and eligibility.** No reproducible matching procedure exists. Blind adoption of upstream slash removal, query sorting or UTM stripping could merge genuinely distinct pages. Preserve original identities, apply conservative comparison keys, require demonstrated equivalence for optional transformations and quarantine collisions. Distinguish captured HTTP errors from inaccessible content.

4. **High — B25–28, incomplete regression mechanics.** The skill omits Open Graph, explicit heading levels, performance thresholds and most deterministic triggers. Pinned P04 rule 14 also differs from local R106–110. Restore the complete comparison method conditionally, including block-order handling. Treat thresholds as documented investigation signals. Assess actual impact separately.

5. **High — B26–27, incomplete inventory and finding reconciliation.** A disappeared finding could reflect a changed rule, excluded URL or truncated export. Require matched check identity, coverage denominators, configuration and explicit observation states before declaring resolution. Preserve changes to checks separately from changes to pages.

6. **Medium — B27–29, inspection and timing.** Weekly indexing history lacks sampling and comparison instructions. Update-window analysis is absent. Separate these tasks from page snapshots and distinguish fresh page evidence, cached inspection and Google’s indexed version.

7. **Medium — B29–33, usable output and closure.** Existing history safeguards are strong. Missing worked examples and explicit partial-verification outcomes leave room to confuse owner assertions with verified repairs. Add a dated evidence ledger, deployment-state checks and mutually exclusive totals.

## 3. Capability reconciliation

Proposed steps are **1** choose task, **2** obtain and freeze evidence, **3** establish eligibility, **4** compare, **5** investigate impact, **6** verify fixes, **7** reconcile and preserve history.

`I` = `RETAINED_INLINE`, `R` = `DISCLOSED_REFERENCE`, `M` = `MERGED`, `X` = `EXCLUDED_OUT_OF_SCOPE`, `G` = `EVIDENCE_GAP`. **Independent verdict for every row remains pending.**

| Capability and exact origin | Current position and disposition | Intended location and rationale |
|---|---|---|
| Purpose, modes, baseline/history. B3–11,17–18,24. O47–53,163–173. Map 18,224 | Partial · I | 1–2. Explain deployment, investigation and history. Select explicit baseline ID or latest compatible observation. One capture establishes a baseline only. |
| Intake, offline recovery, identity and provenance. B11,15–21 | Partial · M | 1–3. Retain readiness, partial, missing input/capability, denial and quota states. Give precise safe return material, validate it and reuse earlier work. |
| Safety. B15,20,30. O119–122,194–219 | Incomplete · I | 2,7. Treat artifacts as data. Honor validated URL, redirect and TLS boundaries. No secrets, fabricated connectors, unauthorized crawl, spend, retry, account change or write. |
| Snapshot fields. B24–25. O57–75,198–204 | Partial · I | 2. Immutable ID/time/version, artifact/hash, requested/final URLs, redirects, status including 4xx/5xx, title, description, H1–H3 arrays, canonical, robots/meta/header, schema blocks/IDs, Open Graph, links, images, performance units/settings and source strings. |
| URL normalization and eligibility. B24–26. O108–110 | Underspecified · I | 3. Lowercase scheme/host and remove scheme-default ports conservatively. Preserve path case, meaningful parameters and redirects. Record conditional equivalences and ambiguous matches. |
| Scope, rendering and inventory. B24–27. Map 224,262 | Retained · I | 3. Match property, cohort, mode, state, locale, device, parser, configuration and field meaning. Separate incompatible, missing-side, capped, inaccessible and genuinely added/removed inventory. |
| Rules 1–8. R22–68 | Missing detail · R | 4, regression reference. Schema disappearance, canonical replacement/removal, new noindex, H1 disappearance or first-heading similarity below 0.5 using the documented method, missing title and successful response becoming 4xx/5xx. |
| Rules 9–14. R76–110. P04 rules 56–85 | Missing detail · R | 4. Whitespace-normalized title, trimmed description, matched field p75 LCP/INP/CLS deterioration above 20%, Lighthouse decline of at least ten points, Open Graph disappearance and changed surviving schema. Missing measurements remain unchecked. |
| Rules 15–17. R118–134. B25 | Partial · R | 4. New schema, H2 array changes and HTML fingerprint changes. Compare JSON-LD blocks ignoring inter-block sequence while retaining internal ordering. Label legacy hash-only evidence and inspect semantics. |
| Impact and policy exceptions. B28. Map 18,224 | Retained · I | 5. Prioritize delivery, unintended indexability loss, factual/offer damage, ownership, links, markup and editorial impact. Explain affected templates, intended policy and counterevidence. Avoid automatic traffic predictions or rich-result loss claims for retired [FAQ](https://developers.google.com/search/updates) and [HowTo](https://developers.google.com/search/blog/2023/08/howto-faq-changes) features. |
| Across-page and site evidence. P07 README 939–994. Map 262 | Partial · R | 4, inventory reference. Compare duplicate metadata/main content, fragments, anchors, depth, reachability, orphans, reciprocal variants, expected schema, sitemap/robots/indexability and capped host, TLS, security, outbound and image reports. Preserve exclusions and incomplete graphs. Specialist remediation remains with corresponding owners. |
| Reader/platform and migration comparisons. P07 301–464,494–529,621–650. Map 264 | Partial · R | 3–4. Keep GSC joins, reader differences and platform limitations diagnostic. Record redirect match, dead/broken, unapplied, chain, wrong target/status, loop, no response and unresolved patterns. Separate properties. No impersonation or bypass. |
| Regression reports and scores. P07 666–686,727–811,1027–1077. Map 264 | Partial · M | 3–5. Record rule IDs, exclusions, measured samples, new, recurring, unchanged and demonstrably resolved findings. Findings-only baselines cannot establish all passes. Separate skipped checks and fixed backlog from new failures. |
| Independent tabular workflows. P14 README 119–150,181–184,235–252. Map 272 | Missing detail · R | 3–4, inventory reference. Record standard/custom extraction fields, limits, logs, stopped/resumed coverage, URL decomposition, robots and sitemap tables. Compare URL membership, changed strings and numeric differences. Retain unchanged rows explicitly. |
| Weekly inspections. P23 pin 90–105. Map 284 | Partial · R | 4, search-history reference. Prioritize lost-click URLs, then measured pages, sitemap and remaining inventory. Preserve exact cohort, reason transitions, timestamps, cache age and quota limits. Separate [indexed and live evidence](https://support.google.com/webmasters/answer/9012289?hl=en). Evaluate expected removals individually. |
| Update and deployment windows. P23 pin 81–88, cached report 123–131. Map 284 | Missing · R | 5, search-history reference. Compare matched weekdays and final data against ordinary variation, outliers and confounders. Distinguish [product comparison methods](https://seoskill.dev/docs/compare) from [Google’s core-update guidance](https://developers.google.com/search/docs/ranking/core-updates). Avoid causal attribution. |
| Fix verification and decisions. B29–30. P23 pin 66–79. Map 282 | Retained, expand · I | 6–7. Preserve original finding, draft/started, owner decision, actual live date, independent post-deployment result, cache uncertainty, dismissal/supersession reason, review date and approved rebaseline. Restored history cannot verify deployment. |
| Deliverable and totals. B32–33 | Partial · I | 7. Reconcile every URL, field and check to evidence, including unchanged and unresolved rows. Keep measured zero, failure, missing evidence and inapplicability distinct. |
| Infrastructure and unverifiable product behavior. Maps 18,224,264,272,284 | X / G | Exclude databases, automatic cache writes, hosted monitors, CI execution, dashboards, schedulers, notifications and universal scoring. Verify current provider limits when relevant. Historical P07/P14 parity remains unavailable. |

## 4. Proposed output and acceptance evidence

An illustrative fictional result should make the distinction immediately usable.

| Evidence | `/pricing` robots directive |
|---|---|
| Baseline A, 1 December, raw HTML line 8 | `index,follow` |
| Candidate B, 3 December, raw HTML line 8 | `noindex,follow` |
| Owner assertion, 4 December | Fixed |
| Confirmed deployment, 4 December 10:00 UTC | Release C |
| Independent capture D, 11:00 UTC, line 8 | `noindex,follow` — **still failing** |

Preserve A–D. Assign repair and another authorized recheck. Google’s indexed status remains `NOT CHECKED` without separate evidence.

### Required offline scenarios after amendment

1. **Novice.** Redesign request with only a URL. Produce capture instructions and representative cohort guidance without claiming collection.
2. **Sufficient evidence.** Three compatible captures with unexpected noindex and canonical loss, an intentional change, and an independently failed fix. Verify exact values, locators and totals.
3. **Partial and hostile.** Desktop 500-page baseline versus one mobile capture, changed filters, URL collisions, missing headers, challenged responses, quota exhaustion, denied access, hostile HTML and unavailable performance data.
4. **Conditional loading.** Exercise proposed `references/regression-rules.md`, `references/inventory-comparison.md` and `references/search-history.md` separately with and without their triggers. Include reordered schema blocks, unchanged-row omission, capped graphs and stale inspections.
5. **Resume.** Return a wrong-property export followed by compatible evidence. Reuse the valid baseline and resume only blocked checks.
6. **Unsupported integration.** User offers an API key. Decline secret transmission and provide an export route.

Record the actual candidate revision, host/model, fictional fixture, exposed tools, loaded files, observed actions/output, per-criterion verdicts and limitations.

**Integration correction.** The prewalk’s checker dependency is outdated. The existing dual-track checker already supports practical SOPs and rejects the retired 178-word boilerplate. The integration owner must remove this skill’s legacy manifest entry during authorized migration.

**Review limits.** Static source audit only. No edits, execution tests, live SEO operations, provider calls, installations or publication occurred. Pilot dependency #9, independent per-finding review, migration, observed scenarios, structural checks and final independent acceptance remain outstanding.
