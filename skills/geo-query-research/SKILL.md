---
name: geo-query-research
description: Build an evidence-labeled AI-search question universe and analyze only actually exposed query traces.
---

# GEO query research

## Required inputs

Require business/audience/offer facts, intent/entity/locale scope, existing URL/section inventory, supplied customer/search/SERP/AI evidence with dates, objective and allowed operations. Optional authorized model inference specifies model/product/surface, budget and prompt panel. Define observed versus synthetic source labels before expansion; model-generated queries are hypotheses, not actual engine fan-out.

## Prerequisite recovery

Check supplied evidence and the tools this client actually exposes first. Minimum input lets you start the limited deliverable named below. Other Required inputs still apply to conclusions or operations that depend on them. Do supported work within scope without waiting for unneeded upgrades or calling the broader request complete. Report the prerequisite state for the requested output: Ready, Partial, Missing input, Missing capability, Access denied, or Quota exhausted. These are not finding PASS/FAIL; missing measurements stay NOT CHECKED. For each gap, name what is missing, what it blocks and why, and the easiest next action. Give exact export or upload steps when known and exactly what to paste or upload to resume. When public setup or export instructions apply, include the relevant official link from this section or current official docs. For private facts, ask the owner for the specific shareable evidence instead. Never invent tools or data, request keys in chat, or default to buying API access. Use secure setup only if the client supports it; get approval before switching providers, spending, or retrying billable work.

- **Minimum input:** The audience, offer and market plus any literal customer or search question for observed-question research. With no observations, return labeled research ideas, not demand or fan-out.
- **Optional upgrades:** URL and section inventory supports ownership mapping. Only an actually exposed trace, with run context, supports trace analysis.
- **Without a connector:** Paste anonymized questions or upload dated rows from the [Search Console Performance report](https://support.google.com/webmasters/answer/7576553). Search Console queries do not reveal AI search traces.
- **Access or quota failure:** Keep the unanswered provider rows and continue offline. Prefer saved exports; if direct access is needed, use only a supported secure connection, never keys in chat. No new inference, billable pull or retry without approval.
- **Resume with:** Literal question or trace strings, source, market/language and date. For a trace, add the exact prompt, raw run ID and product/surface that exposed it; for owner mapping, add actual URLs.

## Procedure

1. **Collect genuine questions.** Extract literal customer questions, first-party query rows, supplied SERP questions/related searches and actual AI prompt evidence, preserving source/time and context. GSC query shape may look conversational but cannot establish AI origin or session/follow-up identity. Page/day co-occurrence is a pattern, not a session trace. Keep zero provider volume, no_data, quota failure and observed impressions distinct.
2. **Preserve literal query evidence.** Record query text without substituting near variants, plus market/language/device/coordinates/time, engine/product, depth and result kinds. Distinguish organic position from absolute block position, paid modules and AI answer presence. An unresolved wrapped URL/truncated breadcrumb cannot establish canonical destination or absence. Preserve provider failed/partial/quota rows; no extra billable recovery without approval.
3. **Expand synthetically only when permitted.** Generate candidate needs from entity attributes, comparison criteria, constraints, stage and genuine unanswered questions. Mark every generated query `synthetic` with prompt/model/run lineage, even if plausible. Do not ask a model to reveal hidden searches and treat its narrative as telemetry. No private provider/model dependency; without inference approval use supplied evidence and analyst-labeled proposals.
4. **Read observed traces exactly.** If the surface exposes searches, retain exact prompt, answer/run ID, product/model/surface/time and raw trace strings, including source of exposure. A reported trace on one surface does not expose another engine's process. If searches are not exposed, record unavailable, not zero searches. Count recurrence across independent comparable runs, not repeated strings from one cached answer; state n and conditions.
5. **Cluster by coherent need.** Group candidate questions using reviewed intent, entity, audience constraints and actual result/content overlap where available. Keep literal queries as child rows and preserve conflicting needs rather than assuming lexical variants are equivalent. Map to existing page/section ownership before proposing anything new. Do not create one page per synthetic query or merge a chain of overlapping questions without whole-cluster review.
6. **Size the smallest intervention.** For each supported gap choose no change, clarification, evidence/table, section repair or truly distinct page with reader rationale. Before content work define panel, baseline, outcome fields, comparison conditions and stopping rule. House recurrence/priority thresholds are explicit proposals, not validated ranking rules. Complete with retained/rejected/needs-evidence candidates and exact action ownership.

## Output

`query_id, literal_query, provenance_class, source_artifact, observed_at, prompt_run, product_surface, market_device, demand_state, trace_state, recurrence_n, intent_entity_constraints, cluster, existing_owner, gap_evidence, smallest_action, decision_reason` plus panel proposal and unresolved destinations/providers.

## Validation and missing data

Every source row and synthetic candidate retains lineage. Distinguish observed queries, surface-reported traces and generated hypotheses in all summaries. Without exposed trace provide question research, not a fan-out reconstruction. Without content inventory propose mapping questions, not duplicate pages. No crawl, paid SERP request or publication follows automatically from research permission.
