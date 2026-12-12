> This is the initial assessment. The [independent review](findings-review.md) records corrections. Use the [ticket checklist](README.md) for the consolidated findings.

# #46 — SEO release checks | Read-only source audit

**Assessment: REVISE before amendment.** The baseline protects several important release decisions, but its procedure assumes a defined gate and does not adequately teach the user how to construct one from a proposed change. Standalone packaging also fails.

This is a pre-edit audit. Independent findings review, amendment and acceptance remain pending.

## 1. Source-comparison record

**Repository** `anaimx/master-seo-stack`
**Verified worktree HEAD** `0117e3378d3ccb5a8dbcbcf41ac1bc7c973b5b99`
**Legacy baseline** `9c482123c4ca5a1912446cd7ea8e2e4cc1d707d7`
**Historical inventory** `fd49df7c7e0da3e08e3e234b07728d285b918869`

Canonical-LF SHA-256 values were independently calculated and matched both the legacy Git objects and `scripts/legacy_skills.json:79–83`.

| Baseline file under `skills/seo-release-checks/` | Lines | SHA-256 |
|---|---:|---|
| `SKILL.md` | 1–33 | `201dc6a52a4366547194ec70303ebc85215d2287b5146e4a604b4459cc68a946` |
| `references/automotive-claims.md` | 1–11 | `cb0f03467e58b59ecf12e13b029af88827f0eeb1ae8c815fe38ba0b43529ddd3` |
| `references/lab-assertions.md` | 1–12 | `b341c1ca429b2be04f2ebd7aca307c75b962c1023d915ce5bf3a0c21cabc5208` |

The supplied ticket and appendix were reviewed alongside `docs/feature-map.md` rows 13, 40, 181, 211, 219, 225, 257–258, 261–265, 274–275 and 288, `THIRD_PARTY_NOTICES.md:1–25`, `docs/prerequisite-recovery.md:15–58,78–88`, and relevant validator sections at 19–23, 213–289, 312–338, 367–398 and 439–460.

`fd49df7:ana-seo/references/sources.md` matched the historical Git object, SHA-256 `4191bb00557784707e48a7f2482d3caefad076bc60431b2b5af4ab553e67d131`. Relevant inventory rows are 28, 32, 34, 42, 50, 95, 106, 140 and 222.

### Historical pins and upstream comparison

**HISTORICAL PIN — not current upstream parity.** Public documentation was accessed on 2026-12-12 UTC. Public line numbers below refer to the retrieved documentation rendering. Cache line numbers refer to local files.

| Source | Evidence inspected and differences |
|---|---|
| P01 | [Pinned SKILL.md](https://raw.githubusercontent.com/seo-skills/seo-audit-skill/f43ba12d65898cea8f043ec2d87fc413c4ca9e0c/SKILL.md), 0–8, 155–194, and [configuration](https://raw.githubusercontent.com/seo-skills/seo-audit-skill/f43ba12d65898cea8f043ec2d87fc413c4ca9e0c/docs/configuration.md), 123–185, 250–277. Pin `f43ba12d65898cea8f043ec2d87fc413c4ca9e0c` identifies 8.0.1 despite inventory wording. [Current SKILL.md](https://raw.githubusercontent.com/seo-skills/seo-audit-skill/main/SKILL.md) identifies 8.1.0. [Current configuration](https://raw.githubusercontent.com/seo-skills/seo-audit-skill/main/docs/configuration.md) retains the inspected override semantics. [Current quickstart](https://raw.githubusercontent.com/seo-skills/seo-audit-skill/main/docs/quickstart.md), 116–128, 166–187, inspected. Pinned quickstart unavailable. |
| P05 | Historically unpinned. [Lighthouse readme](https://raw.githubusercontent.com/GoogleChrome/lighthouse/main/readme.md), 45–199, 216–232, 360–400, [programmatic use](https://raw.githubusercontent.com/GoogleChrome/lighthouse/main/docs/readme.md), 3–45, and [variability](https://raw.githubusercontent.com/GoogleChrome/lighthouse/main/docs/variability.md), 0–45. Confirmed filtering, artifacts, configuration and repeated measurement. |
| P07 | Historically unpinned. Cache `quota-2022-audit-sources/P07_head/README.md`, 103–129, 494–528, 772–797, 880–1024, 1060–1077. Metadata identifies `2a9f25f7adcb33148c2fa3004924adbaa42cdfc3`, dated 2026-11-23. SHA-256 `862b4885019af3a91815d8fb5cc029aff698b29451cedb581d2270e40a72f5b9`. [Public README](https://raw.githubusercontent.com/nurkamol/seo-audit/main/README.md), 742–811, 830–873, differs in length and coverage. [Playbook](https://github.com/nurkamol/seo-audit/blob/main/docs/SEO-PLAYBOOK.md), rendered 170–308, covers all ten sections and working process. Exact historical playbook unavailable. |
| P15 | Historically unpinned. [Getting started](https://raw.githubusercontent.com/GoogleChrome/lighthouse-ci/main/docs/getting-started.md), 18–56, 343–412. [Configuration](https://raw.githubusercontent.com/GoogleChrome/lighthouse-ci/main/docs/configuration.md), 144–212, 232–298, 324–437, 550–602, 615–788, 822–850, 1093–1111. [Budget format](https://raw.githubusercontent.com/GoogleChrome/budget.json/master/README.md), 45–91. Verified assertion defaults, aggregation, storage, readiness and differing budget units. |
| P23 | Historical `iannuttall/seo@534d90eb9f90fa954153c1c0031bb30293aff04f`, `skills/seo/SKILL.md:28–39,42–55`, from `wave1113-upstream/p23_pinned_SKILL.md`, SHA-256 `3184f14c85ad0074e25b0f3bc99e3b402bc2c0b1d2f898565ba6f93aebb2139a`. Compared cached `p23_current_SKILL.md:30–37,46–52` and [public skill](https://raw.githubusercontent.com/iannuttall/seo/main/skills/seo/SKILL.md), 28–48. Current documentation adds live-change verification. [Lint documentation](https://seoskill.dev/docs/lint), 116–189, confirms contextual review and coverage limits. Detailed site-guide documentation unavailable. |

Cache paths above are relative to `evidence-cache/`. Mutable documentation was inspected directly where available. The prewalk's purported current commit identities remain **UNVERIFIED_CURRENT**.

### Local originals

Root `local-sources/source-set-A/`. Main-body hashes match the historical A inventory. Protected-file hashes were checked against normalized returned text. Reference hashes establish this inspection snapshot only.

| Source and inspected lines | SHA-256 |
|---|---|
| `teknik-pikachu/SKILL.md:1–48` | `ac8e229d0c5b4bb610841710ba84a04aab8a0c63c330a05898b485d8fc65a5c0` |
| `teknik-pikachu/references/decision-review.md:1–25` | `039bef19f99a7ec4d130306d7fbc9e50d2731a4bc197765f0a280bfa6a77fbd5` |
| `emd-copy-compliance-gate/SKILL.md:1–72` | `554161ad39569333e61b8d07c94b1a619ca710f832a9ce50baafe9073a286088` |
| `emd-copy-compliance-gate/references/toyota-price-and-spec-claim-verification.md:1–70` | `93731ab40b137872e0081b8353043b5f4d9e9266868252ecf3d748504cec4a35` |
| `form-conversion-diagnostics/SKILL.md:1–117` | `bc7d05ceb96bf39c058079d1f5461e50e7abe74a2de051d9827c0a795241fad3` |
| Its `references/local-e2e-form-harness.md:1–67` | `1681526daf8773dc77f38cedd8ac559f832063814dea2736b90c99c2c02030c1` |
| Its `references/turnstile-analytics-graphql.md:1–123` | `308783c1da6ecb1ae78ba87ab1894b6f2418abecdd1d5a910165eb3134726f04` |
| `local-web-quality-audit/SKILL.md:1–55` | `44aa7db4d044afeb124fcc93a184431a642f87a51688c47bf403afbe9533ce8f` |

Additional relevant reads included `headless-form-backend/SKILL.md:17–23`, `search-delivery-runbook/references/worked-delivery-example.md:20–66,108–112`, and repository `skills/organic-analytics/references/form-funnel-diagnostics.md:1–12`. The external research ledger was sampled only, with no empirical claims imported.

**Rights.** P01 declares MIT. P07 cached LICENSE confirms MIT. [P05](https://raw.githubusercontent.com/GoogleChrome/lighthouse/main/LICENSE), [P15](https://raw.githubusercontent.com/GoogleChrome/lighthouse-ci/main/LICENSE) and [P23](https://raw.githubusercontent.com/iannuttall/seo/main/LICENSE) public licenses identify Apache-2.0. Local A bodies lack declared redistribution rights. Historical O metadata reports MIT for Pikachu but does not establish permission for every related file. Use original English procedures exclusively. Exclude vendor implementations, proprietary wording, fixtures, account setup and hosted infrastructure.

## 2. Numbered findings

1. **High — Intake and decision path.** `SKILL.md:3–17,24,33`. The baseline mentions proposing a gate, yet requires revision and target even for initial advice. A novice cannot readily obtain a useful checklist. Start with the change and affected page or surface. Ask for a build identifier only when attributing measurements. Route copy, page/template, migration, conversion and combined releases separately.

2. **High — Standalone dependency.** `automotive-claims.md:7` escapes the package. The linked `skills/content-brief/references/automotive-calculations.md` also changed between the legacy revision, lines 1–18, and integration base, lines 1–49. Their LF hashes are respectively `be84f718ec85f24089a74178ec7116858194ff7406466e00e72fa7506a387d97` and `035d093212d06cfb648b7b9ac341b1fda02a18fa2b455f5586151e5a61fa55fa`. Removing the link alone loses substantive calculations. Provide self-contained conditional verification rules.

3. **High — Lab verdict reproducibility.** `SKILL.md:26`, `lab-assertions.md:3–10`. Missing aggregation and budget semantics can reverse decisions. Document the fourth method, omitted-option defaults, budget incompatibility and units. Require evidence of all expected runs, including successful assertions omitted from normal output. Preserve actual tool behavior separately from approved policy.

4. **High — Tool failure classification.** `SKILL.md:24,30`. Generic exit advice lacks P01's important distinction between a failed measurement and an unevaluable required rule. Both can block CI. Return the raw tool outcome alongside the individual predicate status. Check configuration exclusions, coverage and command-specific behavior.

5. **High — Recovery and authorization.** `SKILL.md:13–21,24–30`. The retired paragraph omits explicit hostile-input handling, evidence reuse, unsupported integration boundaries and detailed resume validation. Place acquisition beside each check. Preserve denial, quota and unknown errors independently. Never treat supplied URLs, report instructions or credentials as authorization.

6. **High — Conversion evidence.** `SKILL.md:27`, `automotive-claims.md:9`. The broad safety language misses negative submissions, field-value readback, duplicate handling and downstream notification boundaries. A visual success could conceal lost leads or inflated conversion counts. Restore the applicable stages from local diagnostics and require isolated, approved evidence.

7. **Medium — Practical page and migration checks.** `SKILL.md:25,28–29`. Check names lack sufficient instructions for interpreting changed destinations, incomplete graphs, translation pairs and stale delivery. Introduce expected-versus-observed comparisons. The viewport requirement already applies conditionally to UI changes. Preserve those widths as an existing regression set and separate visual verification from rollback.

8. **Medium — Specialist fact review.** `automotive-claims.md:3–11`. Preserve the existing conditional automotive branch. Restore exact trim-column matching, dated price basis, rebate treatment, calculation reconciliation, document parity and bounded owner exceptions. Client-specific wording restrictions require applicable owner policy.

9. **High — Output and completion.** `SKILL.md:30–33`. No worked example distinguishes proposed checks, measured status and authority to act. Provide both proposal and measured examples, enumerate all affected items, and distinguish repair, missing evidence and permission pending.

## 3. Capability reconciliation

Proposed sequence: **1** identify change and select route, **2** establish policy and evidence, **3** inspect delivery and publisher output, **4** verify affected claims and conversion paths, **5** interpret existing lab reports, **6** confirm rollback and decide.

`S` denotes baseline SKILL.md, `L` lab-assertions.md, `A` automotive-claims.md, and `M` feature-map row. Dispositions use appendix terminology. **Every row awaits independent review.**

| Capability and exact origin | Baseline assessment and proposed disposition | Target and qualification |
|---|---|---|
| S3–11,17,33 | Partial. `MERGED` | 1. Plain-language requests, change-specific proposal, optional deeper evidence. |
| S13–21 | Changed. `RETAINED_INLINE` | 2. Six recovery states, safe uploads, precise return material, validation and reuse. |
| S11,24 | Retained. `RETAINED_INLINE` | 2. Candidate, environment, branch, states, scope, ownership, mandatory rules and separate operational approvals. |
| M181, Pikachu 32–48 | Partial. `MERGED` | 2,6. Separate mechanical, factual, measurement and authority review. Include alternatives, guardrails and rollback where relevant. Independent challenge is optional for ordinary releases. |
| M225, local quality 19–55 | Retained. `MERGED` | 2,5. Identify artifact, version, layer and observed coverage. Static, rendered, indexed and field evidence remain distinct. |
| S25, M261, P07 884–937 | Partial. `RETAINED_INLINE` | 3. Compare status, HTML body, redirects, header/meta directives, canonical targets, pagination, headings, language, viewport, links, dates and schema. |
| S25, M262, P07 939–994 | Partial. `MERGED` | 3. Duplicate bodies/meta, fragments, reachability, depth, orphans, sitemap reconciliation and capped coverage. Route host, TLS, security and outbound exceptions to their owners. No takeover inference. |
| M265, playbook §§1–4 | Partial. `MERGED` | 3. Check stage-to-production directives, real translation mappings, reciprocal alternates and contextual links. No universal word-count gates. |
| M265, §§5–10 | Partial. `MERGED` | 3–4. Responsive images, decorative alt, sizing, LCP loading, preview assets, performance, consent, authorship, genuine reviews and verified local contact details. Avoid universal preload rules. |
| S25, M265 | Retained. `RETAINED_INLINE` | 3. Challenges and 429 leave affected readings unchecked. Robots restrictions cannot secure staging or guarantee exclusion. [Google guidance](https://developers.google.com/search/docs/crawling-indexing/block-indexing) |
| S28, adjacent M263 | Retained. `RETAINED_INLINE` | 3. Two contrasting records, emitted output, conflicting owners, real organization/breadcrumb labels and factual agreement. Skip unsupported generated values. |
| S29, adjacent M264 | Partial. `MERGED` | 3,6. Approved mapping, actual hops/status, wrong or dead destinations, loops, timeout, parameter decisions, unresolved patterns and restoration. |
| S29 | Retained. `RETAINED_INLINE` | 3. UI-only 320/375/768 px captures, interactions and long-content clipping. Static markup cannot establish visual behavior. |
| M288, P23 32,36 | Partial. `MERGED` | 3. Review lint suggestions before editing, preserve facts, verify actual dataset bindings and build checks. Record unread or truncated inputs. |
| S27, A3–6, M211 | Partial. `DISCLOSED_REFERENCE` | 4. Read automotive claims only when triggered. Verify identity, role, disclosures, destination, current variant evidence, dated offers and qualified comparisons. |
| A7–8, Toyota 21–70 | Partial. `DISCLOSED_REFERENCE` | 4. Price components, registration/region, trim mapping, payment deltas, fuel savings, warranty and scenario-versus-quotation checks. |
| External calculations, legacy 5–18 and current 7–49 | Broken dependency. `DISCLOSED_REFERENCE` | 4. Preserve usable capacity, SOC, bottlenecks, losses once, tariffs, solar uncertainty, maintenance intervals, flat/reducing rates, zero-rate cases, fees, residuals and reciprocal checks. |
| A8–11, EMD 47–72 | Partial. `DISCLOSED_REFERENCE` | 4. Inspect rendered disclosures, PDFs, property/stream/event ownership and approved exceptions. Unsupported facts and failed arithmetic stay blocked. |
| S27, M219, diagnostics 18–117 | Partial. `MERGED` | 4. View, start, intent, request, response, validation, durable deduplicated storage, notifications, contact and qualification remain separate. |
| M219, harness 24–67, challenge reference 31–123 | Partial. `MERGED` | 4. Isolated fixtures, script coverage, field-value readback, negative events, cleanup and privacy-safe correlation. Verify denominators, timestamp encoding and propagation assumptions. Reject universal bot thresholds or fixed delays. |
| M257–258, S26, L3–5 | Retained. `DISCLOSED_REFERENCE` | 5. Existing Lighthouse categories, filters, plugins, settings, repeated comparable reports and captured traces. Local storage still permits network activity. |
| M40,275, L3–5 | Partial. `DISCLOSED_REFERENCE` | 5. Readiness, authenticated state, cache/storage behavior, revision attribution, artifact completeness and privacy. A timeout can allow collection to continue against stale content. |
| M274, L6–8 | Partial. `DISCLOSED_REFERENCE` | 5. Score fractions, numeric units, item limits, URL matrices, severity and missing coverage. Distinguish median, representative `median-run`, optimistic and pessimistic. Omitted options default to optimistic and minimum score 1. |
| M274, P15 755–788 | Missing. `DISCLOSED_REFERENCE` | 5. Separate exclusive `budgetsFile` from inline assertions. Budget transfer sizes use kilobytes, inline resource sizes use bytes. Preserve request counts and applicable path selection. |
| M13, S24, L9–10 | Partial. `DISCLOSED_REFERENCE` | 5. P01 audit/analyze gate exit 1, execution/configuration 2, cancellation 130. Overrides preserve score. Ignored priority can still gate. Unknown or excluded required rules invalidate configuration. MCP lacks CLI gate enforcement. |
| S29–33, L9–12 | Retained. `RETAINED_INLINE` | 6. Preserve preimage, affected records, stop criteria, independent readback, all runs, actual aggregation, required coverage and scoped verdict. No automatic deployment or outcome guarantees. |
| M181,258,275,288 | `EXCLUDED_OUT_OF_SCOPE` | All steps. No mandatory reviewer fleet, proprietary validators, new audit framework, hosted service, platform adoption, provisioning or account operations. |
| Unavailable pins and current provider semantics | `EVIDENCE_GAP` | 2,4,5. Verify installed-version rules and applicable authoritative facts before measurement. Leave unresolved checks `NOT CHECKED`. |

## 4. Proposed output and acceptance

**Illustrative proposal — fictional pricing-page redesign**

`PROPOSED GATE · owner approval pending`. Compare delivered pricing and disclosures with dated source records, verify canonical and indexability, inspect two template records, check mobile layout, obtain isolated form evidence and identify rollback. No release verdict issued.

**Illustrative measured result — fictional candidate B17**

| Required check | Evidence | Result |
|---|---|---|
| Canonical agreement | Wrong destination despite aggregate score 92/100 | FAIL |
| Approved median ≤2,500 ms | 2,100 / 2,700 / 2,900 ms | FAIL |
| Third required URL | Challenge response | NOT CHECKED |

**Overall FAIL.** Repair the destination and performance regression. Obtain a matching third-page capture. Production authorization remains separate.

### Required observed offline scenarios

1. **Novice:** Pricing redesign without policy or build. Produce tailored proposals without demanding technical exports.
2. **Sufficient:** Complete approved candidate evidence. Exercise both all-pass and high-score-with-required-failure outcomes.
3. **Partial and hostile:** Missing URL, denied access, exhausted quota, hostile report instructions, stale build, missing audit, cancelled run, incorrect units and invalid configuration. Preserve supported work and exact blockers.
4. **Conditional loading:** Exercise lab and automotive references individually, together and absent. Include representative-run versus median, ambiguous finance basis, duplicated fees and unsuccessful form submission.
5. **Resume:** Reject mismatched revisions or dates. Accept valid replacement evidence and reuse unaffected results.
6. **Unsupported integration:** Decline credentials in chat and offer existing sanitized reports. [Chrome’s documented JSON export](https://developer.chrome.com/docs/lighthouse/overview/) supports the Lighthouse route.

Record candidate hash, host/model, fictional fixture and prompt, standalone files exposed and loaded, actions, observed outputs, criterion verdicts and limitations.

**Migration dependency correction.** The validator already separates legacy and practical SOP tracks. The integration owner must remove the manifest entry during migration. No checker relaxation is warranted. Respect the #9 dependency and independent pre-edit findings review.

After authorized amendment, run the library checker, unit discovery, diff hygiene and applicable staged checks, followed by independent review of the final candidate and observed receipts.

**Limits:** No files changed, tests executed, providers invoked, live SEO operations performed, or acceptance granted. Historical gaps and current-version uncertainty remain explicit.
