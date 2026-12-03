---
name: keyword-research
description: Research keyword demand, expand source-labeled candidates or recommend page queries using comparable metric exports.
---

# Keyword research

Separate ideas, estimated demand and observed search performance before selecting queries.

## Required inputs
Business offer/exclusions; target page or topic; country/location, language, engine, device and time window; seed queries and origin; current page/inventory if placement is requested; provider exports including endpoint/mode/status, query, returned locale, metric definitions/units, dates, currency, caps and raw evidence; authorized collection/spend ceiling if collection is requested.

## Procedure
1. **Define the candidate boundary.** Start with buyer jobs and fulfillable supply. Expand seeds with supplied query logs, related searches, PAA, competitor rows and transparent entity/modifier combinations. Preserve literal queries and observed/derived/synthetic origin per row. Generated combinations are candidates, not measured searches; do not silently collapse near-query wording or language cohorts.
2. **Verify the metric family.** Keep Ads ideas separate from historical metrics, Google from Bing, Trends normalized interest from search counts, AI-query demand from web demand, paid competition from organic KD, CPC from revenue and GSC impressions from market volume. Ads low-spend ranges stay ranges; rarely-served is a status requiring diagnosis, not permission to broaden matching or mutate campaigns. Record provider definition, unit, window and market for every field.
3. **Reconcile provider evidence.** Count submitted unique queries, returned query records, duplicates, no-data, denied, quota/error and missing rows. HTTP success can contain task errors; retain envelope/task status, task ID, mode (sandbox/live/database), cost units and raw capture. Sandbox examples are not market evidence. Zero returned volume remains provider zero even when GSC impressions are positive; no-row and quota failures remain unknown, not zero or proof of a provider bug. Never blind-retry a billable request.
4. **Join without changing identity.** Join only compatible query/market/language/window records, preserving source row IDs and many-to-one ambiguity. Page organic exports, SERP competitor exports and demand tables have different grains; traffic share cannot replace volume. Automotive registrations require exact maker/model/fuel/period rules in [automotive data joins](references/automotive-data-joins.md); registrations are not queries or unique buyers.
5. **Prioritize with business and intent.** Review actual page purpose and observed SERPs where available. Select a primary query task and supporting variants that fit the offer, audience and page type. Consider measured demand, seasonality, commercial fit, competing pages and real proof. Explain rejected retail/geographic/variant candidates. Any weighted score, CPC×volume proxy or sample floor is a disclosed proposal, not a validated ranking or profit rule.
6. **Return a page shortlist or research table.** For page recommendations include exact title/H1/section placement, current owner, alternatives and rationale. Do not keyword-stuff or require density. Unsupported intent labels stay hypotheses. If procurement is in scope, compare eligible feature-equivalent routes using [provider workload costs](references/provider-workload-costs.md), not headline prices.

## Output
Rows: candidate_id, literal_query, origin, source/row_id, market/language/engine, time/window, provider_state, volume or range, CPC/currency, paid_competition, organic_KD, AI_demand, GSC_clicks/impressions, intent evidence, business fit, owner/placement, decision/reason and unknowns. Include submitted/returned/status counts and a source-semantics dictionary.

## Validation and missing data
Every supplied query gets a disposition. Validate same-record joins and units before scoring. Missing metrics still allow a fit-first provisional shortlist; missing SERPs prevent a measured intent/cluster claim. No collection permission means export request only. Current official endpoint fields, location identifiers, eligibility, tariffs and quotas must be checked before any separately approved request; no connector is required by this method.
