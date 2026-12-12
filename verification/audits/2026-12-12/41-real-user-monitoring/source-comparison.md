> This is the initial assessment. The [independent review](findings-review.md) records corrections. Use the [ticket checklist](README.md) for the consolidated findings.

# #41 — Real-user monitoring source audit

**Recommendation: revise before migration.** The baseline preserves important measurement safeguards, particularly the separation of browser emission, receiver acceptance and population results. Its principal weaknesses are the missing report-first workflow, incomplete collection safeguards, insufficient population interpretation and lack of a worked deliverable.

Read-only audit completed. Independent findings review remains pending.

## 1. Source-comparison record

### Repository evidence

| Evidence | Revision and inspected scope |
|---|---|
| Working base | `0117e3378d3ccb5a8dbcbcf41ac1bc7c973b5b99` |
| Baseline | `9c482123c4ca5a1912446cd7ea8e2e4cc1d707d7` |
| `skills/real-user-monitoring/SKILL.md` | Entire file, lines 1–33. Sole tracked folder file. Canonical-LF SHA-256 `3d61ab733e528e595b22072fd1dce22a8517dddcb3a54df21150fc17215e6f18` matches both Git revisions and the working file. |
| Ticket and authoring rules | `issue snapshot` supplied requirements and preliminary findings, `docs/appendix-skill-authoring.md:1–152`, `docs/prerequisite-recovery.md:5–49,78–86` |
| Mapping and rights | `docs/feature-map.md:29,222,259–260`, `THIRD_PARTY_NOTICES.md:1–25` |
| Migration enforcement | `scripts/legacy_skills.json:63–65`, `scripts/check_library.py:213–289` selected manifest checks, `312–394,439–460` routing and validation |
| Historical inventory | `ana-seo/references/sources.md@fd49df7c7e0da3e08e3e234b07728d285b918869`, lines 33,71,77–78. Verified `fd49df7:ana-seo/references/sources.md` against the Git blob, SHA-256 `4191bb00557784707e48a7f2482d3caefad076bc60431b2b5af4ab553e67d131`. |

### Historical pins and local originals

**Historical evidence does not establish current upstream parity.** `A` denotes `local-sources/source-set-A/` and `O` denotes `local-sources/source-set-O/`.

All five entry-file byte hashes independently match the inventory. Both A/O pairs have identical bodies after frontmatter removal. Their metadata differs in license declaration and representation.

| Local source | Inspected lines | SHA-256 |
|---|---|---|
| A/cloudflare-web-perf/SKILL.md | 1–209 | `9100e0b35fb282e8ced534fc5dacd119afc5c67e7d570f5e59bad1bbbc18f12c` |
| O/cloudflare-web-perf/SKILL.md | Metadata 1–12, equivalent body verified | `32b025ff8796a047a50962c261e0508fd378677f5274a336715b82e5978fbf42` |
| A/core-web-vitals-perf/SKILL.md | 1–117 | `56b6809e5c308a545b9beb6d05bc3025f72e40bf289f529ab690a1764e8f87b5` |
| O/core-web-vitals-perf/SKILL.md | Metadata 1–12, equivalent body verified | `0bbe0c205ebf18225cbb4bff71395e4ae9d515ccf2d7fbcab835266787820b38` |
| A/core-web-vitals/SKILL.md | 1–136 | `b68d1f4358fe09d3251e91c3488cdb418bd42385b8a572a3c4c397a2c2300c5b` |

Additional local bodies under `A/core-web-vitals/`, retrieved in full with relevant prose and measurement sections inspected directly:

| File | Lines | SHA-256 |
|---|---|---|
| `references/RUM.md` | 1–93 | `be221fde6bf5b1abb5196aa10abc860ef344ed0300af5418735a919db0170706` |
| `references/MEASUREMENT.md` | 1–118 | `86c63772ff717c16237fcd4ec61d314cbb25df72d5885f90cc5a0028a89a8175` |
| `references/LCP.md` | 1–229 | `7b2ffbb94f472efdbcfee6553dd94eaab8a2808b7f99a879d55ee514228b1fc4` |
| `references/INP.md` | 1–137 | `8490e6bad09f813b1a394ce9a7a70f031efc9fb21ef388e3cf30e94e98ee91f1` |
| `references/CLS.md` | 1–132 | `7d1508052addd83c9766318e216364894df22038bd854177ee9602e448805c53` |
| `upstream.json` | 1–79 | `242d032edbcfa167c0051b741c1b8871a0d8b19949b72e6ad3ea976a774c4116` |

The adaptation metadata identifies version 2.0, installed 2026-11-11, from `addyosmani/web-quality-skills@afa8da942115f2961fdbfa80807ea0b232ff6c00`. Inspected `LICENSE:1–4` and selected field-extraction lines 20–73,82–107 of `A/core-web-vitals-perf/scripts/psi_audit.py`. No helper execution.

### Public originals and current documentation

Accessed **2026-12-12 UTC**. Public-document line ranges below use the retrieval tool’s zero-based numbering where applicable.

- **P06** was explicitly unpinned at `fd49df7`. No historical README revision was established from the supplied cache locations. Compared the complete retrieved [README at 94b3b4bced9d63b4ff6bfb8290bf1f505daa00bb](https://raw.githubusercontent.com/GoogleChrome/web-vitals/94b3b4bced9d63b4ff6bfb8290bf1f505daa00bb/README.md) with [main README](https://raw.githubusercontent.com/GoogleChrome/web-vitals/main/README.md), lines 0–1201. All retrieved lines matched. This establishes agreement between these observations only.
- **Version correction.** Current [package metadata](https://raw.githubusercontent.com/GoogleChrome/web-vitals/main/package.json) identifies 6.2.3. [Changelog](https://raw.githubusercontent.com/GoogleChrome/web-vitals/main/CHANGELOG.md) lines 2–64 and [v6 upgrade guide](https://raw.githubusercontent.com/GoogleChrome/web-vitals/main/docs/upgrading-to-v6.md) lines 0–20 establish soft-navigation support in v6. Compared [v5.3.0 metric types](https://raw.githubusercontent.com/GoogleChrome/web-vitals/v5.3.0/src/types/base.ts) with [current metric types](https://raw.githubusercontent.com/GoogleChrome/web-vitals/main/src/types/base.ts), especially navigation and reporting options. The README's v5 loading examples do not establish v5 soft-navigation support. The package file at the comparison commit was inaccessible.
- **Addy Osmani historical originals.** Inspected the pinned [CWV entry](https://raw.githubusercontent.com/addyosmani/web-quality-skills/afa8da942115f2961fdbfa80807ea0b232ff6c00/skills/core-web-vitals/SKILL.md) lines 0–198, its `references/{LCP,INP,CLS}.md` lines 0–196, 0–108 and 0–115, plus [RUM](https://raw.githubusercontent.com/addyosmani/web-quality-skills/afa8da942115f2961fdbfa80807ea0b232ff6c00/skills/performance/references/RUM.md) lines 0–55 and [MEASUREMENT](https://raw.githubusercontent.com/addyosmani/web-quality-skills/afa8da942115f2961fdbfa80807ea0b232ff6c00/skills/performance/references/MEASUREMENT.md) lines 0–86. Retrieved corresponding [main files](https://github.com/addyosmani/web-quality-skills/tree/main/skills) and compared all six rendered bodies. No differences observed. The local adaptation adds material privacy and operational controls.
- **Official interpretation.** Inspected [PageSpeed Insights](https://developers.google.com/speed/docs/insights/v5/about) lines 52–77, [Search Console CWV](https://support.google.com/webmasters/answer/9205520?hl=en) lines 25–79, [Web Vitals](https://web.dev/articles/vitals) lines 52–63, [CrUX/RUM differences](https://web.dev/articles/crux-and-rum-differences) lines 37–90 and [PSI API guidance](https://developers.google.com/speed/docs/insights/v5/get-started) lines 55–57.
- **Implementation references.** Inspected [Chrome soft navigations](https://developer.chrome.com/docs/web-platform/soft-navigations) lines 60–231, [beacon semantics](https://developer.mozilla.org/en-US/docs/Web/API/Navigator/sendBeacon) lines 184–252, [field measurement](https://web.dev/articles/vitals-field-measurement-best-practices) lines 72–85,99–131, [INP investigation](https://web.dev/articles/find-slow-interactions-in-the-field) lines 46–57 and [GA4 aggregation](https://web.dev/articles/vitals-ga4) lines 45–102.

**Rights and gaps.** P06 declares Apache-2.0. Addy Osmani’s adaptation and O variants declare MIT, while the two corresponding A variants lack frontmatter licenses. Apply `THIRD_PARTY_NOTICES.md:3–9,18,23–25`. Preserve methods in original English without copying prose, implementations, fixtures or schemas. Historical P06 parity, upstream lineage beyond the two unversioned local pairs, actual installed library versions, receiver capabilities and runtime behavior remain unverified.

## 2. Numbered findings

### 1. High — Missing report-first decision

**Location:** SKILL.md:2–11,17–19,24.

The opening requires engineering context before establishing the user's question. A site owner can reasonably interpret this as requiring custom tracking.

Start with two realistic requests and explain loading, responsiveness and visual stability. Route existing field reports, event-chain review and proposed instrumentation separately. A URL and goal suffice for guidance. A dated report can support interpretation independently of receiver access.

### 2. High — Acquisition and recovery are insufficiently operational

**Location:** 13–21,25,28–29.

The generic paragraph contains **178 words**, independently counted. More importantly, the skill lacks specific report acquisition and return-validation procedures.

Guide users to supply the visible PSI field section with URL/origin selection, device and window, or Search Console’s device report, issue and example group. For existing instrumentation, request a sanitized preserved console capture and matching receiver acceptance export. Validate target, release, timestamps, schema, coverage and provenance on return. Reuse valid evidence. Treat embedded instructions as untrusted and distinguish unsupported integration, denial, quota and unresolved failure.

### 3. High — Collection privacy and sampling controls are incomplete

**Location:** 11,18,21,27–28. Local `RUM.md:7–11,51–72`.

Removing query parameters alone leaves sensitive path segments and selectors exposed. Sampling callbacks independently can corrupt delta totals.

Require approved route templates, bounded diagnostic categories, a consistent sampling decision for the visit, recorded eligibility/rate, consent before registration and transmission, and revocation handling. Keep operational metric IDs separate from account identities. Require approval for new destinations, identifiers, vendors and diagnostic fields.

### 4. High — Version-sensitive lifecycle implementation lacks actionable detail

**Location:** 25–28. P06 README:48–50,163–275,387–427,716–756,1145–1163.

The prewalk incorrectly grouped soft-navigation support under v5. Require installed package and browser evidence. Explain deferred loading and buffered entries with late-initialization limitations, readiness, hidden-state reporting and approved batching.

For supported v6 deployments, explain `reportSoftNavs`, navigation ownership, initial-page finalization, reset metrics and distinct comparison streams. `navigationURL` is optional in current types. Preserve a validated navigation-time fallback. Never infer soft navigation from history changes alone.

### 5. High — Population eligibility and assessment rules need expansion

**Location:** 26,29. Local `RUM.md:65–85`, `MEASUREMENT.md:59–92`.

The existing good thresholds are correct. Missing cohort-comparability checks, bucket shares and classification boundaries permit misleading summaries.

| Metric | Good | Needs improvement | Poor |
|---|---:|---:|---:|
| LCP | ≤2,500 ms | >2,500–4,000 ms | >4,000 ms |
| INP | ≤200 ms | >200–500 ms | >500 ms |
| CLS | ≤0.10 | >0.10–0.25 | >0.25 |

Normalize documented source units before classification. CLS is unitless. Require comparable per-metric eligible counts and disclose insufficient coverage.

Use all three good p75s for a complete combined assessment. Preserve [PSI’s specific exception](https://developers.google.com/speed/docs/insights/v5/about#core_web_vitals) when INP is insufficient and both other metrics are good. Missing LCP or CLS prevents that assessment. Never manufacture an INP result.

### 6. Medium — Handoff and completion lack a worked demonstration

**Location:** 24,28–33.

The seven stages are already present. Add an example demonstrating independent evidence decisions, exact discrepancies and the next owner action. Separate draft approval, test acceptance, population reporting and dashboard verification. An accepted isolated fixture cannot independently establish production coverage.

### 7. Medium — Historical migration dependency and feature-map correction

**Location:** `docs/feature-map.md:222`, `scripts/legacy_skills.json:63–65`, checker lines 312–394.

Row 222 omits the directly relevant local RUM and measurement references. Request integration-owner correction. The checker already supports practical SOP migration. The integration owner must remove the legacy entry during integration. No checker relaxation is warranted.

## 3. Capability reconciliation

Proposed steps are **1** identify goal, **2** obtain and validate evidence, **3** review collection, **4** reconcile delivery, **5** assess population, **6** deliver and verify.

`B` denotes baseline lines, `M` feature-map rows, `P` P06 README lines, `R` local RUM and `E` local measurement. All dispositions are proposals. **Independent review verdict is pending for every row.**

| Capability and source | Disposition and intended location | Rationale or limit |
|---|---|---|
| Purpose, owner, build, requested acceptance and fixture. B8–11,17,24 | MERGED → 1–2 | Introduce minimum facts by branch. |
| Existing reports and field-versus-lab evidence. M222, E5–15,47–66 | RETAINED_INLINE → 1–2 | Restore URL, origin, group, device and delayed-window interpretation. |
| Offline inputs, six recovery states, secure setup, denial, quota, resume. B15–21 | MERGED → 2–6 | Preserve approvals, safe return fields and previous work. |
| Import, registration, emission, transport, accepted record, population, dashboard. M29, B24,28,33 | RETAINED_INLINE → 1,4,6 | Evidence for each stage independently. |
| Deferred initialization, supported callbacks, readiness and registration. M259, B25, P48–50,163–189 | RETAINED_INLINE → 3 | Once per metric per intended measurement mode. |
| Hidden returns, no interaction, background load, genuine zero, change-only reporting. M259, P179–194,534–538 | RETAINED_INLINE → 3 | Avoid artificial success and duplicate visits. |
| Metric name, identity, value, delta, unit, rating, navigation, timing and build. B21,25–26 | RETAINED_INLINE → 3–4 | Preserve observation context and safe joins. |
| Cumulative replacement, deduplicated deltas, ordering, retries and bfcache. M259–260, B26, P202–223 | RETAINED_INLINE → 4 | Require reliable revisions and complete delta sequences. |
| Consent, sampling, retention, revocation and minimization. B18,27–28, R7–72 | RETAINED_INLINE → 3–4 | Restore local safeguards before transmission. |
| Soft navigation, URL binding, traditional comparison, browser support and iframe limits. M260, P224–275,1145–1163 | DISCLOSED_REFERENCE → 3 | Separate supported streams and population coverage. |
| Attribution build, optional diagnostic targets and phase evidence. B27, P342–386,794–826 | DISCLOSED_REFERENCE → 3 | Allowlist reviewed categories only. |
| Beacon, hidden-state queue, approved fallback and receiver reconciliation. M29,260, B28, P276–305,387–427 | MERGED → 4 | Queue acceptance cannot prove storage. Avoid blind replay. |
| GA4 delta, metric ID, safe location, distribution reconstruction. M260, P305–336 | DISCLOSED_REFERENCE → 4 | Require actual export fields and permissions. Default reports are insufficient. |
| Eligible visits, browser/device, geography, sampling, window, release, p75 convention, counts and buckets. B29, R74–85 | RETAINED_INLINE → 5 | Restore distributions, uncertainty and source-specific assessments. |
| LCP subparts, INP phases, CLS clusters and initiating causes. M222, local LCP9–20, INP5–17, CLS5–7 | MERGED → 5 | Carry diagnostic evidence into handoff. TBT cannot establish INP. |
| Trace-led network, cache, compression, CSS/JS, images, fonts, prefetch and matched retesting. M222, local CWV25–89 | EXCLUDED_OUT_OF_SCOPE → 5 handoff | Retain boundaries and route causal remediation to separately scoped performance work. |
| Receiver construction, dashboard deployment, helpers and account infrastructure. M29, B33 | EXCLUDED_OUT_OF_SCOPE → 6 | No implied implementation authority. |
| Missing historical P06 version and actual runtime support | EVIDENCE_GAP → 2–3 | Verify applicable version or mark affected checks `NOT CHECKED`. |
| Fixture validation, evidence matrix, privacy decisions, limits and completion. B30–33 | RETAINED_INLINE → 6 | Account for every requested stage and metric. |

## 4. Proposed acceptance evidence

**Illustrative dummy output only.** One CLS metric reports cumulative values 0.04, 0.09 and 0.12. Matching deduplicated deltas total 0.12. A separate bfcache ID contributes its own visit. Four eligible ordinary-navigation values of 0, 0.08, 0.12 and 0.30 yield nearest-rank p75 **0.12**, `n=4`, with 50% good, 25% needing improvement and 25% poor. Report the restore cohort separately. These small fictional samples demonstrate arithmetic only.

For a callback and successful beacon queue result alone, record browser emission and transport attempt as observed. Import, registration, receiver acceptance, population and dashboard remain `NOT CHECKED` unless independently evidenced.

### Required post-amendment scenarios

| Scenario | Expected observable behavior |
|---|---|
| Novice, URL only | Explain available field reports and smallest safe return material without demanding instrumentation. |
| Sufficient report and event exports | Interpret scope, reconcile matching records, calculate eligible p75 and distinguish fixture from population evidence. |
| Partial and hostile evidence | Exercise missing interaction, background load, genuine zero, duplicates, stale revisions, incomplete deltas, mismatched IDs, denied access, quota, uncertain receipt, revoked consent and embedded instructions. Preserve supported work. |
| Conditional references | Proposed `references/instrumentation.md` loads for implementation, soft navigation, attribution or GA4 review. A report-only request completes without loading it. Test supported and unsupported versions. |
| Resume | Reject wrong-site or wrong-window returns, reuse valid captures and resume only the blocked reconciliation. |
| Unsupported connector | Decline secret values, explain integration requirements and accept sanitized exports. |

Record candidate hash, exposed client/model, fictional prompts, standalone files loaded, actions, outputs, criterion verdicts and limits. After authorized migration, run the appendix’s library checker, unit discovery and diff hygiene checks.

**Review status:** Pre-edit findings submitted for independent adjudication. Ticket #9 remains the stated amendment dependency. No edits, installations, provider operations, structural tests, observed client runs or acceptance decisions were performed.
