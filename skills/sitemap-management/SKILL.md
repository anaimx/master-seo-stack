---
name: sitemap-management
description: Validate, reconcile or draft XML sitemaps and indexes without confusing discovery with indexing.
---

# Sitemap management

## Required inputs

Require `mode` (validate/generate/reconcile), origin/allowed hosts, supplied sitemap bytes or explicitly authorized retrieval targets, URL inventory with source/date/completeness, intended canonical/indexability and `allowed_operations`. Generation additionally needs eligible URL facts and accurate modification evidence. Optional crawl/GSC/publisher exports identify their settings, time and caps. Do not assume a plugin setting proves delivered output.

## Prerequisite recovery

Check supplied evidence and the tools this client actually exposes first. Minimum input lets you start the limited deliverable named below. Other Required inputs still apply to conclusions or operations that depend on them. Do supported work within scope without waiting for unneeded upgrades or calling the broader request complete. Report the prerequisite state for the requested output: Ready, Partial, Missing input, Missing capability, Access denied, or Quota exhausted. These are not finding PASS/FAIL; missing measurements stay NOT CHECKED. For each gap, name what is missing, what it blocks and why, and the easiest next action. Give exact export or upload steps when known and exactly what to paste or upload to resume. When public setup or export instructions apply, include the relevant official link from this section or current official docs. For private facts, ask the owner for the specific shareable evidence instead. Never invent tools or data, request keys in chat, or default to buying API access. Use secure setup only if the client supports it; get approval before switching providers, spending, or retrying billable work.

- **Minimum input:** Validate, generate or reconcile mode and the origin. XML alone supports syntax and listed-URL review; generation needs evidence of intended canonical, indexable URLs.
- **Optional upgrades:** Child files establish inventory coverage, status/canonical exports support eligibility, and documented modification dates support `lastmod`.
- **Without a connector:** Paste XML or upload an index and available child files. The [Google sitemap guide](https://developers.google.com/search/docs/crawling-indexing/sitemaps/build-sitemap) explains formats and limits; a draft does not require submission.
- **Access or quota failure:** Keep denied or capped child files in the coverage register and request their bytes. Do not infer zero entries or treat a partial inventory as publishable.
- **Resume with:** Origin, requested mode, index URL and missing dated child XML, or the candidate URL rows with canonical/indexability and supported modification dates for generation.

## Procedure

1. **Discover and inventory actual files.** Use supplied robots Sitemap declarations, known publisher index and inventory; preserve actual URLs, redirects, content type, gzip and retrieval failures. Parse XML with external entity/network expansion disabled. Distinguish urlset from sitemapindex using namespaces and root, not filename. Recursively enumerate child indexes with cycle detection and explicit depth/count limits; failed/denied children stay rows. Completion of a capped walk is partial.
2. **Validate protocol and entries.** Enforce each sitemap's maximum 50,000 URLs and 50 MB (52,428,800 bytes) uncompressed size; an index has at most 50,000 sitemap entries and the same uncompressed size ceiling. Count bytes after decompression. Check XML escaping, absolute loc values, duplicate entries and scope/host requirements for the intended engine/property, including separately verified cross-site arrangements. Do not silently drop off-host URLs. Validate lastmod syntax/timezone and evidence, not just parseability; do not stamp every URL with today's date.
3. **Reconcile URL outcomes.** For each listed URL retain response/redirect, canonical, noindex/robots state and crawl reachability when supplied. Exclude from a proposed sitemap redirects, errors, noncanonical duplicates and intentionally nonindexable URLs with reasons; blocked or unmeasured URLs require investigation, not an invented status. Compare sitemap inventory against crawl/CMS/inspection: listed but unreached is an orphan candidate, not proven orphan under incomplete discovery. A priority mismatch is a prioritization clue, not ranking evidence.
4. **Analyze table cohorts.** Flatten `sitemap_url, parent_index, loc, lastmod, source_row, retrieval_state` without losing failed files. Group by host/path/template and lastmod age, with explicit denominator and date. Missing lastmod remains null. Listed counts are not live, indexed or traffic counts. Reconcile raw entries, duplicates, unique URLs, excluded rows and unknowns.
5. **Generate only eligible drafts.** Select final intended indexable canonical URLs from supported inventory. For generated pages require complete/fresh data, distinct purpose and standalone value rather than name-swapped templates, fixed word counts or invented uniqueness thresholds. Split at count/byte limits, create an index and retain original-to-output file mapping. Image/video/news/hreflang extensions need the current official feature requirements and real required fields; absent prerequisites produce an extension gap, not invented metadata.
6. **Verify publisher and handoff.** Parse actual generated bytes, recount uncompressed size/entries, compare manifest with eligible inventory, and list removed/added/unknown URLs. If a CMS/plugin is involved compare configured inclusion with supplied delivered index and child entries. Return draft files and installation/submission instructions only within requested scope; do not publish or submit automatically.

## Output

Deliver file register, per-URL eligibility table, cohort summaries, validation errors and optionally draft XML/index plus manifest. Include `state, errors, warnings, raw_count, unique_count, excluded_count, unknown_count, failed_children, cap_hit, complete` and proposed repair/owner. Submission accepted, sitemap processed and URL indexed are different downstream states.

## Validation and missing data

Every source file and URL row needs a disposition. Validate gzip bounds before expansion; oversized or malformed input remains failed with no clean certification. Without status/canonical evidence, produce syntax/inventory checks and conditional eligibility only. Without current extension rules, generate only the supported standard sitemap and state omitted extension requirements. No URL removal from a sitemap proves deindexing or access control.
