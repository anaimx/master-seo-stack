> This decision concerns the initial findings only. Implementation is paused. See the [ticket checklist](README.md) for the current scope.

READY_FOR_AMENDMENT

# Independent pre-edit findings review — #27 indexing-diagnostics

**Overall verdict — ACCEPTED_WITH_MODIFICATION**

The proposed single-page workflow, separate loss triage and two conditional references are sound. Amendment may proceed within the accepted scope and recorded dependency gates, incorporating the corrections below. This verdict concerns findings and design only.

## 1. Independently verified baseline

- Branch `remediation/sop-27-indexing-diagnostics`, HEAD `0117e3378d3ccb5a8dbcbcf41ac1bc7c973b5b99`.
- The entire skill folder contains only `SKILL.md`, lines 1–37. Its canonical-LF SHA-256 is `30457919d0487cba4bb98d7a5813a9757ea7bc04327b1f0104d40e67d701377a`, identical at `9c482123` and consistent with `scripts/legacy_skills.json:17–18`.
- `fd49df7:ana-seo/references/sources.md` matches `fd49df7:ana-seo/references/sources.md`, including the reported hash. `issue snapshot:60–157` contains an additional preliminary review, which has no independent evidentiary authority.
- Confirmed the 178-word recovery paragraph and 22 output fields. `scripts/check_library.py:19–22,374–376` identifies the retired fingerprint.

## 2. Numbered findings

| # | Verdict | Independent rationale and required correction |
|---|---|---|
| 1 | ACCEPTED | B3–16 introduces technical prerequisites before practical guidance. A URL and complaint should unlock help immediately. Obtain missing intent and engine only where necessary. |
| 2 | ACCEPTED_WITH_MODIFICATION | B14–20 already identifies return material and links to inspection. The defect is insufficient acquisition guidance. Explain sanitized response capture and authorized inspection screenshots or copied fields without promising an export facility. |
| 3 | ACCEPTED | B24–29 imposes inventory work before individual diagnosis. Route by request. Use sufficient supplied inspection immediately even when delivery evidence is unavailable. |
| 4 | ACCEPTED_WITH_MODIFICATION | B26–27 preserves useful classifications but lacks actionable distinctions. Separate engine reason, analyst interpretation, intended outcome and repair priority. Allow unresolved and expected outcomes. |
| 5 | ACCEPTED_WITH_MODIFICATION | F94 and B27 establish genuine omissions. Include directive channels, destination checks, variants and rendering conflicts. Keep specialist checks conditional and distinguish observed faults from hypotheses. |
| 6 | ACCEPTED | B14–20,29,37 contain partial protections. Add hostile-input handling, scoped authorization, sensitive-result minimization, connector limitations and validated reuse. |
| 7 | ACCEPTED_WITH_MODIFICATION | B24,29,37 lack reproducible selection and turnover accounting. Preserve an explicit baseline roster, comparable performance windows and independent confirmation of consequential losses. |
| 8 | ACCEPTED | B28 needs an executable sequence with separate measurement, infrastructure, security, manual-action and visibility evidence. Concurrent causes remain possible. |
| 9 | ACCEPTED | B29–37 provides fields and limited validation but no worked answer. Preserve all useful fields, competing explanations, ownership, verification conditions and exhaustive reconciliation. |
| 10 | ACCEPTED_WITH_MODIFICATION | F106 ambiguously describes inspection. Local metrics and webmaster setup bodies do not establish URL Inspection capability. F161 and F164 have stale locators. Refer the shared corrections to the integration owner. |

## 3. Capability reconciliation

Rows below follow the audit table in order, numbered 1–60 (`source audit:119–178`). Each verdict covers every identified row.

| Rows | Verdict | Decision and conditions |
|---|---|---|
| 1–3, 5–10 | ACCEPTED_WITH_MODIFICATION | Preserve intake, provenance and recovery. Distinguish property ownership from authorized read access. Validate Domain versus URL-prefix coverage, including protocol, host and path. Retain all six prerequisite states and distinguish timeout, authentication and quota failures. |
| 4 | ACCEPTED_WITH_MODIFICATION | Exclude verification execution. Retain verification and host/key publication as separately authorized prerequisites, including exact scope and the prohibition on implied writes. |
| 11–20 | ACCEPTED_WITH_MODIFICATION | Preserve status, redirect permanence, HSTS distinction, robots, directives, privacy, canonicals and variants. Distinguish a redirect loop from a destination canonical pointing back. Never weaken private access controls to expose a directive. |
| 21–24 | ACCEPTED_WITH_MODIFICATION | Retain conditional pagination, rendering, size and reassessment checks with the technical qualifications below. |
| 25–35 | ACCEPTED | Preserve discovery, actual content, reason-specific diagnosis, intentional retirement, contradictory signals and recorded/live distinctions. Keep soft-error assessments evidence-dependent. |
| 36–38 | ACCEPTED_WITH_MODIFICATION | Analyst labels remain optional. Preserve unexpected and absent API values. Indexed pages can still have delivery defects or visibility restrictions. |
| 39–44 | ACCEPTED_WITH_MODIFICATION | Retain public observations and explicitly exclude unsafe matching. Record exact scope, phrase, device, market, timestamp, returned URL and completed depth. Redaction overrides disclosure of sensitive details. |
| 45–50 | ACCEPTED_WITH_MODIFICATION | Retain inventory, priority, sampling, history and incomplete coverage. Add the comparison requirements below. |
| 51–56 | ACCEPTED | Preserve defensive triage and proposal boundaries. Exclude unsupported causal shortcuts and automatic interventions. Keep submission, processing, inclusion and ranking independent. |
| 57–58 | ACCEPTED_WITH_MODIFICATION | Retain the full evidence register behind readable findings. Reconcile unique targets and input duplicates separately, with mutually exclusive inspection outcomes. |
| 59–60 | ACCEPTED | Exclude infrastructure and score systems. Preserve the historical local-version evidence gap explicitly. |

## 4. Required technical and source corrections

**Inspection.** The [Google inspection guide](https://support.google.com/webmasters/answer/9012289?hl=en) and [API method](https://developers.google.com/webmaster-tools/v1/urlInspection.index/inspect) confirm recorded-state limitations. A live test may silently follow redirects. Obtain independent chain and destination evidence. Distinguish inspection capture time, last crawl, cached-result age and deployment time. Missing crawl dates can be legitimate. Preserve raw [API verdicts](https://developers.google.com/webmaster-tools/v1/urlInspection.index/UrlInspectionResult), including unspecified values.

**Delivery.** Apply [Googlebot limits](https://developers.google.com/search/docs/crawling-indexing/googlebot) to uncompressed data, with 2 MB for HTML and 64 MB for PDFs. Non-200 rendering [may be skipped](https://developers.google.com/search/docs/crawling-indexing/javascript/javascript-seo-basics). The [two-week reassessment qualification](https://developers.google.com/search/docs/crawling-indexing/canonicalization-troubleshooting) concerns corrected duplicate clusters. Avoid universal deadlines. Preserve crawlable pagination links and independent canonicals. Distinguish unavailable robots evidence from observed robots HTTP responses.

**Sampling.** [P23 pinned indexing.mdx:15–56](https://github.com/iannuttall/seo/blob/534d90eb9f90fa954153c1c0031bb30293aff04f/apps/web/src/content/docs/indexing.mdx#L15-L56) supplies an actual lost-click heuristic of at least three prior clicks and at most 20% retained across 28-day windows. Document this as an optional product example or explicitly explain its replacement. Keep important landing pages, performance ordering, sitemap and remaining inventory. Compare intersections, additions and omissions separately. Preserve the [weekly audit’s second-check method](https://github.com/iannuttall/seo/blob/534d90eb9f90fa954153c1c0031bb30293aff04f/apps/web/src/content/docs/weekly-site-audit.mdx#L48-L54) for consequential drops within authorized limits.

**Source fidelity.** Verified P23 pin, intermediate `880a8481` and `d46435f0` indexing bodies, including [later blocked-page and history distinctions](https://github.com/iannuttall/seo/blob/d46435f045ee5cf2f86ecec7828c8f4f8f2f3020/apps/web/src/content/docs/indexing.mdx#L29-L70). Verified P04 `b209a097` technical and Google bodies and inspection reference hashes. Local `seo-technical` and `seo-google` are 1.9.6. Historical 2.6.0 parity remains unverified.

Local `search-delivery-runbook/scripts/index_check.py:98–125,129–148,212–249` confirms lossy matching, overbroad negative classification and automatic retry behavior. Exclude these shortcuts explicitly. Unrelated results, absent matches and failed searches must remain distinct.

## 5. Acceptance and limits

**Test design — ACCEPTED_WITH_MODIFICATION.** Add inspection-only, indexed-but-blocked, private-page, unknown API verdict, pagination, oversized-document, changed-cohort, conflicting canonical, confirmed manual-action and separate security-notice cases. Exercise both conditional references independently with positive and negative triggers. Require actual fictional observations, resume validation and standalone loading receipts under appendix lines 95–117.

**Rights — ACCEPTED.** Apply `THIRD_PARTY_NOTICES.md:3–25`. Retain original English expression only. P04 wrapper, separate FLOW rights, P23 lineage and undeclared local rights confer no additional copying permission.

**Review limits.** Static review and public documentation reads only, dated 2026-12-12 UTC. No tests, live SEO operations, installations, edits or publication. Pilot implementation is visible in history at `02b6282`. Formal dependency closure was not independently established. Final acceptance, repository checks, manifest coordination and publication authorization remain separate.
