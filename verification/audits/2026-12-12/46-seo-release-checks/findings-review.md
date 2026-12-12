> This decision concerns the initial findings only. Implementation is paused. See the [ticket checklist](README.md) for the current scope.

READY_FOR_AMENDMENT

# Independent pre-edit findings review — #46

**Overall verdict — ACCEPTED_WITH_MODIFICATION**

The proposed amendment addresses the ticket’s primary outcome and preserves the important release safeguards, subject to the corrections below. This verdict clears the findings and proposed scope for amendment within the existing dependency and branch rules. It does not accept an implementation or authorize publication.

## 1. Independent evidence verification

Verified worktree HEAD `0117e3378d3ccb5a8dbcbcf41ac1bc7c973b5b99`. All three release-check files match HEAD, their legacy Git objects and `scripts/legacy_skills.json:79–83` by canonical-LF SHA-256. The audit’s three hashes are correct. `fd49df7:ana-seo/references/sources.md` matches the `fd49df7` inventory object.

Read the complete release-check folder, both historical and integration-base automotive calculation bodies, ticket, applicable appendix and recovery requirements, notices, feature-map rows and relevant validator logic. Inspected the four named local source bodies and their specialist references, including the form notification boundary. Independently consulted public documentation on 2026-12-12 UTC.

The prewalk’s assertion that P01 historical and current versions are identical is rejected. The [pinned skill](https://raw.githubusercontent.com/seo-skills/seo-audit-skill/f43ba12d65898cea8f043ec2d87fc413c4ca9e0c/SKILL.md) identifies 8.0.1, while the [public main skill](https://raw.githubusercontent.com/seo-skills/seo-audit-skill/main/SKILL.md) identifies 8.1.0. The inventory’s 8.0.0 description is historical metadata.

## 2. Numbered findings

| Finding | Verdict | Independent determination |
|---|---|---|
| 1. Intake and decisions | **ACCEPTED** | `SKILL.md:11,17,24` acknowledges proposals but makes the starting threshold unnecessarily technical. Begin with the proposed change and affected surface. Combine applicable routes and identify the evidence each proposed check needs. |
| 2. Standalone dependency | **ACCEPTED_WITH_MODIFICATION** | `automotive-claims.md:7` escapes the package. Both dependency hashes and the 18-to-49-line expansion are verified. Retain substantive calculations locally, including the additional compatibility and maintenance rules detailed below. |
| 3. Lab reproducibility | **ACCEPTED_WITH_MODIFICATION** | `SKILL.md:26` and `lab-assertions.md:6–10` omit material configuration semantics. Preserve version-specific defaults, representative-run selection, configuration exclusivity and artifact completeness. Distinguish disabled assertions from unavailable underlying measurements. |
| 4. Tool failure classification | **ACCEPTED_WITH_MODIFICATION** | `SKILL.md:24,30` already distinguishes broad outcomes. Add precise, conditional P01 interpretation. An unevaluable rule can fail the tool gate while its underlying measurement remains `NOT CHECKED`. |
| 5. Recovery and authorization | **ACCEPTED** | `SKILL.md:13–21` contains useful recovery instructions but lacks explicit hostile-evidence handling and complete resume validation. Preserve six prerequisite states, separate unresolved errors and require operation-specific approvals. |
| 6. Conversion evidence | **ACCEPTED_WITH_MODIFICATION** | `SKILL.md:27` and `automotive-claims.md:9` underspecify actual submission integrity. Restore the relevant acceptance, failure, deduplication, notification and cleanup checks without importing a full conversion-optimization workflow. |
| 7. Page and migration checks | **ACCEPTED** | `SKILL.md:25,28–29` requires actionable comparisons and coverage decisions. The three viewport widths are already conditional. Retain them for UI changes and separate their verification from rollback. |
| 8. Specialist fact review | **ACCEPTED_WITH_MODIFICATION** | `automotive-claims.md:3–11` provides a sound starting boundary. Restore document-specific verification, calculation reconciliation and restricted discretionary exceptions. Avoid universalizing Malaysian dealer policies or dated financing terms. |
| 9. Output and completion | **ACCEPTED_WITH_MODIFICATION** | `SKILL.md:30–33` lacks worked examples. Include the proposed and measured examples, plus an explicit outcome for fully passing measurements awaiting operational authorization. |

## 3. Capability reconciliation decisions

Rows below follow the audit’s capability table in its original order, numbered 1–28.

| Rows | Verdict | Required disposition or correction |
|---|---|---|
| 1–3 | **ACCEPTED** | Preserve tailored proposals, recovery, candidate identity, approved rules and separate permissions. |
| 4–5 | **ACCEPTED** | Preserve independent factual, mechanical, measurement and authority review. Keep evidence layers distinct. Optional reviewer involvement in ordinary releases does not waive mandatory migration review. |
| 6–10 | **ACCEPTED_WITH_MODIFICATION** | Retain the mapped page, graph, multilingual, media and trust checks. Compare intended versus observed targets. Distinguish incomplete graphs, unavailable fragment evidence and capped sweeps. Robots restrictions can prevent discovery of `noindex`, as [Google documents](https://developers.google.com/search/docs/crawling-indexing/block-indexing). |
| 11–14 | **ACCEPTED** | Preserve emitted-output checks, two contrasting bound records, source-derived labels, migration outcomes, conditional viewport checks and reviewable lint/build evidence. |
| 15–18 | **ACCEPTED_WITH_MODIFICATION** | Retain conditional automotive verification. Add minimum charging current, regional connector compatibility, PHEV versus BEV assumptions, incompatible driving cycles and manufacturer distance-or-time maintenance limits. Preserve lender-schedule precedence and unknown-basis withholding. Exceptions require recorded evidence, exact candidate, approver, scope and date. |
| 19–20 | **ACCEPTED_WITH_MODIFICATION** | Preserve stage-specific evidence and privacy-safe correlation. Add script version coverage across affected pages, exact submitted-value readback, negative-event suppression, retired-surface checks and cleanup verification. A timeout requires backend reconciliation before resubmission. |
| 21–22 | **ACCEPTED** | Preserve comparable runs, filtered coverage, existing audit extensions, readiness, authenticated state, private artifacts and actual revision attribution. |
| 23–25 | **ACCEPTED_WITH_MODIFICATION** | Apply the precise assertion, budget and CLI distinctions below. Keep specialist interpretation conditional on the supplied tool and version. |
| 26 | **ACCEPTED_WITH_MODIFICATION** | Preserve rollback, independent readback, failed runs and exhaustive accounting. Separate measurement outcome, release readiness and permission to perform the next operation. |
| 27–28 | **ACCEPTED** | Infrastructure exclusions and explicit evidence gaps are appropriate. Unsupported dependencies remain unresolved without fabricated parity. |

### Technical safeguards requiring explicit preservation

- [LHCI configuration](https://raw.githubusercontent.com/GoogleChrome/lighthouse-ci/main/docs/configuration.md), lines 615–788, confirms four aggregation methods. `median-run` selects a representative run using performance metrics. No-options assertions default to optimistic aggregation and minimum score 1. Preserve matching URL policies, score fractions, numeric units, item counts and all expected runs. Missing ordinary output alone cannot establish failure or success.
- `budgetsFile` excludes **every other assert option**. Inline resource sizes use bytes. [Budget format](https://raw.githubusercontent.com/GoogleChrome/budget.json/master/README.md), lines 49–91, uses transfer kilobytes, request counts and the last matching budget. Separate build configurations and final URL groupings.
- [Pinned SEOmator configuration](https://raw.githubusercontent.com/seo-skills/seo-audit-skill/f43ba12d65898cea8f043ec2d87fc413c4ca9e0c/docs/configuration.md), lines 151–185, confirms score-independent overrides, ignored-priority enforcement, invalid exclusions, and the MCP limitation. A required rule with **no reading on any page** can cause exit 1. Preserve per-URL missingness independently, plus coverage thresholds, execution/configuration exit 2 and cancellation 130.
- Local `form-conversion-diagnostics/SKILL.md:61–81,97–111` and `headless-form-backend/SKILL.md:17–23` support telemetry validation and isolated notification safeguards. Zero observed requests cannot independently establish user intent. Reject fixed bot classifications, universal propagation delays and unsupported zero imputation.

## 4. Evidence gaps, rights and acceptance design

**Source record — ACCEPTED_WITH_MODIFICATION.** P05, P07 and P15 lack historical pins. The cached P07 README hash and metadata match the audit. Cached P23 pinned and current bodies differ, but the additional live-verification instruction appears in [public main](https://raw.githubusercontent.com/iannuttall/seo/main/skills/seo/SKILL.md), lines 45–47, and is absent from cached current lines 50–51. Attribute that addition precisely. Pinned P01 quickstart, detailed P23 site-guide content and mutable HEAD identities remain unverified.

**Rights — ACCEPTED.** Follow `THIRD_PARTY_NOTICES.md:3–25`. Preserve methods through original English guidance. Exclude third-party expression, helpers, fixtures, implementation code and proprietary operational details. Local metadata and public license declarations do not establish blanket redistribution rights.

**Test design — ACCEPTED_WITH_MODIFICATION.** Retain all six proposed offline classes. Add a passing-but-unauthorized candidate, mixed release routes, overlapping budget paths, disabled versus absent assertions, partial rule coverage, duplicate or timed-out submissions, and an unsupported owner exception. Verify conditional loading for every added reference. For B17, report the calculated median of 2,700 ms and identify the metric and URL. Record observed responses, actions, revision, host/model, loaded files and criterion outcomes.

**Limits.** Static independent review only. No tests, installations, provider operations, live SEO checks, account changes or repository mutations were performed. The integration owner retains manifest responsibility. Respect the #9 dependency and require independent post-edit acceptance.
