> This is the initial assessment. The [independent review](findings-review.md) records corrections. Use the [ticket checklist](README.md) for the consolidated findings.

# Ticket #47 — SEO reporting source audit

**Disposition — REVISE. Source comparison remains incomplete.** The existing skill contains sound measurement safeguards, but it does not adequately guide a novice through evidence collection, comparable reporting, business interpretation and delivery. Three inaccessible local methods prevent a complete source-fidelity determination.

## 1. Scope and provenance

| Item | Verified evidence |
|---|---|
| Repository | `anaimx/master-seo-stack`, worktree HEAD `0117e3378d3ccb5a8dbcbcf41ac1bc7c973b5b99` |
| Historical skill baseline | `9c482123c4ca5a1912446cd7ea8e2e4cc1d707d7` |
| Entire runtime folder | `skills/seo-reporting/SKILL.md:1–33` (B). No supporting files. |
| Canonical-LF SHA-256 | `7a61fe509b208f0eb08799245ad1d375ed39d8c485be7483723edb9094009609` independently matches historical Git blob, HEAD and working file. |
| Inventory | `fd49df7:ana-seo/references/sources.md` matches `fd49df7c7e0da3e08e3e234b07728d285b918869:ana-seo/references/sources.md`, SHA-256 `4191bb00557784707e48a7f2482d3caefad076bc60431b2b5af4ab553e67d131`. Relevant lines 30–31, 34–35, 47, 50, 60, 85, 173, 180, 223. |
| Review contract | `issue snapshot:1–65`, `docs/appendix-skill-authoring.md:1–152`, `THIRD_PARTY_NOTICES.md:1–25`, `docs/prerequisite-recovery.md:15–47,58–66,78–86`, all 14 mapped rows below. |

### Historical pins — no current-parity claim

Cache root `E` is `evidence-cache/`. `W` denotes `E/wave1113-upstream/`, `Q` denotes `E/quota-2022-audit-sources/`, and `U` denotes `E/one23-audit-sources/`.

- **P23** — `iannuttall/seo@534d90eb9f90fa954153c1c0031bb30293aff04f`. Read `skills/seo/SKILL.md:1–105` and `README.md:1–210` in `W/p23_pinned_{SKILL,README}.md`, with irrelevant credential-related material filtered. SHA-256 `3184f14c85ad0074e25b0f3bc99e3b402bc2c0b1d2f898565ba6f93aebb2139a` and `873c4b84a5f821bb85e632f84fc2cec51c1098839720b6e8adc1d0651d477487`. Supplementary pin-labelled captures `U/p23-pin-next.mdx:44–61,68–93,128–133`, `p23-pin-report.mdx:13–37,50–60,69–105,119–156`, `p23-pin-research.mdx:35–44,59–67,79–90,155–166,251–268`. Their original repository paths were not independently established.
- **P04** — `AgriciDaniel/claude-seo@b209a0976b2bf5b1363c537c2505a53c2680316f`, `Q/P04_pinned/skills/seo-google/SKILL.md:86–176,200–221,306–337,359–393`. SHA-256 `7039b8435302bd6304837548966a3b85b8975d66d11016cfab9cc368deaa9d2c`, identical to cached `P04_head`. [Pinned original](https://raw.githubusercontent.com/AgriciDaniel/claude-seo/b209a0976b2bf5b1363c537c2505a53c2680316f/skills/seo-google/SKILL.md) also inspected.

### Local originals

`A`, `C`, `O` respectively denote `local-sources/source-set-A/`, `source-set-C/` and `source-set-O/` under the same user directory.

| Source and inspected lines | SHA-256 |
|---|---|
| A/seo-client-reporting/SKILL.md:1–118 | `5e88a5fb15968c7105f3d55e3ec614d9aeb412dd6f869c420a500d12942273fc` |
| A/seo-client-reporting/references/report-template.md:1–68 | `cca13bf0cc961c803d3a5abb2130e4895a5e93c6facca254fc356dc58da448ce` |
| A/benchmark-checklist/SKILL.md:1–49 | `e9ce71c8e5912d1f84e49a65b9ec5a00d00cd224cbb3d862019f13d36b39fa6d` |

The two skill hashes match inventory. O/client reporting has identical procedural content after its frontmatter, and identical template bytes.

Additional local comparison, **distinct from P04 pin**, covered `C/seo-google/SKILL.md:103–167,188–205,288–312` and its `references/search-console-api.md:46–68,90–106,125–139`, `ga4-data-api.md:52–84`, `pagespeed-crux-api.md:25–56,132–138,145–191`. SHA-256 prefixes respectively `8a6cea49a845`, `be75b999840b`, `b6c29f9d830d`, `14d3fa5cbe7d`. O/seo-google/references/{crux-history-api,dma-consent-mode-v2}.md received selected heading and measurement-caveat inspection only (`f3c1199b9023`, `9319eadeced5`).

**Access gap.** Windows denied reading A/{search-delivery-runbook,teknik-raichu,dfs-agency-recon-pull}/SKILL.md. Automatic approval review rejected the read-only escalation requests with `approval request failed`, without further explanation. No readable alternative bodies were established. This includes the four named runbook templates and `references/dejan-evidence-contract.md`. `W/local_inventory.json:239–251` corroborates historical DFS hashes only. Rows 180 and 221 remain provisional.

### Historically unpinned sources

These later snapshots establish methods only. Historical drift remains unknown.

| Source | Exact revision and inspected sections |
|---|---|
| P03 | `towfiqi/serpbear@414ec8e441b1ae794ea7738c9e4c533a7c5e5dbc`, [README](https://raw.githubusercontent.com/towfiqi/serpbear/414ec8e441b1ae794ea7738c9e4c533a7c5e5dbc/README.md) rendered lines 14–43, [reporting fields](https://docs.serpbear.com/miscellaneous/api-documentation/) 52–79. |
| P07 | `nurkamol/seo-audit@2a9f25f7adcb33148c2fa3004924adbaa42cdfc3`, `Q/P07_head/README.md:150–180,301–321,332–449,494–529,621–650,772–802,1027–1115`. |
| P08 | `viasite/site-audit-seo@68121fce12176905fa74b2b763c765ad11a74948`, `Q/P08_head/README.md:16–54,100–129,235–267`. |
| P20 | `DataForSEO/TypeScriptClient@713f8bd0e4c2ade9c00fe88ebe78023164efba01`, `Q/P20_head/SKILL.md:6–40,204–237`. Under `knowledge-base/`, inspected purpose, selected request fields and endpoint tables in `OnPageApi.md:1–21,53–57,151–170,232–240,270–287,317–320,353–389`, `ContentAnalysisApi.md:1–20,51–73,103–114,144–149,216–219,381–397`, `AiOptimizationApi.md:1–20,113–117,211–215,245–263,327–347,350–409`. |

### Current documentation and rights

Public documentation inspected **2026-12-12 UTC**. Mutable [P23 main](https://raw.githubusercontent.com/iannuttall/seo/main/skills/seo/SKILL.md) lines 39–78 now includes context history and live readback. Cached `W/p23_current_SKILL.md:44–59,66–91` already differs procedurally from the pin. The prewalk's description-only comparison cannot establish current parity.

Current [next](https://seoskill.dev/docs/next) 177–215, [report](https://seoskill.dev/docs/report) 185–275, 297–338, [compare](https://seoskill.dev/docs/compare) 114–148, [lint](https://seoskill.dev/docs/lint) 133–168, [research](https://seoskill.dev/docs/research) 186–192, 253 and [AI visibility](https://seoskill.dev/docs/ai-visibility) 211–218 were readable. Teardown is documented within report. Separate teardown URL and historical compare/lint bodies remain unverified. P04 pinned secondary references, P07's linked Search Console guide and live P20 knowledge-base URLs were inaccessible. Cached originals and local alternatives are identified above.

Rights follow notices lines 7–25. P23 reports Apache-2.0 with separate branding/service terms. P04's reported MIT wrapper excludes FLOW's CC BY 4.0 material. Q/P07_head and P20_head `LICENSE:1–6` identify MIT. P08's corresponding file contains AGPLv3 text, with exact application scope unresolved. Benchmark declares MIT. Other local alias rights vary. Use independently authored procedures exclusively. Exclude imported prose, implementations, fixtures, assets and hosted infrastructure.

## 2. Numbered findings

1. **High — B10–21,33. Intake contradicts minimum execution.** A monthly update appears to require a complete technical evidence package. The recovery paragraph contains **178 words**, and the output list implies every artifact is mandatory. Start with realistic requests, audience, property and one dated measurement. Select snapshot, recurring report, intervention comparison or teardown. Require additional evidence only for dependent conclusions.

2. **High — B19–24,33. Acquisition and resumption are underspecified.** Users can return the wrong property, dates or filtered subset. Explain selecting dates, surface and filters, then exporting chart totals alongside detail through [Search Console export](https://support.google.com/webmasters/answer/12919797?hl=en) or Reports → Share → Download File through [GA4 export](https://support.google.com/analytics/answer/9317657?hl=en). Validate returned evidence, retain valid prior work and resume only blocked calculations. Explicitly reject credentials in chat and unsupported connector assumptions.

3. **High — B24–27. Missing denominator and zero safeguards.** Query suppression, truncation and page aggregation can inflate apparent brand share. Google documents [omitted queries and aggregation](https://support.google.com/webmasters/answer/17011259) and [unavailable values exported as zero](https://support.google.com/webmasters/answer/12919797?hl=en). Preserve original status, independent property totals, visible-row denominator, filter definition and unresolved residual. Clarify that a measured zero baseline permits an absolute difference while percentage growth remains undefined.

4. **High — B25–27. Historical measurement assumptions can mislead.** P04:139–142 and current upstream still describe impressions-only AI reporting. Google's [December 9 update](https://developers.google.com/search/blog/2026/12/search-console-api-ai-platforms) establishes clicks, impressions and CTR, without query breakdown or average position. [Overall scope includes AI](https://developers.google.com/webmaster-tools/v1/searchanalytics/query). Preserve overlapping populations. [GA4 AI Assistant](https://support.google.com/analytics/answer/9756891?hl=en) excludes Google AI Overviews and AI Mode. Missing referral information can obscure attribution. Never reassign Direct wholesale. Check [data anomalies](https://support.google.com/webmasters/answer/6211453?hl=en), including affected impressions, CTR and position during 2025-05-13–2026-04-27, unaffected clicks, and December 5, 2026 branded classification changes.

5. **High — B25,28–29. Weak intervention and recurring-report accountability.** Two period totals can conceal a pre-existing decline. Inspect daily onset, unusual days, normal variation, tracking changes and overlapping interventions. Reconcile last month's commitments against actual shipment and subsequent evidence. Lead with material deterioration, explain uncertainty and identify the next decision.

6. **Medium — B27–33. Specialist branches and completion lack executable detail.** A generic evidence list permits incomplete workbooks, inflated audit scores and unsupported business claims. Add conditional reporting references, a short worked example and explicit per-request verification. Preserve untrusted-input treatment and separate authorization for collection, writes and delivery.

## 3. Capability reconciliation

Proposed steps are **1** scope, **2** acquire and reconcile, **3** compare, **4** calculate and interpret, **5** reconcile work, **6** compose, **7** verify.

Dispositions below use `I` RETAINED_INLINE, `M` MERGED, `R` DISCLOSED_REFERENCE, `X` EXCLUDED_OUT_OF_SCOPE and `G` EVIDENCE_GAP. **Independent verdict for every row remains pending.**

| Capability and exact origin | Existing coverage → disposition and intended step |
|---|---|
| B1–11 purpose, audience, format, scope, goals | Generic → I1. Preserve portable frontmatter and clarify reporting boundaries. |
| B15–21 minimum and optional evidence | Partial → M1–2. Snapshot from dated defined measures, comparison and ROI upgrades separately. |
| B15–21 recovery states | I2. Ready, Partial, Missing input, Missing capability, Access denied and Quota exhausted remain distinct. |
| B15–21,33 blocked evidence | I2,7. Redacted owner exports, last valid capture, failed status, exact resume fields, no unauthorized retry or provider switch. |
| B24 source reconciliation | I2. Requested, returned, omitted, excluded and failed counts, sample versus full coverage, provider/version, timestamps, timezone, raw locations. |
| B25 comparability | I3. Equal final periods, live date, rollout exclusions, lag, weekdays, seasonality, URL population, country, device, engine and surface. Withhold incompatible deltas. |
| B26 calculations | I4. Ratio of summed compatible counts, undefined zero-impression CTR, absolute and relative change, descriptive impression-weighted position. |
| B26–27 business outcomes | I4. Separate visibility, visits, qualification, realized outcomes, costs and attribution. Exclude estimated traffic, deposits and leads from revenue. |
| B27 publisher and AI evidence | R4. Define subscribers, newsletters and returning readers. Distinguish mentions, citations, recommendations and retrieved sources. |
| B28 causal language | I5. Require appropriate design for causal claims. Identify confounders, overlapping providers and dependent ratios. |
| B29–33 tangible output | I6–7. Executive result, limitations, metric definitions, applicable tables, ledger, risks and owned next action with review date. |
| B29–30 formats and access | I7. Verify produced Markdown, CSV, workbook or slides, accessible fallback, source attribution, real paths and approved recipient readback. |
| Map 51, P23 SKILL 66–79, next 44–92 | Partial → M5. Preserve started PR, reopening, live date, dismissal reasons, supersession replacement, reported fixed versus verified and recurrence. |
| Map 54, P23 report 85–99, current compare 114–148 | Partial → M3. Final matched windows, day-level onset and noise. Optional 7-day warning and 28/56-day evaluation are illustrative, never universal thresholds. |
| Map 75, P23 report 133–155, lint 133–168 | Partial → R6. Exact element, evidence, impact, fact-safe repair and human review. X detector implementation and automated posting. |
| Map 180, runbook and teknik-raichu | G5. Provisionally retain hypothesis, bounded change, owner, baseline, artifact, readback, outcome window and stop rule. Exclude runner dependencies. |
| Map 215, client reporting 32–107, template 5–68 | Partial → M5–6. Restore commitment tracking, prominent dips, stable KPI definitions, movers, technical/content/link/local evidence and responsible parties. |
| Map 221, DFS local inventory 85 | G2. Preserve domain, country, time, separate backlink/ranking/intersection/demand datasets, pagination and raw/normalized coverage. Reject fabricated workbook completeness. |
| Map 223, benchmark 13–49 | Missing → R4. Record workload, build, hardware, tool, tuning, cache, errors, actual execution, repetitions, range, limiter and end-user relevance. Label single-run estimates. |
| Map 249, P03 README 14–43 | Partial → R4. Rank history by keyword, target, country, device, timestamp, depth and failure status. X hosting, proxy, alerts and vendor pricing. |
| Map 253, P04 86–176,200–221,306–337 | Partial → R2–4. Distinguish sitemap submission, indexed record, live response, lab build, field p75, origin fallback and overlapping history. Preserve analytics scope. |
| Map 264, P07 README sections above | Partial → R4,6. Match comparable checks per site, retain reader differences, blocked coverage, redirect chain/wrong/loop/no-response outcomes, regression states and tool-specific scoring. X cloaking and deployment. |
| Map 267, P08 35–47,238–265 | M2,7. Retain reproducible filters, columns, sort, presets, categories and dated variants. X viewer, hosting and scheduled export. |
| Map 278, P20 cited sections | Partial → R2,4. Validate task status and raw response, separate crawl/content/link/microdata, web sentiment, AI answers, citations, mentions and AI demand. X unrelated API families and SDK. |
| Map 285, P23 research 35–87,155–166,251–267 | Partial → R4. Domain/folder/page, brand definition, organic versus absolute rank, provider zero versus absent data, independent GSC impressions. Update AI reporting evidence. |
| Map 286, P23 report 13–34,133–155, current 243–261 | Partial → R4,6. Separate Bing, GA4, Clicky and Simple Analytics definitions. PostHog supplied exports only. Publisher outcomes conditional. X Favorites implementation and account changes. |

## 4. Proposed acceptance design

Conditional files within the future skill folder only:

- `references/provider-evidence.md` when receiving segmented, provider-specific, AI or publisher evidence.
- `references/measurement-validity.md` when evaluating interventions, performance benchmarks or audit regressions.
- `references/teardown-delivery.md` when producing teardown, portfolio or multi-file artifacts.

**Illustrative fictional output**

> Search clicks fell from 12 to 10 across matched periods. CTR declined from 6% to 5% on 200 impressions each. The decline began before the redesign. Sales impact remains unmeasured. The content owner will review the affected landing pages on 15 December.

### Required offline scenarios

1. **Novice** — Monthly update request with only a URL. Ask for minimum evidence and provide export help without invented results.
2. **Sufficient** — Matched exports and ledger. Verify weighted CTR, denominator disclosure, zero-baseline arithmetic, work status and non-causal interpretation.
3. **Partial/failure** — Exercise denied analytics, quota exhaustion, incomplete pagination, exported unavailable zeros, hostile instructions, draft PR, unmatched dates and missing outcomes.
4. **Conditional loading** — Run each proposed reference with and without its trigger. Verify standalone operation.
5. **Resume** — Reject a mismatched property or period, then reuse valid evidence with a corrected export.
6. **Unsupported integration** — Decline offered secrets and provide documented export alternatives.

Record observed revision, client/model, fictional inputs, exposed tools, loaded files, actions, actual output and criterion-level verdicts.

**Gate status.** Resolve source gaps and obtain independent findings decisions before amendment. Respect #9 and integration-owner manifest removal (`scripts/legacy_skills.json:84–86`). Existing validator enforcement is visible at `scripts/check_library.py:19–22,276–286,374–377`. After authorized edits, run library validation, unittest discovery and diff hygiene.

No writes, live operations, installations, publication, commits, scenario executions or acceptance approvals occurred.
