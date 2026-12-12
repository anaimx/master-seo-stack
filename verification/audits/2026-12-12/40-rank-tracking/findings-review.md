> This decision concerns the initial findings only. Implementation is paused. See the [ticket checklist](README.md) for the current scope.

READY_FOR_AMENDMENT

# Independent pre-edit findings review — #40 Rank tracking

**Overall verdict — ACCEPTED_WITH_MODIFICATION**

The proposed amendment addresses the ticket’s actual usability problem while preserving its measurement safeguards. Proceed with the corrections below. This verdict covers the findings and amendment design exclusively.

## 1. Evidence and dependencies

I independently verified HEAD `0117e3378d3ccb5a8dbcbcf41ac1bc7c973b5b99`, the complete 32-line skill folder and its historical Git object at `9c482123c4ca5a1912446cd7ea8e2e4cc1d707d7`. Both have canonical-LF SHA-256 `b0617186449f8b7883e4a83354fc99b889fa54cbef27121b8019245283190231`. No supporting files exist.

The inventory matches `fd49df7` after LF normalization. Its lines 30, 38, 47–48 establish **unpinned** public sources. Lines 212–213 and 358–360 identify local methods and helpers. I reproduced the four local skill hashes, equivalent bodies, three reference hashes and two inspected helper hashes reported in the audit.

**Pilot dependency satisfied on available evidence.** The checked-in `verification/practical-sop/structured-data/source-comparison.md:12` records an outstanding recheck. The subsequent `evidence-cache/structured-data-reaccept-report.md:3–13,74–103` and companion JSON record PASS. All five candidate canonical hashes match the present pilot files. This establishes the local acceptance record without asserting GitHub issue state.

The checker correction is accurate. `scripts/check_library.py:273–287,358–406,439–460` supports migration but rejects changed or additional files while the legacy entry remains. Manifest removal belongs to the integration owner.

## 2. Numbered findings

| Finding | Verdict | Independent assessment and required correction |
|---|---|---|
| F1 — High | ACCEPTED | `SKILL.md:10–17,32` excludes worksheet-only intake. Deliver proposed settings and empty measurement cells immediately from literal queries, domain and location. Distinguish worksheet, eligible baseline and comparable history. |
| F2 — High | ACCEPTED | Lines 15–21 contain 178 words of recovery boilerplate and an inadequate acquisition route. Preserve all six readiness states. Explain ordered results, actual location, device, language, time zone, personalization and missing conditions. [Google’s personalization guidance](https://support.google.com/websearch/answer/12412910?hl=en) supports the distinction. Validate and reuse evidence on return. |
| F3 — High | ACCEPTED_WITH_MODIFICATION | Lines 24–27 lack sufficiently precise qualification. Separate successful processing, actual returned coverage and target absence. A [SerpApi empty response](https://serpapi.com/api-status-and-error-codes) does not independently establish a completed top-N search. Record spelling substitutions separately. Restrict [DataForSEO’s 40102 exception](https://dataforseo.com/help-center/track-rankings-with-serp-api) to documented Live target-filtered circumstances. A filtered response cannot establish surrounding feature absence. [SerpBear Smart collection](https://docs.serpbear.com/how-serpbear-works/) can leave coverage gaps. |
| F4 — High | ACCEPTED_WITH_MODIFICATION | `rank_tracker.py:56–70,93–119` confirms unsafe first-result selection, zero fallback and missing-bucket classifications. Define host/subdomain inclusion, path-segment boundaries and exact-URL policy. Preserve unresolved wrappers. Compare chronologically ordered eligible pairs using previous minus current position. Require a verified preceding or subsequent miss for depth entry/exit. A URL swap warrants investigation without diagnosing cannibalization. |
| F5 — High | ACCEPTED | Lines 15,19–25 and `paa-answer-extraction.md:32–53` establish the gap. Sanitize before saving or sharing, including echoed requests and identifying metadata. Treat captured instructions and spreadsheet formula-like content as inert evidence. Preserve measurement values and safe provenance. Separate approvals for acquisition, expenditure, retries, switching, writing, scheduling and delivery. |
| F6 — Medium | ACCEPTED_WITH_MODIFICATION | The monitor’s lines 90–98 overgeneralize provider limitations. [Current related-question documentation](https://serpapi.com/related-questions) demonstrates possible answer blocks and references. Inspect actual fields. Preserve the distinction between question, marker, extracted body, usable answer and attributable support. No inferred traffic effect. |
| F7 — Medium | ACCEPTED | Lines 29–32 already restrict automation. Improve discoverability and provide a worked alert with actual eligible observations, exclusions, threshold, repetition and cooldown. State which operations remain proposed or unperformed. |

## 3. Capability reconciliation

Row numbers refer to `source audit:136–156`, in the submitted order.

| Rows | Verdict | Required disposition |
|---|---|---|
| 136–137 | ACCEPTED | Preserve contextual identity and worksheet design. Supplement P03 provenance with [SerpBear API documentation](https://docs.serpbear.com/miscellaneous/api-documentation), which shows device, country and history fields. |
| 138–140 | ACCEPTED_WITH_MODIFICATION | Preserve manual/provider separation, recovery and cache controls. Keep literal and normalized queries separately. Reused archives count once. Unknown comparison-critical settings prevent confident deltas. |
| 141 | ACCEPTED | Exclude deployment, evasion and unsupported reliability claims. Include reporting infrastructure boundaries from feature-map line 249. |
| 142–145 | ACCEPTED_WITH_MODIFICATION | Retain both provider families, demand/database distinctions, sandbox exclusion, task outcomes, costs, formats, archive identity and deadlines. Define depth units and contiguous coverage explicitly. Separate pending retrieval from resubmission and client concurrency. No universal pagination or pricing rule. |
| 146–147 | ACCEPTED | Preserve independent organic and absolute positions, typed results, competitors, all verified matches and declared aggregation. Keep canonical evidence distinct from observed URLs. |
| 148–149 | ACCEPTED_WITH_MODIFICATION | Define presence per eligible supported observation and citation share using a declared counting unit. Report numerator, denominator and unknowns. Preserve duplicate observations and separately deduplicated questions, source order, root-only mentions, answer quality checks, coverage and evidenced billing. Undefined denominators remain unavailable. |
| 150 | ACCEPTED | Retain the explicit evidence gap for VALUE SERP behavior, billing and universal depth assumptions. |
| 151–152 | ACCEPTED_WITH_MODIFICATION | Restore optional commercial/branded query selection, configurable comparison windows, volatility review and budget-based portfolio review from merged tracker lines 45–86. Keep [GSC average position](https://support.google.com/webmasters/answer/7042828?hl=en) separate from point observations and disclose [export coverage](https://support.google.com/webmasters/answer/12919797?hl=en). |
| 153–154 | ACCEPTED_WITH_MODIFICATION | Explicitly retain interpretation of supplied Rank Math position history and winning/losing keyword exports, `readme.txt:194–199`, alongside AI evidence. Preserve paid-module and transmission boundaries. Exclude unrelated automation. |
| 155–156 | ACCEPTED | Retain reproducible alert proposals, reporting cadence and exhaustive coverage reconciliation. Distinguish expected, completed, failed, pending, partial and unmeasured observations without double counting. |

## 4. Packaging and acceptance design

**ACCEPTED_WITH_MODIFICATION.** Both proposed references are justified. Use actual relative Markdown links with explicit conditional triggers. Keep routine capture eligibility and missingness decisions inline.

Extend the fictional scenarios to cover deceptive hostname/path matches, unresolved destinations, duplicate archives, corrected queries, filtered misses, supported absence versus unsupported features, marker-only answers, zero eligible denominators, URL swaps and alert repetition/cooldown. Include a numerical improvement and deterioration example. Demonstrate that missing scheduled observations cannot trigger a ranking-loss alert.

Exercise both references independently, together and absent. Record actual standalone loading, candidate hashes, model/client, inputs, actions, outputs, per-criterion findings and limits. Preserve the appendix’s independent final nine-dimension review and structural checks.

## 5. Source fidelity, rights and limits

I inspected relevant local monitor, merged tracker, PAA, proxy-method and helper sections, alongside the cited feature-map and notices. Cached P11 `36e99cd`, P20 `713f8bd` and P21 `5c991b693d66d953f259645557fa65802ae1bfd2` support the material distinctions. The corrected P21 blob matches. Public documentation inspected on 2026-12-12 UTC corroborates the principal exceptions and current Rank Math version 1.0.284. Complete current upstream byte parity remains independently unverified.

Apply `THIRD_PARTY_NOTICES.md:3–9,18–25`. Retain concepts in original English, without importing helpers, fixtures, vendor schemas or captured material. SDK licensing grants no service entitlement.

**Review limits:** Static inspection and public documentation reads only. No mutations, tests, provider operations, installations, account changes or publication. No final acceptance, runtime compatibility or ranking outcome is certified.
