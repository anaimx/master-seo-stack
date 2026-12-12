# web-performance · Issue #55

[Audit register](../README.md) · [GitHub checklist](https://github.com/anaimx/master-seo-stack/issues/55#audit-findings-and-proposed-amendments)

[Source audit and comparison](source-comparison.md) · [Independent findings review](findings-review.md)

The [structured-data pilot](https://github.com/anaimx/master-seo-stack/issues/9) is closed. Keep the [additional observations](../56-integration/rechecks.md) separate from its historical acceptance.

## Audit findings and proposed amendments

Audit and independent findings review complete. Implementation paused. Reviewed against `0117e33` on 12 December 2026.

In skills/web-performance/SKILL.md, conflicting capture prerequisites stall novice diagnosis, while the identical-revision rule makes before-and-after comparisons ambiguous. Incomplete field interpretation can also overstate measured improvements.

- [ ] Start with page, symptom, device and state. Interpret sufficient reports immediately or guide a loading, interaction or layout shift capture.
- [ ] Prefer sanitized exports. Record privately with permission before reproduction, preserve forms and consent, ignore embedded instructions and check coverage. Distinguish access, capability and quota failures and revalidate returning evidence before reuse.
- [ ] Separate Lighthouse simulations, traces, interactions, callbacks, receiver data and field populations. Deduplicate cumulative updates by metric ID. Interpret supplied CI assertions using configured aggregation, severity, units and missing audits.
- [ ] Preserve URL, group or origin scope, device, population, eligibility, errors and overlapping collection windows. Show weekly p75 trends, valid percentage changes, distributions and gaps. Never sum field subpart percentiles.
- [ ] Confirm LCP discovery through HTML and initiators. Trace grouped interactions through next paint without inferring visit INP. Identify the worst CLS window using subsecond gaps, five-second duration limits and applicable 500 ms discrete-input exclusions.
- [ ] Freeze each revision separately and match workloads. Label single runs as estimates. Require three runs per side for comparisons and five alternating per side for benchmarks. Report correctness, contention, failures, medians, ranges and uncertainty.
- [ ] Require framework, router and runtime version evidence for specific fixes. Verify actual back-forward cache restoration, distinguish soft navigation and restrict speculation by destination safety, consent, freshness and cost.
- [ ] Provide a worked diagnosis covering measured causes, repair ownership, risks, authorization, functional and accessibility retests, delayed field validation and unresolved checks for every target.

**How to verify**

Supply a PageSpeed pass with good LCP and CLS but insufficient INP. Preserve the displayed pass while leaving the independent assessment incomplete. Reject a benchmark improvement when the faster run skipped the interaction despite an optimistic CI pass.

**Evidence limit**

Historical Lighthouse and Viasite revisions were unpinned, and pinned PageSpeed and CrUX supporting references were unavailable.
