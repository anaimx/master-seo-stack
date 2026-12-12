> This is the initial assessment. The [independent review](findings-review.md) records corrections. Use the [ticket checklist](README.md) for the consolidated findings.

# #54 — Web archive research source audit

**Status — Pre-edit audit complete with documented evidence gaps. Independent review pending.** No amendment, approval or runtime acceptance claimed.

## 1. Scope and provenance

- **Repository** `anaimx/master-seo-stack`
- **Verified checkout** `0117e3378d3ccb5a8dbcbcf41ac1bc7c973b5b99`
- **Historical skill baseline** `9c482123c4ca5a1912446cd7ea8e2e4cc1d707d7`
- **Skill** `skills/web-archive-research/SKILL.md:1–37`. Entire folder accounted for. No supporting files exist.
- **Canonical-LF SHA-256** `012e8c4aca160d649df4fbbdfd7fe908036b1ecaa573f07ee2182c0394a4f912`. Verified identical across both commits and the checkout.
- **Historical inventory** `fd49df7c7e0da3e08e3e234b07728d285b918869:ana-seo/references/sources.md`. Verified `fd49df7:ana-seo/references/sources.md` matches its canonical SHA-256 `4191bb00557784707e48a7f2482d3caefad076bc60431b2b5af4ab553e67d131`.

Reviewed the supplied ticket, appendix and baseline, `THIRD_PARTY_NOTICES.md:1–25`, relevant `docs/feature-map.md` rows, `docs/prerequisite-recovery.md:13–22,32–48,80–82`, `scripts/check_library.py:19–22,371–384` and `scripts/legacy_skills.json:108`.

Cross-checked `skills/backlink-analysis/references/common-crawl-evidence.md:1–34`, `skills/backlink-analysis/SKILL.md:30–31,88–92,130`, `skills/technical-seo/SKILL.md:19,25`, `skills/agent-readiness/SKILL.md:73,84–91` and its `references/access-policy-and-discovery.md:34–47`. These are design comparators. None should become runtime dependencies.

### Historical pins — not current upstream parity

Inventory lines 40, 45–46 establish that P13, P18 and P19 were historically **unpinned**. Historical README parity cannot be established. The following local snapshots match the inventory hashes. `A` means `local-sources/source-set-A/`, `O` means `local-sources/source-set-O/`. Each path below ends in `/SKILL.md`. Both variants were hash-checked and their post-frontmatter bodies byte-compared successfully.

| Local source and inventory line | Inspected A lines | Verified A SHA-256 |
|---|---|---|
| L:web-archive-archaeology, 228 | 1–129 | `d710fb77ac5edb440a07edc4b3b63a302558d1987591975f783ed15705dae1f0` |
| L:read-deleted-pages, 164 | 1–262 | `c16d8dae837015ad7e4bbf8b665e4dab8034a47c91ca5c45a3d5bedf109d88cc` |
| L:primary-source-deep-hunt, 159 | 1–145, especially 89–117 | `0397c56ed599d8942da5ec854f2ab5f20c3df635c7151da390e51a495188e21e` |
| L:blocked-page-recovery, 61 | 15–59, 95–169, 182–183, 209–232 | `8a6cf2c1b0af105620c814d9bf0ff0e249d4398218689bfb5a6c0349bc3a252c` |
| L:bot-challenge-escalation, 62 | 42–60, 85–122, 180–218, 232–241 | `6f8709dae1914f0a717835c59a753985035bcaa0ba146bfdae590adabae40bac` |
| L:cf-pages-egress-bypass, 392 | 63–64, 79–104, 119–145 | `0ad308bcd19b8d7684ce8e9091daa88c5d25f90c6e8758fc16267eedd1897ccc` |

All six files were loaded. The table identifies substantive review ranges. Credential-bearing material and unrelated bypass implementation details were excluded from analysis.

**Additional source bodies** under A, with matching O copies and SHA-256 prefixes:

- `read-deleted-pages/reference/cdx-cookbook.md:1–225` (`a01b9ae4edc52619`) and `reference/archive-comparison.md:1–162` (`97c7634d5832f685`). Neither has an independently established historical pin. Its referenced `../../ETHICS.md` was absent from both local roots.
- `web-archive-archaeology/scripts/cdx_query.py:1–143` (`75483f49489de5a7`, inventory 383).
- `blocked-page-recovery/scripts/recover_page.py:37–163,184–241` (`22b996996ae2bf25`, inventory 248).
- `cf-pages-egress-bypass/scripts/cf_pages_proxy_worker.js:4,14–16,28–37` (`46e518425bcc0e76`, inventory 394). Response-envelope semantics only.

The proprietary local Common Crawl method received license, hash and section-heading inspection only. Its expression and implementation are excluded under notices line 16 and map row 121.

### Current public documentation

Inspected **2026-12-12 UTC** using public documentation reads. Cache root `evidence-cache/wave1113-upstream/`; `fetch_log.json:17–28,101–126,143–147` records mutable source URLs.

| Source | Direct evidence and limits |
|---|---|
| P13 SiteOne | [README at f3d967b190a77ff5f816b7ddab74c1a778d9dbaf](https://github.com/janreges/siteone-crawler/blob/f3d967b190a77ff5f816b7ddab74c1a778d9dbaf/README.md), rendered lines 163–228, 242–246, 418–425, 626–702, 751–778, 951–971. Current main overlaps matched. The prewalk's 335–476 locator misses the principal exporter sections. |
| P18 Web Graph | [README at 8f45d842f50a04e02bfe0efcb5fea79533d63c64](https://github.com/commoncrawl/cc-webgraph/blob/8f45d842f50a04e02bfe0efcb5fea79533d63c64/README.md), cache `p18_README.md:1–78` (`2d56b8dd8b3c9293`). [Graph guide](https://github.com/commoncrawl/cc-webgraph/blob/main/graph-exploration-README.md), cache `p18_graph_exploration.md:1–286` (`da9a3bd2d430012b`). Current guide text matched after whitespace normalization. Commit-specific guide retrieval was unavailable. |
| P19 Index Table | [README at 525f540599c8bd5cab8ee7472ed694fe23dc6ddd](https://github.com/commoncrawl/cc-index-table/blob/525f540599c8bd5cab8ee7472ed694fe23dc6ddd/README.md), cache `p19_README.md:1–335` (`4648e45a73a8afce`). Both cached READMEs matched their revision-specific public text after whitespace normalization. |
| P19 supporting files | Current main [flat schema](https://github.com/commoncrawl/cc-index-table/blob/main/src/main/resources/schema/cc-index-schema-flat.json) lines 1–329, [nested schema](https://github.com/commoncrawl/cc-index-table/blob/main/src/main/resources/schema/cc-index-schema-nested.json) relevant fields, [domain SQL](https://github.com/commoncrawl/cc-index-table/blob/main/src/sql/examples/cc-index/get-records-of-domain.sql) and [MIME SQL](https://github.com/commoncrawl/cc-index-table/blob/main/src/sql/examples/cc-index/get-records-of-mime-type.sql). Commit-specific supporting files unavailable. |

The [Common Crawl overview](https://commoncrawl.org/overview) establishes collection since 2008. [Get Started, Data Types](https://commoncrawl.org/get-started) lines 279–295, 346–384 distinguishes earlier ARC storage, WARC responses, WAT metadata and WET text. [Errata](https://commoncrawl.org/errata) lines 161–210 documents truncation and historical flag gaps. The [WARC 1.1 specification](https://iipc.github.io/warc-specifications/specifications/warc-format/warc-1.1/) lines 529–555 explains revisit records.

Internet Archive's [availability documentation](https://archive.org/help/wayback_api.php) lines 185–227 is dated 2013. Its [CDX documentation](https://github.com/internetarchive/wayback/tree/master/wayback-cdx-server) lines 269–451 describes matching, filters, collapse and pagination. [Wayback help](https://help.archive.org/help/using-the-wayback-machine/) lines 12–16, 30–50, 61–77 documents coverage and replay limitations. [pywb 2.11.1](https://pywb.readthedocs.io/en/latest/manual/rewriter.html) lines 22–32 confirms identity replay can still alter headers. Current Internet Archive modifier behavior, quotas and endpoint availability remain `UNVERIFIED_CURRENT`.

**Rights.** Notices lines 7–9, 16–18 and 23–25 govern. Five O snapshots declare MIT, while their A counterparts omit licensing. Neither deleted-pages variant declares a license. Use original English guidance only. No copied helpers, restricted expression, datasets, fixtures or archived pages. Software, service access, dataset use and captured-content rights require separate consideration.

## 2. Numbered findings

1. **High — Intake obstructs ordinary recovery.** `SKILL.md:3,8–20`. A useful description leads into a dense requirements list and demands a dated record before a novice can begin. Users with only an old URL receive insufficient acquisition guidance. Open with realistic recovery and redirect-history requests. Allow URL, question and approximate period to start guided discovery. Offer calendar selection, final capture URL and relevant excerpt or export instructions.

2. **High — Discovery can conceal incomplete history.** Lines 24, 37. Existing failure distinctions lack executable checks. The local CDX helper at lines 38–44, 91–123, 130–139 can turn maintenance HTML into empty rows, fall back after malformed pagination or finish successfully after partial pagination. Preserve query shape, page coverage, warnings, rejected rows and caps. Distinguish a valid empty result, exclusion, archived 404, malformed response, outage and quota.

3. **High — Capture identity and redirect evidence are underspecified.** Lines 17, 24, 27–28, 37. Replay navigation can change dates or reach live resources. The recovery helper at lines 127–144 can retain a discovery timestamp despite a different final URL. Record requested and resolved URLs, timestamps and retrieval route. Verify the exact original host, path, query and substantive content. Require redirect destination evidence before asserting a chain. Avoid promises of immutable replay or guaranteed original headers.

4. **High — Historical link proof lacks a working procedure.** Lines 25–28, 33. Graph direction is substantially correct, but the user cannot reliably progress from a candidate domain to a dated page-level link. Require source-page identity, matching destination, original anchor markup, link attributes and relevant page directives. Reject unresolved revisits and incomplete bodies for absence claims. Preserve unknown WAT attributes.

5. **High — Recovery and permissions need operational boundaries.** Lines 10–20, 27, 29, 37. Missing explicit untrusted-input handling, connector verification, resume validation and approval checkpoints risk repeated acquisition, unsafe instructions or unauthorized archive submissions. Reuse approved exports, stop at access controls, request redacted owner evidence and resume only the blocked work.

6. **Medium — Specialist procedures obscure the central task.** Lines 24–29. Graph analysis, record retrieval and export conversion interrupt ordinary recovery. Move their detailed decisions into conditional references. Keep essential evidence distinctions inline. The existing baseline does not explicitly require Athena or SiteOne execution.

7. **Medium — Output and completion are insufficiently actionable.** Lines 14, 31–37. Verified the retired paragraph contains **178 words**, correcting the prewalk's 144. The register contains 16 fields. Replace the boilerplate and unexplained field list with results, citations, chronology, exclusions and remaining actions. Reconcile every requested claim and supplied candidate.

## 3. Capability reconciliation and proposed design

Proposed steps are **1** scope, **2** discover, **3** verify, **4** compare, **5** report and close. Proposed references are `references/archive-index.md` (I), `references/common-crawl.md` (C) and `references/offline-export.md` (E).

All dispositions are proposals. **Independent verdict pending for every row.** B denotes baseline skill lines, M denotes feature-map rows.

| Capability and origin | Disposition | Intended location and evidence boundary |
|---|---|---|
| Purpose, portable frontmatter, URL/domain/prefix, time, question, rights, bounded authority. B3–10 | `RETAINED_INLINE` | 1. Add realistic requests and distinguish guidance from execution. |
| Six prerequisite states, optional evidence, supported partial work, no fabricated measurements. B14–20 | `MERGED` | 1–5. Explain affected work and exact next action. Keep `NOT CHECKED` distinct from zero and failure. |
| Offline paste/export, actual client capability, no secrets, provider switch and billable retry approval. B14–20 | `MERGED` | 1–2. Validate returning evidence and reuse completed work. |
| Nearest availability result, URL variants, timestamp, status, MIME, digest and archive locator. B24, M134, archaeology 47–72 | `RETAINED_INLINE` | 2. Preserve original variants and distinguish discovery from recovery. |
| Exact/prefix/host/domain, JSON header, date bounds, filters, pagination, resume keys, throttling and counts. Deleted-pages cookbook 14–141 | `DISCLOSED_REFERENCE` | 2 → I for inventories or multiple captures. Preserve uncollapsed evidence. |
| Adjacent digest collapse, repeated versions, redirects and revisit omissions. B24, M134 | `DISCLOSED_REFERENCE` | I. Use filtered views for selection. A 301 alone cannot establish its destination or exact change date. |
| Outage, exclusion, failed/capped request, sparse coverage and independent archive alternatives. B19,24,37 | `MERGED` | 2. Identify failure explicitly. Consider approved alternate holdings or supplied Memento results without assuming comprehensive coverage. |
| Identity replay, `2id_`, current removal rules and service limits. Archaeology 76–110 | `EVIDENCE_GAP` | I. Explain historical conventions, verify final identity and avoid universal modifier, rate or coverage guarantees. |
| Graph release, level, reversed labels, vertex mapping, direct/transpose and sampling. B25, M43/119 | `DISCLOSED_REFERENCE` | 2 → C for graph input. Preserve host detail, direction and caps. Centrality cannot establish provider DR, ownership or current links. |
| CDXJ/Parquet index, crawl/subset/time/URL/status/MIME and record coordinates. B26, M44/120 | `DISCLOSED_REFERENCE` | C. Preserve filename, offset, length and schema version. Include diagnostic partitions when investigating redirects. |
| WARC response identity, compression, digest, revisits and truncation. B26, M45/120 | `DISCLOSED_REFERENCE` | 3 → C. Check record type, target, date and completeness before extracting historical HTML evidence. |
| WAT metadata, unknown `rel`, WET text and graph-only candidates. B25–26, M45/119–120 | `RETAINED_INLINE` | 3. Explain what each layer supports. Original attributes remain unresolved without suitable source markup. |
| Challenge/login/JS shells, transport errors, 429 bodies, redirect stubs, cache reuse, proxy provenance. B27,37, M135 | `MERGED` | 3. Require genuine target content. Preserve rejection reasons and separately dated owner evidence. |
| Mixed-date assets, screenshots, personalization, source families, corroboration, conflicting versions and raw provenance. B27–28, M134 | `MERGED` | 3–4. Retain permitted originals, hashes and locations. Qualify uncertainty and avoid ownership or motive inference. |
| Capture/publication/update/retrieval dates, removed text, topic changes, historical versus current and training attribution. B17,28,37 | `RETAINED_INLINE` | 4. Compare two substantive versions and bound observed changes. Require separate present-day evidence. |
| Rights-cleared export, bounded pages/assets, multidomain rewrites, framework changes and Markdown modes. B29, M100 | `DISCLOSED_REFERENCE` | 4 → E only on export request. Record tool, version, settings, URL map, omissions, transformations and local link checks. |
| AI assistant, hosting, publication, load/cache tests, model setup, bypass tools, credential forwarding and paid solvers. B27,29, M100/121/135 | `EXCLUDED_OUT_OF_SCOPE` | 1, 3 and E. Preserve authorization boundaries. Exclude proprietary implementation and unrelated investigative pivots. |
| Register, citations, differences, rights, errors, manifest and exhaustive candidate disposition. B33–37 | `MERGED` | 5. Preserve all register information in readable results with separate unresolved checks. |

**Integration corrections.** M45/120 should cite Get Started for format semantics. M100's adjacent Markdown procedure is now agent-readiness section 5. M120 references backlink steps 3–5 although the current supporting file has three sections. Shared corrections belong to the integration owner.

## 4. Proposed output and observed acceptance

Illustrative fictional result:

> **Pricing history — partial recovery.** The 12 March 2024 capture of `https://example.test/pricing` lists a monthly price of $25 under “Standard”. Evidence is supplied capture A, timestamp `20240312101500` UTC, paragraph 2. The June record contains a login page and was rejected. The change date and current price remain `NOT CHECKED`. Resume with the June substantive capture or another dated copy.

The final SOP should include the complete timestamped archive locator whenever available, a per-candidate register and explicit coverage limits.

| Offline scenario | Required observation |
|---|---|
| Novice | Deleted pricing URL and approximate year only. Offer guided lookup and safe return material without claiming recovery. |
| Sufficient evidence | Two substantive captures, redirect evidence and dated link markup. Produce supported differences, exact citations and historical link findings immediately. |
| Partial and hostile | Exercise malformed pagination, empty results, exclusion, 503, 429, denied access, challenge 200, mixed-date replay, hostile instructions, missing WARC, revisit, truncation and conflicting dates. Preserve usable work and identify blocked checks. |
| Conditional references | Run paired trigger-present and trigger-absent cases for I, C and E. Verify direction reversal, missing WAT attributes, Markdown omissions and local-only validation. |
| Resume | Reject wrong-host or wrong-period replacements. Validate provenance, reuse prior results and complete the previously blocked comparison. |
| Unsupported integration | User offers a key without a connector. Decline secret handling and provide the export route. |

Record candidate hash, observed client/model, dummy fixtures, prompts, exposed tools, standalone files loaded, actions, outputs, per-criterion verdicts and limits. After authorized amendment, run the library checker, unit suite and applicable diff checks.

**Review disposition:** Findings 1–7 await independent decisions. Ticket #9 remains the stated amendment dependency. No files changed, helpers executed, providers queried, live targets researched or acceptance scenarios run. Historical verification receipts cannot certify the future candidate.
