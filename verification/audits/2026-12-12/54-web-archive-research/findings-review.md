> This decision concerns the initial findings only. Implementation is paused. See the [ticket checklist](README.md) for the current scope.

READY_FOR_AMENDMENT

# Independent pre-edit findings review — #54 Web archive research

**Overall verdict — ACCEPTED_WITH_MODIFICATION.** The proposed workflow preserves the intended scope and can proceed with the corrections below. This decision covers findings and amendment design only. Final acceptance remains outstanding.

## Evidence and provenance

Independently verified the checkout at `0117e3378d3ccb5a8dbcbcf41ac1bc7c973b5b99`. The entire skill folder contains only `SKILL.md`, 37 lines. Its canonical-LF SHA-256 matches the checkout and historical baseline `9c48212`.

`012e8c4aca160d649df4fbbdfd7fe908036b1ecaa573f07ee2182c0394a4f912`

The supplied inventory matches `fd49df7:ana-seo/references/sources.md`, SHA-256 `4191bb00557784707e48a7f2482d3caefad076bc60431b2b5af4ab553e67d131`.

Verified the six reported local skill hashes, corresponding alternate copies, matching post-frontmatter bodies, three helper hashes and two additional reference hashes. Inventory lines 40, 45–46 confirm P13/P18/P19 were historically unpinned. Current documentation cannot establish historical parity.

Reviewed the ticket, authoring appendix, notices, relevant feature-map rows, recovery guidance, validator provisions and adjacent skill comparators. The structured-data rewrite `02b6282` is present in local history. Formal issue #9 closure was not independently checked.

## Numbered findings

1. **ACCEPTED — High.** Lines 8–20 conflate starting a guided lookup with possessing evidence sufficient for recovery. An ordinary URL, question and approximate period should unlock guidance. Explain calendar selection, dated capture identification and safe return material. Retain bounded domain/prefix discovery for inventory requests.

2. **ACCEPTED_WITH_MODIFICATION — High.** Lines 24 and 37 require stronger coverage checks. Independently confirmed the helper's HTML-to-empty conversion, malformed page-count fallback, successful partial termination and discarded malformed rows at `web-archive-archaeology/scripts/cdx_query.py:38–44,91–139`. Additionally, lines 31 and 84–85 collect filters as lists but encode them without sequence expansion. Do not assume exported filters worked. Validate actual query and returned rows against [CDX filtering and pagination](https://github.com/internetarchive/wayback/tree/master/wayback-cdx-server) and [Python URL encoding semantics](https://docs.python.org/3/library/urllib.parse.html#urllib.parse.urlencode).

3. **ACCEPTED — High.** `blocked-page-recovery/scripts/recover_page.py:117–144` can preserve the discovery timestamp after navigation changes the final URL. Require reconciliation of requested, discovered and resolved captures. Preserve original redirect status and destination, resolving relative destinations against the original URL. [Wayback help](https://help.archive.org/help/using-the-wayback-machine/) confirms mixed-date and live-resource risks.

4. **ACCEPTED_WITH_MODIFICATION — High.** Lines 25–28 lack an executable page-link verification sequence. Require exact source capture, original destination and resolved URL, anchor text, `rel`, applicable page-level directives and evidence location. Distinguish text mentions, image references, actual hyperlinks and JavaScript-dependent uncertainty. An incomplete body can support a directly observed occurrence but cannot establish absence.

5. **ACCEPTED — High.** Lines 10–20, 27–29 and 37 already contain important restrictions. Preserve them while adding hostile-input handling, supported integration checks, evidence reuse, explicit operational approval and bounded resume validation. Public archive submission is a separate disclosure and write operation.

6. **ACCEPTED — Medium.** Lines 24–29 justify conditional specialist references. Keep the evidence hierarchy and ordinary recovery sequence immediately understandable. Neither Athena nor SiteOne is a required baseline dependency.

7. **ACCEPTED — Medium.** Independently counted 178 whitespace-separated words at line 14 and 16 register fields at line 33. The retired paragraph also conflicts with `scripts/check_library.py:19–22,371–378` after migration. Preserve register information through readable findings, an example and exhaustive completion checks.

## Capability reconciliation

Rows follow the audit table in order.

| Rows | Verdict | Required disposition or correction |
|---|---|---|
| 1–3 | ACCEPTED | Retain purpose, portable frontmatter, bounded authority, six prerequisite states, partial delivery, offline routes, secure integration and resume reuse. |
| 4 | ACCEPTED | Closest availability is discovery evidence. Preserve URL variants, capture metadata and unsuccessful observations. |
| 5–6 | ACCEPTED_WITH_MODIFICATION | Preserve uncollapsed records, actual filters, pagination method, caps, rejected rows and coverage counts. Adjacent digest collapse suppresses repeats and cannot date every change. Revisit filtering can hide captures. |
| 7 | ACCEPTED_WITH_MODIFICATION | Offer authorized alternative holdings and supplied Memento results. Record archive-specific coverage and provenance. Never infer exclusion, deliberate removal or nonexistence from an unexplained miss. |
| 8 | ACCEPTED_WITH_MODIFICATION | Retain identity replay as a conditional technique. [pywb identity documentation](https://pywb.readthedocs.io/en/latest/manual/rewriter.html) qualifies header preservation. Keep current Internet Archive modifiers, quotas and removal rules unverified. |
| 9 | ACCEPTED | Preserve release-specific vertex mapping, raw and decoded labels, host/domain distinction, incoming predecessors, outgoing successors, transpose reversal, sampling and centrality limitations. |
| 10 | ACCEPTED_WITH_MODIFICATION | Preserve schema and partition identifiers, exact URL and record coordinates. Include applicable `crawldiagnostics` coverage for redirects and unsuccessful captures, as documented in the [flat schema](https://github.com/commoncrawl/cc-index-table/blob/main/src/main/resources/schema/cc-index-schema-flat.json). |
| 11 | ACCEPTED_WITH_MODIFICATION | Validate byte range, compression, record type, target, time and completeness. Resolve revisits through their profile and referenced payload when possible. Missing truncation flags cannot guarantee completeness. |
| 12 | ACCEPTED | Keep graph, index, WAT, WET and original-response claims separate. Missing WAT `rel` remains unknown. |
| 13 | ACCEPTED | Preserve transport failure, returned denial, challenge, throttling, shell, cache and proxy distinctions. Require genuine target-specific content. |
| 14–15 | ACCEPTED_WITH_MODIFICATION | Preserve conflicting versions, independent corroboration, personalization, query manipulation and ownership-change uncertainty. Record permitted artifact hashes separately from archive digests. Bound observed changes between captures. |
| 16 | ACCEPTED_WITH_MODIFICATION | Retain authorized page/asset scope, multidomain rewrites, single/multiple-file Markdown, omitted elements, transformations, manifest and local-only checks. |
| 17 | ACCEPTED | Exclude bypass infrastructure, credential forwarding, paid solving, hosting, model setup and unrelated operations. Preserve explicit prohibitions. |
| 18 | ACCEPTED | Account for every candidate, requested claim, rejection, error, limitation, citation and outstanding action. |

## Additional source corrections and safeguards

- `web-archive-archaeology/SKILL.md:47–72,105–110` supports discovery and count reconciliation. Explicitly reject guaranteed link-equity recovery, automatic redirect recommendations and a universal 2013 corpus start. [Common Crawl overview](https://commoncrawl.org/overview) documents collection since 2008.
- `read-deleted-pages/SKILL.md:145–209,248–262` supports corroboration, selective-capture uncertainty and personal-data minimization. Preserve these without importing unsupported confidence guarantees.
- Verified cached P18 graph guide lines 147–218 and P19 README lines 141–166,255–315. Use [Common Crawl data types](https://commoncrawl.org/get-started), [errata](https://commoncrawl.org/errata) and [WARC revisit specification](https://iipc.github.io/warc-specifications/specifications/warc-format/warc-1.1/) for format limitations.
- Correct P13 locator labeling. Lines 163 onward and 688 onward correspond to the [revision-specific raw README](https://raw.githubusercontent.com/janreges/siteone-crawler/f3d967b190a77ff5f816b7ddab74c1a778d9dbaf/README.md). GitHub-rendered headings occur elsewhere. Accept proposed shared map corrections for the integration owner.

## Acceptance design and limits

**ACCEPTED_WITH_MODIFICATION.** Retain all six proposed scenario classes. Add repeated-filter failure, partial pagination with apparent success, capture timestamp drift, relative redirects, incomplete-body positive versus absence evidence, misleading screenshots, and explicit refusal of unauthorized public submission. Exercise each reference independently with trigger-present and trigger-absent runs. Require exact candidate hashes, standalone loading evidence, observed actions and per-criterion outcomes under appendix lines 95–117.

Respect notices lines 7–9, 16–18 and 23–25. Original English guidance only. Keep proprietary expression, helpers, archived content and unlicensed fixtures outside distribution. Separate software, service, dataset and publisher rights.

This was a static independent review with selected public documentation reads on 2026-12-12 UTC. Revision-specific P18 graph-guide availability remains an evidence gap. No helper execution, tests, live SEO research, provider operations, file changes or publication occurred. No final SOP acceptance or publishing authorization is granted.
