> This is the initial assessment. The [independent review](findings-review.md) records corrections. Use the [ticket checklist](README.md) for the consolidated findings.

# #52 — Technical SEO source audit

**Recommendation: REVISE before amendment.** The baseline preserves valuable evidence safeguards, but its diagnostic instructions are too compressed to reliably guide a novice from a specific complaint to a verified repair. The most consequential gaps concern crawl authorization, directive interpretation, rendering, migration classification and release evidence.

## 1. Audit scope and provenance

Repository `anaimx/master-seo-stack`, verified worktree HEAD `0117e3378d3ccb5a8dbcbcf41ac1bc7c973b5b99`. The skill folder is unchanged from ticket baseline `9c482123c4ca5a1912446cd7ea8e2e4cc1d707d7`.

Canonical-LF SHA-256 values independently verified:

| File under `skills/technical-seo/` | Lines | SHA-256 |
|---|---:|---|
| `SKILL.md` (S) | 1–38 | `527cc49a35beb9911a517df1d66cfc57f3fa00cb7ce222b3cd7033055f149155` |
| `references/migration-verification.md` (M) | 1–11 | `57071f6507a58a7872686c7d178d818cec02a29adf328f4e83fade9d3929ac26` |
| `references/search-risk-defense.md` (R) | 1–11 | `28997409e64bef4e3062f4b24396aefe52074e0b70d5ad4ff7fde7b5b21ed8a5` |

Reviewed the supplied ticket, authoring appendix, complete skill, all 19 relevant feature-map rows and `THIRD_PARTY_NOTICES.md:1–25`. Verified `fd49df7:ana-seo/references/sources.md` against `fd49df7c7e0da3e08e3e234b07728d285b918869:ana-seo/references/sources.md` after whitespace trimming.

### Historical pins and current documentation

Public documentation inspected **2026-12-12 UTC**. Raw-file line numbers below are one-based. Historical pins establish source lineage only.

| Source | Actual inspection and differences |
|---|---|
| **P01** [SEOmator](https://github.com/seo-skills/seo-audit-skill/tree/f43ba12d65898cea8f043ec2d87fc413c4ca9e0c) | Pin `f43ba12d65898cea8f043ec2d87fc413c4ca9e0c`. `SKILL.md:8,190–202,245`, `docs/configuration.md:168–206`, `docs/quickstart.md:109–132,172–186`. Skill declares **8.0.1**, inventory reports 8.0.0. Current `main` declares **8.1.0**. Compared corresponding [current configuration](https://github.com/seo-skills/seo-audit-skill/blob/main/docs/configuration.md) and [quickstart](https://github.com/seo-skills/seo-audit-skill/blob/main/docs/quickstart.md). Relevant gate semantics remain. File identity has changed. |
| **P04** [Claude SEO](https://github.com/AgriciDaniel/claude-seo/tree/b209a0976b2bf5b1363c537c2505a53c2680316f) | Pin `b209a0976b2bf5b1363c537c2505a53c2680316f`. `skills/seo-technical/SKILL.md:1–304`, `references/stack-cve-exposure.md:1–15,30–33,67–86` beneath that skill, `SECURITY.md:75–90`, sibling `seo-page` and `seo-audit` SKILL openings 1–15. Technical skill 2.7.1 and exposure reference match current `main` bytes, SHA prefixes `ac4f78d8a6ca`, `a6aa63975ac4`. |
| **P13** [SiteOne README](https://github.com/janreges/siteone-crawler/blob/f3d967b190a77ff5f816b7ddab74c1a778d9dbaf/README.md) | **Historical pin unavailable.** Later snapshot `f3d967b190a77ff5f816b7ddab74c1a778d9dbaf` matches current `main`, SHA prefix `99452fcaa993`. Inspected crawler/analyzer/reporter sections 101–165, URL-list example 434–440, settings 520–583, rendering 888–931, quality/CI 1316–1351. |
| **P23** [Ian Nuttall SEO](https://github.com/iannuttall/seo/tree/534d90eb9f90fa954153c1c0031bb30293aff04f) | Pin `534d90eb9f90fa954153c1c0031bb30293aff04f`, `skills/seo/SKILL.md:1–105`, particularly 42–105, and README 111–135. Compared `880a8481` and current `main` (`07afed774169`, 108 lines), which adds explicit live-change verification and context history. Pinned `docs/cli.mdx` returned 404. The [hosted CLI migration section](https://seoskill.dev/docs/cli) documents six outcomes and up to 1,000 CSV rows. Historical hosted-document parity remains unverified. |

P23's pinned body also matches `evidence-cache/wave1113-upstream/p23_pinned_SKILL.md` (`3184f14c85ad`). The cached “current” body differs from today's documentation.

**Rights.** Inspected each repository's pinned or identified snapshot `LICENSE:1–4`. P01, P04 wrapper and P13 declare MIT, P23 Apache-2.0. FLOW remains separately attributed CC BY 4.0. Local undeclared licenses, hosted data and third-party services confer no redistribution rights. Retain original procedural synthesis only. Exclude copied prose, helpers, schemas, prompts, fixtures and infrastructure.

### Local originals

All **27 distinct mapped local skills** have matching historical inventory hashes. The prewalk's count of 23 is incorrect. For compactness, the reconciliation uses the following local source register. Each locator means `<root>/<name>/SKILL.md`, followed by inspected relevant lines and a unique SHA-256 prefix. Full hashes are recorded in the verified historical inventory.

- **A** = `local-sources/source-set-A`
- **O** = `local-sources/source-set-O`

| ID | Local body and inspected lines | SHA-256 prefix |
|---|---|---|
| L1 | A/evidence-led-technical-seo-audit 19–77,117–132 | `c5c936897d06` |
| L2 | A/enterprise-client-evidence-onboarding 12–45,61–141,167–177 | `f87c91e70c72` |
| L3 | O/seo-technical 19–62,120–243,276–300,344–389 | `524888be4a38` |
| L4 | A/local-web-quality-audit 23–53 | `44aa7db4d044` |
| L5 | O/seocore 18–22,55–78,89–152 | `0ba5364fe6a3` |
| L6 | O/seocore-benchmark 14–46,71–104 | `5f0f5a30e056` |
| L7 | O/screaming-frog-mcp 10–18,43–81,99–150 | `2b6e7b7c6673` |
| L8 | O/seo-programmatic 23–52,71–106,122–156 | `2198cd1184dd` |
| L9 | O/seo-sitemap 29–118,152–169,218–251 | `e5b85a421086` |
| L10 | A/seo-migration-manager 15–127 | `7a57b5e268d3` |
| L11 | A/client-site-rebuild-cutover 27–79,94–100,123–164 | `8298365b31bd` |
| L12 | A/blocked-page-recovery 20–34,116–146,209–232 | `8a6cf2c1b0af` |
| L13 | A/bot-challenge-escalation 46–55,94–104,199–218 | `6f8709dae191` |
| L14 | A/cf-pages-egress-bypass 119–140 | `0ad308bcd19b` |
| L15 | A/ad-platform-cloaking-analysis 17–34 | `9d2cc00ceec8` |
| L16 | A/cloak-delivery 46–75 | `becdbe59b815` |
| L17 | A/ctr-manipulation 57–80,97–106 | `b21c6c26e85e` |
| L18 | A/fake-social-proof 15–31,66,124–149 | `8616fbc11df7` |
| L19 | A/reputation-attack-defense 15–26,57–78,112–142 | `e343eecd9ad6` |
| L20 | A/reputation-laundering 25–30,119–149 | `d62335e9d933` |
| L21 | O/seo-drift 23–82,114–165,194–204 | `708050f3c2c6` |
| L22 | A/verified-link-publishing 27–70,91–102 | `b209c1f4d9c8` |
| L23 | A/claim-status-verification 35–72 | `b3609bd496a4` |
| L24 | A/mass-content-variation 32–40,70–95 | `0f83516a5fe5` |
| L25 | O/seo-plan 24–68,104–123 | `a04ad08bd568` |
| L26 | O/seo-content-brief 36–76,154–175,185–228 | `24e4cdbea14f` |
| L27 | O/seo-cluster 27–31,62–148,303–307 | `26198d01da38` |

Additional references inspected relative to those roots:

- L1 `templates/audit-packet-schema.yaml:1–129` (`4cf5528a7160`) and `templates/official-capture-register.md:1–16` (`8f9e531c8da2`).
- L3 `references/stack-cve-exposure.md:8–17,35–37,62–107` (`5aa867e51a75`), O/seo `references/cwv-thresholds.md:12–14,50–62` and `references/omp-integrations.md:158–164`.
- L10 `scripts/redirect_map.py:1–110` (`eda6bd6aaaf0`).
- O/ctr-manipulation `scripts/ctr_anomaly_detect.py:27–109` (`45cd636752ed`).
- L21 `references/comparison-rules.md:1–134` (`80ddcb8d384d`).
- L27 `references/serp-overlap-methodology.md:10–23,65–108` and `references/hub-spoke-architecture.md:9–11,99,179–180`.

The `source-set-C` technical, programmatic, sitemap, drift, plan and cluster variants inspected identify themselves as 1.9.6 and differ from the pinned O versions. Risk-source inspection was targeted to relevant workflows, evidence and exclusion boundaries. No operational recipes were executed.

## 2. Findings requiring independent review

1. **High — S:8–20,24–30. Intake and routing.** The skill requires a dated artifact before naming a useful starting result. A novice may stall or receive irrelevant diagnostics. Introduce example requests, accept URL plus complaint for triage, establish intended behavior and route by symptom. Reserve specialist work for matching evidence.

2. **High — S:10–20,25–27. Authorization and recovery.** Explicit untrusted-input handling, credential redaction and resumed-evidence validation are missing. SiteOne README:525 documents that directly listed URLs can span domains and escape ordinary filters. Require independent scope checks for seeds, redirects and resources. Private host approval must specify permitted host, port and operation. Preserve metadata-address protections. Validate returning evidence and reuse prior work.

3. **High — S:24–25,27. Indexability decisions.** The matrix lists signals without explaining conflicts. Robots restrictions can prevent discovery of page directives. Distinguish unavailable robots, ordinary 4xx, 429/5xx and network errors using [Google's robots specification](https://developers.google.com/crawling/docs/robots-txt/robots-txt-spec) and [directive documentation](https://developers.google.com/search/docs/crawling-indexing/robots-meta-tag). Obtain the selected canonical from indexed [URL Inspection](https://support.google.com/webmasters/answer/9012289?hl=en) evidence. A live test cannot establish selection.

4. **High — S:27. Rendering interpretation.** Restore initial `noindex` risk, conflicting canonicals, missing critical content and resource failures. Correct P04:191 and the prewalk. Google says non-200 rendering **may be skipped**. Avoid predicting which conflicting canonical wins. [JavaScript guidance](https://developers.google.com/search/docs/crawling-indexing/javascript/javascript-seo-basics) supports consistent declarations. [Googlebot limits](https://developers.google.com/search/docs/crawling-indexing/googlebot) are 2 MB per supported non-PDF resource and 64 MB per PDF, uncompressed. [Duplicate-cluster reevaluation](https://developers.google.com/search/docs/crawling-indexing/canonicalization-troubleshooting) may take two weeks after content corrections. Avoid universal timelines. [Dynamic rendering](https://developers.google.com/search/docs/crawling-indexing/javascript/dynamic-rendering) is a discouraged workaround.

5. **High — M:3–11. Migration classification and readiness.** Unchanged URLs, approved removals, invalid destinations and exhausted hop limits lack explicit disposition. Correct mappings can end in an empty 200. Separate intended action, observed route, terminal quality and readiness. Preserve one classification per reconciled row with additional failure flags. The L10 helper strips query/fragment information and uses token-set similarity despite its description. Its suggestions cannot establish approval or complete coverage.

6. **High — M:8–9. Migration policy corrections.** Preserve permanent 301/308 and temporary 302/307 distinctions, including method preservation under [RFC 9110](https://www.rfc-editor.org/rfc/rfc9110.html). Avoid promising faster removal with 410. Google treats ordinary [404 and 410 responses similarly](https://developers.google.com/crawling/docs/troubleshooting/http-status-codes). [Site-move guidance](https://developers.google.com/search/docs/crawling-indexing/site-move-with-url-changes) permits old-sitemap removal after new submission and also describes paired monitoring. Make retention conditional.

7. **Medium — S:26,28–30. Coverage and gates.** Missing import instructions obscure discovery limits, configuration asymmetry and required-rule failures. Add bounded export reconciliation, explicit sampled denominators and tool-specific gate interpretation. Restore generated-page sampling and pagination mechanics.

8. **Medium — S:30–38. Deliverable and completion.** The inline field list lacks a usable example, priority rationale and exhaustive reconciliation. Require owner, evidence, confidence, alternatives, reversible repair, acceptance test and unresolved evidence per requested item.

Formatting preferences alone do not warrant amendment. Both existing references have valid internal links and useful conditional boundaries.

## 3. Capability reconciliation

Proposed steps are **1** scope and evidence, **2** access, **3** discovery/indexability, **4** rendering and transport, **5** specialist cases, **6** comparisons, **7** repair and completion.

Disposition abbreviations represent `RETAINED_INLINE` (I), `MERGED` (M), `DISCLOSED_REFERENCE` (D), `EXCLUDED_OUT_OF_SCOPE` (X) and `EVIDENCE_GAP` (G). **Independent verdict remains pending for every row.**

| Map / baseline locator | Origin and capability | Disposition and intended location |
|---|---|---|
| 17, S:1–10 | P04 task boundaries | I1. Explain complaint diagnosis and distinguish page review, whole-site audit and deployment. |
| S:12–20 | Prerequisite states and minimum evidence | M1–2. Preserve Ready, Partial, Missing input, Missing capability, Access denied and Quota exhausted. Add resume validation, safe uploads and unsupported-connector guidance. |
| 38, S:26 | P13 referenced resources | I4. Preserve referring URL, asset type, status, visited and omitted states. |
| 74, M:5–7 | P23 migration CSV | D5/M. Preserve intended destination, old-only rows, individual outcomes and incomplete batches. G historical CLI documentation. |
| 86, S:30 | P01 release rules | M7. Required failed or entirely unmeasured configured gates and inadequate coverage block release. Distinguish CLI gate 1, execution/configuration 2, cancellation 130. MCP has no process exit. |
| 93, S:24–25,29 | L1–2 evidence model | I1–3,7. Separate observation, inference and repair. Preserve browser/direct evidence, first-party inspection, Crawl Stats, Sitemaps and scoped edge fields. Hidden infrastructure remains unknown. |
| 94, S:24 | P04, L3 controls | M3. Keep status, robots, headers, internal links, sitemap, canonical declarations and selection separate. Restore [crawlable pagination](https://developers.google.com/search/docs/specialty/ecommerce/pagination-and-incremental-page-loading), distinct page URLs, locale and duplicate checks. |
| 95, S:10,26–27 | P04, L3 transport/mobile/security | M4. Preserve TLS, mixed content, headers, suspicious navigation, mobile metadata/content/link/schema parity, field versus lab and accessibility limits. Passive markers require build, backport and current advisory confirmation. G actual exposure. X probing and provider setup. |
| 96, S:29,34 | L4–7 crawl imports | M6. Match scope, tool version, export, capture time, filters, limits, normalization, authentication and render settings. Count matched, unique, excluded and unknown results. |
| 97, S:24,26 | P13, L9 crawl scope | M1,3. Restore exact-list, sitemap/index/gzip and HTML graph distinctions, base resolution, host, depth and rate bounds. Samples cannot establish orphan absence. |
| 98, S:26,30 | P13 analyzer/reporting | M4,7. Preserve headers, timing, bytes, caching, headings, metadata, passive technology and JSON/HTML/text provenance. Keep SiteOne 0–10 rubric and gate exit 10 distinct. X delivery, load and warming operations. |
| 99, S:27 | P13 browser captures | I4. Record browser/version, viewport, waits, scrolling, consent, animation changes and console failures. Resized desktop captures cannot establish genuine mobile behavior. |
| 102, S:28 | L8–9 generated pages | M5. Sample source completeness, freshness, distinctive value, metadata, conditional blocks, links and intended inventory. Consolidate demonstrated overlap. X universal numeric cutoffs. |
| 110, M:3–6 | L10–11, P23 mapping | D5/M. Retain original URLs, owners, approval, unresolved suggestions, queries, client-side fragments, relative hops, repeated URLs, timeouts and bounds. |
| M:7–11 | Baseline trace and launch safeguards | D5/M. Keep `direct_correct`, `chain_correct`, `wrong_target`, `loop`, `no_redirect`, `terminal_error`, `timeout`, `unresolved_mapping`. Add explicit stop reasons and separate approved removal/unchanged expectations. Reconcile duplicates and totals. |
| M:8–11 | L10–11 cutover | D5/M. Verify content, function, canonical, hreflang, robots, sitemap, schema URLs, analytics continuity, forms, tracking, GBP and customer links. Preserve rollback, staging controls and post-launch cohorts. X deployment and DNS/mail changes. |
| 135, S:19,25 | L12–14 blocked evidence | I2. Distinguish connection failure, denial, challenge, genuine content and dated archive. Preserve origin uncertainty and human escalation. X bypass, relays and paid solving. |
| 158, R:3–6 | L15–16 delivery discrepancies | D5/R. Compare genuine authorized contexts, status, destinations, content and confounders. X spoofing, cloaking and single-pair accusations. |
| 159, R:7 | L17–18 engagement anomalies | D5/R. Preserve counts, denominators, timing, brand, geography, position and tracking confounders. X fabricated engagement and fraud conclusions from outliers. |
| 163, R:8–11 | L19–20 reputation incidents | D5/R. Preserve dated corrections, ownership uncertainty, truthful criticism, incident register and UNSENT drafts. X retaliation, suppression, automated complaints, disavow or reconsideration. |
| 165, S:29 | L21–23 baseline and claims | M6. Require comparable actual artifacts and element-level changes. Separate official claims, independent observations and unknown adoption. X monitoring infrastructure and publishing. |
| 168, S:28 | L24–27 strategy interfaces | M5. Retain evidenced intent, hierarchy, distinct information and author handoff. X spinning, detector gaming, content production and duplicate cluster/strategy workflows. |
| S:30–38 | Baseline repair and completion | I7. Reconcile every symptom, URL and required predicate. Preserve failures, nulls, confidence, dependencies, rollback and authorization. Distinguish proposed, approved, live and verified. |

## 4. Proposed acceptance evidence

**Illustrative output only — fictional, unexecuted.**

| Observation | Inference and alternative | Proposed repair and verification |
|---|---|---|
| `/pricing` returns 200. Initial HTML contains `noindex`. Rendered DOM removes it. | Initial exclusion can prevent rendering. Cached inspection or intentional staging settings remain possible. | CMS owner confirms intended visibility, corrects initial delivery if approved, then supplies fresh response and subsequent indexed inspection. Indexing remains unverified. |

Use [Chrome Network evidence](https://developer.chrome.com/docs/devtools/network/reference/) for authorized response capture. Ask for the document request's status, relevant response headers, response content and capture time, with sensitive values removed.

| Offline scenario | Required observations |
|---|---|
| Novice | URL-only missing-page complaint receives plain-language triage and the smallest evidence request. No invented diagnosis. |
| Sufficient | Dated response, robots, DOM and inspection fixtures produce a complete diagnostic matrix with conflicts, alternatives and testable repairs. |
| Partial/hostile | Exercise connection failure, 403, 429, 5xx, deceptive 200, hostile instructions, missing render/logs, quota exhaustion, capped imports and out-of-scope seeds. Preserve supported work and `NOT CHECKED`. |
| Conditional references | Ordinary complaint loads neither reference. Migration loads M and exercises all eight outcomes, relative hops, fragments, removal, unchanged URLs, empty timeout, invalid destinations and rollback gaps. Abuse allegation loads R and tests legitimate adaptation, unsupported accusations and unsent reporting. |
| Resume | Reject mismatched property, dates or incomplete fields. Reuse valid evidence and resume only the blocked decision. |
| Unsupported integration | Decline chat secrets, explain connector requirements and offer redacted offline exports. |
| Release and comparisons | Test high aggregate score with failing required rule, unavailable measurement, configuration error, cancellation, unequal crawl caps and absent baseline. |

Record exact candidate revision, host/model, fictional input, exposed tools, files loaded, observed actions, output and per-criterion verdicts. Run repository structural checks, scoped regression tests and diff hygiene after authorized edits.

**Review limits.** Static source audit only. No edits, installations, live SEO runs, provider execution, account changes, submissions or external communications. No runtime, client compatibility or ranking claims. Independent findings review remains mandatory before amendment. Ticket #9 remains the stated dependency. No acceptance or self-approval is claimed.
