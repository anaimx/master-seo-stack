> This decision concerns the initial findings only. Implementation is paused. See the [ticket checklist](README.md) for the current scope.

READY_FOR_AMENDMENT

# Independent pre-edit findings review — #48 SEO strategy

**Overall verdict — ACCEPTED_WITH_MODIFICATION**

The proposed amendment preserves the principal strategy capabilities and addresses substantive usability defects. Incorporate the corrections below into the source-comparison record and amendment scope. This verdict covers findings and design only. Final acceptance remains outstanding.

## 1. Independent evidence verification

Verified HEAD `0117e3378d3ccb5a8dbcbcf41ac1bc7c973b5b99`. Both skill files match the original `9c482123` baseline and the audit’s canonical-LF SHA-256 values.

| File | Confirmed SHA-256 |
|---|---|
| `SKILL.md:1–33` | `f0c0e1a21c340a4888bf51e14377f4d6f548c95a932012d76af2339d2e1ea861` |
| `references/publisher-strategy.md:1–12` | `8df2601699d6c1755fdd3ac7daad723ecf7125b8d90d77f7f9b35da627440e66` |

Verified `fd49df7:ana-seo/references/sources.md` against `fd49df7c7e0da3e08e3e234b07728d285b918869`. The reported digest matches. Confirmed the eight accessible local skill-body hashes against their corresponding inventory entries.

Inspected the cached P04 planning and FLOW bodies, P23 coordinator, relevant local methods, selected asset and supporting-reference sections, repository handoffs, notices and official documentation. The three cached upstream body hashes match the audit.

Additional relevant feature-map rows include **111, 168, 175, 178, 179, 194 and 282**. Record their applicable interfaces without importing adjacent skills as runtime dependencies.

## 2. Numbered findings

| Finding | Verdict | Independent assessment |
|---|---|---|
| 1. Novice intake | ACCEPTED_WITH_MODIFICATION | `S:8–21` places extensive evidence requirements before the four useful starting facts. Introduce realistic requests and explicit launch, growth and restructuring choices. Missing URL alone cannot establish a new site. Ask only when site status or identity affects the decision. |
| 2. Acquisition and integrity | ACCEPTED_WITH_MODIFICATION | `S:15–21` provides an export pointer but insufficient acquisition and resume mechanics. Capture property, dates, timezone, search type, filters, dimensions, limits and provenance. Preserve separate page/query datasets without assuming two downloads are necessary or that rows can be joined by position. |
| 3. Competitive evidence | ACCEPTED_WITH_MODIFICATION | `S:25` lacks reproducible selection and comparison rules. Restore measured cohort selection conditionally. Without captures, supply a proposed comparator list with explicit uncertainty. Do not require competitive research before every bounded planning task. |
| 4. Hierarchy and migration | ACCEPTED_WITH_MODIFICATION | `S:26` preserves ownership principles but omits inventory reconciliation, conflict handling and verification. Restore category ownership, evidence-supported children, reachability and migration decisions. Neither SKU count nor reported keyword volume alone establishes a justified page. |
| 5. Vertical execution | ACCEPTED_WITH_MODIFICATION | `S:27–28` compresses six distinct branches. Restore page families, evidence requirements, conversion paths, capacity and relevant technical prerequisites. P04 planning `49–54` also includes hosting and AI-search readiness. Address these conditionally without implying universal requirements or guaranteed eligibility. |
| 6. Publisher application | ACCEPTED_WITH_MODIFICATION | `P:3–12` already contains substantial completion and missing-data rules. Strengthen the trigger at `S:27`, distinguish minimum from optional inputs, explain Favorites and demonstrate one lifecycle decision. Preserve all existing editorial safeguards. |
| 7. Delivery and completion | ACCEPTED | `S:29–33` contains strong initiative fields but insufficient demonstration and item-level reconciliation. The proposed worked example, lifecycle states and exhaustive completion checks address genuine execution risks. |

`S` denotes `skills/seo-strategy/SKILL.md`. `P` denotes its publisher reference.

## 3. Capability reconciliation

Row numbers follow the submitted reconciliation table in order.

| Rows | Verdict | Required preservation or correction |
|---|---|---|
| 1, 3 | ACCEPTED | Preserve offer, exclusions, market, audience, stage, outcome, readiness baseline and owner-agreed targets. Keep timelines provisional. |
| 2 | ACCEPTED_WITH_MODIFICATION | Preserve all six prerequisite states, specific recovery actions, safe return materials and validated reuse. Distinguish measured zero, unknown, `NOT CHECKED`, `PASS` and `FAIL`. |
| 4 | ACCEPTED_WITH_MODIFICATION | Keep observed demand, estimates and hypotheses separate. Retain differentiated supply, commercial contribution and reopening conditions. CPC × volume is an optional proxy. Rounded zero volume cannot establish absent demand. |
| 5 | ACCEPTED_WITH_MODIFICATION | Retain reproducible language-specific cohorts, independent discovery, platform disclosures, omitted-leader correction, price conditions, evidence grading, watchlist and observational limits. Apply the counting correction below. |
| 6 | ACCEPTED_WITH_MODIFICATION | Keep basic hierarchy and ownership decisions available inline for every site. Trigger specialist detail for restructuring, complex inventories or disputed ownership. Preserve exact matching before conceptual overlap review. |
| 7 | ACCEPTED_WITH_MODIFICATION | Preserve explicit registry authority, separate content/slug languages, market-specific field decisions, derived-value labels, stable record identity, atomic changes, readback and downstream propagation. Compare independent evidence carefully. Overlapping samples cannot corroborate themselves. |
| 8 | ACCEPTED_WITH_MODIFICATION | Retain record quality, conditional content and metadata, collisions, canonical and sitemap eligibility, contrasting samples, staged release and rollback. Exclude arbitrary thresholds, spinning and doorway production. |
| 9 | ACCEPTED_WITH_MODIFICATION | Preserve all six P04 planning stages and business types, resource constraints, risk mitigation, competitor insights and measurable phase objectives. Explicitly explain generic fallback and missing specialist evidence. |
| 10 | ACCEPTED | Preserve editorial lifecycle, substantive date changes, genuine expertise, source rights, corrections, archive usefulness and commissioning capacity. |
| 11 | ACCEPTED_WITH_MODIFICATION | Preserve subscriber, delivery, returning-reader and realized-revenue distinctions, cohort windows, refresh queue and bounded experiment. Favorites remains an optional separately assessed proposal. |
| 12 | ACCEPTED_WITH_MODIFICATION | Retain transparent offers, voluntary capture, destination, per-piece attribution and qualification through realized outcomes. Include measurement coverage and deduplication. Exclude deceptive engagement and unsupported benchmarks. |
| 13, 14 | ACCEPTED | Preserve context-sensitive research, off-site, optimization, local and conversion decisions. Exclude prompt copying, synchronization, mandatory cache writes and provider infrastructure. |
| 15 | ACCEPTED_WITH_MODIFICATION | Accept `EVIDENCE_GAP` for inaccessible originals. Preserve independently supported delivery mechanics inline, including count reconciliation and readback. No source-parity claim. |
| 16, 17 | ACCEPTED_WITH_MODIFICATION | Preserve dependency ordering, counterevidence, effort ranges, alternatives, transparent scoring, rollback and matched final windows. Include rejected/superseded decision history, measurable acceptance artifacts and explicit reconsideration triggers. |

## 4. Technical corrections and exact evidence

- **Cohort counting.** `A/market-cohort-selection/scripts/cohort_aggregate.py:97–106` increments per organic result. Multiple URLs can inflate both metrics. Count each actor once per comparable query for breadth and separately for top-ten presence. Exclude failed captures from measured denominators. `skills/business-context/references/cohort-selection.md:16–35` independently corroborates this correction.
- **Search Console.** Google’s [direct export guidance](https://support.google.com/webmasters/answer/12919797?hl=en) confirms truncation and unavailable values exported as zeros. [Dimension guidance](https://support.google.com/webmasters/answer/17011259) confirms omitted queries and aggregation differences. Preserve original indicators where obtainable and qualify ambiguous zeros.
- **Architecture.** `A/site-architecture/SKILL.md:52–80,266–272` and `A/content-registry-governance/SKILL.md:34–108` support the proposed restoration. Reject blanket redirects and page-one canonicalization. Follow [pagination guidance](https://developers.google.com/search/docs/specialty/ecommerce/pagination-and-incremental-page-loading) and [migration guidance](https://developers.google.com/search/docs/crawling-indexing/site-move-with-url-changes).
- **Favorites.** [Official guidance](https://developers.google.com/search/docs/appearance/favorites) confirms reader selection and domain/subdomain eligibility boundaries. Verify applicable availability, privacy, consent and measured readback separately. No script installation under planning authority.

## 5. Acceptance design and limits

**ACCEPTED_WITH_MODIFICATION.** Retain all six proposed scenario classes. Add a genuinely underspecified URL-only request, duplicate-domain cohort results, shallow captures, absent supply despite demand, overlapping locale samples, publisher missing monetization and capacity, and a deployment with incompatible comparison windows. Exercise every new reference both triggered and absent.

The fictional booking example should distinguish an authorized test receipt from a proposed verification step. Define qualified bookings, denominator, measurement owner, baseline and reopening condition.

Require original English wording under `THIRD_PARTY_NOTICES.md:9–23`. Preserve separate FLOW attribution and exclude copied prompts, assets and private infrastructure.

Windows denied both local delivery-source bodies. The escalated read returned an approval-request failure. Five pinned planning assets also remained unavailable through public retrieval. These are explicit provenance gaps. Mutable documentation was inspected on 2026-12-12 UTC. P04 [main](https://raw.githubusercontent.com/AgriciDaniel/claude-seo/main/skills/seo-plan/SKILL.md) and cached [HEAD](https://raw.githubusercontent.com/AgriciDaniel/claude-seo/HEAD/skills/seo-plan/SKILL.md) views differed in version.

The structured-data pilot amendment appears in base history at `02b6282`. Its formal dependency closure was not independently established. Integration ownership of the legacy manifest remains unchanged.

**Review boundary:** Static independent findings review only. No mutations, tests, acceptance runs, live SEO operations or publication approval.
