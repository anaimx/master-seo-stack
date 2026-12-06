# Competitor cohort qualification from SERP captures

Read this reference **only** when building, auditing, or correcting a competitor cohort from SERP captures.

**Minimum evidence for a measured cohort:** Business objective, target market, buyer segment, language(s), literal broad nonbrand buying/service queries, capture depth/time/device/engine, ordered resolved destination evidence, actor identity, and explicit platform exclusion rules. Without real SERP captures, return only a **proposed / unverified** competitor list — never measured market leaders.

## 1. Set eligibility rules before inspecting preferred competitors

1. **Define inclusion and exclusion rules upfront:** Lock fulfillable offer, target geography, buyer segment, language, and excluded platform classes before inspecting any preferred companies.
2. **Exclude non-operator platforms transparently:** Directories, marketplaces, aggregators, review boards, social platforms, and government portals may be excluded from an *operator* cohort, but must remain explicitly disclosed as observed SERP competitors.
3. **Never gate cohort membership by backlink intersection:** Restricting candidates to domains sharing referring domains with one chosen competitor biases the sample and systematically drops real market leaders.
4. **Treat user-named competitors as hypotheses:** Test named rivals against the exact same query universe and denominators as every other observed actor.

## 2. Build the language-separated, single-counted query-by-actor table

1. **Keep languages, markets, and buyer segments strictly separate:** Run broad nonbrand buyer queries per language (for example, `en` vs `ms`) and preserve separate denominators. Never pool disjoint languages, geographies, or buyer segments into one unweighted cohort score.
2. **Verify resolved destination URLs and never read truncated JSON:** Assign rows to actors strictly from actual resolved destination URLs — unresolved redirect wrappers stay **`unknown`**. Never infer ranks, missing entries, or cohort totals from truncated JSON dumps.
3. **Count each actor at most once per query for BOTH breadth AND page-one hits:**
   - **Breadth** = eligible comparable queries where the actor has at least one result within captured depth, divided by comparable captured queries (`numerator / n`).
   - **Page-one hits** = eligible comparable queries where the actor has at least one observed result in positions `1–10` (requiring capture depth `>= 10`).
   - **Capture-depth honesty:** If capture depth is `< 10` (for example, top `3` or top `5`), label the metric **`top-3 coverage`** or **`top-5 coverage`** — never page-one hits.
   - **No multi-URL double-counting:** If one actor ranks with two URLs on the same query (for example, `#1` and `#4` on `Q2-EN`), count that actor **once (not twice)** for breadth AND **once (not twice)** for page-one hits. Log extra URLs in a separate note if useful.
4. **Keep failed or blocked queries outside the measured denominator:** Timed-out, failed, `access_denied`, or `quota_exhausted` queries stay **`NOT CHECKED`** outside the comparable denominator — never fold them into zero presence.

## 3. Audit outliers, swaps, authority metrics, and study design limits

1. **Run the omitted-leader outlier check:** Inspect the strongest observed operators across the captures. If an unexamined operator repeatedly ranks near the top, restore it to the cohort — or document a defensible business-scope exclusion (wrong offer, geography, or buyer segment) and withdraw any unqualified "market leader" claim.
2. **Measure the outgoing subject on cohort swaps:** Whenever replacing a previously studied competitor with a new candidate, record the outgoing subject's actual measured performance rather than dropping it silently.
3. **Keep provider authority separate and honest:**
   - Report breadth, page-one/top-depth hits, and provider authority side-by-side. Do **not** auto-spend on authority lookups without explicit authorization.
   - Missing or `null` authority stays **`unknown` / `NOT CHECKED`**, never `0`.
   - Provider authority is a modeled estimate: **never** exclude an observed search leader because of low authority, and **never** claim that high authority paired with low breadth proves "bought" or legacy authority.
   - **SERP rank is not client-delivery quality:** Ranking first demonstrates search visibility, not service outcomes or customer satisfaction.
4. **Enforce the observational vs causal design gate:**
   - Observational competitor cohorts cannot establish *why* an actor ranks or prove causal lift from copying its tactics.
   - Causal tests require a controllable property, and same-domain control pages can suffer site-wide contamination and are not automatically independent.
   - Small query samples (for example, 4–10 queries) are not full-market proof — state sample limits and what broader captures could change the cohort.

## Cohort qualification exit checks

- [ ] Platform exclusions and business-scope rules were declared upfront, with excluded platforms still disclosed as visible SERP competitors.
- [ ] Zero backlink-intersection gating and zero low-authority exclusion; any omitted top-ranking operator was restored or explicitly excluded with scope limits.
- [ ] Every language/market/buyer segment has its own denominator; failed/timed-out queries stay `NOT CHECKED` outside the denominator; unresolved redirect wrappers stay `unknown`.
- [ ] Every actor is counted at most once per query for both breadth and page-one/top-depth hits; depth `< 10` is never called page-one.
- [ ] Missing authority stays `unknown` (never `0`), zero bought-authority or delivery-quality overclaims appear, outgoing swap subjects are measured, and observational vs causal limits are stated explicitly.
