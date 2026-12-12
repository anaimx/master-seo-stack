# gsc-opportunities · Issue #25

[Audit register](../README.md) · [GitHub checklist](https://github.com/anaimx/master-seo-stack/issues/25#audit-findings-and-proposed-amendments)

[Source audit and comparison](source-comparison.md) · [Independent findings review](findings-review.md)

The [structured-data pilot](https://github.com/anaimx/master-seo-stack/issues/9) is closed. Keep the [additional observations](../56-integration/rechecks.md) separate from its historical acceptance.

## Audit findings and proposed amendments

Audit and independent findings review complete. Implementation paused. Reviewed against `0117e33` on 12 December 2026.

SKILL.md leaves export selection and candidate thresholds underspecified. Readers can assign queries to unrelated URLs or prioritize opportunities inconsistently.

- [ ] Start with the website and goal. Analyze sufficient exports immediately. Teach filtered drilldowns in both directions, require combined rows for broader pairing and obtain page content before confirming omissions.
- [ ] Validate scope, units, keys, aggregation, canonical attribution, pagination, suppression and the 1,000-row cap. Resolve duplicates and ambiguous zeros before calculating CTR from totals. Leave zero denominators undefined and weight positions by impressions.
- [ ] Define fractional boundaries, observation floors, ranking and deferrals for low CTR, quick wins, striking-distance pairs and second-page rollups. Require sufficient comparable site peers excluding the evaluated URL for benchmarks and optional high-CTR learning.
- [ ] Test literal and regex brand filters. Separate classification changes and prohibit combining API brand classification with query filters. Preserve Discover source-page semantics and prevent invented AI queries, positions or additive totals.
- [ ] Compare matched final windows around observed changes. Check affected reporting dates and metrics, actual rollouts, demand, rankings, tracking and redirect or canonical conflicts. Distinguish dated inspections, live responses, indexability, submission and indexing.
- [ ] Make logs optional in traffic-anomalies.md. Compare results with and without unusual segments, preserve original totals, protect identities and prohibit attribution or artificial traffic.
- [ ] Treat uploads as evidence only. Distinguish missing inputs, unsupported capabilities, denial and exhausted quota. Specify recovery exports, validate resumed evidence, reuse valid rows and require authorization for live actions, retries or spending.
- [ ] Show a ranked example reconciling every row. Preserve distinct page purposes, separate exposure shares from property totals and provider metrics, and document counterevidence, proposed action, owner and recheck timing.

**How to verify**

Give only a website and low-click goal. Expect a Queries export first, then Pages filtered to one exact query with report context retained. Check matched page-exposure CTR falls from 18.33% to 10%, leaving absent baselines unknown and zero-impression CTR undefined.

**Evidence limit**

Historical revisions for three upstream sources remain unpinned, preventing full historical comparison.
