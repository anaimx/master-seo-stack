> This decision concerns the initial findings only. Implementation is paused. See the [ticket checklist](README.md) for the current scope.

READY_FOR_AMENDMENT

# Independent pre-edit findings review — #41

**Overall verdict — ACCEPTED_WITH_MODIFICATION**

The proposed amendment preserves the essential measurement capabilities and addresses genuine usability defects. Proceed within the reviewed scope, subject to the corrections below and the existing #9 dependency. This finding clears the design for amendment only.

## 1. Independently verified evidence

- Working HEAD is `0117e3378d3ccb5a8dbcbcf41ac1bc7c973b5b99`. The complete skill folder contains only `SKILL.md`, lines 1–33. Its canonical-LF SHA-256 is `3d61ab733e528e595b22072fd1dce22a8517dddcb3a54df21150fc17215e6f18`, identical at the working revision, historical baseline `9c482123` and working file.
- `fd49df7:ana-seo/references/sources.md` matches the Git blob at `fd49df7c7e0da3e08e3e234b07728d285b918869`. Lines 33, 71, 77–78 confirm the historical source identities. P06 has **no historical commit pin**. The specified cache directories yielded no identifiable historical P06 body.
- Independently recalculated all five local entry hashes and the five CWV reference hashes reported in the audit. They match. Both A/O entry pairs have equivalent bodies after frontmatter removal.
- Reviewed `docs/feature-map.md:29,222,259–260` and adjacent field-evidence mappings at 87, 213, 233 and 253. The latter establish useful boundaries without transferring unrelated audit or provisioning responsibilities into #41.
- Reviewed the local CWV entry, `references/RUM.md:1–93`, `MEASUREMENT.md:1–118`, relevant metric-specific sections, supporting performance methods and selected PSI helper logic. The local adaptation identifies [Addy Osmani’s pinned source](https://github.com/addyosmani/web-quality-skills/tree/afa8da942115f2961fdbfa80807ea0b232ff6c00/skills). Its [original RUM reference](https://raw.githubusercontent.com/addyosmani/web-quality-skills/afa8da942115f2961fdbfa80807ea0b232ff6c00/skills/performance/references/RUM.md) supports the proposed population and collection safeguards.

## 2. Numbered findings

| Finding | Verdict | Independent assessment and required correction |
|---|---|---|
| 1. Report-first decision | ACCEPTED | High. Lines 3, 8–11 and 17 presume engineering knowledge. Introduce the three requested paths and explain loading, responsiveness and visual stability. A goal and target suffice for guidance. Existing aggregate evidence can independently satisfy report interpretation. |
| 2. Acquisition and recovery | ACCEPTED_WITH_MODIFICATION | High. Line 15 contains 178 whitespace-delimited words. Replace the generic block while retaining all six acquisition states. Include concrete sanitized return material, provenance, coverage and resume validation. Console capture requires existing observable instrumentation or a separately authorized fixture. Preserve unsaved page state and exclude sensitive targets from hosted tools. |
| 3. Privacy and sampling | ACCEPTED_WITH_MODIFICATION | High. Lines 18, 27–28 provide partial protection. Apply local `RUM.md:7–11,51–72`, including consent checks at registration and dispatch, revocation handling, consistent sampling, approved route templates and bounded diagnostics. Keep existing aggregate interpretation available without requesting fresh collection approval. |
| 4. Version-sensitive lifecycle | ACCEPTED_WITH_MODIFICATION | High. The preliminary v5 attribution is incorrect. The [v6 upgrade guide](https://raw.githubusercontent.com/GoogleChrome/web-vitals/main/docs/upgrading-to-v6.md) establishes soft-navigation support. Verify installed version, browser capability and active options. Preserve the distinctions detailed below. |
| 5. Population assessment | ACCEPTED_WITH_MODIFICATION | High. The proposed threshold table and PSI exception agree with [official PSI guidance](https://developers.google.com/speed/docs/insights/v5/about#core_web_vitals). Require counts and bucket shares when available. Published aggregates can remain interpretable when underlying counts are undisclosed. Never invent counts, distributions or minimum sample thresholds. |
| 6. Worked handoff | ACCEPTED | Medium. Lines 24–33 already separate seven stages. Add a compact example identifying observed evidence, discrepancy, unresolved checks and responsible next action. Distinguish proposal, approved fixture, production observation and verified reporting. |
| 7. Migration dependency | ACCEPTED_WITH_MODIFICATION | Medium integration concern. Map row 222 should acknowledge the local RUM and measurement references. Checker lines 213–289, 338–394 and 439–460 confirm existing migration support. Manifest removal and shared-map changes belong to the integration owner. No validator changes are required. |

## 3. Capability reconciliation verdicts

Row numbers follow the submitted reconciliation table in order.

| Rows | Verdict | Required disposition |
|---|---|---|
| 1–2 | ACCEPTED | Retain branch-specific minimums, existing reports, field scope and lab distinctions. |
| 3 | ACCEPTED_WITH_MODIFICATION | Preserve independent recovery states, unresolved errors, exact resume requirements, evidence reuse, supported integration checks and approval boundaries. |
| 4 | ACCEPTED | Preserve seven independently evidenced stages. A later-stage artifact does not retrospectively establish every preceding operation. |
| 5–6 | ACCEPTED_WITH_MODIFICATION | Register once per metric per intended measurement mode. Explain deferred initialization, readiness, visibility, background-load gaps, genuine zero and change-only reporting. |
| 7–8 | ACCEPTED_WITH_MODIFICATION | Preserve all observation fields, navigation ownership, idempotent event identity, revision ordering and complete deduplicated deltas. Snapshot emitted values before batching. |
| 9 | ACCEPTED_WITH_MODIFICATION | Apply finding 3 and retain existing transport, retention and access controls. Prohibit persistent identity expansion by implication. |
| 10–11 | ACCEPTED_WITH_MODIFICATION | Use explicitly triggered standalone instrumentation guidance covering supported soft navigation, browser and iframe limitations, optional attribution and diagnostic minimization. |
| 12–13 | ACCEPTED_WITH_MODIFICATION | Retain batching, approved fallback, receiver reconciliation and GA4 reconstruction with actual export-field verification. |
| 14 | ACCEPTED_WITH_MODIFICATION | Retain metric-specific eligible counts, comparable cohorts, explicit percentile convention, uncertainty, units and source-specific assessments. |
| 15 | ACCEPTED | Preserve measured LCP subparts, INP phases and CLS clusters with initiating causes. |
| 16–17 | ACCEPTED | Exclude implementation infrastructure and causal remediation execution. Preserve trace requirements, matched retesting and scoped handoff. |
| 18 | ACCEPTED | Maintain explicit historical and runtime evidence gaps. |
| 19 | ACCEPTED_WITH_MODIFICATION | Require exhaustive requested-stage accounting, exercised-case records and actionable outstanding evidence. |

## 4. Mandatory technical safeguards

- **Lifecycle.** The [comparison README](https://github.com/GoogleChrome/web-vitals/blob/94b3b4bced9d63b4ff6bfb8290bf1f505daa00bb/README.md) supports buffered observation, repeated emissions and new bfcache identities. Hidden-state reporting can precede later updates. Preserve legitimate signed deltas and latest valid revisions. Never substitute the largest observed cumulative value for the final value.
- **Navigation.** Current [metric types](https://raw.githubusercontent.com/GoogleChrome/web-vitals/main/src/types/base.ts) make `navigationURL` optional. Preserve validated navigation-time ownership or mark route attribution unavailable. Separate traditional and opted-in streams, including initial-page finalization, fresh CLS/INP, soft-navigation paint semantics and zero soft-navigation TTFB. Avoid double-counting comparisons.
- **Delivery.** Flush available approved observations on hidden visibility changes without waiting for every metric. [Beacon success establishes browser queueing](https://developer.mozilla.org/en-US/docs/Web/API/Navigator/sendBeacon#return_value). Require independent accepted-record matching across identity, value semantics, units, release, route and timing. Preserve uncertain receipt without replay.
- **Population.** Keep [Search Console groups](https://support.google.com/webmasters/answer/9205520?hl=en), PSI origin fallback, eligible CrUX visits and first-party cohorts distinct. Account for delayed windows and release coverage. The [PSI API documentation](https://developers.google.com/speed/docs/insights/v5/get-started) announces planned field-data removal. Inspect actual supplied fields before relying on legacy helper assumptions.

## 5. Acceptance design and limits

**ACCEPTED_WITH_MODIFICATION.** The proposed fictional CLS arithmetic is correct. Require independent population evidence for the four-visit illustration. Add boundary-value tests, scaled CLS, insufficient INP versus missing LCP/CLS, mismatched release, repeated hidden returns, missing delta sequences, unsupported navigation, revoked consent before dispatch and absent receiver acceptance. Exercise report-only completion without loading the specialist reference and triggered completion with it.

Capture the appendix’s complete observed receipts after amendment. The current baseline requires revision on rubric dimensions 1–8. Dimension 9 passes static baseline inspection and requires renewed assessment after adding references.

**Rights.** Apply `THIRD_PARTY_NOTICES.md:3–9,18,23–25`. Retain methods through original English guidance. No third-party prose, code, fixtures, helper implementations or infrastructure may be imported.

**Review limits.** Public documentation inspected 2026-12-12 UTC. Current package metadata reports 6.2.3. Comparison-commit package metadata remained inaccessible. Historical P06 parity, complete upstream byte equality, deployed capabilities and #9 final acceptance were not independently established. Commit `02b6282` confirms pilot implementation. Preserve the dependency gate.

No mutations, installations, live SEO operations, test execution, publication approval or final acceptance occurred.
