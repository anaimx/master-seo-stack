---
name: page-seo-audit
description: Audit one page's search presentation, on-page signals and delivered evidence, including release-rule failures.
---

# Page SEO audit

## Purpose and required inputs

Use for a named URL, supplied HTML or a page-level audit export. This is not a site-wide graph audit. Require:
- `requested_url`, business/page purpose, intended audience, language/market and intended indexability.
- `evidence[]`: artifact or supplied body, capture time, requested/final URL, response status/headers or error, raw/rendered mode, tool/version/settings. Unknown values remain null.
- `allowed_operations`: offline analysis by default; any fetching, browser interaction or publishing needs explicit scope.
- `required_checks[]` and any supplied release predicates. If omitted, propose checks rather than invent an approved gate.
- Optional target queries, owned fact ledger, mobile capture, field/lab performance reports and comparable prior capture.

## Procedure

1. **Establish evidence modes.** Inventory raw HTML, response headers, rendered DOM, viewport/screenshots, accessibility-tree capture, performance and crawl evidence separately. A failed fetch is `NOT CHECKED`, not a missing title. A challenge page or login shell is not the intended article. Finish with one coverage row per evidence mode, including missing prerequisites.
2. **Check delivered search signals.** Extract all title, description, robots meta, X-Robots-Tag, canonical and language declarations with source locations. Resolve relative URLs against the final document URL and applicable base element. Compare response status, redirect destination, canonical and intended URL ownership. Report conflicting/duplicate declarations and distinguish canonical hint from selected search-engine canonical. Robots blocking can prevent a crawler reading noindex. Finish with actual values, not only tool scores.
3. **Inspect page checks.** Review heading hierarchy and visible purpose; main-content relevance, factual support, author/business/contact/date evidence where applicable; internal/external links and anchors; images' purpose/alt/dimensions/loading; JSON-LD/Microdata/RDFa and visible-fact agreement; OG/social metadata and URL consistency. Flag absent evidence, not automatically a defect: decorative images may have empty alt, multiple H1s need contextual review, title length is not a universal ranking cutoff. Record exact excerpt/selector for each actionable issue.
4. **Separate technical measurements.** Use raw-versus-rendered comparison for missing main text, links, metadata and schema. Browser evidence can establish console/resource errors and interaction states; static HTML cannot. For mobile sampling, compare real phone viewport content, metadata, links and schema with desktop, retaining browser/version/viewport/wait/scroll/consent changes. User-agent substitution is not viewport verification. Lab results, CI results, browser callbacks and field measurements remain separate; no inferred CWV pass.
5. **Prioritize repair.** Classify each check `PASS`, `FAIL`, `NOT CHECKED` or `NOT APPLICABLE`, with rule definition and reason. Order blockers to intended discovery/indexability first, then reader/task failures, then lower-impact presentation improvements; this is editorial priority, not a ranking model. Recommend the smallest repair using real facts. Do not generate ratings, offers or business claims to fill gaps.
6. **Apply release criteria.** Evaluate each required predicate independently. A passing aggregate score cannot mask a required failure or required unmeasured check. Record the tool's own exit semantics: for documented SEOmator reports 1 denotes gate failure, 2 execution/usage error and 130 cancellation; these are not universal library exits. A proposed predicate remains proposed until approved. Complete only when every requested check has a disposition and each repair has a verification method.

## Output

Deliver a page evidence matrix and prioritized register:
`finding_id, rule_id, check_status, category, requested_url, final_url, captured_at, evidence_mode, artifact, selector_or_excerpt, observed_value, expected_condition, severity, recommendation, verification, owner, decision_status`.
Include coverage limits, exact supplied gate result, optional draft metadata/schema only when requested, and a concise list of missing inputs. Keep draft, approved and live states distinct.

## Validation and missing data

Reconcile each finding to its actual artifact and URL; distinguish unavailable source from an observed absent feature. Do not claim inbound links, click depth, or site-wide duplicates without a graph/inventory. Compare history only for the same URL/cohort, render conditions, filters and rule definitions. With HTML only, still return a useful static audit plus `NOT CHECKED` mobile/rendered/field/AX rows. Rechecking or deploying repairs is a separate authorized operation; read access grants neither.
