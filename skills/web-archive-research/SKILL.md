---
name: web-archive-research
description: Recover dated page versions and historical link evidence while separating archive catalogs, metadata and original content.
---

# Web archive research

## Required inputs

Require exact URL/domain/prefix, research question and time window, supplied capture/index/graph records or separately authorized bounded retrieval, content rights/retention limits and allowed operations. Optional live copy, prior citations and offline export. No archive or public record authorizes republishing third-party pages or bypassing authentication.

## Procedure

1. **Discover captures.** Preserve exact URL variants and supplied availability/CDX/index results including timestamp, status, MIME, digest and archive URL. Enumerate prefix results with pagination/caps and distinguish no matching record from request failure. Availability miss is not proof the page never existed. Keep redirects and topic/version changes, not only successful HTML rows.
2. **Use graph discovery correctly.** If supplied Common Crawl graph data is relevant, record release, host/domain level and label form: `org.example` decodes to `example.org`. Predecessors are incoming neighbors; successors outgoing; transpose reverses that interpretation. These historical sampled nodes discover candidates, not current page links, anchors or ownership. Centrality is not provider DR.
3. **Locate original records.** Bound capture-index lookup by crawl/partition/time/domain-or-URL/status/MIME. Preserve WARC filename, byte offset and length. Index rows are pointers, not page evidence; actual retrieval needs permission/budget and record identity checks. WARC contains original response/body, WAT derived metadata/outlinks, WET extracted text. WET cannot establish HTML rel/anchors; WAT outlink metadata is not the original page. Missing WARC stays a limitation.
4. **Read the exact version.** Compare capture identity, original response status and substantive body. Separate archive replay rewrites/toolbars from original markup, and original URL/status from replay/proxy URL/status. Reject challenge/login/JS-shell copies as recovered article content even when HTTP 200. Mark missing assets/rendered behavior. A click or large body does not prove origin content. Never forward credentials, deploy relays or rotate egress to recover blocked sources.
5. **Reconcile claims and chronology.** Extract only question-relevant passages with capture citation and source location. Compare live and historical versions with capture/publication/update/retrieval dates distinct. Track redirects, removed text and source families; do not infer training attribution or original publication from earliest available capture. Conflicting versions remain visible rather than silently choosing the convenient one.
6. **Create authorized local capture only when requested.** For rights-cleared supplied/offline exports retain original-to-local URL map, assets, rewrite manifest, tool/version/settings and exclusions. Markdown conversion or offline asset/framework rewriting changes the local copy, not source-site behavior. Test internal local links only in that copy; no claim of original live functionality. No publication, local server, stress/cache tests or model setup is implied.

## Output

Capture register: `original_url, archive_or_index, capture_time, original_status, replay_status, mime, digest, graph_release_level_direction, warc_locator, evidence_layer, substantive_content_state, excerpt, version_difference, source_family, rights_limit, retrieval_error`. Deliver a source-cited recovery/chronology, offline manifest if requested and unresolved gaps.

## Validation and missing data

Every supplied candidate needs disposition; retain failed/capped queries and rejected challenge bodies. Without original content provide catalog/discovery findings only, never fabricate recovered text or current links. Without current evidence label all claims historical. Human authentication/challenge resolution and publisher permissions are explicit prerequisites, not instructions to bypass access controls.
