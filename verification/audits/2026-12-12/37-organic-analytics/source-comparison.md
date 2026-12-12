> This is the initial assessment. The [independent review](findings-review.md) records corrections. Use the [ticket checklist](README.md) for the consolidated findings.

# #37 — Organic analytics source audit

**Recommendation — revise before migration.** The baseline preserves important measurement safeguards, but it gives users too little help obtaining evidence and interpreting it. Several proposed restorations in the prewalk would introduce incorrect technical conclusions.

**Status — read-only audit submitted for independent review.** No amendment, approval, execution or acceptance claimed.

## 1. Scope and provenance

Repository `anaimx/master-seo-stack`
Worktree HEAD `0117e3378d3ccb5a8dbcbcf41ac1bc7c973b5b99`
Historical baseline `9c482123c4ca5a1912446cd7ea8e2e4cc1d707d7`
Public documentation inspected 2026-12-12 UTC.

The working files and both Git revisions have identical canonical-LF SHA-256 values.

| File under `skills/organic-analytics/` | Lines | SHA-256 |
|---|---:|---|
| S — `SKILL.md` | 1–33 | `61ab0a31b34f9fbfddba3a9ff559594434d6bea032849fc6df712cebc4f01ab1` |
| E — `references/provider-export-semantics.md` | 1–18 | `37b990ff025ff65777896976fa63c7847b6f9a89a54420f517542fa81396536f` |
| F — `references/form-funnel-diagnostics.md` | 1–12 | `c64ed47d40eca1ed1749e2192b7f11ad05f8df072968b0a8c0abbd2ebb7951bc` |

Reviewed supplied complete ticket, baseline bodies, appendix and mapped rows. Checked `docs/prerequisite-recovery.md:5–57,78–88`, `THIRD_PARTY_NOTICES.md:1–25`, `scripts/legacy_skills.json:49–53` and relevant checker logic at `scripts/check_library.py:213–289,312–382,415–460`.

Verified `fd49df7:ana-seo/references/sources.md` against `ana-seo/references/sources.md@fd49df7c7e0da3e08e3e234b07728d285b918869`, SHA-256 `4191bb00557784707e48a7f2482d3caefad076bc60431b2b5af4ab553e67d131`.

### Historical pins — not current upstream parity

**P04**, inventory line 31, [AgriciDaniel/claude-seo@b209a0976b2bf5b1363c537c2505a53c2680316f](https://github.com/AgriciDaniel/claude-seo/tree/b209a0976b2bf5b1363c537c2505a53c2680316f). Inspected `skills/seo-google/SKILL.md:86–221,223–285,306–338,376–393`, version 2.7.1. Under its `references/`, inspected `search-console-api.md:15–29,63–76,159–164`, `ga4-data-api.md:9–44,52–85,118–138,181–184`, `dma-consent-mode-v2.md:3–41`, `crux-history-api.md:5–12,43–54`, `pagespeed-crux-api.md:45–53,66–71,139–146`, `auth-setup.md:92–108,187–196`. Also `skills/seo-dataforseo/SKILL.md:27–70,102–115,257–265,394–416`.

**P23**, inventory line 50, [iannuttall/seo@534d90eb9f90fa954153c1c0031bb30293aff04f](https://github.com/iannuttall/seo/tree/534d90eb9f90fa954153c1c0031bb30293aff04f). Inspected `README.md:17–32,146–164,192–209`, `skills/seo/SKILL.md:8–35,42–65,81–88` and actual `apps/web/src/content/docs/` bodies `report.mdx:17–66,95–105,119–142`, `analytics.mdx:12–35,52–78`, `data.mdx:13–91`, `bing.mdx:34–72`, `compare.mdx:11–38`. The cached `one23-audit-sources/p23-pin-report.mdx` matches upstream Git blob `091cf94649d1c3f50df99cd1ba95cf6c0642c46a`.

**P11**, inventory line 38, historically unpinned. Inspected `quota-1719-audit-sources/upstream/P11_head/readme.txt:8–10,33–77,83–99,186–220,328–414`, cached `rankmath/seo-by-rank-math@36e99cd064ac12894f6fe42cd6209b3d11a4db1b`, version 1.0.283. Historical parity remains unavailable.

### Local originals

Roots A = `local-sources/source-set-A/`, O = `local-sources/source-set-O/`, C = `local-sources/source-set-C/`. Each entry below identifies `<root>/<name>/SKILL.md`. SHA-256 prefixes identify independently verified exact full inventory hashes at the cited lines. Sensitive configuration was excluded from inspection output.

| Local method | Inspected lines | Inventory line / SHA-256 prefix |
|---|---|---|
| A `content-to-pipeline-engine` | 1–134 | 75 / `3a604ab0b9b27889` |
| A `form-conversion-diagnostics` | 1–117 | 106 / `bc7d05ceb96bf39c` |
| A `ga4-ads-conversion-linking` | 1–186 | 108 / `e662712f45c82033` |
| A `ga4-gsc-conversion-tracking` | 1–252 | 109 / `218356fcce700739` |
| A `ga4-gsc-lead-tracking` | 1–135 | 110 / `1c173783398ecee7` |
| A `ga4-scroll-depth-reporting` | 1–97 | 111 / `d22841172f8e39c9` |
| A `google-site-metrics` | 1–72 | 126 / `002b4c79beaa54c3` |
| A `google-webmaster-tools` | 1–65 | 128 / `94d260cebed395da` |
| O `seo-google` v2.6.0 | 1–379 | 192 / `3bfa53060147fb56` |

All nine O hashes also match inventory. The three differently packaged A/O versions have matching bodies after frontmatter removal. C `seo-google:17,103–206,288–365` is an older v1.9.6 snapshot, SHA prefix `8a6cea49a845aff9`.

Additional directly inspected material, SHA-256 prefixes in parentheses:

- A form `references/local-e2e-form-harness.md:1–67` (`1681526daf8773dc`), `turnstile-analytics-graphql.md:1–123` (`308783c1da6ecb1a`), A `headless-form-backend/SKILL.md:17–23,687` (`c9b36ac9a31e41f2`).
- A tracking, lead and scroll `scripts/` respectively `audit_scroll_depth.py:26–68` (`7254db7c493b6b4d`), `check_realtime_lead.py:17–25` (`63a30ecf204a9b7d`), `ga4_scroll_depth.py:88–171` (`cdfd3879bf348c30`). Static inspection only.
- O `seo-google/references/` full `search-console-api.md:1–166` (`8319e0458cbf0435`), `ga4-data-api.md:1–188` (`dd03b89d9a4d134d`), `crux-history-api.md:1–68` (`f3c1199b90238ab7`), `dma-consent-mode-v2.md:1–67` (`9319eadeced5ab76`). Selected coverage, permissions and scope sections of `pagespeed-crux-api.md:47–73`, `rate-limits-quotas.md:21–37`, `auth-setup.md:22–92`, `keyword-planner-api.md:26–45`, `indexing-api.md:5–9`, `youtube-api.md:3–22`, `nlp-api.md:3–41`, O `seo/references/omp-integrations.md:28–98`.

### Mutable upstream and rights

P04 main's inspected skill remains blob `d282953ed3e28e1746a8d72c18a29ad2fe746f3a`. P23's prewalk revision `880a8481f73992a3156b69faa92c45a807a0d3b0` is superseded by observed main skill blob `e51ea9c7a1ee6841c35bc03c538657e3d0ac4d38`. Main `report.mdx:33–103,172–205,257–278`, blob `fbb8cd745236d716f38efab209f78c2c7c87bd0d`, adds AI reporting, page groups, conversion definitions and automation heuristics. [Rank Math master](https://github.com/rankmath/seo-by-rank-math/blob/master/readme.txt) now reports 1.0.284, blob `cc08c6991d110edb4393da024a72e2471b2a0424`, lines 8–10,194–199,393–400,444–447.

P04 wrapper MIT reported, FLOW separately CC BY 4.0. P23 Apache-2.0 reported, hosted services separately governed. P11 readme declares GPLv3+. Undeclared local rights permit no assumed redistribution. Re-express methods independently. Exclude upstream text, code, prompts, fixtures, infrastructure and proprietary schemas.

## 2. Numbered findings

1. **High — S3–11,17.** The opening demands technical metadata before a novice can obtain it. Separate starting help from measurable analysis. Begin with “Did our blog bring in leads last month?” and “Why does Ads show zero when Analytics records leads?” Establish site, period and intended outcome, then inspect existing evidence.

2. **High — S13–21, E5–11.** Recovery contains 178 words before its bullets and only a generic GA4 route. Users can easily supply all-channel traffic or the wrong metric. Provide branch-specific acquisition instructions, safe return fields and owner-export alternatives. Add supported-integration checks and validate resumed evidence before reuse.

3. **High — S24–26, E7–16.** Coverage rules lack actionable checks for hidden values and reporting changes. [Search Console exports](https://support.google.com/webmasters/answer/12919797?hl=en) can encode unavailable values as zero and truncate tables. Preserve chart totals and grouping separately. [Google's anomaly record](https://support.google.com/webmasters/answer/6211453?hl=en) confirms affected impressions, CTR and position from May 13, 2025 through April 27, 2026, with clicks unaffected, and a branded-classification change December 5, 2026. The inspected notice does not establish the prewalk's no-backfill claim.

4. **High — S28.** Restore event-specific acquisition, template coverage, timing, repeated-event checks and valid denominators. The local helper divides events by sessions and cannot establish unique session reach. Google's [enhanced measurement guide](https://support.google.com/analytics/answer/9216061?hl=en) documents the default 90% milestone. [Missing dimension values](https://support.google.com/analytics/answer/13504892?hl=en) have multiple possible causes. Reject automatic duplicate diagnosis or configuration changes.

5. **High — S25,29.** The Ads branch lacks an ordered evidence chain. Request sanitized link, historical event, action source, campaign goal, counting and attribution evidence. Compare interaction dates against event dates and both conversion columns. [Google's import guide](https://support.google.com/google-ads/answer/2375435?hl=en) describes up to 24 hours for imports. [Custom goals](https://support.google.com/google-ads/answer/11461796?hl=en) complicate primary/secondary interpretation. Avoid fixed 24–48-hour promises and automatic action replacement.

6. **Medium — S27, F3–12.** Publisher proposals interrupt routine analysis. Form diagnosis omits explicit field-parity, encoded timestamp and test-delivery checks. Move specialist material behind triggers. Reject source assertions that a thank-you visit guarantees storage, geography proves bots, or a fixed consistency delay proves cleanup.

7. **High — S30–33.** No worked business answer or exhaustive exit checks. Require every requested claim accounted for, evidence coverage and exclusions, valid calculations, one next action and outstanding approvals. Distinguish export assistance, partial diagnosis and completed analysis.

## 3. Capability reconciliation

Proposed steps are **1** clarify intent, **2** obtain evidence, **3** qualify coverage, **4** segment and reconcile, **5** diagnose, **6** answer and verify. M denotes `docs/feature-map.md` line. R = `RETAINED_INLINE`, D = `DISCLOSED_REFERENCE`, Merged = `MERGED`, X = `EXCLUDED_OUT_OF_SCOPE`, G = `EVIDENCE_GAP`. **Independent verdict pending for every row.**

| Capability and origin | Disposition and intended location | Preservation or correction |
|---|---|---|
| S3–21, recovery guide 15–48 | Merged 1–2 | Plain purpose, minimum evidence, optional upgrades, actionable next request, all six recovery states. |
| S15–21, E16, P04 security 387–393 | R 2–3 | Untrusted uploads, no secrets, no invented integration, distinguish denial/quota/error, reuse valid rows, approval before retries, switching, spend or operations. |
| M25, M253, P04 Google 117–221, DataForSEO 102–115,257–265 | Merged 3–4 | Named property, actual dimensions, sessions, users, engagement, landing pages, search totals. Keep modeled traffic and planner volume separate. |
| M213, O Google 81–278,299–371, local metrics 13–31, webmaster 20–36 | D E, step 3 | Domain versus prefix, stream identity, permissions, filters, dates, freshness, limits. A 403 has multiple possible explanations. |
| M213/253 ancillary methods | X 3 | Route inspection, sitemap status, restricted submission, lab/field/history, keyword research, video/NLP and report production to their mapped owners. No provisioning or ranking inference. |
| M55, S26, P23 report 19–34, data 21–65 | D E, step 4 | Explicit brand dictionary versus provider classification, unknown classifications, market/device/engine splits, web/image/video/news/Discover/multimodal boundaries. Preserve hidden rows and overlapping scopes. |
| M56, E7–10, P23 analytics 23–78, Bing 34–70 | D E, steps 2–4 | Separate weekly top Bing rows, GA4 sessions, all-source Clicky landing visits and Simple Analytics visitors. Keep internal site-search terms separate. Missing rows stay unknown. |
| M56, S26, E14 | R 4 | Require observed source, channel or tag evidence. Direct stays unresolved. [GA4 channel definitions](https://support.google.com/analytics/answer/9756891?hl=en) separate assistant referrals from Google Search AI features. |
| P04 Google 138–142, P23 current report 41–59 | D E, step 3 | Replace historical impressions-only guidance. Current [Search report](https://support.google.com/webmasters/answer/16984139?hl=en) includes clicks, impressions and CTR. [API documentation](https://developers.google.com/webmaster-tools/v1/searchanalytics/query) establishes overlapping overall/AI coverage and May 18, 2026 availability. |
| S25, E8,13–16, P04 consent reference 8–30 | R 3–4 | Audit consent, blocking, deployment, thresholding, caps, row provenance and join cardinality. Treat presumed EU effects as hypotheses. Preserve raw values and unmatched rows. |
| M182, S27, local pipeline 34–105 | Merged 4 | Voluntary CTA, destination, per-post source/UTM, capture, subscription, meeting, qualification and sale. Reject fabricated engagement, unsupported benchmarks and deceptive promotion. |
| M286, S27, E10–11,18 | D E, step 4 | Supplied custom/PostHog events, identity and dedupe, returning-reader/newsletter evidence, realized value and currency. Favorites remains an unverified proposal requiring separate consent, documentation and readback. |
| M270, P11 194–199,328–414 | Merged 4 / X | Interpret supplied post/page, rank and AdSense evidence separately. Exclude automation, content generation, bulk changes, purchases and automatic service transmission. |
| M216, S25, tracking 161–252, lead 110–135 | D 5, proposed `references/measurement-diagnostics.md` | Distinguish configuration, dispatch, processing, historical population and attribution. Check host, build, duplicate listeners, preview contamination, PDF delivery and one event per intended action. No implied writes. |
| M217, S29, Ads 29–186 | D 5, measurement diagnostics | Verify link, action source, key event, goal, eligible interaction, consent, reporting columns, window and lag. Realtime cannot establish historical Ads attribution. |
| M218, S28, scroll 17–97 | D 5, measurement diagnostics | Confirm actual milestones, registration and collection dates, session/user/event units, adjacent retention, campaign/page/device cohorts and sample uncertainty. Missing intermediate or inverted counts degrade evidence. Trailing omissions require verified completeness. |
| M219, F3–7, form 18–81 | D F, step 5 | Preserve view/start/intent/POST/response/validation/storage/dedupe timeline, denominators, retries, timeouts, source-specific timestamp decoding and eventual consistency. |
| M219, F8–12, form 83–117 and both references | D F, step 5 | Separate widget, solve, verification and rejection populations. Preserve optional-field friction, contact, qualification, opt-out and sale states. Isolated fixtures only, private test notifications, no personal analytics data. |
| S30–33, E13–18, F12, P23 compare 19–34 | R 6 | Comparable final periods, absolute and defined relative changes, confounders, incomplete denominators, competing explanations, no causal ROI claim. |

## 4. Acquisition and output design

Read E when obtaining or comparing provider exports. Read F only for form loss or storage disputes. Load the proposed measurement reference for event coverage, PDF, scroll or Ads diagnosis.

- **GA4** — select the [landing-page report](https://support.google.com/analytics/answer/12931766?hl=en), dates, session acquisition and named outcome, then [download CSV](https://support.google.com/analytics/answer/9317657?hl=en). Use [Explore export](https://support.google.com/analytics/answer/7579450?hl=en) for available milestone dimensions.
- **Search Console** — select property, surface, period and filters, export chart and relevant tables. Separate query and page tables cannot establish paired journeys.
- **Other sources** — [Simple Analytics](https://docs.simpleanalytics.com/export-data) supports selected pageview/event fields. [PostHog Trends](https://posthog.com/docs/product-analytics/trends/overview) exposes aggregation and export options. Request existing redacted Bing/Clicky rows with definitions and actual periods. Native menu paths remain `UNVERIFIED_CURRENT`. The [P23 analytics](https://seoskill.dev/docs/analytics), [Bing](https://seoskill.dev/docs/bing), [data](https://seoskill.dev/docs/data) and [report](https://seoskill.dev/docs/report) guides describe product-specific behavior, including changed hosted Bing support.

**Illustrative fictional answer**

> In November 2026, the blog recorded 400 organic landing sessions and 12 lead events. The backend contains nine distinct accepted leads, seven linked to those sessions through permitted identifiers. Two remain unattributed. Sales and revenue are `NOT CHECKED`. Verify the unmatched records before deciding whether to expand the campaign.

## 5. Required verification after amendment

| Offline scenario | Expected evidence |
|---|---|
| Novice | Business question alone produces minimum acquisition help without technical intake or invented metrics. |
| Sufficient | Fictional GA4, GSC and backend rows produce a reconciled answer with timezones, definitions, duplicates and unmatched outcomes. |
| Partial and hostile | Exercise denied property, exhausted quota, capped rows, exported placeholder zero, conflicting dates, hostile instructions, missing backend and ambiguous joins. |
| Specialist limits | Missing 50% milestone between 25% and 75%, repeated events, unregistered dimensions, secondary Ads action, organic-only leads, timeout followed by duplicate storage, challenge failures and silent alerts. |
| Conditional loading | Paired present/absent runs for E, F and every added reference. |
| Resume and integration | Validate returned provenance, reuse valid work, reject wrong-property evidence, decline credentials in chat and offer exports. |

Record candidate hash, host/model, fictional prompts, exposed files/tools, actual loading and actions, transcripts, criterion verdicts and limits. Run the appendix checker, unit tests and diff hygiene after amendment.

**Gates remain open.** Respect #9 and independent findings review. The checker already supports practical SOP migration. The integration owner must remove the legacy manifest entry during integration. No checker relaxation is needed. No tests, live operations, writes, account changes or publication were performed in this audit.
