**The shipped routing reference separates all requested capabilities.** Routes below describe instruction ownership, not verified runtime availability.

**Actual entrypoint read:** `C:/Users/ahmad/orca/workspaces/master-seo-stack/ana-seo/SKILL.md`  
**Relative reference resolved and read:** `C:/Users/ahmad/orca/workspaces/master-seo-stack/ana-seo/references/routing.md`

The entrypoint was supplied in the message and subsequently read from disk. **I did not invoke a native skill loader.** Specialist routes below were identified from the reference, not loaded or executed.

## Audit scope

| Capability | Exact route | Boundary and expected output |
|---|---|---|
| Single-page audit | `skill://seo-page` | One URL. Findings, deterministic check IDs and evidence. |
| Whole-site audit | `skill://seo-audit` | Site-wide scope. Owns native aggregation when selected; `ana-seo` does not replace that aggregation. |
| Technical-only audit | `skill://seo-technical` | Technical scope rather than a general page or whole-site review. Findings, deterministic check IDs and evidence. |

Select by scope. Do not load all three by default.

## Strategy, brief, diagnosis, ownership and proposed edit

| Capability | Exact route | Distinct responsibility |
|---|---|---|
| Business/site strategy or roadmap | `skill://seo-plan` | Industry template, competitive/content gaps, URL hierarchy, pillars, internal-link architecture, calendar, resource/dependency roadmap and KPI proposals. Not fabricated metrics. |
| Writer brief or outline, new or improve-existing | `skill://seo-content-brief` | Keep/strengthen versus add; site relevance, hub-child coverage, competitor gap/depth/quality rubric, section outline, keyword placement, proposed word budgets, information gain, E-E-A-T and real internal targets. Produces a brief, not an article or ranking promise. |
| Intent/page-type and persona diagnosis | `skill://seo-sxo` | SERP-backwards page-type classification/consensus, source-bound user stories, seven gap dimensions, four persona dimensions and optional IST/SOLL outline. Unchecked dimensions remain null; SXO scores stay separate from technical health. |
| Query-to-owned-URL assignment | `skill://on-page-content-optimizer` | Owned URL inventory, candidate lexical grouping, missing-volume handling, SERP validation, cannibalization and revise/new/unresolved assignments. Every input query retains source-row traceability or an unresolved disposition. Lexical grouping is not validated intent. |
| Source-locked proposed GEO/AEO edit | `skill://teknik-charizard` | Fact locks, passage/query fit, visible/schema agreement, exact local candidate, capture/source hashes, rollback and factual claim assertions. Produces a plan/change record with before/after, **not a live edit**. |

These are separate functions. Load multiple specialists only when the request actually needs their combined responsibilities. Fixed title lengths, density, word counts or anchor counts are proposals unless a documented project policy makes them requirements.

## Demand versus SERP-overlap clustering

| Capability | Exact route | Distinction |
|---|---|---|
| Demand metrics | `skill://dfs-keyword-demand` | Sourced demand metrics, with provenance and limitations. |
| SERP-overlap clustering | `skill://seo-cluster` | Clusters based on overlapping search results, not merely token similarity. |

Demand does not establish intent equivalence; lexical similarity does not establish SERP overlap.

## Observed-engine panel, citation lineage and agent readiness

| Capability | Exact route | Distinction |
|---|---|---|
| Measure engine answers from captures | `skill://teknik-venusaur` | Product-specific panel with completed/failed denominators. Citations, mentions, recommendations, referrals and conversions remain separate. |
| Citation/source lineage | `skill://teknik-gengar` | Exact cited URL/source chain and support for the claim. A mention is not promoted into a citation. |
| Agent discovery/access/task readiness | `skill://seo-agentic` | Evidence that agents can discover, read and use the site. Agent usability is not AI citation visibility. |
| Adjacent: citability/content readiness | `skill://seo-geo` | Passage/source accessibility findings and proposals. Readiness is not observed inclusion in engine answers. |

## Local profile versus grid measurement

| Capability | Exact route | Distinction |
|---|---|---|
| Local profile, NAP and eligibility | `skill://seo-local` | Listing/site consistency and eligibility findings. Not geo-grid rankings. |
| Source-led Maps/local diagnosis | `skill://teknik-golem` | Investigation and diagnosis grounded in local evidence. |
| Grid measurement, reviews and radius data | `skill://seo-maps` | Geo-grid/review/radius data when requested. Preserve query, exact location, device/surface, timestamp/timezone, planned/completed points and every failed capture. |

## Historical backlinks, reclamation and editorial prospecting

| Capability | Exact route | Distinction |
|---|---|---|
| Historical Common Crawl footprint | `skill://common-crawl-backlink-recon` | Domain/host graph leads, WAT page-link extraction, WARC context when needed, release provenance, original/normalized URLs, exact-page verification and eligibility/reuse risk. Historical or blocked items are not current links or reusable surfaces. |
| Lost/broken-link reclamation | `skill://broken-lost-link-reclamation` | Evidence packet and correction proposal. Does not send outreach. |
| Unlinked-mention reclamation | `skill://unlinked-mention-reclamation` | Mention evidence and correction proposal. Does not send outreach. |
| Editorial prospecting | `skill://editorial-link-prospecting` | Genuine audience/editorial fit and risk disqualification, not vendor scores alone. |

Adjacent boundaries:

- `skill://seo-backlinks`: source-specific referring domains, anchors and gaps, with source dates and coverage limits. Not a complete-web count.
- `skill://backlink-audit-outreach`: inventory reconciliation, page-level risk evidence, dispositions, draft disavow candidate and prioritized **UNSENT** outreach queue. Preserve its six native output fields; missing evidence stays unresolved/partial. Uploading or sending requires a separate action.

## Existing images versus generation planning

| Capability | Exact route | Distinction |
|---|---|---|
| Existing-image audit | `skill://seo-images` | Findings about existing images. |
| Image generation brief/plan | `skill://seo-image-gen` | A generation plan or brief. **Not a generated image.** |

## Checks and limits

- **PASS:** Read the on-disk entrypoint and its relative routing reference; every requested distinction is mapped above.
- **PASS:** Read-only scope maintained. No network, credential reads, installs, writes, helpers or provider calls. No verification files or `examples/README` read.
- **NOT CHECKED:** Specialist bodies, dependency resolution, native loader registration and runtime capabilities. The routing reference sufficed for this request; none were exercised.

**Next decision:** Select the route matching the next concrete deliverable; routing alone authorizes no execution.
