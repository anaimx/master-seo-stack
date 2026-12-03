---
name: gsc-opportunities
description: Find Search Console CTR, striking-distance, decay, query-page overlap or update-correlated opportunities from comparable exports.
---

# GSC opportunities

Diagnose first-party search opportunities at their actual row grain.

## Required inputs
Exact verified property/scope and allowed analysis; export date and data finality; date windows/timezone; search type; dimensions and filters including country/device/query/page/search appearance; clicks, impressions, CTR and position where supported; row limit/pagination/suppression; brand matcher; actual change dates; page/inventory and inspection evidence if supplied.

## Procedure
1. **Qualify the export.** Record property prefix/domain meaning, engine, search surface, grain, filters and complete/capped status. Query-dimension rows can omit anonymized queries and need not equal property totals; some surfaces do not support query/position. AI page CSV is not web performance or an assumed AI-query API. Keep fresh/cached inspection timestamps distinct from live page captures.
   For supplied query/page filters retain operator and literal pattern, include/exclude logic and case behavior. If a documented regex filter uses RE2, avoid unsupported lookaround/backreferences; test the intended matcher against supplied positive/negative rows before trusting the filtered cohort. An escaped brand literal differs from a regex alternation; preserve the exact definition across periods. Current official search-type/dimension/filter support controls any separately approved export request.
2. **Calculate correctly.** Use summed clicks/summed impressions for CTR; zero impressions gives undefined CTR, not zero performance. Aggregate compatible positions using impressions when appropriate and disclose its descriptive nature. Do not average row CTRs or merge incompatible query/page totals. Preserve measured zero versus absent/error rows and reconcile returned/paginated counts.
3. **Define candidate bands before selecting.** Use business-relevant minimum observation and position/CTR bands as disclosed proposals. Quick wins, striking-distance, second-page and low-CTR candidates are different lists. Build an own-site CTR comparator within similar position/device/country/brand/surface cohorts only when enough comparable evidence exists; no universal CTR or uplift threshold. Inspect SERP type/features and title relevance before recommending a snippet change.
4. **Diagnose decay and daily drops.** Compare matched final windows, actual live dates, weekdays/seasonality and page/query cohorts. Split click loss into impression/demand, CTR and position context; inspect indexing, SERP features and instrumentation as alternatives. Official update dates may establish timing, not cause. Sudden daily anomalies require coverage checks and [traffic anomaly review](references/traffic-anomalies.md), not accusations or panic rewrites.
5. **Review query-page overlap.** Group compatible query rows by exact competing URLs and time. Determine whether they serve distinct tasks or represent unstable ownership; impressions overlap alone is not harmful cannibalization. Inspect page purpose/SERPs and preserve valuable content before proposing improve/consolidate/defer. Do not merge solely because two URLs rank for a term.
6. **Find useful omissions and tracked-query detail.** Inspect high-value actual page queries not answered on-page, validating business fit and natural placement rather than exact-phrase stuffing. Join tracked-query clicks/impressions/top countries/pages only at matching context; provider rank is not Google click evidence and a visits label is not GA4 sessions. Zero provider demand with positive GSC impressions is compatible evidence, not proof either source failed.
7. **Prioritize a bounded change.** For every candidate include query/page, opportunity family, denominator/window, evidence, counterevidence, expected observation, action/owner and recheck window. Inspection reason changes/lost-click priority need exact URL and fresh evidence; a normal removed URL does not imply redirect-to-home. Complete when every supplied row has a disposition and the next action is defensible or deferred precisely.

## Output and missing data
Return opportunity tables by family, calculation/coverage notes, matched-window comparison, page ownership decisions and exact missing exports. No property authorization means supplied-data analysis only, not profile selection. Missing final windows blocks before/after conclusions; missing SERPs makes intent/snippet advice provisional. Submission accepted, indexability and indexed state must never be reported as the same result.
