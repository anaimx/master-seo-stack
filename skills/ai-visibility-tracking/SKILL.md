---
name: ai-visibility-tracking
description: Track comparable AI answer panels, citation and recommendation states, and factual brand accuracy.
---

# AI visibility tracking

## Required inputs

Require literal prompt/query panel and selection rationale, target entity aliases/domain, dated owned fact ledger, supplied raw answers/captures, run context and allowed operations. Context fields: engine/product/model if exposed, UI/API surface, locale/language/device, account/personalization conditions, run ID/time and fresh/cached state. Optional SERP/trace/source exports retain current provider field definitions. New inference/paid requests need explicit approval and budget; existing credentials grant neither.

## Prerequisite recovery

Check supplied evidence and the tools this client actually exposes first. Minimum input lets you start the limited deliverable named below. Other Required inputs still apply to conclusions or operations that depend on them. Do supported work within scope without waiting for unneeded upgrades or calling the broader request complete. Report the prerequisite state for the requested output: Ready, Partial, Missing input, Missing capability, Access denied, or Quota exhausted. These are not finding PASS/FAIL; missing measurements stay NOT CHECKED. For each gap, name what is missing, what it blocks and why, and the easiest next action. Give exact export or upload steps when known and exactly what to paste or upload to resume. When public setup or export instructions apply, include the relevant official link from this section or current official docs. For private facts, ask the owner for the specific shareable evidence instead. Never invent tools or data, request keys in chat, or default to buying API access. Use secure setup only if the client supports it; get approval before switching providers, spending, or retrying billable work.

- **Minimum input:** An exact prompt, the target name or domain, and one dated raw answer for a single-run baseline. A prompt alone supports a measurement plan, not a visibility result.
- **Optional upgrades:** Add comparable runs for change, any exposed sources for the source-to-citation comparison, and dated brand facts for accuracy.
- **Without a connector:** Paste saved answers or upload redacted captures, with sources if displayed. For example, [ChatGPT Search help](https://help.openai.com/en/articles/9237897-chatgpt-search) describes its Sources display; it is not a hidden search trace.
- **Access or quota failure:** Keep failed or pending runs separate from completed answers. Use existing captures; if direct access is needed, use only a supported secure connection, never keys in chat. No new inference, retries or spending without approval.
- **Resume with:** Prompt, raw answer, capture date, product and surface, locale, model if shown, and whether sources were visible. Add a dated fact or matching prior run only for the corresponding comparison.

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
