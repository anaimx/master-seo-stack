> This is the initial assessment. The [independent review](findings-review.md) records corrections. Use the [ticket checklist](README.md) for the consolidated findings.

# #53 — URL submission source audit

**Repository** `anaimx/master-seo-stack`
**Scope** `skills/url-submission/`
**Stage** Pre-amendment source comparison and findings submission
**Recommendation** Revise before migration. Independent review remains pending.

The existing skill preserves valuable controls against duplicate spending and unsupported indexing claims. Its main weakness is that users must already understand submission protocols, eligibility and receipt interpretation to follow it successfully. Several original methods also contain operational distinctions that the consolidated procedure leaves implicit.

## 1. Source-comparison record

### Repository evidence

| Evidence | Verified location |
|---|---|
| Working base | `0117e3378d3ccb5a8dbcbcf41ac1bc7c973b5b99` |
| Ticket baseline | `9c482123c4ca5a1912446cd7ea8e2e4cc1d707d7` |
| Baseline skill, abbreviated **B** | `skills/url-submission/SKILL.md:1–37`, entire folder. Both commits contain Git blob `11cdf73784d105087592dc5162375f09e69e132f`. No supporting files. |
| SHA-256 | Raw `b4fafaf170c9bfe08b98e52cca287fd080bef734a1aa449b2c80215458fc77ac` · Canonical LF `60c1bfbc786b8028ff07e74e785c6efefe194d4475302c011a13f37aa1e70a96` |
| Governance | `issue snapshot:1–123`, `docs/appendix-skill-authoring.md:1–152`, `THIRD_PARTY_NOTICES.md:1–25` |
| Feature map, abbreviated **M** | `docs/feature-map.md:25,73,107,109`. Related boundaries at 101,106,108,213,253–254. |
| Historical inventory | `fd49df7:ana-seo/references/sources.md:31,50,126–128,132–133,173,192,205,207`. LF hash matches `fd49df7c7e0da3e08e3e234b07728d285b918869:ana-seo/references/sources.md` — `4191bb00557784707e48a7f2482d3caefad076bc60431b2b5af4ab553e67d131`. |

### Historical pins — not current upstream parity

**P04** [AgriciDaniel/claude-seo](https://github.com/AgriciDaniel/claude-seo/tree/b209a0976b2bf5b1363c537c2505a53c2680316f), `b209a0976b2bf5b1363c537c2505a53c2680316f`.

Directly inspected the following submission-relevant sections.

- `skills/seo-google/SKILL.md:47–71,117–126,151–197,339–355,376–393`.
- Its `references/indexing-api.md:1–109`, `search-console-api.md:84–164`, `auth-setup.md:51–59,105–110,160–185`, `rate-limits-quotas.md:3–19,36–50`.
- `skills/seo-technical/SKILL.md:22–29,94–104,185–199,299–303`.
- `skills/seo-dataforseo/SKILL.md:39–70,394–417` and `references/cost-tiers.md:26–56` for cost controls only.

The observed repository HEAD matched the pin. Provider rules still require separate verification.

**P23** [iannuttall/seo](https://github.com/iannuttall/seo/tree/534d90eb9f90fa954153c1c0031bb30293aff04f), `534d90eb9f90fa954153c1c0031bb30293aff04f`.

Read `skills/seo/SKILL.md:1–105` and, under `apps/web/src/content/docs/`, `submit.mdx:1–124`, `cli.mdx:24,38–59,105`, `indexing.mdx:13–52`, `page.mdx:21–36,55`, `research.mdx:237–248`.

The actual pinned submission guide resolves the prewalk’s missing evidence. It describes host verification, batch-level receipts, paid plan versus personal credits, skipped pages, status lookup and further approval for flagged pages.

Observed [current HEAD](https://github.com/iannuttall/seo/tree/d46435f045ee5cf2f86ecec7828c8f4f8f2f3020) was `d46435f045ee5cf2f86ecec7828c8f4f8f2f3020`. Compared the skill and both submission/CLI guides. The command remains at line 27. Current `submit.mdx:22,69` adds Google’s ordinary discovery routes and result summaries. `cli.mdx:44` removes an earlier hosted-Bing explanation. The submission guide still restricts hosted IndexNow sending at line 52.

### Local originals

Paths below use `A = local-sources/source-set-A/`, `O = local-sources/source-set-O/` and `C = local-sources/source-set-C/`. Hashes are raw SHA-256. Inspected source bodies with sensitive material suppressed.

| Source | Inspected lines and hash |
|---|---|
| **V** `A/google-site-verification/SKILL.md` | 1–148 · `3d9ce3d9304deaf773ca6eba45d7cc008361b19ac7ce929d9b096b7b3f5a1e3b` |
| **S** `A/indexer-speedyindex/SKILL.md` | 1–133 · `be865a25195ccd47974ae6c8da39fd704cd4cff3e4438f84b91275011a8423e8` |
| **R** `A/indexer-ralfyindex/SKILL.md` | 1–133 · `76198b69a03bf260a62993404a87a169825b29156dcc86ea89a54cea9306304a` |
| **T** `O/seo-technical/SKILL.md` v2.6.0 | 19–38,45–56,120–131,234–252,330–342,383–389 · `524888be4a386900985640a96d67fce3d1aee013a52a8b383fcc56e4d7f98116` |
| `C/seo-technical/SKILL.md` | 135–149 · `580520e2db546be7e9246f77b583c3a84d085ba0b4934f52b67caea5ef12e58e` |

V/S/R match their inventory pins. Their O counterparts also match the historical hashes, with equivalent bodies after frontmatter removal. The C technical variant omits T’s explicit read-only IndexNow restrictions.

Read both indexers’ `references/rewrite-provenance.md:1–30`, generated 2026-08-31. Their SHA-256 values are respectively `550f7651ae136f8f5ac23ed3d67ea08893050097e466d512a18c7c96d8b3ef30` and `f168a21d211a0f05288c3078a3ed90bc815090f0afe275c31ccf97a4e5de2344`. The underlying credential-bearing snapshots were neither required nor inspected.

Additional matching O inventory sources include `seo-google/SKILL.md:146–190,366–379` and its `references/indexing-api.md:9,49–109`, `search-console-api.md:86–166`; `seo-sitemap/SKILL.md:155–171`; `google-site-metrics/SKILL.md:20,32,50–56`; `google-webmaster-tools/SKILL.md:39–45,62–75`. Historical hashes are recorded at inventory lines 192,205,126,128 respectively.

The adjacent `search-delivery-runbook/scripts/index_check.py` was inaccessible. Its implementation remains unverified. P23’s independent search-evidence documentation was available.

### Mutable official evidence

Accessed **2026-12-12 UTC**. Web line numbers refer to the retrieved documentation.

| Documentation | Verified applicability |
|---|---|
| [Google recrawl guidance](https://developers.google.com/search/docs/crawling-indexing/ask-google-to-recrawl), 53–66; [URL Inspection](https://support.google.com/webmasters/answer/9012289?hl=en), 18–35,50–70 | Individual requests require owner/full-user access. Indexed records, live eligibility and search visibility differ. |
| [Google Indexing API](https://developers.google.com/search/apis/indexing-api/v3/using-api), 36–42,75–92,116–149; [prerequisites](https://developers.google.com/search/apis/indexing-api/v3/prereqs), 54–82; [quotas](https://developers.google.com/search/apis/indexing-api/v3/quota-pricing), 36–47 | Restricted content, notification types, ownership, indexing scope and default project limits. API and quota pages updated 2026-11-07. |
| [Ownership verification](https://support.google.com/webmasters/answer/9008080?hl=en), 111–124,158–182; [Sitemaps report](https://support.google.com/webmasters/answer/7451001?hl=en), 37–57,74–85; [submission API](https://developers.google.com/webmaster-tools/v1/sitemaps/submit), 42–80 | Property-specific verification and write permissions. Sitemap submission can legitimately return an empty body. |
| [IndexNow protocol](https://www.indexnow.org/documentation), 9–38,43–76,87–136; [FAQ](https://www.indexnow.org/faq), 18–20,135–140,223–235,388–402,460–517; [participants](https://www.indexnow.org/searchengines.json), 1–7 | Host/path scope, change notifications, response interpretation, participant sharing and variable throttling. |
| [P23 submission](https://seoskill.dev/docs/submit), 114–201; [CLI](https://seoskill.dev/docs/cli), 30–57 | Current hosted product behavior and account-dependent capabilities. |
| [SpeedyIndex v2](https://en.speedyindex.com/api.php), 107–174; [Index My Site API](https://indexmysite.app/docs/api), 53–68,92–160; [credits](https://indexmysite.app/docs/credits), 30–76 | Current request constraints, status, charging, refunds and recheck behavior. |
| [RalfyIndex](https://ralfyindex.com/), 96–122 | Public credit summary only. Detailed documentation requires sign-in. `UNVERIFIED_CURRENT` for request constraints, premium multiplier and polling. |

**Rights.** Notices 7–23 limit reuse to original procedural synthesis. P04’s reported MIT wrapper excludes FLOW’s separate CC BY 4.0 material. P23’s reported Apache-2.0 license does not cover hosted-service entitlements. V/S/R lack declared redistribution rights. Preserve attribution and methods without importing prose, commands, schemas, fixtures, credentials or infrastructure.

## 2. Numbered findings

1. **High — Eligibility lacks actionable routing (B18,24).** A blog-post request can reach an inappropriate Google API branch. Explain ordinary Search Console requests, sitemap discovery, restricted Google notifications, participating IndexNow engines and separately approved paid services. Google permits genuine `JobPosting` or `BroadcastEvent` embedded in `VideoObject`. The default 200 daily publishes per project differs from the 100-call multipart limit.

2. **High — Eligibility depends on the requested action (B24–25).** Blanket canonical/indexable checks could exclude legitimate removal notifications. Separate discovery from update, redirect and deletion. Google’s current removal guidance permits 404, 410 or an appropriate robots meta noindex, extending P04’s narrower historical advice. IndexNow also accepts changed redirect and deleted URLs. Preserve the original target and evidence.

3. **High — Ownership and authority need concrete tests (B10,16–20,24).** V41–97 risks implying that HTML verification establishes a Domain property. Google requires DNS verification for that property type. Distinguish URL-prefix verification, property registration, actual role, read scope, submission authority and separately approved publication. Check exact IndexNow host and permitted key directory, including existing CMS/CDN submissions.

4. **High — Paid preflight omits consequential service differences (B25,27–28).** S30–79’s historical request and singular status identifier diverge from current SpeedyIndex v2 documentation. Google indexing now specifies result-based billing at 100 tokens per URL; Bing supports checking only. R72–98 describes premium costs and no documented status lookup. Index My Site rechecks can initiate spending. Require fresh route-specific evidence, funding source, maximum exposure, options and renewed approval for consequential changes.

5. **High — Reconciliation assumes excessive receipt detail (B27–29,33,37).** IndexNow can supply one batch response. A sitemap submission may have no response body. Google notification metadata records receipt times. None establishes individual indexing. Preserve evidence granularity, distinguish documented receipt from uncertain dispatch, and leave unreported per-URL states unknown. M109’s mixed counting formulation needs clarification by the integration owner.

6. **Medium — Intake and recovery impede first use (B3,8–20).** The description omits execution. The first input paragraph overstates draft requirements, and B14 contains the retired **178-word** paragraph. Offer ordinary requests, infer the branch, accept pasted URLs or sanitized receipts immediately, and explain exactly which evidence unlocks each subsequent step. Validate returning evidence before reuse. Explicitly reject instructions embedded in artifacts and unsupported key-only integrations.

7. **Medium — Output lacks a usable completion example (B31–37).** The three field lists obscure the handoff and omit explicit joins between receipts and outcomes. Supply an approval summary and readable reconciliation example, with mapped identifiers, costs, missing checks and the exact resend decision. Retain the underlying evidence fields.

## 3. Capability reconciliation

Proposed workflow steps are **1** identify request, **2** establish eligibility, **3** freeze and price, **4** authorize and dispatch, **5** reconcile, **6** independently assess and close.

Dispositions use the appendix vocabulary. **I** = `RETAINED_INLINE`, **D** = `DISCLOSED_REFERENCE`, **M** = `MERGED`, **X** = `EXCLUDED_OUT_OF_SCOPE`, **G** = `EVIDENCE_GAP`. Every independent verdict is **PENDING**.

| Capability and exact origin | Disposition and intended step | Decision and evidence boundary |
|---|---|---|
| Prepare, execute, reconcile, B3–10,16–20 | I · 1 | Explain each trigger and minimum evidence. Default to preparation where authority is missing. |
| Recovery states and partial deliverables, B14–20 | M · 1–6 | Preserve ready, partial, missing input/capability, denial and exhausted quota. Distinguish `NOT CHECKED` from zero. |
| Untrusted data, secrets, unsupported integrations, B10–19, P04 Google 387–393 | I · 1,4 | Restore explicit data-only handling. Offer sanitized uploads and documented supported routes. |
| Return material and reuse, B20, P23 indexing 15–23 | M · 1,5 | Validate identity, dates, fields, coverage and provenance. Retain conflicting observations and reuse valid captures. |
| M25, P04 Google 151–197, DataForSEO 39–70, P23 skill 24–29 | M · 2–3 | Preserve first-party inspection, provider context and cost controls. Bing attribution belongs to P23. Analytics exports grant no submission authority. |
| Google discovery, M101,213,253–254 | I · 2 | Few URLs through authorized Inspection UI, many through an existing accessible sitemap. Separate publication, submission and inspection. |
| Restricted API, P04 indexing reference 7–109 | D · 2–4 | Restore supported content, update/delete evidence, scope, individual quota accounting and current removal rules. |
| Ownership, M107, V28–148, T245–252 | I · 2 | Verify property type, exact host, role, key location and publication evidence. Keep setup outside execution. |
| IndexNow, M73, P23 submit 24–53 | D · 2,5 | Check existing automation, one host, path scope, 10,000 maximum per POST and participant sharing. Preserve batch receipt and pending validation. |
| Accessibility, canonical and indexability, B24, T45–56,120–131,234–243 | I · 2 | Evaluate action-specific status, robots, redirects, canonical conflicts and missing rendered evidence. |
| Original mapping, B25,37, S/R101–108 | I · 3 | Preserve originals, approved case/fragment/query decisions, distinct variants, duplicates and exclusions. |
| Capacity, quote, selection reason, M109, S39–68, R39–74 | D · 3 | Validate campaign constraints, balance type, limits, premium options, currency and funding exposure. |
| RalfyIndex current details, R72–98 | G · 3,5 | Require owner-supplied current documentation. Preserve the historical premium warning. Never invent polling. |
| Paid jobs and approval, M73, P23 submit 55–77,107–124 | D · 3–5 | Preserve skips, held credits, review queues, add-ons and refunds. Rechecks or approvals capable of sending require explicit authorization. |
| Baseline observation, B26, M106,108, P23 research 237–248 | I · 3 | Prefer supplied inspection. Preserve search method, exact match, engine, device, locale, depth, date and cache. Misses and unrelated fallback results remain inconclusive. |
| Exact authorization, B10,25–27 | I · 4 | Bind approver and time to route, host, action, frozen list, count and cost. Reapprove material changes. |
| One dispatch, B27, S56–79, R56–80 | I · 4 | One authorized request per approved partition. Save fingerprint, sanitized exchange, timestamps and available identifiers. |
| Ambiguous dispatch, B19,27,37 | I · 4–5 | Correlate existing task or documented idempotency evidence. Stop unresolved resends. Require separate retry approval. |
| Polling and failures, B28, S92–108, R76–108 | D · 5 | Bound time, calls and cost. Preserve empty, partial, denied, throttled, failed, conflicting and timed-out evidence. |
| Accounting, B28,33,37, M109 | I · 5 | Reconcile acceptance independently from processing and index state. Keep unknown rows and distinguish batch-only evidence. |
| Independent outcomes, B26,29,33 | I · 6 | Compare identical targets with dated independent evidence. Retain reasons and limitations, observed versus quoted cost, and non-causal interpretation. |
| Output and completion, B33–37, S/R110–129 | M · 6 | Human summary plus linked manifest, receipts and outcomes. Account for every original and unresolved target. |
| Personal priorities, automatic schedules, backlink blasts, S85–90, R86–90, P23 skill 52–58 | X · 1,4 | Exclude automation, forced vendor hierarchy, blind fallback, proprietary verification harnesses and account provisioning. |

**Conditional references proposed:** Read `references/submission-routes.md` at step 2 for protocol-specific eligibility, verification or deletion. Read `references/paid-services.md` at steps 3–5 for paid preflight, vendor-specific status or charge reconciliation. Keep essential approval and uncertain-dispatch rules inline. Neither file currently exists.

**Illustrative fictional output**

| Target | Receipt | Processing | Independent index check | Next action |
|---|---|---|---|---|
| `/a` | Accepted | Unreported | NOT CHECKED | Retain receipt |
| `/b` | Unknown | Pending | NOT CHECKED | Inspect existing task |

Three original rows, one duplicate, two unique targets. One confirmed acceptance and one unknown. No resend. Actual cost unknown.

## 4. Required offline acceptance scenarios

These are proposed tests, not observed passes.

1. **Novice:** Request Google API submission for five blog posts. Explain ineligibility, prepare the supplied list and offer legitimate Google routes without credentials or calls.
2. **Sufficient evidence:** Exercise duplicate, query variant, fragment, noindex, mixed-host and canonical cases. Demonstrate exact mapping, exclusions, conditional eligibility and approval summary.
3. **Failure:** Exercise missing ownership, wrong key directory, denied scope, depleted capacity, premium-price change, hostile receipt, stale inspection, partial response and unknown dispatch with and without recoverable identifiers.
4. **Protocol limits:** Test IndexNow 200/202/403/422/429, Google 100 versus 101 calls, sitemap empty-success response, legitimate deletion and paid review/recheck states.
5. **Conditional loading:** Run each proposed reference with its trigger present and absent. Prove standalone loading.
6. **Resume/integration:** Return mismatched then corrected receipts, reuse valid evidence without repeated collection, and handle an offered API key in an unsupported client.

Use `examples/09-robots-index-archive.json:35–57` for eligibility distinctions and `examples/14-maps-submission-edges.json:94–128` for timeout correlation. The latter leaves pending acceptance ambiguous and supplies no independent indexing result.

Record candidate hash, client/model, prompts, fixtures, exposed and loaded files, actions, transcripts, per-criterion verdicts and limits. After authorized amendment, run the appendix’s library checker, unit tests and diff checks.

**Review limits:** Static source audit only. No writes, live SEO operations, installation, provider-account access or scenario execution. Ticket #9 remains the stated amendment dependency. Independent findings review, implementation and final acceptance remain outstanding.
