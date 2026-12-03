---
name: web-performance
description: Diagnose page speed or Core Web Vitals from controlled lab runs, interaction traces and clearly scoped field evidence.
---

# Web performance

Find the measured bottleneck before prescribing a performance change.

## Required inputs
Exact URL/build/revision and page state; objective/affected interaction; supplied Lighthouse/trace/resource/browser evidence; tool/browser/version, device/viewport, hardware/network/CPU throttling, cache/cookie/consent state, capture time, run count and units; field evidence if supplied with URL/origin, window, population and p75; authorized runtime/change scope.

## Procedure
1. **Separate evidence layers.** Navigation lab, controlled interaction trace, CI assertion, browser callback, first-party receiver data and CrUX field population are distinct. A lab score is not field CWV or full accessibility conformance. Missing/ineligible CrUX values are unavailable. Field good boundaries are LCP ≤2500 ms, INP ≤200 ms and CLS ≤0.1 at p75; FCP/TTFB are diagnostics and TBT is not INP. Reconfirm current consumer definitions before implementation if versions differ.
2. **Qualify the measurement.** Retain URL/state/build/tool/settings and raw report/trace paths. Compare identical workload, cache state, throttling and revision; repeat comparable runs and show distribution rather than selecting the best. If no approved measurement is available, make a capture request, not an invented score. Long-task logs alone cannot measure INP or CPU attribution.
3. **Attribute LCP.** Identify the actual LCP element/resource from trace. Break into TTFB, resource discovery/load delay, resource load duration and render delay; text LCP may have no image resource. Link delay to evidenced HTML/CSS/JS/font/image/network behavior. Recommend preload, fetch priority, responsive source, server/cache/compression or critical rendering changes only when that phase and safety evidence support them. Do not lazy-load a confirmed initial LCP image by default.
4. **Attribute INP.** Use an actual interaction with input delay, event processing and presentation delay; identify relevant tasks/handlers, main-thread contention and rendering work. Split or defer noncritical work, reduce handler/DOM cost or schedule yielding only for the measured cause. A navigation audit without interaction cannot establish field INP; TBT improvement is a lab observation, not measured INP improvement.
5. **Attribute CLS.** Inspect unexpected shift clusters and impacted/source elements, distinguishing source from victim and expected input-related movement. Investigate missing image/embed dimensions, async insertion, font swaps and layout changes using trace/DOM evidence. Reserve appropriate space or stabilize actual causes without hiding useful content. A screenshot or one zero lab CLS run cannot prove shift-free population experience.
6. **Review subsequent navigation separately.** Diagnose bfcache eligibility/restoration and app navigation using supported browser evidence. Conditional prefetch needs real likely destinations, bandwidth/consent/data-cost and freshness safeguards; do not prefetch every URL or prescribe universal caching/self-hosting. Soft-navigation support varies by library/browser/version and must not be simulated into a claim of field measurement.
7. **Choose and verify the smallest change.** Record root-cause evidence, proposed code/resource owner, risks, unchanged facts and exact retest workload. After authorized changes run the scoped relevant checks and comparable lab/interaction retest; inspect actual affected surface. Report measured difference/distribution and limitations. A local win cannot immediately establish CrUX improvement, causal SEO uplift or revenue.

## Output and missing data
Deliver measurement envelope, phase/element/resource evidence, prioritized root causes, bounded repairs, matched retest and field-validation plan. Missing traces limit attribution; missing interaction limits INP; missing field data limits population conclusions. Preserve failed/blocked runs and explain denominator. Existing tools and supplied reports suffice; this skill neither installs a performance framework nor authorizes crawling or deployment.
