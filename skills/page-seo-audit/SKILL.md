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

## Prerequisite recovery

Check supplied evidence and the tools this client actually exposes first. Minimum input lets you start the limited deliverable named below. Other Required inputs still apply to conclusions or operations that depend on them. Do supported work within scope without waiting for unneeded upgrades or calling the broader request complete. Report the prerequisite state for the requested output: Ready, Partial, Missing input, Missing capability, Access denied, or Quota exhausted. These are not finding PASS/FAIL; missing measurements stay NOT CHECKED. For each gap, name what is missing, what it blocks and why, and the easiest next action. Give exact export or upload steps when known and exactly what to paste or upload to resume. When public setup or export instructions apply, include the relevant official link from this section or current official docs. For private facts, ask the owner for the specific shareable evidence instead. Never invent tools or data, request keys in chat, or default to buying API access. Use secure setup only if the client supports it; get approval before switching providers, spending, or retrying billable work.

- **Minimum input:** One URL or page identifier, its purpose, and supplied HTML or a page capture. Inspect available elements; a failed response is not a missing title. Static findings do not complete requested mobile or field checks.
- **Optional upgrades:** Headers and redirects support delivery checks. Actual browser captures support rendered and mobile checks at their recorded viewports; accessibility-tree and field reports support separate measurements.
- **Without a connector:** Paste raw HTML or upload a saved capture. Use [Chrome DevTools Network](https://developer.chrome.com/docs/devtools/network/reference/) for status and headers. Share the field section of an existing [PageSpeed Insights report](https://pagespeed.web.dev/), or enter an approved public URL there and copy its field results if available. Do not submit private URLs.
- **Access or quota failure:** Ask for an approved capture of the intended page. Keep unavailable checks `NOT CHECKED`, not passed or failed from a login screen, challenge or rate-limited request.
- **Resume with:** Requested and final URL if known, capture time, missing evidence and exact required rule. For rendered or mobile checks, share actual DOM or visual captures for the relevant viewports with browser version and page state. For field checks, send the report URL or origin scope, device, window and metric values with units and p75 if shown.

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
