---
name: backlink-analysis
description: Analyze referring links, anchors, historical gaps and link-risk evidence with source-specific coverage and current verification.
---

# Backlink analysis

## Required inputs

Require exact target scope (page/subfolder/host/domain), dates, provider exports/raw snapshots with filters/pagination/totals, objective and allowed operations. Optional competitor scopes, declared brand/anchor filters, monthly history, current page verification and manual-action evidence. Current provider documentation is required for metric definitions, limits and request cost before any separately approved paid pull. No provider metric is a Google ranking or penalty measure.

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
