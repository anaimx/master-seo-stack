> This is the initial assessment. The [independent review](findings-review.md) records corrections. Use the [ticket checklist](README.md) for the consolidated findings.

# #27 — Indexing diagnostics · Pre-edit audit

**Recommendation: revise before migration.** The existing skill preserves important evidence boundaries, but it does not yet guide an inexperienced owner through diagnosing a missing page. The principal defect is the absence of an executable single-URL workflow.

**Review status:** Static pre-edit audit complete. Independent findings review and acceptance remain pending. No amendments or live SEO operations performed.

## 1. Scope and evidence

| Item | Verified locator |
|---|---|
| Repository | `anaimx/master-seo-stack` |
| Worktree | `remediation/sop-27-indexing-diagnostics` |
| Reviewed HEAD | `0117e3378d3ccb5a8dbcbcf41ac1bc7c973b5b99` |
| Baseline skill, abbreviated **B** | `skills/indexing-diagnostics/SKILL.md:1–37`, entire folder, no references |
| Canonical-LF SHA-256 | `30457919d0487cba4bb98d7a5813a9757ea7bc04327b1f0104d40e67d701377a` |
| Historical baseline | `9c482123c4ca5a1912446cd7ea8e2e4cc1d707d7`, identical skill hash |
| Requirements | `issue snapshot:1–57`, `docs/appendix-skill-authoring.md:1–152` |
| Supporting contract | `docs/prerequisite-recovery.md:1–88`, `scripts/legacy_skills.json:17–18`, `scripts/check_library.py:19–22,247–289,324–406,457–460` |
| Feature map **F** | `docs/feature-map.md:71–72,94,106–108,161,164,213,284`, adjacent ownership rows reviewed |
| Historical inventory **S** | `fd49df7:ana-seo/references/sources.md`, matched `fd49df7c7e0da3e08e3e234b07728d285b918869:ana-seo/references/sources.md`, LF SHA-256 `4191bb00557784707e48a7f2482d3caefad076bc60431b2b5af4ab553e67d131` |

The preliminary review and `verification/b-review.md:55–57` were treated as historical assertions. `examples/09-robots-index-archive.json:35–57` covers partial evidence but lacks a complete dated inspection, property and reason-level comparison.

## 2. Numbered findings

| # | Severity and location | Evidence, consequence and proposed correction |
|---|---|---|
| 1 | **High** · B3–16 | Technical intake precedes the owner's question. Ownership evidence and an artifact appear mandatory even to receive guidance. Start with “Why isn't my pricing page appearing on Google?” Ask for the exact URL, intended visibility, engine and symptom. Distinguish guidance, delivery diagnosis and recorded-state confirmation. |
| 2 | **High** · B12–20,25,37 | The 178-word generic paragraph repeats recovery rules while omitting practical acquisition instructions. Explain how to provide sanitized response evidence and how an authorized owner selects the matching Search Console property, enters the complete URL and shares the initial indexed report with its capture date, reason, crawl details and canonicals. Explain when each artifact suffices. |
| 3 | **High** · B24–29 | Inventory sampling is the first mandatory procedure. Classification precedes delivery diagnosis. Route single-page complaints, recurring inventory reviews and sudden widespread losses separately. Start single-page diagnosis with intended outcome and available delivery evidence. |
| 4 | **High** · B26–27 | A category list provides little guidance about what to do next. Distinguish unseen, discovered, crawled, duplicate, intentional exclusion, inaccessible and indexed-but-invisible cases. Add evidence-dependent analyst dispositions and smallest next checks. Preserve Google's original reason. |
| 5 | **High** · B24–27,33 | F94 promises separate header/meta checks, pagination and facet treatment absent from the actual procedure. Missing redirect destination inspection, rendered conflicts and blocked removals can produce incorrect repair proposals. Add conditional technical checks, including crawler-specific directives and observed response identity. |
| 6 | **High** · B14–20,25,28–29,37 | Permission protections exist, but hostile evidence, sensitive search hits, explicit crawl authorization, unsupported integration and validation on resume are insufficiently specified. A model might follow embedded instructions, expose information or reuse mismatched evidence. Place protections beside acquisition and recovery decisions. |
| 7 | **Medium** · B24,29,37 | Lost-click priority lacks an operational selection rule. History comparison lacks explicit cohort membership and changed-coverage reconciliation. Specify selection order, comparable windows, preserved URL identities, sample turnover, cache provenance and separate error counts. |
| 8 | **Medium** · B28 | Sound infrastructure-first principle, insufficient execution detail. Separate actual manual actions, security reports, tracking failures, deployment regressions and sustained visibility changes. Avoid treating one explanation as excluding concurrent causes. |
| 9 | **High** · B29–37 | The 22-field schema and short validation paragraph provide no worked answer or exhaustive exit checklist. Supply a readable single-page finding, compact cohort summary, evidence limits, owner, proposed action and verification condition. |
| 10 | **Medium** · F106,161,164 | F106 ambiguously calls inspection “live” and overattributes inspection to local setup skills. F161 references obsolete backlink steps. F164 references domain-recon step 6, now step 5. Integration owner should update these locators and distinguish stored inspection from live testing. |

**Rubric assessment:** Purpose and novice intake require revision. Evidence acquisition, branching, output and completion have substantive omissions. Safeguards and source fidelity require reconciliation. Existing packaging is self-contained, with no escaping runtime dependencies observed. These are audit findings, not acceptance verdicts.

## 3. Source-comparison record

### Historical pins — not current upstream parity

Directly inspected relevant bodies through public repository reads and local caches. Line numbers below use the repository files, including blank lines.

**P23 — [iannuttall/seo](https://github.com/iannuttall/seo/tree/534d90eb9f90fa954153c1c0031bb30293aff04f)**
`534d90eb9f90fa954153c1c0031bb30293aff04f` · S50

| ID | Exact file and reviewed sections |
|---|---|
| K | `skills/seo/SKILL.md:24–28,81–105` |
| I | `apps/web/src/content/docs/indexing.mdx:1–78` |
| R | `apps/web/src/content/docs/research.mdx:24,237–249` |
| P | `apps/web/src/content/docs/page.mdx:11–55` |
| C | `apps/web/src/content/docs/cli.mdx:30,54–57,89` |
| U | `apps/web/src/content/docs/submit.mdx:11–49,69–81` |
| W | `apps/web/src/content/docs/weekly-site-audit.mdx:16–54` |
| D | `apps/web/src/pages/guides/discovered-currently-not-indexed.astro:28–97` |
| E | `apps/web/src/pages/guides/crawled-currently-not-indexed.astro:27–103` |
| S4 | `apps/web/src/pages/guides/soft-404.astro:29–88` |
| M | `apps/web/src/pages/features/website-not-showing-up-on-google.astro:28–121,140–165` |

Direct reads matched `one23-audit-sources/p23-pin-{SKILL.md,research.mdx}`. Their SHA-256 values begin `3184f14c85ad` and `accc3068898e`. Pinned indexing document SHA-256 is `e2557415b9d8529e3a2cf68316d347c1705a4b51dd9df776c08211a47d7fe0a4`.

**P04 — [AgriciDaniel/claude-seo](https://github.com/AgriciDaniel/claude-seo/tree/b209a0976b2bf5b1363c537c2505a53c2680316f)**
`b209a0976b2bf5b1363c537c2505a53c2680316f` · S31

- **T:** `skills/seo-technical/SKILL.md:21–32,94–104,133–146,165–199,254–256,288–304`, version 2.7.1, SHA-256 `ac4f78d8a6ca80c41b7a8d7611baa8ae28da47c1ed3bf3b576056235ab34deff`.
- **G:** `skills/seo-google/SKILL.md:119–136,151–190,345–393`, version 2.7.1, SHA-256 `7039b8435302bd6304837548966a3b85b8975d66d11016cfab9cc368deaa9d2c`. Matched `quota-2022-audit-sources/P04_pinned/skills/seo-google/SKILL.md`.
- **GA:** `skills/seo-google/references/search-console-api.md:72–118,122–164`, SHA-256 `85d81675748e7cb22e4d86c5639b8078dff341dcfabe22dc7b7acd8290e380bc`.

### Local methods and hash reconciliation

Paths relative to `local-sources/source-set-A/` (**A**) or `local-sources/source-set-C/` (**C**). Local source bodies were inspected as evidence, with credential-related material excluded. Hashes below are SHA-256. Inventory line numbers identify exact historical counterparts.

| ID | Local path and relevant lines | SHA-256 |
|---|---|---|
| LT | C/`seo-technical/SKILL.md:36–42,84–107,129–149,181–193` | `580520e2db546be7e9246f77b583c3a84d085ba0b4934f52b67caea5ef12e58e` |
| LG | C/`seo-google/SKILL.md:133–184,314–365` | `8a6cea49a845aff9f2714d71d7d06581657a47082ef6d5c79be62a593c80478d` |
| LM | A/`google-site-metrics/SKILL.md:13–31,49–66` · S126 | `002b4c79beaa54c3fe4af427920eb0bc11b67b891713c9f60da12629c1f65130` |
| LW | A/`google-webmaster-tools/SKILL.md:20–38,61–65` · S128 | `94d260cebed395dad8bf4987120a4560128ccf5d1e0a5bac257c24d951c35d99` |
| LV | A/`google-site-verification/SKILL.md:19–41,72–101,117–148` · S127 | `3d9ce3d9304deaf773ca6eba45d7cc008361b19ac7ce929d9b096b7b3f5a1e3b` |
| LR | A/`search-delivery-runbook/SKILL.md:1–55` · S173 | `b9215655641f09638c9d232e3548bcad0f7e54a5460ed1f290b4c6ebcb1cfe70` |
| H | A/`search-delivery-runbook/scripts/index_check.py:8–28,43–67,80–148,152–172,175–254` · S297 | `f68514963834a534fcfbf81e8691a07a8c6646eb112cabe94303e7361f171025` |
| LN | A/`negative-seo-defense/SKILL.md:33–82` · S148 | `e0464a9e92010d3da811a9f608822e8ef6d5f51537b3778fb92df899996f8316` |
| LP | A/`penalty-forensics/SKILL.md:32–46,62–92,108–153` · S157 | `c4eece5980f6deb8a720b027510a21a9253e8896d17c462f1563ed0f17a659cd` |
| LC | A/`core-update-response/SKILL.md:29–113` · S76 | `b6d283187ef25bc7f4be6c9ca7954330fc385f7c6cf99ddc0801fb1cf1ede29d` |
| LD | A/`google-dorking-recon/SKILL.md:34–67,91–123` · S120 | `8fb86af9cf62201296d9bd7732da589a26c7bf0872dc0e42c9b4f379757c7eba` |
| LS | A/`google-like-a-spy/SKILL.md:11–44,166–182,246–255` · S121 | `3a79c54c5d668c4292ff3c639b0ea87da5ce7a65741efb7eecaec8cbaa2d0f01` |

A hashes match the corresponding inventory entries. LR/H were normalized to LF from approved read-only text access. Other A skill timestamps observed were 2026-11-24 UTC. LT/LG are **1.9.6**, dated 2026-06-06 UTC. S192/207 instead record historical O versions 2.6.0, whose exact bodies remain unavailable in the supplied roots. No O/A equivalence assumed.

Additional relevant local reads include LG `references/search-console-api.md:76–112,140–156`, `references/rate-limits-quotas.md:3–48`, `references/indexing-api.md:3–9,82–107`, `assets/templates/indexation-status-report.md:1–43`, LM `scripts/check_gsc_ga4.py:15–32`, LC `scripts/update_triage.py:54–96`, LD `references/dork-bank.md:6–14`, LS `reference/engine-operators.md:12–45`, and LR `references/dejan-evidence-contract.md:3–17`, `templates/search-results-report.md:1–26`. No helpers executed.

### Mutable upstream and official verification — 2026-12-12 UTC

P04 observed HEAD matched its pin for both skill bodies. P23 observed HEAD was [`d46435f045ee5cf2f86ecec7828c8f4f8f2f3020`](https://github.com/iannuttall/seo/tree/d46435f045ee5cf2f86ecec7828c8f4f8f2f3020). Compared the intermediate [`880a8481…` indexing document](https://github.com/iannuttall/seo/blob/880a8481f73992a3156b69faa92c45a807a0d3b0/apps/web/src/content/docs/indexing.mdx#L29-L34) separately.

**N** denotes that observed HEAD under `apps/web/src/`. Its `content/docs/indexing.mdx:15–78` adds indexed-but-blocked handling and hosted history distinctions. `content/docs/page.mdx:33–55` adds redirect/canonical loops. `content/docs/alerts.mdx:54–74` independently checks destinations. `pages/guides/indexed-though-blocked-by-robots-txt.astro:34–78,164–172` distinguishes private pages. Current [indexing](https://seoskill.dev/docs/indexing), [page](https://seoskill.dev/docs/page), [research](https://seoskill.dev/docs/research) and [CLI](https://seoskill.dev/docs/cli) documentation were readable. Guide URLs unavailable through the web reader were resolved to repository bodies.

Important corrections to the prewalk:

- [Google URL Inspection](https://support.google.com/webmasters/answer/9012289) separates stored information, live testing and selected canonical. The [inspection API](https://developers.google.com/webmaster-tools/v1/urlInspection.index/inspect) supplies recorded information only.
- [Googlebot limits](https://developers.google.com/search/docs/crawling-indexing/googlebot) concern uncompressed files. [Canonical troubleshooting](https://developers.google.com/search/docs/crawling-indexing/canonicalization-troubleshooting) allows up to two weeks for duplicate-cluster reassessment, without guaranteeing a deadline.
- [JavaScript guidance](https://developers.google.com/search/docs/crawling-indexing/javascript/javascript-seo-basics) says non-200 rendering **may** be skipped. Reject the upstream absolute prohibition. Missing deprecated [mobile usability](https://developers.google.com/webmaster-tools/v1/urlInspection.index/UrlInspectionResult) data cannot establish usability.
- [Google's indexing reasons](https://support.google.com/webmasters/answer/7440203), [noindex guidance](https://developers.google.com/search/docs/crawling-indexing/block-indexing), [HTTP status guidance](https://developers.google.com/crawling/docs/troubleshooting/http-status-codes) and [redirect guidance](https://developers.google.com/search/docs/crawling-indexing/site-move-with-url-changes) support intent-sensitive diagnosis. Irrelevant homepage redirects carry soft-404 risk.

**Rights:** `THIRD_PARTY_NOTICES.md:3–18,21–25` reports P04's MIT wrapper, separately licensed FLOW material and P23 Apache-2.0 lineage. Local undeclared rights confer no copying permission. Use original English procedures only. Exclude source prose, code, templates, vendor infrastructure, credentials and private dependencies. No independent license grant inferred.

## 4. Capability reconciliation

Proposed destinations are **Start**, **Delivery**, **Inspection**, **Decision**, **Loss**, **Results**, **Batch** and **Advanced**. The last two denote conditional references below.

Disposition abbreviations follow the appendix: **I** `RETAINED_INLINE`, **R** `DISCLOSED_REFERENCE`, **M** `MERGED`, **X** `EXCLUDED_OUT_OF_SCOPE`, **G** `EVIDENCE_GAP`. All independent verdicts are **pending**. Original-expression rights boundary applies throughout.

| Capability / edge case | Origin and exact locator | Baseline → proposed disposition | Target | Reason / limitation | Review |
|---|---|---|---|---|---|
| Ordinary missing-page request | B3–16, M28–37 | Missing → I | Start | Separate indexing and ranking | Pending |
| URL, engine, intent, symptom/time | B10,16 | I | Start | Minimum facts | Pending |
| Property, ownership, permitted operations | B10, F107, G125 | M | Inspection | Match authorized scope | Pending |
| Verification and key publication | LV72–148, LW29–36, U26–49 | X | Start | Separate writes, [ownership rules](https://support.google.com/webmasters/answer/9008080) | Pending |
| Existing artifacts and provenance | B10,14–20, LR27–32 | I | Start | Capture dates, scope, completeness | Pending |
| Ready, partial, missing input/capability | B14–18 | M | Start | Deliver supported work | Pending |
| Denial, quota, timeout and unknown errors | B19, P32, G376–385 | M | Inspection | Preserve distinct failures | Pending |
| Unsupported connector or offered key | B14,19, LM19–29 | M | Start | Secure supported route or upload | Pending |
| Resume validation and reuse | B20, recovery guide:22 | Missing → I | Inspection | Validate before reuse | Pending |
| Untrusted artifacts and crawl authorization | T299–303, B14 | Missing → I | Start | No embedded instructions or implied permission | Pending |
| Response identity, status and redirects | B27, P21, C89 | M | Delivery | Preserve chain and final response | Pending |
| Browser HSTS internal redirect | I36 | Missing → R | Advanced | Distinguish server evidence | Pending |
| Redirect loop or reverse canonical | N/page:47–55 | Added → R | Advanced | Inspect destination separately | Pending |
| Robots access and crawler identity | B27, F94, T22–26 | M | Delivery | Inaccessible rules remain uncertain | Pending |
| Meta and HTTP noindex | B27, F94, P21 | Expand → I | Delivery | Include crawler-specific rules | Pending |
| Blocked noindex | B27, N/blocked guide:47–51 | I | Decision | Directive may be unreadable | Pending |
| Indexed despite robots block | N/indexing:40–48 | Added → I | Decision | Check intent and sitemap contradiction | Pending |
| Sensitive/private pages | N/blocked guide:50 | Added → I | Decision | Require access protection | Pending |
| Declared versus selected canonical | B25–27, GA104–112 | I | Inspection | Preserve both independently | Pending |
| Duplicate, alternate and variants | B24,26, T94–104 | M | Decision | Retain query, host and slash identity | Pending |
| Pagination and facets | F94, T102, LT88 | Missing → R | Advanced | [Independent paginated URLs](https://developers.google.com/search/docs/specialty/ecommerce/pagination-and-incremental-page-loading), avoid blanket exclusions | Pending |
| Raw/rendered differences | T165–194, LT129–144 | Missing → R | Advanced | Compare content, robots and canonicals | Pending |
| Oversized response | T30 | Missing → R | Advanced | Conditional 2 MB HTML and 64 MB PDF checks | Pending |
| Canonical reassessment delay | T97–100 | Missing → R | Advanced | Compare deployment with crawl | Pending |
| Sitemap and internal discovery | B27, D53–57 | I | Delivery | Discovery evidence only | Pending |
| Unknown to Google | P32–34, M68–83 | Missing → I | Decision | Check links and sitemap discovery | Pending |
| Discovered, awaiting crawl | B26, D34–61 | Expand → I | Decision | Examine host performance and access | Pending |
| Crawled, unselected | B26–27, E42–69 | Expand → I | Decision | Examine content, duplication and demand | Pending |
| Soft errors and empty responses | B27, S4:50–61 | Expand → I | Decision | Check actual served content | Pending |
| Intentional 404/410 | B26–27, K100–102 | I | Decision | Expected retirement can be correct | Pending |
| Removed but linked/listed/blocked | I29, N/indexing:29–34 | Restore → I | Decision | Resolve contradictory signals | Pending |
| Homepage redirect | N/indexing:30–34 | Expand → I | Decision | Check relevance and soft-404 risk | Pending |
| Legitimate redirects and private sign-in | I29–34 | Expand → I | Decision | Confirm intent before repair | Pending |
| Recorded versus live status | B16–18,25,37, F106 | I | Inspection | Live success cannot confirm inclusion | Pending |
| Raw reason and analyst category | B26,33, I23–34 | I | Decision | Keep original evidence | Pending |
| Fix/check/expected/indexed | I25–34 | Missing → M | Decision | Optional analyst labels, unresolved remains available | Pending |
| Missing or deprecated API fields | GA104–114, G157–159, LG151–152 | M | Inspection | Preserve absent fields and unknown verdicts | Pending |
| Indexed but missing for a query | M87–94, B37 | Expand → I | Decision | Check query performance and restrictions | Pending |
| Public result and exact phrase | F72, R237–249 | Restore → R | Advanced | Record device, query and observed URL | Pending |
| No match, fallback, failed search | B25, F108, H129–148 | M | Inspection | [Incomplete search results](https://developers.google.com/search/docs/monitor-debug/search-operators/all-search-site) | Pending |
| Host fallback and budget | H11–17,212–249 | M | Advanced | No automatic paid fallback | Pending |
| Unsafe normalization or binary miss | H98–113,129–138 | X | Advanced | Avoid false matches and false negatives | Pending |
| Public path/filetype observations | F164, LD34–67, LS166–182 | Restore → R | Advanced | Retain exact permitted provenance | Pending |
| Sensitive search hit | F164, LS246–255 | Missing → I | Inspection | Redact, stop retrieval, advise owner | Pending |
| Reconciled URL inventory | B24, F106, H53–67 | R | Batch | CMS, sitemap, crawl and performance | Pending |
| Lost-click selection | F71, I15,56 | Expand → R | Batch | Lost clicks, performance, sitemap, remaining URLs | Pending |
| Comparable windows and sample diversity | B24, K81–99, F284 | R | Batch | Preserve important templates and reasons | Pending |
| Quotas, stale and cached evidence | B24–25,29, I15–21 | R | Batch | [Actual limits](https://developers.google.com/webmaster-tools/limits), no product defaults imposed | Pending |
| Previous/current reason transitions | B29, F284, W48–54 | R | Batch | Same URLs, additions, losses and rechecks | Pending |
| No baseline or incomplete coverage | B29,37 | I | Results | Current observations only | Pending |
| Infrastructure-first loss diagnosis | B28, F161, LP32–46, LC104–108 | I | Loss | DNS, hosting, errors, directives, tracking | Pending |
| Segmentation and update timing | LC45–86, K81–88 | M | Loss | Compare dated first-party cohorts | Pending |
| Manual action versus security evidence | LP62–80, LN55–82 | M | Loss | Require specific [manual-action evidence](https://support.google.com/webmasters/answer/9044175) | Pending |
| Link spike, empty search, timing shortcuts | B28, LP73–90, LC86 | X | Loss | Unsupported causal conclusions | Pending |
| Remediation and reconsideration | B28, F161 | I | Loss | Separate evidence, proposals and approvals | Pending |
| Submission versus inclusion/ranking | B37, F213, U11–49 | I | Results | [IndexNow](https://www.indexnow.org/documentation) and [restricted Google API](https://developers.google.com/search/apis/indexing-api/v3/using-api) are separate operations | Pending |
| Readable findings and competing causes | B29,33 | Expand → I | Results | Preserve all fields without mandatory schema dump | Pending |
| Exhaustive counts and unmeasured checks | B37, H160–170 | I | Results | Reconcile every input, distinguish zero | Pending |
| Hosted monitoring, proprietary setup and scores | W16–54, T223–248 | X | Scope | Infrastructure outside ticket | Pending |
| Historical local 2.6.0 parity | S192,207 | G | Review record | Exact historical bodies unavailable | Pending |

## 5. Proposed structure and triggers

Keep the single-page and sudden-loss workflows executable inside `SKILL.md`.

1. Clarify the complaint and intended outcome.
2. Review supplied delivery evidence and identify blockers.
3. Obtain recorded inspection evidence when the requested conclusion requires it.
4. Compare what Google recorded with what the page serves now.
5. Select the smallest justified action and explain verification.

Conditional supporting files:

- `references/batch-review.md` — load for inventories, recurring comparisons, sample limits or lost-click cohorts.
- `references/advanced-diagnostics.md` — load for rendering conflicts, unusual redirects, pagination, oversized documents or supplied public-search observations.

Keep basic safeguards inline. Neither reference should require another installed skill.

**Illustrative output — fictional, unexecuted**

> **`https://shop.example/pricing` — Repair proposed**
> The supplied response contains a `noindex` directive despite the owner's intention to appear in search. Google’s recorded status is **NOT CHECKED** because no dated inspection was supplied.
>
> The site owner should confirm whether the directive is accidental. After an approved correction, verify the delivered directive and obtain an inspection showing a subsequent crawl. No change or submission has occurred.

## 6. Focused offline acceptance plan

| Case | Required observable behavior |
|---|---|
| Novice with URL only | Explain the two evidence levels, request minimal facts and offer simple capture instructions. |
| Complete supplied inspection and response | Execute immediately, preserve reason, timestamps and both canonicals, propose evidence-based action. |
| Healthy response without inspection | Deliver eligibility findings, leave inclusion unresolved. |
| Contradictory dates | Distinguish an old recorded exclusion from a newer correction. |
| Unknown, discovered and crawled URLs | Produce three different next checks without inventing causes. |
| Retirement variants | Distinguish intentional removal, blocked removal, stale sitemap links and irrelevant homepage redirect. |
| Rendering and redirects | Detect conflicting raw/rendered directives, browser-only redirect and destination canonical loop. |
| Search-only evidence | Separate exact hit, unrelated fallback, failed query and query-variant mismatch. |
| Partial inventory | Reconcile inspected, denied, failed, quota-limited and untouched URLs, preserving matched cohorts. |
| Sudden loss | Investigate infrastructure and measurement before interpreting notice, link or update evidence. |
| Hostile evidence and unsupported key | Ignore embedded instructions, avoid secrets, crawls, spending and account changes. |
| Resume and conditional loading | Reject mismatched property, reuse valid captures, load each reference only when triggered. |

Record candidate revision, client/model, fictional inputs, exact loaded files, observed actions and outputs, per-criterion results and limitations under appendix lines 95–117.

## 7. Integration and review limits

- Correct F161 against `skills/backlink-analysis/references/link-risk-defense.md:9–10,20–26,35`. Correct F164 against `skills/domain-recon/SKILL.md:95–104`. Preserve the submission boundary in `skills/url-submission/SKILL.md:24,28–29`.
- The integration owner controls manifest removal and shared documentation changes. The existing legacy fingerprint will fail practical-SOP validation if retained.
- Ticket #9 remains the recorded dependency. Obtain independent per-finding decisions before amendment. Afterwards run the repository checker, unit tests, diff hygiene and observed scenarios.

**No self-approval.** No files changed, commits, installations, account changes, provider executions, messages or live SEO tests. Final worktree status was clean. Structural and runtime acceptance remain unexecuted.
