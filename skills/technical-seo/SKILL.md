---
name: technical-seo
description: Diagnose crawl, canonical, rendering, transport and migration failures using explicit technical evidence.
---

# Technical SEO

## Required inputs

Require `target_hosts_and_url_cohorts`, intended discovery/indexability behavior, reported symptom/time, `allowed_operations`, and supplied response/crawl/render/log artifacts with timestamps and capture conditions. Optional: GSC Inspection/Crawl Stats/Sitemaps, edge logs, deployment/revision history, migration map and baseline. For private targets require exact operator-approved hosts; never infer network scope from a public domain.

## Prerequisite recovery

Check supplied evidence and the tools this client actually exposes first. Minimum input lets you start the limited deliverable named below. Other Required inputs still apply to conclusions or operations that depend on them. Do supported work within scope without waiting for unneeded upgrades or calling the broader request complete. Report the prerequisite state for the requested output: Ready, Partial, Missing input, Missing capability, Access denied, or Quota exhausted. These are not finding PASS/FAIL; missing measurements stay NOT CHECKED. For each gap, name what is missing, what it blocks and why, and the easiest next action. Give exact export or upload steps when known and exactly what to paste or upload to resume. When public setup or export instructions apply, include the relevant official link from this section or current official docs. For private facts, ask the owner for the specific shareable evidence instead. Never invent tools or data, request keys in chat, or default to buying API access. Use secure setup only if the client supports it; get approval before switching providers, spending, or retrying billable work.

- **Minimum input:** An exact affected URL, symptom and intended behavior, plus a dated response, crawl row or page capture. Use that to diagnose the observed layer, not the whole stack.
- **Optional upgrades:** Rendered DOM supports JS diagnosis; owner-provided logs identify verified bot or edge behavior; inspection and redirect mapping support indexing and migration checks separately.
- **Without a connector:** Paste status, headers and redirect steps or upload an existing crawl row. [Chrome DevTools Network](https://developer.chrome.com/docs/devtools/network/reference/) documents how to capture request and response evidence when authorized.
- **Access or quota failure:** Stop at denial, challenge or limit; ask the owner for scoped redacted logs or an approved capture. Do not infer private infrastructure, bypass controls or retry/spend without approval.
- **Resume with:** Exact URL and intended outcome, symptom time, capture mode and response/error, plus the missing dated DOM, inspection, mapping or verified-bot record that tests the hypothesis.

## Procedure

1. **Construct the evidence matrix.** For each URL record discovery source, status/redirect trace, robots access, delivered meta/X-Robots-Tag, declared canonical, engine-selected canonical if supplied, sitemap membership, internal links and inspection state. Keep observation, inference and proposed repair in separate columns. A canonical is a hint; indexability is not indexed state. Check pagination/facets/duplicates against actual purpose instead of blanket noindex or canonical-to-category rules.
2. **Diagnose access before intent.** Distinguish DNS/connection/TLS failure, returned 403/429/5xx, challenge/login content and genuine document. A direct 403 is not proof a verified search crawler is blocked; HTTP 200 challenge text is not the page. Request scoped edge evidence containing time, host/path, status, action/rule, verified-bot category, ASN and edge/origin/cache outcome. Do not infer private origin, database or deployment state. Stop at authentication/challenges; use approved logs, exports or dated archives, never bypass infrastructure.
3. **Inspect transport and assets.** Follow authorized redirect evidence, TLS/mixed content and headers, caching, response time/bytes and broken referenced CSS/JS/images/documents. Separate response timing from render/CWV. Record each asset's referring page and fetched/not-visited state. Assess security header implications in context; passive technology markers are tentative, absence is not non-use, and a CVE claim requires exact version plus current advisory. No exploit, load test or cache-warming operation is implied.
4. **Compare rendering and mobile.** Compare raw and rendered main content, anchors, metadata, canonical and schema. Retain browser/version, viewport, wait/scroll/interactions, consent and animation modifications. Review resource/console failures and content after lazy loading; an altered screenshot cannot prove normal visitor behavior. Compare desktop and real phone viewport captures for content/metadata/link/schema parity. Static HTML or user-agent simulation cannot prove mobile, AX or field CWV behavior.
5. **Resolve special cohorts.** For generated/faceted pages assess standalone usefulness, fresh/complete source data, distinctive purpose, actual duplication, conditional blocks and internal discovery. Keep genuinely useful variants when their intent warrants it; no word-count/uniqueness percentage is a search policy. For migrations execute the row method in [migration verification](references/migration-verification.md). For traffic-class discrepancies and abuse allegations use [search-risk defense](references/search-risk-defense.md), not offensive techniques.
6. **Compare coverage and hand off.** Align URL cohorts, raw/render modes and rule meaning when comparing tool exports. Record unequal caps and unavailable checks instead of claiming parity from issue totals. For baseline comparison retain actual before/after artifacts and settings; without baseline provide current state only. Produce owner-specific requests for GSC, CDN, CMS or engineering evidence, not broad credentials or production access.
7. **Specify release verification.** Give each proposed repair exact affected cohort, dependency, intended response/DOM condition, authorized validation and rollback owner. Required predicates cannot be masked by a score; unmeasured required predicates remain unresolved. Do not execute changes or label drafts live. Completion requires each symptom classified as supported cause, competing hypotheses or unresolved with the smallest discriminating evidence request.

## Output

`url, cohort, captured_at, evidence_source, mode, observed_value, inference, confidence_basis, competing_explanation, repair, owner, required_evidence, acceptance, approval_state` plus discovery/canonical matrix, asset register and migration/risk appendices when relevant. Retain failed/denied requests and tool/version/export provenance.

## Validation and missing data

Trace each cause to an artifact; do not infer crawler identity from user-agent text or penalty from search absence. A capped crawl is not a full inventory. With offline exports only, complete the matrix using null for absent inspection/render/log evidence and provide concrete next evidence fields. Publication, DNS, backend, disavow and reconsideration remain separate authorized actions. No unsupported safety/legal assurance or ranking uplift claim.
