# Competitor cohort selection

Use this reference only when choosing or auditing competitor operators from SERP captures.

Required inputs for a measured cohort: objective, target market/languages, literal broad nonbrand buying/service queries, capture depth/time/device/engine, ordered destination evidence, actor identity, and explicit platform exclusions. Without actual SERP captures, return only a **proposed / unverified** competitor list — never measured market leaders.

## 1. Set eligibility rules before looking at favored companies

1. **Define inclusion and exclusion rules upfront:** Specify fulfillable offer/service area, language, and platform class before inspecting any preferred competitors.
2. **Exclude non-operator platforms cleanly without hiding them:** Directories, marketplaces, aggregators, OTAs, social platforms, and government sites can be excluded from an *operator* comparison cohort, but must remain disclosed as observed SERP competitors for visibility.
3. **Never define cohort membership by shared backlink intersection:** Selecting only companies that share referring domains with one chosen competitor conditions the sample on the hypothesis being tested and systematically drops the true market leader.
4. **Treat a user-named competitor as a hypothesis, not a verified leader:** Test named examples against the same query universe as every other observed actor.

## 2. Build the language-separated query-by-actor table

1. **Use broad nonbrand buying/service queries separated by language:** Keep each language's query set and denominator separate (for example, `en` vs `ms`). Show a combined multi-language breadth **only** with explicit query weights and without claiming disjoint-language queries measure the same population.
2. **Resolve real destinations and never read truncated JSON:** Assign rows to actors only from actual resolved destination URLs — unresolved redirect wrappers stay `unknown`. Never infer ranks or missing entries from truncated JSON dumps.
3. **Count at most once per query per actor for BOTH breadth AND page-one hits:**
   - **Breadth** = eligible queries where the actor has at least one result within captured depth, divided by comparable captured queries.
   - **Page-one hits** = eligible queries where the actor has at least one observed result in positions `1–10` (requiring capture depth `>= 10`; if depth is `3`, label it **top-three coverage**, never page-one coverage).
   - **Multiple URLs from the same actor on one query count at most once for breadth AND at most once for page-one hits** (you may log extra URLs in a separate note, but never double-count query-level breadth or page-one hits).
4. **Distinguish missing capture from absent-within-depth:** Failed, timed-out, or `quota_exhausted` queries stay `NOT CHECKED` outside the measured denominator rather than zero presence.

## 3. Audit outliers, authority metrics, and study design limits

1. **Run the omitted-leader outlier check:** Inspect the strongest observed actor in the captures. If an unexamined actor repeatedly ranks at the top, add it to the cohort — or record a defensible business-scope exclusion (such as wrong offer or geography) and withdraw any unqualified "market leader" claim.
2. **Check the outgoing subject on swaps:** When replacing a previously studied competitor with a new one, measure and record the outgoing subject's actual performance rather than dropping it silently.
3. **Keep provider authority separate and honest:** Report breadth, page-one/top-depth hits, and provider authority side-by-side.
   - Missing authority lookup stays **`unknown` / `NOT CHECKED`**, never `0`.
   - Provider authority is a modeled metric — **never** use low authority to exclude an observed market winner, and **never** claim that high authority with weak breadth proves "bought" or legacy authority.
   - **SERP rank and visibility are not client-delivery quality** (ranking first proves search visibility, not service outcomes).
4. **Enforce the observational vs causal design gate:**
   - Observational competitor cohorts cannot establish *why* an actor ranks or prove causal lift.
   - Causal intervention requires a controllable property, and same-domain control pages can suffer site-wide contamination and are not automatically independent.
   - A small 6–10 query sample is not automatically representative of the full market — state capture limits and what broader evidence would change the cohort.
