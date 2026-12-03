---
name: site-seo-audit
description: Audit site-wide crawl coverage, template-level defects and prioritized SEO repairs from bounded crawl evidence.
---

# Site SEO audit

## Required inputs

Require `origin_and_allowed_hosts`, business/site type, important conversions and URL cohorts; `allowed_operations` with rate/depth/page/time and exclusion boundaries if crawling is authorized; supplied `inventories[]` and `crawl_exports[]` with tool/version/settings/start/end/state; requested audit categories and report format. Optional GSC, analytics, sitemap, browser, lab and prior-crawl exports must identify property, period and coverage. No account discovery or crawl starts merely because credentials/tools exist.

## Procedure

1. **Freeze scope and inventories.** Identify ecommerce/local/publisher/service or mixed templates and representative high-value URLs. Keep sitemap discovery, strict URL-list testing, HTML-link discovery and rendered crawling as different modes. Preserve include/exclude patterns, hosts, query handling, HTML base resolution, robots policy, rate/depth/URL caps and asset/document filters. Finish with requested versus available cohorts and source-specific URL counts.
2. **Measure crawl completeness.** Reconcile discovered, attempted, successful, failed, excluded and pending URLs using the export's definitions; do not sum overlapping counters. Record terminal state, cap hits, blocked hosts, failed child sitemaps and unexplored queues. A stopped/capped crawl is partial even if its queue was discarded. A sitemap-only or list-only sample cannot establish graph completeness or site-wide orphan absence.
3. **Build the crawl issue register.** Group broken internal links with source/target; redirects with full trace and loop/chain type; missing/duplicate titles/descriptions; heading-order defects; canonical/robots conflicts; status/indexability cohorts; image/resource failures; duplication candidates and URL variants. Retain all affected URLs or a full machine-readable table plus explicitly labeled report samples. A count of issues without examples and evidence is incomplete.
4. **Cover specialist dimensions.** Maintain rows for core search/index/canonical, performance, links, images, transport/security, crawlability, structured data, JavaScript, accessibility, content/trust, social, URL/redirects, mobile, international, HTML validity and AI/agent access. For each, record measured method, cohort, result, unavailable checks and responsible reviewer. Raw markup is not measured AX/mobile/field performance; cookie-consent observation is not legal certification. Business type changes relevant checks, not permission to probe integrations.
5. **Reconcile cross-source URLs.** Compare crawl reachability with sitemaps, CMS/inventory, GSC and analytics. URLs present elsewhere but not reached are orphan candidates with source and last-seen date; distinguish true unlinked pages from crawl caps/exclusions. Preserve exact URLs before approved normalization. Analytics absence is not zero traffic unless coverage supports it.
6. **Import tool evidence without score conflation.** Record original rule IDs, tool/version/settings, counts, export paths, status and unmeasured checks. Compare rule meanings and identical URL cohorts, not headline rule totals. Preserve external gate result separately: documented SiteOne exit 10 is its quality-gate failure, not the SEOmator gate code or this library's score. Optional JSON/HTML/text/workbook exports are evidence formats, not a required dashboard or database.
7. **Prioritize and compare history.** Merge duplicate symptoms into root-cause/template groups while retaining URL-level evidence. Queue indexability/discovery blockers and business-critical breakage before editorial improvements, then list owner, dependency and exact acceptance check. Compare prior/current status, title/meta/H1, canonical, links and issues only under equivalent scope, rendering, filters and rules. New/removed from a partial crawl means changed observed membership, not proven creation/deletion.

## Output

Deliver `scope_and_coverage`, an exhaustive category register, root-cause repair queue and URL evidence export. Finding fields: `finding_id, rule_id, category, severity_basis, affected_count, count_scope, urls_or_export, example, artifact, observed, repair, owner, dependency, acceptance, status`. History fields include both run IDs, capture conditions, comparable flag and before/after values. Unsupported category scores are null; never fabricate a complete health score by treating missing categories as passes.

## Validation and missing data

Completion requires disposition for every requested category, reconciled cohort counts, explicit complete/partial/not-run status and actionable evidence for each repair. Check duplicate URLs, pagination completeness, failed rows and report samples against full exports. If only a sitemap is supplied, produce an inventory-led review and sampling plan, not a graph verdict. If no comparable baseline exists, output a baseline proposal instead of a regression claim. No automatic installation, persistent schedule, notification upload or site change is part of this audit.
