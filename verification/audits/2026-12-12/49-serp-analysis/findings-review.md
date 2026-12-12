> This decision concerns the initial findings only. Implementation is paused. See the [ticket checklist](README.md) for the current scope.

READY_FOR_AMENDMENT

# Independent findings review — #49 `serp-analysis`

**Overall verdict: ACCEPTED_WITH_MODIFICATION**

The proposed amendment preserves the essential analytical capabilities, subject to the corrections below. This clears the independent findings-review stage only. The separate #9 dependency remains applicable under `issue snapshot:52–53`. Its completion was not independently established here.

## 1. Independently verified evidence

- Confirmed HEAD `0117e3378d3ccb5a8dbcbcf41ac1bc7c973b5b99`. The complete skill folder contains only `SKILL.md:1–33` (S). Its canonical-LF SHA-256 is `e140edb4e82052e441bebcfd23573ef8542d0fb471d19d1d3f8addb3ad027868`, identical at baseline `9c482123`.
- Confirmed `fd49df7:ana-seo/references/sources.md` matches `fd49df7:ana-seo/references/sources.md`. Reviewed the ticket, authoring appendix, notices and 14 directly applicable feature-map rows. Adjacent rows 62, 153 and 190 clarify ownership boundaries.
- Confirmed the seven historical local body hashes at inventory lines 82–83, 147, 185, 206, 212 and 214, including the managed wrapper quality gate. The cited local reference hash prefixes also match.
- Verified P04 `b209a097` SXO body and references against cached manifest material, and its current matching SXO blob. Verified P23 `534d90eb` research blob `f1d080931b191b3bd37c6abcf8f1c2da5bfbbe97` and compared current `d46435f0`.
- Confirmed P20 `713f8bd0` SDK and three knowledge-base file blobs, and P21 `5c991b69` README blob, against current default-branch files. Inventory lines 47–48 establish no historical pins for either.

## 2. Numbered findings

| Finding | Verdict | Independent assessment |
|---|---|---|
| 1 | ACCEPTED | High. S11 mixes collection, analysis and commercial prerequisites. S15 contains 178 whitespace-separated words. The prewalk’s 144-word figure is incorrect. Preserve S17’s useful minimum and replace S19’s homepage link with practical capture instructions. |
| 2 | ACCEPTED | High. S15–25 contains partial recovery safeguards but lacks explicit hostile-input handling, sanitized evidence retention and complete resume validation. Historical `seo-dataforseo:252–275` supports the correction. |
| 3 | ACCEPTED | High. S24 states the principle without actionable failure decisions. P20 `SKILL.md:204–231` and P21 `README.md:54–89,153–211` establish materially different response and asynchronous semantics. |
| 4 | ACCEPTED_WITH_MODIFICATION | High. Preserve S27 and restore the managed quality gate’s lines 8–14. The three-page illustration comes directly from that local source. [DataForSEO’s coverage guide](https://dataforseo.com/help-center/what-is-max-crawl-pages-and-how-does-it-work) establishes variable page yield and page caps, without establishing that specific numerical example. |
| 5 | ACCEPTED_WITH_MODIFICATION | High. Local `serp-feature-geo-monitor:91–140` and `references/paa-answer-extraction.md:55–130` substantiate extraction-quality risks. Reject universal provider limitations and fixed character-length cutoffs. Validate each actual answer and citation. |
| 6 | ACCEPTED_WITH_MODIFICATION | High. Restore classification cues and qualified consensus from P04 `seo-sxo:49–93` and local `seo-sxo:49–100,237–258`. Require comparable, sufficiently evidenced results before recommending a format change. |
| 7 | ACCEPTED | Medium. Map 189 and 255 explicitly preserve both editorial rubrics and optional outlines. Local `seo-sxo:124–170` supplies stronger evidence boundaries than the historical upstream body. |
| 8 | ACCEPTED_WITH_MODIFICATION | Medium. S33 already requires reconciliation. Expand it into checkable completion criteria and supplement the proposed example with capture context, one supported hypothesis and the exact missing evidence. |

## 3. Capability reconciliation verdicts

Row numbers below follow the submitted reconciliation table in order.

| Rows | Verdict | Required treatment |
|---|---|---|
| 1–3 — dated observation, recovery, authorization | ACCEPTED | Preserve minimum and optional inputs, all prerequisite states, secure integration boundaries, explicit operation approvals and reuse of valid evidence. |
| 4–6 — provider selection, typed requests, endpoint families | ACCEPTED | Keep first-party aggregates, live observations, historical databases, demand metrics and synthetic results separate. Preserve supplied-export-only analytics. |
| 7 — request and errors | ACCEPTED_WITH_MODIFICATION | Check transport, envelope, every task, echoed parameters and actual payload. Distinguish submitted tasks, result objects, individual items and organic rows. Reconcile estimated versus actual charges without double counting. |
| 8–9 — provider identity and archives | ACCEPTED | Preserve raw format, JSON errors, archive identity, observation/retrieval times, timeouts and bounded deadlines. Separate queued jobs from client concurrency. |
| 10 — literal dataset | ACCEPTED_WITH_MODIFICATION | Preserve literal observations independently of discovery deduplication. Record comparable URL and domain intersections separately, with excluded rows and denominators. Empty or unusable pairs cannot establish zero overlap. |
| 11–13 — ordered rows, identity, resolution | ACCEPTED_WITH_MODIFICATION | Apply the rank, grouping, resolution and coverage safeguards below. |
| 14–15 — verticals and features | ACCEPTED | Preserve dedicated versus embedded surfaces, source-specific schemas, image rights, location precision, sponsors, feature order and separate AI evidence fields. |
| 16 — expanded questions | ACCEPTED_WITH_MODIFICATION | Count observations, unique questions, substantive answers and usable citations separately. Preserve provider-specific answer provenance and initial-block coverage. |
| 17–19 — backwards analysis, classification, stories | ACCEPTED_WITH_MODIFICATION | Preserve all eight types and mixed intent. Show observed versus classifiable denominators, ambiguity, ties and counterexamples. Treat consensus bands as optional editorial heuristics. |
| 20 — deeper review | ACCEPTED_WITH_MODIFICATION | Retain the seven stated weights and four 25-point dimensions, scoring direction, evidence per dimension, null incomplete totals and weakest-supported-area prioritization. Distinguish static content order from observed layout. |
| 21 — scope and zero | ACCEPTED_WITH_MODIFICATION | Preserve filter provenance, missingness and scope-specific aggregation. Update the historical API limitation as described below. |
| 22–23 — reporting and exclusions | ACCEPTED | Reconcile every requested item and retain practical handoffs without importing external infrastructure or requiring unrelated skill folders. |

## 4. Technical safeguards and missing facts

**Rank semantics.** P23 `research.mdx:159` uses its normalized numeric `position`. Native [DataForSEO Live Advanced](https://docs.dataforseo.com/v3/serp/google/organic/live/advanced/) uses `position` for alignment, `rank_group` for type-relative order and `rank_absolute` for block order. Nested groups can have container-relative positions. Preserve parent context, actual page and original fields. Never derive global organic rank from a cropped screenshot.

**Resolution.** The same specification distinguishes goto resolution from poisoned-result resolution. The latter adds a page charge and conflicts with `udm=web` or `udm=14`. Recheck the announced December 21, 2026 default change before authorized use. Require a comparable verified positive control before batch recovery. Keep unresolved destinations unknown. Multiple URLs establish overlap only, without proving harmful cannibalization.

**Provider drift.** [SerpApi’s related-question documentation](https://serpapi.com/related-questions) documents answer snippets and references for supported variants. Local lines 97–101 cannot establish a universal limitation. Preserve question-only evidence whenever actual answer fields are missing.

**Current reporting.** [Google’s Search Analytics reference](https://developers.google.com/webmaster-tools/v1/searchanalytics/query) supports generative-AI scope. [Current P23 data guidance](https://seoskill.dev/docs/data) distinguishes aggregate AI reporting, unavailable query/position evidence and overlapping web totals. Preserve the historical 403 receipt separately. Shared map corrections belong to the integration owner.

## 5. Acceptance design, rights and limits

**ACCEPTED_WITH_MODIFICATION.** Retain all six proposed offline scenario classes. Add grouped organic children, misleading host matches, incomplete page coverage, equal and boundary consensus percentages, missing scoring evidence, duplicate corrections, conflicting capture contexts and unsupported verticals. Exercise each reference both triggered and absent. Record observed outputs and individual criteria against the exact amended revision under appendix lines 95–117.

**Rights — ACCEPTED.** Apply `THIRD_PARTY_NOTICES.md:7–23`. Retain independently expressed methods only. Preserve separate FLOW attribution, local licensing uncertainty and SDK/service/data rights boundaries.

**Review limits.** Static inspection and public documentation reads dated 2026-12-12 UTC. Selected upstream sections and file identities were independently checked. Current entitlements, billing outcomes, connector availability and real-world recovery behavior remain unverified. No mutations, tests, provider requests, installations or publication occurred. Final SOP acceptance requires separate post-edit review and observed evidence.
