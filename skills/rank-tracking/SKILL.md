---
name: rank-tracking
description: Track repeated query rankings and SERP features, compare eligible history or define evidence-based alerts.
---

# Rank tracking

A rank is a contextual observation; one pull is not history and missing results are not rank zero.

## Required inputs
Tracked literal queries and target domain/subfolder/exact URL; engine/vertical/location/language/device; requested depth and schedule/review cadence; source/provider/parser version; timestamp and cache/freshness; ordered raw results including organic/group and absolute position; feature observations; status/error/caps; prior history, alert policy and allowed collection/notification cost.

## Procedure
1. **Define the observation key.** Key query, engine/product, vertical, exact location method, language, device, destination scope, depth and capture time. Preserve URL versus domain ownership and changes in target. A country parameter is not a map coordinate. Declare cache expiry/freshness and reuse only identical eligible captures; archive retrieval time is not capture time.
2. **Qualify returned evidence.** Keep completed, partial, capped, blocked, failed and no-matching-result states. A completed full-depth search can report not observed within depth, not globally absent or rank 0. HTTP success can contain task/parser errors. Retain raw response/ordered capture, task/status/source/cost and parser version. Parse drift or a 200 challenge makes affected results unmeasured; no proxy/CAPTCHA bypass is part of this method.
3. **Record ranks and features.** Store actual matched URL, organic/group position and absolute/block position independently. Do not mix paid/local/image results into organic rank. Unresolved wrappers/breadcrumbs cannot establish target identity. Preserve feature flags and source for featured snippets/PAA/local/video/AI panels, with null for unsupported features rather than false. A PAA question list does not prove expanded answers or citations.
4. **Compare like-for-like history.** Match context, depth, parser/field meaning and source mode before computing deltas. Exclude incompatible samples with a reason; retain them in history. If multiple target URLs appear, report each and the declared aggregation (for example best observed eligible position), not silent URL substitution. Position improvements do not establish traffic or conversion gains.
5. **Add first-party context cautiously.** Join GSC tracked-query clicks/impressions/top countries/pages only on compatible windows and scope. Provider estimates are not Google click records or analytics visits. AI answer mention, citation, recommendation and retrieval evidence need their own fields and completed denominators; do not turn a product marketing label into an observed engine feature.
6. **Apply explicit alerts.** Define baseline, threshold, required repeated observations, affected scope, cooldown and severity as operating proposals. Separate confirmed movement from collection failure and feature-coverage change. Daily/weekly/monthly summaries are output options, not authority to schedule jobs or send notifications. Complete when a reviewer can reproduce the alert from eligible rows and see all exclusions.

## Output and validation
Deliver context-keyed history, target URL/rank table, feature evidence, coverage/failure ledger, comparable deltas and proposed alerts. Include expected/completed/failed counts and time coverage. Missing history produces a baseline only; missing target identity produces unresolved rank, not guessed ownership. Current provider documentation and task-specific collection/notification authorization are prerequisites to execution, not assumed connectivity.
