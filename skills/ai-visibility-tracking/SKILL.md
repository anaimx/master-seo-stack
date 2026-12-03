---
name: ai-visibility-tracking
description: Track comparable AI answer panels, citation and recommendation states, and factual brand accuracy.
---

# AI visibility tracking

## Required inputs

Require literal prompt/query panel and selection rationale, target entity aliases/domain, dated owned fact ledger, supplied raw answers/captures, run context and allowed operations. Context fields: engine/product/model if exposed, UI/API surface, locale/language/device, account/personalization conditions, run ID/time and fresh/cached state. Optional SERP/trace/source exports retain current provider field definitions. New inference/paid requests need explicit approval and budget; existing credentials grant neither.

## Procedure

1. **Freeze the panel.** Define genuine informational/comparison/local customer questions and any synthetic test prompts separately. Fix lenses, repetitions, surfaces and stopping rule before comparing. Record expected runs, completed answers, completed no-answer, pending and errors. Copies/reparses of one run are not independent samples. API output does not establish rendered UI behavior.
2. **Preserve primary observation.** Store raw answer and supplied screenshot/export lineage plus context/time; redact private information. A completed response can contain no answer or no exposed source list. Keep `source_list_available` separate from its empty count. No source display means unavailable source-to-citation evidence, not proof no retrieval occurred. Exposed fan-out remains surface-reported only.
3. **Classify distinct occurrences.** Record target mention text/order; recommendation text/order and endorsement context; citation URL/marker/order and claim; retrieved/exposed source URL/order separately. Mention is not recommendation, retrieved is not cited, citation is not verified support. A brand mentioned second, recommended first and cited third has three independent orders. Resolve exact destinations only within scope; wrapped/truncated hints stay unresolved.
4. **Compute transparent measures.** Report numerator/denominator for mention/recommendation/answer-visible citation among completed answer-present runs with relevant observability; also report completed answer-present/expected and no-answer/error/pending counts. For source-to-citation funnel restrict denominator to runs exposing sources and distinguish run-level incidence from URL-level counts. Do not mix unavailable source lists into zero citations, or blend arbitrary weighted scores as validated visibility.
5. **Audit factual brand accuracy.** Extract exact answer claims and compare with owned fact validity at answer time: correct, wrong, outdated, unsupported or unresolved. If a once-valid price expired, label outdated only with historical validity evidence; otherwise wrong/unsupported as appropriate. Record citation/source support separately from owned-fact truth. Draft a specific factual correction or owned-documentation repair, not answer manipulation.
6. **Handle SERP and supplied platform exports.** Record literal query/market/device/coordinates/time, AI Overview/answer feature present/absent/unavailable, sponsors, organic versus absolute positions and exact cited destinations. Failed/quota/partial reports stay unknown. A supplied generative-AI page export keeps its documented dimensions/availability separate from web impressions; do not assume unavailable API fields or sum incompatible surfaces.
7. **Compare history.** Match prompt, panel, identity, surface/product/model conditions, locale and source visibility. Show paired entry/exit of mentions/citations/recommendations and factual changes; unmatched runs remain separate. Changed product/model, personalization or grid/local conditions are confounders. Before/after association is not causal content lift. Complete with all runs and claims accounted for, including bad and missing results.

## Output

Run ledger, occurrence table, claim-accuracy table and comparable deltas. Minimum fields: `panel_id, run_id, prompt, provenance, context, state, raw_artifact, answer_present, sources_available, source_urls, citations, mentions, recommendations, each_order, claim, fact_valid_at, accuracy, denominator, comparability, correction_proposal`. Include coverage/cost states and unresolved destinations.

## Validation and missing data

Reconcile planned runs to terminal/pending states; each metric must state its observable population. Without raw answers do not certify extracted mentions; without dated facts leave accuracy unresolved. Without prior comparable runs deliver a baseline only. No ranking/citation guarantee, hidden-search reconstruction, publication or paid follow-up.
