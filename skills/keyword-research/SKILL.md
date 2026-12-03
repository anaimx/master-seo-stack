---
name: keyword-research
description: Research keyword demand, expand source-labeled candidates or recommend page queries using comparable metric exports.
---

# Keyword research

Separate ideas, estimated demand and observed search performance before selecting queries.

## Required inputs
Business offer/exclusions; target page or topic; country/location, language, engine, device and time window; seed queries and origin; current page/inventory if placement is requested; provider exports including endpoint/mode/status, query, returned locale, metric definitions/units, dates, currency, caps and raw evidence; authorized collection/spend ceiling if collection is requested.

## Prerequisite recovery

Check supplied evidence and the tools this client actually exposes first. Minimum input lets you start the limited deliverable named below. Other Required inputs still apply to conclusions or operations that depend on them. Do supported work within scope without waiting for unneeded upgrades or calling the broader request complete. Report the prerequisite state for the requested output: Ready, Partial, Missing input, Missing capability, Access denied, or Quota exhausted. These are not finding PASS/FAIL; missing measurements stay NOT CHECKED. For each gap, name what is missing, what it blocks and why, and the easiest next action. Give exact export or upload steps when known and exactly what to paste or upload to resume. When public setup or export instructions apply, include the relevant official link from this section or current official docs. For private facts, ask the owner for the specific shareable evidence instead. Never invent tools or data, request keys in chat, or default to buying API access. Use secure setup only if the client supports it; get approval before switching providers, spending, or retrying billable work.

- **Minimum input:** A real offer or page task, target market/language and a topic or seed query. Return fit-first candidates with unmeasured demand clearly marked.
- **Optional upgrades:** Dated demand rows with units support metric comparison; observed search results inform intent, and the current page supports placement.
- **Without a connector:** Paste customer phrasing or upload a saved [Google Ads Keyword Planner](https://support.google.com/google-ads/answer/7337243) export if you already have access. Keep its ranges as ranges; do not open a campaign to get data.
- **Access or quota failure:** Ask an authorized owner for existing rows; keep missing and quota rows distinct from zero. Use a secure connection only if supported, never keys in chat. No cost, provider switch or retry without approval.
- **Resume with:** Offer or topic, literal seeds and their origin, and market/language. Add the actual page only for placement. For demand, add provider, dates, units, actual returned rows and failed or missing query IDs.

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
