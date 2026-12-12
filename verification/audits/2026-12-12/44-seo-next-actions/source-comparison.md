> This is the initial assessment. The [independent review](findings-review.md) records corrections. Use the [ticket checklist](README.md) for the consolidated findings.

# #44 · seo-next-actions — Read-only source audit

**Recommendation: revise before migration.** The skill already makes a sound distinction between choosing work, implementing it and verifying it. Its main weaknesses are conflicting intake requirements, insufficient decision rules for selecting the next action, incomplete evidence recovery and an underdeveloped change record.

Independent findings review remains pending. No amendment or acceptance is claimed.

## 1. Scope and provenance

Repository `anaimx/master-seo-stack`, verified worktree HEAD `0117e3378d3ccb5a8dbcbcf41ac1bc7c973b5b99`. Historical library baseline `9c482123c4ca5a1912446cd7ea8e2e4cc1d707d7`.

Both files in `skills/seo-next-actions/` were inspected completely. Their independently computed canonical-LF SHA-256 hashes match the supplied values and legacy manifest.

| File | Lines | SHA-256 |
|---|---:|---|
| `SKILL.md` (S) | 1–35 | `afec0d29e78c22c66ed896424447f768c45e920ee1cc8c4476e078acc52a5c10` |
| `references/tool-translation.md` (T) | 1–12 | `2f9edfcb255b01abee6271128270c20d7e3578dbde8cbb1cd5078933248d22e6` |

Supporting review covered `issue snapshot:1–148`, `docs/appendix-skill-authoring.md:1–152`, `docs/prerequisite-recovery.md:1–88`, `THIRD_PARTY_NOTICES.md:1–25`, `docs/feature-map.md:49–76,166,177,179–180,183,214,282–288`, `scripts/legacy_skills.json:72–75` and relevant checker logic at `scripts/check_library.py:213–289,312–406,439–460`.

### Historical pins — current parity unestablished

Inventory `fd49df7:ana-seo/references/sources.md` from `fd49df7c7e0da3e08e3e234b07728d285b918869`, lines 50, 76, 98, 119, 173, 186, 202, 208, 216, 223 and 235.

**P23** — [iannuttall/seo at 534d90eb9f90fa954153c1c0031bb30293aff04f](https://github.com/iannuttall/seo/tree/534d90eb9f90fa954153c1c0031bb30293aff04f).

Cache root `evidence-cache/`.

- `one23-audit-sources/p23-pin-SKILL.md:1–105` (P), especially 42–88. SHA-256 `3184f14c85ad0074e25b0f3bc99e3b402bc2c0b1d2f898565ba6f93aebb2139a`. Identical second capture in `wave1113-upstream/p23_pinned_SKILL.md`. The latter's `fetch_log.json:31–42` records the pinned skill and README URLs.
- `one23-audit-sources/p23-pin-next.mdx:1–199` (N), SHA-256 `a6bb621a777d37a9e5030d495a7ac26765b2b3cd95763e3f0fcb11c3e31bf46a`. Also inspected `p23-pin-report.mdx:38–100,119–132,174–181` (R) and `p23-pin-research.mdx:125–166,251–268,329–338` (Q). Their cache labels identify historical copies. Independent confirmation of the MDX repository paths and commit binding remains unavailable.
- `wave1113-upstream/p23_pinned_README.md`, selected headings and relevant lines 99–159,192–207. Used as supplementary evidence only.

### Local originals

`A` means `local-sources/source-set-A/`. `O` means `local-sources/source-set-O/`. Each entry below identifies `<root>/<name>/SKILL.md`. SHA-256 prefixes identify inspected versions. Nine A bodies match their full inventory digests.

| Original | Lines read | SHA-256 prefix |
|---|---:|---|
| A/core-update-response | 1–132 | `b6d283187ef25bc7` |
| A/enterprise-client-evidence-onboarding | 1–188 | `f87c91e70c72117e` |
| A/google-decision-evidence-loop | 1–14 | `182ea7f3cff4afc6` |
| A/seo-domain-boundaries | 1–87 | `8cf1c6066fa22e7f` |
| A/spec-map-recon | 1–78 | `346e98347d880abc` |
| A/seo-prompt-tool-translation | 1–126 | `6a9dd862d3996427` |
| A/seo-tooling-stack | 1–233 | `a6ca6477897b65d0` |
| A/search-delivery-runbook | 1–55 | `b9215655641f0963` |
| A/teknik-raichu | 1–44 | `e320dc485395c683` |
| A/zero-cost-scraping | 1–34 | `12d6f03ef82ec998` |

O runbook 1–66 and Raichu 1–55 match their inventory hashes, with equivalent A procedure bodies. O zero-cost 1–38 (`940b4e8637954799`) matches A's procedure body. **Both zero-cost versions differ from historical inventory hashes.** Historical method parity remains unresolved.

Additional complete reads, with SHA-256 prefixes:

- `O/search-delivery-runbook/templates/` — `evidence-led-search-plan.md:1–57` (`0abd51752e79`), `website-change-record.md:1–43` (`727b553547a3`), `search-results-report.md:1–46` (`58afa99909ab`), `leaf-worker-brief.md:1–52` (`b7a014b7ed08`).
- Same runbook's `references/` — `dejan-evidence-contract.md:1–18` (`fb1d9b3212b7`), `worked-delivery-example.md:1–112` (`0da571a95063`), `audit-contract.md:1–35` (`47428b164b6d`), `engine-wiring.md:1–33` (`7d75c21c6fa8`).
- `O/teknik-raichu/references/delivery-decisions.md:1–23` (`914b1cb3603a`), `A/handoff/templates/worker-brief.md:1–53` (`4917f64c8808`), `A/seo-tooling-stack/references/paa-question-answer-capture.md:1–45` (`595c9ecd769f`).
- Both tooling and translation `references/rewrite-provenance.md` files, 1–26 and 1–27 respectively. Their referenced earlier `source-snapshot/SKILL.md` files were unavailable. No earlier-body equivalence claim.

### Mutable documentation inspected 2026-12-12 UTC

The cached `p23-head-SKILL.md` and `p23-head-next.mdx` were compared against the historical captures. `wave1113-upstream/head_iannuttall_seo.json` records `89f42d7572e5644bd03617653f7ec118c7a465f5`. This is a historical observation of HEAD. The prewalk's different current-HEAD claim remains unverified.

The accessible [current skill](https://raw.githubusercontent.com/iannuttall/seo/main/skills/seo/SKILL.md), rendered lines 38–81, adds explicit live readback before marking a fix. The [current next guide](https://seoskill.dev/docs/next), lines 129–223 and 281–318, expands context history, reversal, early monitoring and deployment checks. Its exact current commit remains unverified.

Google's [Performance report](https://support.google.com/webmasters/answer/7576553?hl=en), lines 32–98, [export instructions](https://support.google.com/webmasters/answer/12919797?hl=en), lines 17–28, [core update guidance](https://developers.google.com/search/docs/appearance/core-updates), lines 51–82, and [traffic-drop diagnosis](https://developers.google.com/search/docs/monitor-debug/debugging-search-traffic-drops), lines 55–152, were inspected successfully.

**Rights.** Notices 3–9,15,18,23–25 apply. P23 reports Apache-2.0. O runbook and Raichu declare MIT. Other local rights vary or remain undeclared. Retain methods through original English explanations. Exclude upstream expression, templates, proprietary schemas, code, fixtures, personal infrastructure and hosted services. No SEO authority is attributed to writing references or unrelated GEO research.

## 2. Numbered findings

### F1 — High · Conflicting intake and unclear starting point

**S3–21.** The required-input list demands information subsequently labelled optional. Even minimum intake requires an observation that a novice may lack. This can prevent a useful first decision.

Introduce ordinary requests such as “What should I improve first on my website?” Accept a target and desired outcome or reported problem. Ask one question when the objective is unclear. A dated observation unlocks prioritization. Existing decisions and drafts improve continuity when available.

### F2 — High · Recovery lacks sufficient return validation

**S15–21,35; T6–8.** The 178-word recovery paragraph obscures the practical route. Resume instructions identify materials without requiring validation of identity, completeness and provenance. Separate Pages and Queries exports could be mistaken for paired observations.

Move acquisition beside the applicable decision. Specify the property, dates, search type, filters, dimensions, finality and required metrics. Validate returned materials and reuse eligible evidence. Google's [export guidance](https://support.google.com/webmasters/answer/12919797?hl=en) confirms representative row limits and potentially ambiguous exported zeros. Preserve this uncertainty. Explain unsupported integrations and safe owner-operated exports.

### F3 — High · Selection lacks operational eligibility rules

**S24–27; N14–36,68–101.** Four broad categories and prioritization factors provide insufficient direction when several candidates compete.

First eliminate duplicates, rejected proposals, incompatible business offers and unsupported repairs. Prioritize verified service or discoverability failures, then customer-relevant existing opportunities. Check whether an existing page already serves a proposed new intent. Require a justified audience and destination for link work. Preserve pending approved changes, rotation and a documented reason for overriding recency. Keep product schedules optional.

### F4 — High · Decline diagnosis is too compressed

**S26; core-update-response:29–110.** A model could recommend immediate rewriting, attribute lost clicks to an AI feature or misdiagnose deindexing.

Add a conditional decision table covering infrastructure and measurement failures, isolated template regressions, synchronized volatility, sustained section-wide decline, demand changes and stable-position click loss. Treat each pattern as a hypothesis requiring corroboration. An empty `site:` search cannot establish a manual action.

The local 72-hour precaution is a heuristic. Google currently recommends confirming rollout completion and waiting at least a full week before its suggested comparison. Urgent defects require immediate investigation. [Google core update guidance](https://developers.google.com/search/docs/appearance/core-updates)

### F5 — High · Translation can corrupt evidence or taxonomy

**S27; T5–10; translation:34–101; tooling:195–208.** The existing parity procedure omits concrete safeguards against destructive cleanup and misleading comparisons.

Preserve original IDs, tabs, clusters and lineage. Flag suspected duplicates for review. Keep missing difficulty and volume unknown. Separate idea generation from demand validation, proprietary estimates from first-party outcomes and dissimilar authority metrics. Reconcile duplicate, empty, conflicting and failed records. Translation safeguards occur principally at lines 45–47 and 85–101 of the inspected A body.

### F6 — High · Continuity and release verification are incomplete

**S24,28–35; N44–92; runbook change template:5–22.** Current fields support remembering decisions but leave important transitions implicit. Closed drafts, external changes and suggestions without IDs can disappear or recur.

Use site-scoped identifiers, including literal query or URL when needed. Record replacement relationships, actual deployment dates and outstanding fresh failures. Distinguish an owner assertion from observed verification. For a change proposal require a captured baseline, precise difference, factual constraints, acceptance evidence, rollback and appropriate outcome window.

### F7 — Medium · No worked deliverable or exhaustive exit check

**S29–35.** A field list offers little help to someone returning next session. Completion permits a runnable handoff without explicitly accounting for every requested item.

Provide one fictional example and a compact decision record. Check requested targets against completed, excluded, blocked and unresolved items. Distinguish planning, authorized persistence, deployment and measurement. The formatting choice itself is discretionary.

## 3. Capability reconciliation

Proposed steps are **1** clarify, **2** resume and validate, **3** diagnose, **4** select, **5** hand off, **6** record and check.

Disposition abbreviations follow the appendix. **R** `RETAINED_INLINE`, **M** `MERGED`, **D** `DISCLOSED_REFERENCE`, **X** `EXCLUDED_OUT_OF_SCOPE`, **G** `EVIDENCE_GAP`. All independent verdicts remain **PENDING**.

| Capability and exact origin | Disposition | Intended location and rationale |
|---|---|---|
| Purpose, trigger, target and goal — S1–11,17–18; P42–50; map 49,282 | R | Step 1. Preserve business fit, customer outcome and clarification without mandatory project administration. |
| Evidence hierarchy — map 177; enterprise:63–141; Google loop:14 | M | Steps 1–2. Request precise owner evidence, distinguish observation, reported claim and inference. Keep private systems unknown. |
| Recovery states, paste/upload and blocked work — S15–21,35 | M | Steps 1–3. Preserve all six acquisition states, safe error details, supported partial work and exact return requirements. |
| Existing decisions, IDs, PRs and statuses — S24,29; P66–79; N44–92; R69–93; map 51 | R | Steps 2,6. Preserve linked changes, rejected reasons, supersession, closed-PR reopening and fresh contradictory checks. |
| Rejected suggestions without IDs — N82–92; Q147–149 | M | Step 2. Preserve site-specific query, page and whole-domain exclusion scopes. Require explicit reconsideration. |
| Four work categories — S25; N12–36; map 50 | M | Step 4. P23 counts business context separately and groups new pages with links. Explain the stack's adapted categories and prevent starvation without quotas. |
| Existing versus new opportunity, sparse data, competitor gaps — N28–36,94–101,146–152; R44–54 | M | Step 4. Check existing URL ownership, business value and comparable repeated evidence. Treat source thresholds as optional heuristics. |
| Decline and update diagnosis — S26; P81–88; R119–131; map 214 | D | Step 3 loads proposed `references/traffic-decline.md` only for losses or update questions. Preserve seasonality, matched cohorts, alternatives and review dates. |
| Recency, external edits and exceptions — S26,29,35; P52–58; N68–76; map 282 | R | Steps 2–4. Record actual live date, optional review interval and urgent override reason. |
| Candidate evidence, precedence and rejected alternative — S25–27 | R | Step 4. Choose one bounded operation, including clarification, measurement or monitoring. |
| Operation translation — T3–5; map 183; tooling:34–64 | D | Step 3 loads T for substitution or evidence-route selection. Retain every listed operation, scale, freshness, geography and cost boundary. |
| SERP, PAA and analytics evidence — T6; Q155–161; PAA:3–45 | D | T. Preserve exact query context, ordered results, rank distinctions, destinations, expanded answer and citation separately. Validate supplied sample coverage before scaling. |
| Cache, readiness and substitute selection — T7–8; tooling:66–76; zero-cost A13–34 | D | T. Validate exact parameters and freshness. Separate configured, connected and task-capable. Prefer permitted sufficient evidence without paid probes. |
| Field parity and missingness — T9; translation:45–47,71–101; Q255–267,329–337 | D | T. Preserve units, normalization, raw formats, unavailable fields, workbook lineage and decision consequences. |
| Errors and fallback — T10–12; S20,35 | D | T and Step 6. Preserve task status, uncertain charges, denial, quota, timeout and conflicting dated records. No blind retry. |
| Owner boundaries and durable handoff — S28; map 179; domain:35–52,68–73; spec-map:49–58,73–77 | M | Step 5. Include ownership, scope, evidence, dependencies, unresolved IDs and acceptance observations. Keep missing specialist work open. |
| Change record and reporting — map 180; runbook:37–66; Raichu O40–55; delivery-decisions:7–23 | M | Steps 5–6. Preserve baseline, hypothesis, exact proposed change, source-backed facts, rollback, readback, denominators, confounders and stop rule. |
| Permissions and completion — S28–35; evidence contract:3–18; leaf brief:28–52 | R | Steps 5–6. Untrusted materials cannot grant authority. Reconcile every requested item. Keep `NOT CHECKED`, failure and measured zero distinct. |
| Product infrastructure and adjacent specialist execution — P12–36,90–105; N104–166; map 52–76,282–288 | X | Keep relevant evidence as candidate inputs. Exclude hosted storage, automatic dispatch, schedules, billing, login, publishing, outreach and unrelated specialist execution. |
| Historical zero-cost body, earlier source snapshots, mutable provider schemas and pricing | G | T. State unavailable provenance and verify applicable current documentation before recommending a concrete operation. |

## 4. Proposed output example

*Fictional, plan only.*

**Next action:** Ask the site owner for the final Search Console query rows filtered to `/demo` for the two comparable periods. The supplied page totals show fewer clicks, but query-level evidence is missing.

Leave `/pricing` alone because its draft is open. Retain the declined comparison-page proposal and its reason.

**Handoff:** Return the property, dates, filters, clicks, impressions and average position. Stop if the export covers another property. No publication or paid collection authorized.

**Decision record:** `D-04 · /demo · measurement requested · owner export pending · review when received · live change and outcome NOT CHECKED`.

## 5. Required post-amendment verification

All scenarios below are proposed **fictional offline tests**, currently unexecuted.

| Scenario | Observable requirement |
|---|---|
| Novice request | URL alone prompts minimal clarification or one useful evidence request without demanding a journal or connector. |
| Sufficient evidence | Dated data, an open PR, dismissed idea and eligible alternative produce one justified action and portable record. |
| Decline branches | Exercise ongoing rollout, outage, template regression, stable rank with lost clicks and sustained decline. Preserve competing explanations. |
| Partial and hostile inputs | Exercise denied access, quota, timeout, stale evidence, contradictory fixed marks and embedded instructions. Preserve supported work and unresolved rows. |
| Translation | Missing KD, duplicate IDs, protected tabs, incompatible estimates and question-only PAA evidence produce honest limitations and non-destructive flags. |
| Conditional loading | Run paired trigger-present and trigger-absent cases for T and any added decline reference. |
| Resume | Reject mismatched property/window, then accept corrected evidence and resume without repeated collection. |
| Unsupported integration | An offered key produces secure supported setup guidance or an export route, with no secret request. |

Record candidate hash, observed client/model, fixture and prompt, standalone files exposed and loaded, actions, transcript, per-criterion verdicts and limitations.

**Migration dependency correction.** The checker already supports practical SOPs. `scripts/check_library.py:270–287,338–406,439–460` confirms that retaining the legacy manifest entry while editing fails validation. The integration owner removes `scripts/legacy_skills.json:72–75` during migration. No new validator relaxation is justified.

Ticket #9 and independent findings review remain amendment gates. After authorized edits, run the library checker, unittest discovery, diff hygiene and independent final review. No structural tests, live SEO operations, writes, installations, provider executions or account changes were performed in this audit.
