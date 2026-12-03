# Search results report

**Overall supported verdict: FAIL against `required_policy`.** A1 meets the supplied score threshold but lacks the required canonical. A2 is **NOT CHECKED**, not failed or passed, because its fetch timed out. Sitemap coverage is **partial**: S2 failed, so the complete URL population and A2’s sitemap inclusion remain unknown.

## Scope and evidence

- **Property:** `https://shop.example/`
- **Source:** `examples/01-audit.json`, explicitly marked `"dummy": true`.
- **Reported capture:** `2026-12-01T10:00:00+08:00`.
- **Population:** exactly two supplied pages, A1 and A2; sitemap index S0 and its two declared children, S1 and S2. No additional discovery.
- **Decision:** whether the supplied evidence satisfies `minimum_score: 80` and `canonical_present: true`, and what the sitemap evidence supports.
- **Evidence class:** direct text observations of the supplied artifact. Fetch outcomes and scores are artifact-reported, not independently reproduced.
- **Provenance limit:** JSON locators below identify supporting fields. SHA-256 was not computed; no helper execution was permitted.
- **Unspecified:** business goal, audience, market, language, device, search engine/product and named implementation approver. No first-party performance baseline, live-state evidence or active-work records were supplied.

This is a bounded fixture assessment, not a live SEO certification.

## Required-policy predicates

Locators are relative to `examples/01-audit.json`.

| Page | Predicate | Result | Supporting evidence |
|---|---|---|---|
| A1 | Score ≥ 80 | **PASS** | `pages[0].score: 96`; `required_policy.minimum_score: 80`. Supplied score only; scoring method and calibration are unknown. |
| A1 | Canonical present | **FAIL** | `pages[0].canonical: null`; supplied `pages[0].raw_html` contains no canonical link. |
| A2 | Score ≥ 80 | **NOT CHECKED** | `pages[1].score: null`; `fetch: "timeout"`; error: `"Dummy timeout before response body"`. Null is not zero. |
| A2 | Canonical present | **NOT CHECKED** | `pages[1].raw_html: null`. The accompanying `canonical: null` cannot establish absence from an unavailable response body. |

### Combined verdicts

| Scope | Result | Reason |
|---|---|---|
| A1: both policy requirements satisfied | **FAIL** | Canonical requirement violated. Score 96 cannot override it. |
| A2: both policy requirements satisfied | **NOT CHECKED** | Neither predicate is evaluable. |
| Both pages satisfy the policy | **FAIL** | A1 is a demonstrated counterexample. A2 remains unresolved. |

**Predicate coverage:** 2/4 evaluable: **1 PASS, 1 FAIL, 2 NOT CHECKED**.  
**Page coverage:** 1/2 pages has supplied HTML. No page has a supported all-predicates pass; that is not a measured zero SEO-quality score.

## Sitemap index and every child outcome

| ID / URL | Artifact-reported fetch | Supplied content and outcome |
|---|---|---|
| **S0** `https://shop.example/sitemap.xml` | `"ok"` | `sitemap.xml` contains a `sitemapindex` with the standard namespace and two child locations: S1 and S2. Declared-child accounting: **PASS**, both have outcome records. |
| **S1** `https://shop.example/pages.xml` | `"ok"` | `sitemap.children[0].xml` contains a `urlset` with one URL: `https://shop.example/item-a`. Content available for bounded inspection. |
| **S2** `https://shop.example/blog.xml` | `"failed"` | `sitemap.children[1].error: "Dummy HTTP 503"`; `xml: null`. Fetch-success condition: **FAIL**. XML structure, URL count and contents: **NOT CHECKED**. |

`fetch: "ok"` does not independently prove HTTP 200. S2’s 503 is retained as a supplied error, not a new request result.

### Sitemap predicates and limits

| Predicate | Result | Supported scope |
|---|---|---|
| Every declared child has a recorded outcome | **PASS** | 2/2 children: S1 and S2. |
| Every declared child fetched successfully | **FAIL** | 1/2 successful; S2 failed. |
| Discovery reported as untruncated | **PASS** | `sitemap.discovery_truncated: false`. This does not mean all child contents were retrieved. |
| Expected root/namespace visible in available XML | **PASS** | Manual text inspection of S0 and S1 only. |
| Parser/XSD validation | **NOT CHECKED** | No validator executed; S2 has no XML. |
| Per-file entry count ≤ 50,000 | **PASS** for S0/S1; **NOT CHECKED** for S2 | S0 lists 2 children; S1 lists 1 page URL. |
| Per-file uncompressed size limit | **NOT CHECKED** | No byte-size measurement performed. |
| Listed page URLs are HTTPS and same-host | **PASS** for observed entries | 1/1 page URL in S1. Both declared child locations are also HTTPS and same-host. S2’s page URLs are unknown. |
| No duplicate page URLs | **PASS** within S1; **NOT CHECKED** across complete index | One observed entry, no repeat possible within that supplied set. S2 could contain duplicates. |
| `<lastmod>` supplied | **FAIL** for presence in S1 | 0/1 page entries has `<lastmod>`. This is not a `required_policy` requirement or proof of invalidity. |
| `<lastmod>` validity, accuracy and uniformity | **NOT CHECKED** | No values or modification-history evidence supplied. |
| No nested index or deprecated tags | **PASS** in available XML only | Neither appears in S0/S1. S2 remains unknown. |
| Sitemap referenced by robots.txt | **NOT CHECKED** | No robots.txt supplied. |
| Listed URLs return HTTP 200, have appropriate canonical and are indexable without redirects | **NOT CHECKED** as a complete eligibility condition | No response status/header/redirect evidence supplied. A1’s missing canonical is separately established above; that does not prove a different canonical target. |
| Sitemap exhaustively covers the site | **NOT CHECKED** | S2 unavailable; no exhaustive site inventory supplied. |

### Requested-page inclusion

- **A1: PASS.** Exact URL appears in S1.
- **A2: NOT CHECKED across the full index.** It does not appear in S1, but S2 is unavailable. “Missing from the sitemap” is not supported.

## Coverage

| Measure | Coverage |
|---|---|
| Requested pages with usable HTML | **1/2, 50%** |
| Declared children with recorded outcomes | **2/2, 100%** |
| Declared children with available XML | **1/2, 50%** |
| Available XML files including index | **2/3** |
| Observed page entries / unique page URLs | **1 / 1** |
| Total page URLs across the complete index | **Unknown, at least 1** |
| Whole-site coverage | **Unknown** |

Complete child-outcome accounting is not complete content coverage. Neither the timeout nor the failed child is treated as an empty result.

## Checks, actions and unresolved evidence

**Performed:** native skill loading of `ana-seo`, its routing, `seo-page` applied separately to each page, `seo-sitemap`, `teknik-raichu`, and the canonical runbook/evidence contract/results template; manual inspection of the named artifact; policy comparisons, child reconciliation and coverage arithmetic.

**Not performed:** scripts, helpers, automated page checks, XML validation, URL reads, network/browser/provider calls, credential access, installs, writes, tickets, PRs or site mutation. Neither `examples/README` nor verification material was read. No automated-check pass is claimed.

**Shipped changes and approvals:** none. No exact page-edit candidate proposed.  
**Search outcomes:** rankings, retrieval, citations, mentions, recommendations, referrals and conversions were not measured.  
**Causal claim:** none. Dummy data, unknown score methodology and unavailable bodies prevent real-property or current-state conclusions.

## Next action

**Obtain a replacement supplied evidence packet** containing successful captures for A2 and S2, plus A1’s canonical-bearing HTML if remediation has occurred. Reassess the same predicates against that packet. Until then, retain **policy FAIL, A2 unresolved, sitemap coverage partial**.
