---
name: organic-analytics
description: Analyze organic outcomes, tracking coverage, scroll/form funnels or GA4-to-Ads attribution using provider-defined exports.
---

# Organic analytics

Keep acquisition, collection, processing and real business outcomes separate.

## Required inputs
Provider/project/property/stream/domain; event/metric definitions and source grain; time/window/timezone/finality; URL/referrer/UTM and channel rule; country/device/host filters; consent and collection coverage; distinct-user/session identity rule; raw exports/status/caps; conversion definitions and backend outcome records if available; allowed actions. [Provider export semantics](references/provider-export-semantics.md) defines accepted supplied-export fields.

## Procedure
1. **Qualify each source.** Keep GSC/Bing search metrics, GA4/Clicky/Simple Analytics traffic and supplied PostHog/custom events separate. A provider label such as visits must be defined before use. PostHog is an accepted supplied-export shape, not an asserted native connector. Different engines, windows and search surfaces do not form one comparable total. GSC clicks are not sessions and cannot identify user journeys.
2. **Audit measurement coverage.** Check actual domain/property/stream, consent states, host filters, tag/event duplication, event introduction dates, custom-dimension availability and reporting lag. Distinguish configured script/import, client dispatch, receiver processing, report population and attributed event. A network request or realtime display does not prove historical processing or correct attribution; no write, linking or property creation is implied.
3. **Define organic segments.** Apply explicit session/user/event acquisition scope and recorded channel/referrer rules. Separate brand/nonbrand definitions, market/device/engine and web/image/video/Discover. Observed AI referrers need actual referrer evidence; Direct is not assumed AI traffic. URL normalization and identity joins must retain ambiguity and consent-related missingness.
4. **Map business outcomes.** Separate content view, voluntary CTA, subscriber/lead, stored deduplicated lead, qualified/contacted outcome and sale/revenue. Per-post UTM and landing route can support association, not deterministic attribution when identity is missing. Returning-reader/newsletter/subscriber definitions must be measured; a proposed Favorites script requires current documentation, privacy/consent approval and readback, not installation by default. Deposits/leads are not commission revenue.
5. **Interpret scroll correctly.** Require exact event/percent parameter, event versus unique-user denominator and coverage window. Default enhanced-measurement scroll does not supply arbitrary 25/50/75 milestones. Cumulative thresholds overlap and repeated events are not exclusive reach buckets. A missing intermediate milestone or inverted counts is degraded evidence; trailing omitted zero requires verified complete reporting. Zero recorded scroll does not establish immediate bounce or weak copy.
6. **Diagnose forms and Ads separately.** Use [form funnel diagnostics](references/form-funnel-diagnostics.md) for intent, browser response, backend acceptance, storage and qualification with dedupe/latency. For GA4-to-Ads inspect actual link/imported conversion-action type/goal, date window, eligible ad interaction, consent and attribution settings. Realtime GA4 events can coexist with zero historical Ads conversions or organic-only outcomes. A 403 does not uniquely identify missing OAuth scope; property role/account mapping remain possible. Do not replace/remove conversion actions.
7. **Compare outcomes responsibly.** Match final windows, population, actual deployment dates and metric definitions. Report absolute/relative changes only where defined, with confounders and coverage. Low engagement can reflect traffic mix or collection rather than content. Complete with a specific measurement or page hypothesis, no causal ROI claim without appropriate design and realized records.

## Output and validation
Deliver provider/metric dictionary, coverage matrix, comparable cohort tables, funnel counts with denominators, reconciliation gaps and one bounded action. Preserve denied/error/unavailable sources; unknown is not zero. Missing backend records limit conclusions to recorded analytics, not real leads. No collection or account changes without separate exact authorization; offline diagnosis and field-level export requests remain valid output.
