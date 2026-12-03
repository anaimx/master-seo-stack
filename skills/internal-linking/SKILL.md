---
name: internal-linking
description: Audit internal graph health or propose contextual links in existing body prose for a whole site or one target page.
---

# Internal linking

## Required inputs

Require `mode` (whole-site/targeted/architecture), allowed hosts, authoritative inventory and authority basis, crawl graph with coverage/caps/date, actual page bodies and existing links, URL purpose/intent/entity/indexability, and allowed operations. Targeted mode needs exact target URL and desired reader journey. Optional CMS/sitemap/GSC/analytics inventories, approved consolidation map and business priorities. An authority registry overrides live evidence only when explicitly designated, with conflicts retained.

## Procedure

1. **Reconcile inventory and intent ownership.** Preserve original URLs; resolve known aliases only through evidence. Match inventory by exact URL first, then reviewed concept/intent overlap, never derived path prefix alone. Keep template, parent/hub, purpose, entity, business value and canonical eligibility. Identify competing purpose, consolidation candidates and deliberate distinct pages before adding links. Account for all sitemap pages/pagination and supplied maps; a partial export is not the whole site.
2. **Measure graph health.** Build directed edges from actual crawl links with source, target, rel, anchor and position. Compute shortest click depth from declared seeds and unique source inlinks, distinguishing body from nav/footer. Compare unreachable URLs against full external inventories, labeling orphan candidates where crawl is capped/excluded. Inspect broken/redirecting links, weak contextual discovery and vague anchors. Any weak-page cutoff is an explicit house proposal, not a Google threshold.
3. **Choose whole-site or target candidates.** Whole-site mode prioritizes important eligible destinations lacking useful contextual discovery; targeted mode searches eligible source bodies for a reader-relevant route to the one approved destination. Inspect existing links and destination status/canonical before proposing. Repair an existing redirecting/broken link rather than adding a duplicate. If canonical points elsewhere, record both URLs and seek the approved intended canonical target; do not silently rewrite ownership.
4. **Extract exact eligible occurrences.** Candidate sentence must already exist in ordinary main body prose and anchor must be an exact substring. Exclude headings, hero/banner copy, captions, quotations, buttons, code and navigation. Record selector/block plus occurrence index or text offsets and surrounding excerpt; repeated identical sentences are not interchangeable. Reject an occurrence already linked to the destination or another incompatible href. A matching phrase in a heading and quote only yields no eligible candidate; do not invent insertion prose.
5. **Review usefulness and architecture.** State the specific reader benefit and destination fit for each candidate; lexical/model similarity alone is not validation. Prefer descriptive natural anchors without quota stuffing. For architecture mode propose hubs, contextual spokes, breadcrumbs and navigation that reflect real hierarchy and distinct intent. Preserve both directions only where useful, not automatic reciprocal links. Product caps/link-count defaults are optional operational limits, not targets or ranking formulas.
6. **Approve and validate changes.** Deliver proposed rows first. Publishing requires separate approval. If changed evidence is supplied, verify exact occurrence, emitted href, destination final status/canonical, existing-link dedupe and hierarchy on the delivered copy. Recompute the same graph cohort and record actual added/repaired/declined/unresolved states. Text search alone cannot certify applied links.

## Output

Graph findings plus opportunity rows: `source_url, destination_requested, destination_final, sentence_verbatim, anchor_verbatim, occurrence, selector_or_offsets, current_href, source_position, existing_link_state, target_eligibility, reader_benefit, priority_basis, approval, decision_reason, post_change_artifact`. Architecture output adds URL/intent/parent/hub and consolidation decisions. Preserve rejected and no-candidate rows, not just accepted opportunities.

## Validation and missing data

Check sentence and anchor against supplied body and exact occurrence, exclude forbidden placements, and reconcile inventory/edge counts. With only URL inventory, produce architecture hypotheses and evidence requests, not contextual sentences or orphan certainty. Without graph completeness, say observed weak discovery, not site-wide orphan. Unknown target status stays unresolved. No automatic edits or newly written prose are part of candidate extraction.
