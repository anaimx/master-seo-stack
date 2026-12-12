> This decision concerns the initial findings only. Implementation is paused. See the [ticket checklist](README.md) for the current scope.

READY_FOR_AMENDMENT

# Independent findings review — Ticket #55

**Overall verdict — ACCEPTED_WITH_MODIFICATION**

The proposed amendment preserves the skill’s diagnostic purpose and substantially improves its usability. Proceed within the corrections below, subject to the existing dependency gate. This verdict covers pre-edit findings and amendment scope only.

## 1. Independent evidence verification

Confirmed working revision `0117e3378d3ccb5a8dbcbcf41ac1bc7c973b5b99`. The complete runtime folder contains only `skills/web-performance/SKILL.md:1–33`, identical after LF normalization to the legacy baseline `9c482123`.

Verified canonical SHA-256 `d1f2d339701eb256990e8e0497daa454d05dcaf0eefb5cb48afc14cfc084999f`. The reported raw hash also matches. Line 15 contains 178 whitespace-separated words.

Read the ticket, authoring appendix, relevant feature-map rows, notices and historical inventory. `fd49df7:ana-seo/references/sources.md` matches the historical Git object at `fd49df7`. Confirmed all nine reported local entrypoint hashes, the four equivalent A/O bodies and the distinct Codex `seo-google` version.

Verified cached P04 `skills/seo-google/SKILL.md` at `b209a0976b2bf5b1363c537c2505a53c2680316f` and matching cached copies. Verified P08 README hash and metadata identifying `68121fce12176905fa74b2b763c765ad11a74948`. Its README contains 399 lines, with the audit’s relevant English inspection ending at line 290.

`verification/a-review.md:32,102` confirms the historical static review and missing native semantic exercise.

## 2. Numbered findings

| Finding | Verdict | Independent determination |
|---|---|---|
| 1 — Novice intake | ACCEPTED | `SKILL.md:8–21` mixes capture planning with measurement prerequisites. Separate symptom-first intake from evidence needed for attribution. Accept an existing report immediately when sufficient. |
| 2 — Capture and recovery | ACCEPTED | Lines 15–25 omit material recording and disclosure safeguards. Preserve private state, start recording before reproduction, inspect capture completeness and validate returning evidence. [Chrome recording guidance](https://developer.chrome.com/docs/devtools/performance/reference) and [trace-sharing guidance](https://developer.chrome.com/docs/devtools/performance/save-trace) support these corrections. |
| 3 — Field interpretation | ACCEPTED_WITH_MODIFICATION | Retain the documented PSI assessment exception separately from an independently calculated three-metric assessment. Preserve returned scope, dates, metric eligibility and missingness. Apply the additional field rules below. |
| 4 — Comparison validity | ACCEPTED_WITH_MODIFICATION | Line 25 ambiguously requires identical revisions. Freeze each condition independently and isolate the intended change. Preserve the quick-estimate exception and distinguish descriptive comparisons from benchmark decisions. |
| 5 — Specialist decisions | ACCEPTED | Lines 26–30 need conditional implementation and navigation guidance. Require actual framework, router, runtime and version evidence. Preserve consent, accessibility, freshness and unsupported-browser boundaries. |
| 6 — Delivery and completion | ACCEPTED_WITH_MODIFICATION | Lines 30–33 identify useful components but lack exhaustive exit checks. Provide the worked example with the causal qualification below. |

## 3. Capability reconciliation

Row numbers follow the submitted reconciliation table in order.

| Rows | Verdict | Required disposition |
|---|---|---|
| 1–2 | ACCEPTED | Retain purpose, symptom routing, minimum facts and optional upgrades. |
| 3 | ACCEPTED_WITH_MODIFICATION | Preserve all six readiness states, exact safe return material, provenance and coverage checks, reuse, connector limitations and explicit operational approvals. |
| 4–5 | ACCEPTED | Preserve controlled local/staging diagnostics, actual exported artifacts, configuration, category limitations and variability. Distinguish simulated report values from underlying trace timings. |
| 6–7 | ACCEPTED | Keep optional Lighthouse enrichment, requested/final URL identity, duplicate handling and legacy field limitations. |
| 8 | ACCEPTED | Maintain separate property, analytics, indexing and performance evidence boundaries. Exclude account provisioning. |
| 9 | ACCEPTED_WITH_MODIFICATION | Restore historical trend direction, weekly p75 series and percentage change where mathematically valid. Preserve distributions, comparable populations and gaps. |
| 10–11 | ACCEPTED | Maintain all six evidence layers, inclusive p75 thresholds, diagnostic FCP/TTFB and TBT limitations. |
| 12 | ACCEPTED_WITH_MODIFICATION | Preserve eligibility, sampling, release and lifecycle ownership. Deduplicate cumulative updates by metric ID or aggregate compatible deltas. |
| 13–14 | ACCEPTED | Retain capture integrity, visibility, incomplete records, artifact verification and local-layer limitations. |
| 15–17 | ACCEPTED_WITH_MODIFICATION | Preserve phase-level attribution with the metric-specific safeguards below. |
| 18–19 | ACCEPTED | Conditional implementation and navigation references are justified. Preserve measured tradeoffs and supported-version requirements. |
| 20 | ACCEPTED_WITH_MODIFICATION | Preserve all seven benchmark validity questions and the distinct repetition rules. |
| 21 | ACCEPTED_WITH_MODIFICATION | Interpret supplied CI assertions only. Preserve configured aggregation, units, warning/error/off behavior and missing audits. |
| 22 | ACCEPTED | Retain bounded repairs, ownership, unchanged facts, denominators, comparable retesting and delayed field verification. |
| 23 | ACCEPTED | Infrastructure exclusions are appropriate. Preserve relevant accessibility and functional regression checks for proposed UI changes. |
| 24 | ACCEPTED | Historical and integration gaps remain explicit. Unsupported measurements stay `NOT CHECKED`. |

## 4. Mandatory technical corrections

**Field evidence.** The [CrUX error guide](https://developer.chrome.com/docs/crux/guides/crux-api) confirms multiple possible causes of a data-not-found 404. Preserve the actual error before diagnosing eligibility. [PSI](https://developers.google.com/speed/docs/insights/v5/about) permits a displayed pass with insufficient INP when LCP and CLS qualify. Missing LCP or CLS prevents assessment. [CrUX History](https://developer.chrome.com/docs/crux/history-api) documents 25 default periods, up to 40, overlapping 28-day windows and Saturday-ending data. Preserve returned dates, `null` percentiles and `"NaN"` densities. Never manufacture missing values.

Add feature-map row 259 and historical inventory line 33 as adjacent P06 provenance for callback interpretation. [Web-vitals reporting](https://github.com/GoogleChrome/web-vitals#report-only-the-delta-of-changes) supports lifecycle-aware aggregation.

**Attribution.** The fictional LCP components total 3,400 ms correctly. Label 1,700 ms as resource load delay. Establish late discovery through initial HTML and initiator evidence before asserting that cause. Independently aggregated [CrUX image subpart percentiles](https://developer.chrome.com/docs/crux/methodology/metrics) cannot reconstruct overall p75 LCP by addition.

Preserve interaction grouping, task ownership and next-frame evidence. A single event cannot establish visit-level INP. For [CLS](https://web.dev/articles/cls), retain the maximum qualifying session window, gaps under one second, five-second duration limit and applicable 500 ms discrete-input exclusion.

**Comparisons.** Local `MEASUREMENT.md:68–81` supports three equivalent runs per condition for headline lab comparisons. `benchmark-checklist/SKILL.md:15,31–45` requires five alternating runs per side for benchmark decisions and permits a labeled single-run ballpark with correctness checks. Neither count guarantees significance. Preserve workload equivalence, contention, failed attempts, meaningful output and inconclusive verdicts. [Lighthouse throttling](https://github.com/GoogleChrome/lighthouse/blob/main/docs/throttling.md) confirms the simulation distinction.

For CI, add P15 historical inventory line 42. [Lighthouse CI configuration](https://github.com/GoogleChrome/lighthouse-ci/blob/main/docs/configuration.md) distinguishes median, representative median-run, optimistic and pessimistic aggregation. Preserve budget-specific units.

## 5. Acceptance design and limits

**Test design — ACCEPTED_WITH_MODIFICATION.** Exercise all six proposed classes using fictional evidence. Add distinct cases for PSI’s missing-INP exception, grouped versus exact URL evidence, non-additive field subparts, duplicate callbacks, simulated timings, failed interactions, post-load CLS and misleading optimistic CI results. Pair triggered and untriggered runs for all four proposed references. Record observed actions, actual outputs, candidate identity and standalone loading.

**Rights — ACCEPTED.** Follow `THIRD_PARTY_NOTICES.md:7–25`. Preserve separate FLOW rights, P08’s observed AGPLv3 declaration and uncertain individual-file coverage. Use original English procedural explanations throughout.

**Review limits.** Public documentation was inspected on 2026-12-12 UTC. P05/P08 historical pins remain unavailable. Exact P04 pinned supporting references and the prewalk P05 snapshot remained inaccessible. Current HEAD parity remains unverified. Local and upstream inspection was scoped to relevant bodies and sections.

No mutations, tests, installations, provider operations, live measurements or publication occurred. Final acceptance remains pending independent review of the amended candidate and observed receipts. Shared manifest changes remain with the integration owner.
