---
name: indexing-diagnostics
description: Explain URL-level indexing reasons, lost visibility and evidence limits using inspection, delivery and search observations.
---

# Indexing diagnostics

## Required inputs

Require `engine`, exact URLs/property/ownership evidence, intended inclusion or exclusion, symptom/time and `allowed_operations`. Supply available URL Inspection/coverage, sitemap, performance, crawl and response exports with source, capture time, last crawl time, cache age and completeness. Optional prior reasons and deployment timeline. Missing inspection rights do not authorize verification TXT/meta publication or account setup.

## Procedure

1. **Build the URL reason register.** Reconcile CMS/sitemap/crawl/performance URL inventories without collapsing query variants silently. Prioritize lost-click pages and important intended landing pages, with a transparent sample spanning templates and reported reasons. Preserve quota/cap and uninspected URLs. Product sampling defaults are not engine-wide quotas.
2. **Separate evidence classes.** Inspection is an observation of the engine's recorded state at its supplied time, potentially cached; a live test of accessibility is not current index inclusion. Record declared versus selected canonical separately. Coverage aggregates do not classify every URL. Search results establish only exact returned URLs for the exact query/engine/market/time/depth, not an indexing census. A failed search is unknown; no matching result is not proof unindexed; unrelated fallback results are not a negative inspection.
3. **Classify intended outcomes.** For each inspected URL group as indexed, excluded intentionally, blocked/error, duplicate/alternate canonical, discovered-not-indexed, crawled-not-indexed, removed/not-found, or unresolved using the actual engine reason, not invented buckets replacing it. Keep raw reason and normalized analyst category. Check whether a legitimate redirect, retired URL or noncanonical variant needs any repair at all.
4. **Diagnose prerequisites.** Compare current response/status, robots access, delivered noindex, canonical, sitemap and internal discovery with inspection's last crawl. A blocked URL may prevent reading noindex; canonical is a hint; indexability does not prove selection. Inspect soft-error or duplication hypotheses against actual content and intended page value. Avoid automatic homepage redirects, robots blocks or repeated submissions for normal exclusions.
5. **Triage loss before penalty.** Check DNS/hosting/status/robots/noindex/security and measurement changes first; then segment timeline by URL/template/market/device. Require actual manual-action/security evidence before asserting a penalty or hijack. Algorithm-update timing is association, not cause. Link spikes and site:-zero are not sufficient. Preserve owner evidence, remediation and reconsideration proposal separately; neither removal requests nor disavow uploads are automatic.
6. **Compare the same URLs.** Pair old/new reasons, timestamps, cache ages, canonical and crawl evidence. Mark stale/unavailable inspections and cap-limited comparisons. Recheck only within explicitly authorized budget; no automatic paid search fallback. Complete with each URL's intended state, observed reason, most supported explanation, competing hypothesis and smallest next check.

## Output

`original_url, normalized_url, normalization_rule, engine, property, ownership_state, intended_state, inspection_time, last_crawl, cache_age, raw_reason, normalized_reason, declared_canonical, selected_canonical, live_access, search_query, returned_url, search_depth, evidence_state, proposed_repair, next_check, owner` plus cohort totals, exclusions and baseline/current transitions.

## Validation and missing data

Reconcile inspected/uninspected/error counts to the input sample. Unknown is not no or zero. Without inspection, deliver access/canonical diagnosis and a precise inspection request rather than an indexed/unindexed verdict. Without a baseline, report current evidence only. Submission receipt, canonical eligibility, index inclusion and ranking remain independent states. No publication, verification changes or submissions follow from read access.
