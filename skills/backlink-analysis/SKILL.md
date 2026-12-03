---
name: backlink-analysis
description: Analyze referring links, anchors, historical gaps and link-risk evidence with source-specific coverage and current verification.
---

# Backlink analysis

## Required inputs

Require exact target scope (page/subfolder/host/domain), dates, provider exports/raw snapshots with filters/pagination/totals, objective and allowed operations. Optional competitor scopes, declared brand/anchor filters, monthly history, current page verification and manual-action evidence. Current provider documentation is required for metric definitions, limits and request cost before any separately approved paid pull. No provider metric is a Google ranking or penalty measure.

## Prerequisite recovery

Check supplied evidence and the tools this client actually exposes first. Minimum input lets you start the limited deliverable named below. Other Required inputs still apply to conclusions or operations that depend on them. Do supported work within scope without waiting for unneeded upgrades or calling the broader request complete. Report the prerequisite state for the requested output: Ready, Partial, Missing input, Missing capability, Access denied, or Quota exhausted. These are not finding PASS/FAIL; missing measurements stay NOT CHECKED. For each gap, name what is missing, what it blocks and why, and the easiest next action. Give exact export or upload steps when known and exactly what to paste or upload to resume. When public setup or export instructions apply, include the relevant official link from this section or current official docs. For private facts, ask the owner for the specific shareable evidence instead. Never invent tools or data, request keys in chat, or default to buying API access. Use secure setup only if the client supports it; get approval before switching providers, spending, or retrying billable work.

- **Minimum input:** The exact target scope and one dated link export or set of source-to-target rows. Profile the supplied links without assuming complete coverage.
- **Optional upgrades:** Comparable peer or monthly exports support gap and trend analysis; current source HTML supports placement, anchor and link-attribute checks.
- **Without a connector:** Paste rows with headings or upload a saved export. The owner's [Search Console Links report](https://support.google.com/webmasters/answer/9049606) is an alternative sample, not the missing provider's full profile.
- **Access or quota failure:** Ask the owner for the same scoped export; keep capped or unavailable pages out of verified totals. Direct access requires supported secure setup, never keys in chat. Do not retry or spend without approval.
- **Resume with:** Source and target columns, provider, scope, export date, filters and reported versus returned rows. For a current placement check, add the dated source-page HTML around the link.

## Procedure

1. **Reconcile complete exports.** Record provider, data date, query scope, page size/cursor, returned rows, reported total and caps. Page through only when authorized; otherwise label sample. Keep raw all-links table and a separate verified subset with exclusion reasons. A single page below a larger total is not a full profile. Deduplicate occurrences with source/target/anchor/position where available, not only referring domain, while retaining provider lineage.
2. **Profile links and anchors.** Summarize unique source URLs/referring domains, top targets, anchor categories using disclosed brand definitions, observed follow/sponsored/ugc attributes and new/lost dates. Unknown rel/anchor stays null, especially for graph-only rows. Compare monthly referring-domain trends only under the same provider/scope/filter definition; detection date is not necessarily publication or loss date.
3. **Verify useful links.** For supplied or authorized live source captures record HTTP/final URL, exact outgoing href and resolved target, anchor/rel/context/visibility and timestamp. Distinguish stale historical source, current removed link, blocked fetch and redirecting target. Call a subset verified only for its actual checks; clean does not mean safe, indexed or endorsement. Apply own-domain, irrelevant and policy exclusions explicitly.
4. **Compare competitors.** Align page/subfolder/domain, provider period and filters. Build referring-domain/page gaps excluding existing links, irrelevant sources and persisted declines. Preserve comparison caps and noncomparable rows. Agency footer credits/portfolio logos are relationship clues, not proven current clients or measured delivery outcomes. Prioritize relevance and actual page fit separately from provider authority.
5. **Interpret metrics and historical discovery.** Keep metric provider/name/date/scope, such as DR, separate from topical relevance. Missing lookup is unknown, not zero; never convert PageRank/centrality/rank to another provider's metric. Common Crawl graph release/direction can discover historical incoming hosts/domains but cannot supply current page anchors/rel; use the evidence layers in [historical graph and captures](references/common-crawl-evidence.md).
6. **Review risks cautiously.** Flag suspicious context/anchor/network chronology with alternatives, not automatic toxicity verdicts. Shared infrastructure alone does not establish common control. Use [link-risk defense](references/link-risk-defense.md) for documented unnatural-link/manual-action cases and proposed disavow preparation. No automatic disavow from low DR, spikes or source score.

## Output

All-links table, verified subset, profile/anchor/target summaries, comparable trend/gap table and risk register. Required columns include `source_url_or_node, node_level, target, provider_release, observed_at, capture_or_live, anchor, rel, context, status, verification, exclusions, metric_name_value_date, evidence_artifact`. Include reported/returned/deduped/verified/failed/capped counts with definitions.

## Validation and missing data

Reconcile each provider independently before merging; overlap between providers is not independent confirmation. Keep denied/failing pages and unverifiable links outside certified subsets without dropping them. Without current page bodies, complete historical/profile analysis but leave current placement/rel unknown. No outreach, submission, link purchase or upload follows from analysis access.
