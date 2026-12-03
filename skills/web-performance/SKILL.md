---
name: web-performance
description: Diagnose page speed or Core Web Vitals from controlled lab runs, interaction traces and clearly scoped field evidence.
---

# Web performance

Find the measured bottleneck before prescribing a performance change.

## Required inputs
Exact URL/build/revision and page state; objective/affected interaction; supplied Lighthouse/trace/resource/browser evidence; tool/browser/version, device/viewport, hardware/network/CPU throttling, cache/cookie/consent state, capture time, run count and units; field evidence if supplied with URL/origin, window, population and p75; authorized runtime/change scope.

## Prerequisite recovery

Check supplied evidence and the tools this client actually exposes first. Minimum input lets you start the limited deliverable named below. Other Required inputs still apply to conclusions or operations that depend on them. Do supported work within scope without waiting for unneeded upgrades or calling the broader request complete. Report the prerequisite state for the requested output: Ready, Partial, Missing input, Missing capability, Access denied, or Quota exhausted. These are not finding PASS/FAIL; missing measurements stay NOT CHECKED. For each gap, name what is missing, what it blocks and why, and the easiest next action. Give exact export or upload steps when known and exactly what to paste or upload to resume. When public setup or export instructions apply, include the relevant official link from this section or current official docs. For private facts, ask the owner for the specific shareable evidence instead. Never invent tools or data, request keys in chat, or default to buying API access. Use secure setup only if the client supports it; get approval before switching providers, spending, or retrying billable work.

- **Minimum input:** Exact URL/build and page state, plus one dated audit or trace for the reported symptom. Interpret the supplied measurement; with none, specify a capture instead of a score.
- **Optional upgrades:** Matched lab runs support retests, a real interaction trace supports INP attribution, and a scoped field report supports population p75. A navigation audit does not replace either.
- **Without a connector:** Upload a saved Lighthouse report or paste existing [PageSpeed Insights](https://pagespeed.web.dev/) lab and field sections separately. For private pages, use a shareable local capture rather than a public test.
- **Access or quota failure:** Ask the build owner for the smallest relevant report. Keep rate-limited runs, missing interactions and unavailable field data distinct; do not retry or switch to a paid test without approval.
- **Resume with:** URL/build, date, state, device and test settings, raw result with units, and the missing trace/capture; for field data add URL versus origin, window, population and p75.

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
