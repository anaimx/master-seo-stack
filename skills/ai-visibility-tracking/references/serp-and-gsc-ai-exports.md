# SERP AI Overviews, PAA captures, and Google Search Console Generative AI exports

Use this reference when auditing supplied Google SERP / AI Overview exports, People Also Ask (PAA) answer captures, or Google Search Console Generative AI performance and Insights exports.

## 1. SERP AI Overview and feature exports

1. **Preserve full observation context:** Record literal query, market/country, language, device, coordinates/location, capture timestamp, and provider/tool identity.
2. **Separate organic rank from absolute block position:** Keep **`rank_group`** (position among organic web results only) strictly separate from **`rank_absolute`** (position counting all SERP blocks including ads, AI Overviews, PAA, local packs, and video blocks). Never report `rank_absolute` as organic rank.
3. **Preserve exact feature states and destinations:**
   - Record AI Overview / AI feature status distinctly as `present`, `absent`, or `unavailable` (failed/partial capture).
   - Record sponsored blocks separately from organic and AI-cited links.
   - Keep exact resolved destination URLs distinct from wrapped redirect hints (such as `google.com/goto?...`) or truncated breadcrumbs — unresolved wrappers stay **`unresolved` / `NOT CHECKED`**, never guessed as canonical URLs.
4. **Preserve near-query literal boundaries:** Keep closely related query variants separate; textual similarity does not establish identical search intent or interchangeable SERP features.
5. **Failure, privacy, and billing hygiene:**
   - Failed, timed-out, `quota_exhausted`, or partial provider reports stay `unknown` / `NOT CHECKED`, never `absent`. Never suggest VPN or session rotation to evade throttling or bot controls.
   - **Scrub echoed credentials:** If a saved third-party SERP provider JSON echoes an `api_key` inside `search_metadata` or request parameters, flag it immediately and instruct the owner to scrub the key before storing or sharing the file (never echo the raw secret back in full).
   - When provider billing metadata is audited alongside captures, verify cost against actual account-balance deltas where supplied rather than assuming per-call estimates are exact.

## 2. People Also Ask (PAA) answer captures

1. **Separate question-only lists from expanded answers:** Some providers return only PAA question strings while others expand answer bodies and cited sources. **PAA questions can be compared across providers, but expanded answer bodies cannot** be treated as comparable across different providers or extraction methods.
2. **Reject UI-label-only placeholders:** If a captured PAA answer field contains only a localized UI marker (such as `"AI Overview"` or `"Featured snippet"`) with no actual answer body text, treat the answer text as **`unavailable` / `NOT CHECKED`** — never fill it in by copying meta descriptions or guessed text from the linked source page.
3. **Check entity, language, and jurisdiction match:** Verify that the cited source actually matches the query's entity, language, and market. If a PAA citation points only to a bare homepage rather than a specific supporting page, label it as a **domain-level mention** rather than page-level claim proof.

## 3. Google Search Console Generative AI and Insights exports

Follow verified official Google Search Console behavior (checked `2026-12-06 UTC`; always confirm current official Google documentation if Google updates these reports):

1. **Generative AI performance report (Search)** — see Google's [Generative AI performance report (Search)](https://support.google.com/webmasters/answer/16984139?hl=en) and [AI optimization guide](https://developers.google.com/search/docs/fundamentals/ai-optimization-guide):
   - **Scope:** Covers Search **AI Overviews** and **AI Mode** only. It does **not** include Search Labs experiments or the standalone Gemini app (Discover generative AI features have a separate report).
   - **Metrics:** Reports **Clicks, Impressions, and CTR** only — there is **no average position metric**.
   - **Dimensions & filters:** Supports **Pages, Countries, Dates (Pacific Time), and Devices** — there is **no individual Queries tab** in this report. Filter scope distinguishes **`Web: text-based`** vs **`Web: multimodal`**.
   - **Never sum with Web Performance impressions:** Generative AI data is a **subset drawn from the Web search type** in the Search Performance report. Adding Generative AI impressions to Web Performance impressions double-counts the same traffic.
   - **Property-vs-page aggregation discrepancy:** The summary chart and Country/Device/Date tables aggregate by **property**, whereas the **Pages** table aggregates by **canonical URL after redirects**. Chart totals can therefore differ legitimately from the sum of rows in the Pages table — do not treat that difference as a corrupted export.
   - **Preliminary data & export quirks:** Recent dotted-line points on the chart represent **preliminary data** that can still change. Standard UI exports cap at **1,000 rows**, and displayed unavailable markers (`~` or `-`) export as `0` in CSV/sheets — interpret exported zeros with source context rather than assuming measured zero.
2. **Insights report (query groups)** — see Google's [Insights report help](https://support.google.com/webmasters/answer/16308503?hl=en):
   - The *Search generative AI features* card surfaces top, trending-up, and trending-down **query groups** with Impressions and 5-segment **Impression share** bands (`0–20%`, `20–40%`, `40–60%`, `60–80%`, `80–100%`) only for groups reaching at least 100 impressions.
   - Note that Google's automated query-group and branded/non-branded classifications are AI-grouped summaries, not exact raw query logs.
3. **Missing AI rows and Search generative AI inclusion control** — see Google's [Search generative AI control help](https://support.google.com/webmasters/answer/16908024?hl=en):
   - If a site has no Generative AI performance report or zero rows, common causes are insufficient impression volume or exclusion under **`Settings > Search generative AI`** (`Include`, `Exclude`, or `Inherit control from parent`).
   - **Inheritance & propagation:** Child properties inherit from the closest manually configured parent (defaulting to the top-level domain), and changes take **1–2+ days** to propagate.
   - This setting applies to AI Overviews, AI Mode, and Discover generative AI features; it does **not** control AI model training (`Google-Extended`) or general Google Search indexing (`noindex`).
4. **Search Console API boundary (verified `2026-11-16 UTC`):**
   - Current official [Search Console API `searchanalytics.query`](https://developers.google.com/webmaster-tools/v1/searchanalytics/query) documentation lists `discover`, `googleNews`, `news`, `image`, `video`, `web`, and `webMultimodal` for `type` and documents **no dedicated Generative AI `type` or dimension** (while `searchAppearance` values depend on live API enumeration / current documentation).
   - Direct users to the documented Search Console UI export rather than assuming undocumented API fields or menus, and re-verify current official API docs before recommending programmatic retrieval.
