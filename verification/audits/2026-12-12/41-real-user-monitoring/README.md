# real-user-monitoring · Issue #41

[Audit register](../README.md) · [GitHub checklist](https://github.com/anaimx/master-seo-stack/issues/41#audit-findings-and-proposed-amendments)

[Source audit and comparison](source-comparison.md) · [Independent findings review](findings-review.md)

The [structured-data pilot](https://github.com/anaimx/master-seo-stack/issues/9) is closed. Keep the [additional observations](../56-integration/rechecks.md) separate from its historical acceptance.

## Audit findings and proposed amendments

Audit and independent findings review complete. Implementation paused. Reviewed against `0117e33` on 12 December 2026.

The input section in skills/real-user-monitoring/SKILL.md leads with engineering prerequisites and omits a report-only path. Incomplete sampling and cohort rules can distort performance assessments.

- [ ] Start with a target and goal, explain loading, responsiveness and visual stability, then offer report interpretation, event review or an instrumentation handoff.
- [ ] Request PageSpeed Insights field panels, Search Console group examples or sanitized existing callback and receiver exports. Validate provenance, device, window, release and coverage. Distinguish origin fallback, groups, first-party visits and lab results.
- [ ] Check consent before registration and dispatch, suppress pending data upon withdrawal, sample once per visit, record eligibility and rate, and enforce approved routes, identifiers, diagnostics, destinations and retention.
- [ ] Package conditional guidance covering deferred observation, registration once per metric and mode, browser and iframe limitations, optional attribution and GA4 export checks. Isolate supported web-vitals v6 reportSoftNavs measurements using verified navigation-time routes.
- [ ] Snapshot emissions before hidden-state flushes. Separate restored visits, retain latest valid revisions or sum complete deduplicated signed deltas, and independently match receiver event IDs, values, units, builds, routes and timestamps.
- [ ] Normalize units, preserve missingness and report per-metric p75 methods, available counts and three rating shares for comparable cohorts. Apply PageSpeed Insights' insufficient INP exception only when LCP and CLS are good.
- [ ] Show a seven-stage example distinguishing queued beacons, accepted fixtures, production populations and dashboard evidence. Record discrepancies, recovery states, outstanding checks and responsible next actions.
- [ ] Assign the integration owner to map RUM.md and MEASUREMENT.md in docs/feature-map.md and remove the skill from scripts/legacy_skills.json without changing validation.

**How to verify**

For independent CLS visits of 0, 0.08, 0.12 and 0.30, expect nearest-rank p75 of 0.12. Test a wrong event ID, timeout and incomplete deltas after quota recovery separately. Keep affected results unverified and request existing evidence without replay or unapproved spending.

**Evidence limit**

The historical web-vitals documentation was unpinned, preventing confirmation of historical parity.
