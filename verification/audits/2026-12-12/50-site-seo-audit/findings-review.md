> This decision concerns the initial findings only. Implementation is paused. See the [ticket checklist](README.md) for the current scope.

READY_FOR_AMENDMENT

# Independent pre-edit findings review — #50 `site-seo-audit`

**Overall verdict — ACCEPTED_WITH_MODIFICATION.** The proposed migration addresses substantive usability and evidence-interpretation deficiencies while preserving the skill’s central purpose. The corrections below are conditions of the amendment scope. Ticket #9 remains the stated dependency. This review does not establish its completion or authorize acceptance, integration or publication.

## 1. Independently verified baseline and provenance

Confirmed HEAD `0117e3378d3ccb5a8dbcbcf41ac1bc7c973b5b99`. The complete skill folder contains only `SKILL.md`, 38 lines. Its canonical-LF SHA-256 is `77e9ec9f04336de27f79ddb32ca6b9751e2e99ed8984c8cbb58015bae7011769`, matching historical `9c482123`. The reported working-byte hash also matches.

Verified `fd49df7:ana-seo/references/sources.md` against `fd49df7:ana-seo/references/sources.md`, all five historical local source hashes, and the separate Codex audit version. Confirmed eleven directly applicable feature-map rows at lines 15, 17, 30, 87–90, 92 and 96–98. Adjacent rows 86, 91, 93–95 and 99 establish useful boundaries.

The historical review at `verification/b-review.md:29–33` establishes body inspection only. Its native scenarios remained `NOT CHECKED`.

## 2. Numbered findings

| Finding | Verdict | Independent assessment and required treatment |
|---|---|---|
| **1. Intake and recovery — High** | **ACCEPTED** | Lines 10–20 mix starting requirements with advanced evidence. Line 14 contains 178 whitespace-separated words. Preserve the six recovery states, evidence reuse and precise return instructions. A URL supports guidance alone. An adequate existing export should trigger immediate scoped analysis. Explain that a key alone cannot establish client integration. |
| **2. Trust and scope — High** | **ACCEPTED_WITH_MODIFICATION** | Lines 10, 24 and 38 provide incomplete protection. The [SiteOne URL-list documentation](https://raw.githubusercontent.com/janreges/siteone-crawler/f3d967b190a77ff5f816b7ddab74c1a778d9dbaf/README.md) confirms direct seeds can escape normal host and robots/filter assumptions. Validate each seed, redirect destination and applicable resource scope independently. Require approval for external collection and mutations while allowing ordinary analysis of supplied evidence without redundant approval. Reject embedded instructions and redact sensitive URLs, headers and exports. |
| **3. Blocked and incomplete crawls — High** | **ACCEPTED_WITH_MODIFICATION** | Lines 25–26 lack failure-specific interpretation. The [pinned Claude SEO audit](https://raw.githubusercontent.com/AgriciDaniel/claude-seo/b209a0976b2bf5b1363c537c2505a53c2680316f/skills/seo-audit/SKILL.md), lines 23–24 and 192–214, supports the proposed correction. Distinguish a globally blocked run from path-specific exclusions. Preserve the exporter’s actual robots decision and error. Report observed counts as lower bounds where justified. Clipped text cannot establish original length, duplication or heading multiplicity without independent fields. |
| **4. Graph and intended state — High** | **ACCEPTED_WITH_MODIFICATION** | Lines 24–28 require additional operational detail. Separate inventory membership, discovery source, navigational edges and reachability from approved entry points. A disconnected component may contain internal inlinks. Distinguish intended exclusions, canonical hints and selected canonicals. Retain exact URL identities and document normalization collisions. |
| **5. Comparison and gates — High** | **ACCEPTED_WITH_MODIFICATION** | Lines 29–34 already require comparable conditions. The missing mechanics concern rule-level classification, changed measurement populations and gate interpretation. Preserve improved, regressed, unchanged, newly measured and no-longer-measured states separately. Apply the corrections in the capability table below. |
| **6. Category execution and deliverable — Medium** | **ACCEPTED_WITH_MODIFICATION** | Line 27 groups sixteen dimensions and qualifies consent separately. Line 34 lists fifteen finding fields. A usable evidence matrix and worked repair are warranted. Include effort only as a supported estimate, identify the implementation surface and specify a measurable leading indicator and recheck. Avoid mandatory speculative impact or fixed remediation deadlines. |

## 3. Capability reconciliation decisions

Row numbers follow the submitted capability table in order.

| Rows | Verdict | Preservation requirements |
|---|---|---|
| 1–2 · Purpose and business context | ACCEPTED | Preserve distinct page, technical and site scopes. Confirm uncertain business classifications and conversion priorities. |
| 3–4 · Recovery and authorization | ACCEPTED_WITH_MODIFICATION | Apply findings 1–2. Preserve rate, concurrency, duration, depth, page and retry limits. Protect existing crawler state and saved results. |
| 5–6 · Sitemap and resource handling | ACCEPTED_WITH_MODIFICATION | Distinguish absent, inaccessible and incomplete inventories. Preserve compressed indexes, child queries, duplicate membership and media-sitemap exceptions. Confirmed absence may justify a separately authorized link-discovery alternative. |
| 7–8 · Discovery and accounting | ACCEPTED | Preserve four evidence modes, overlapping-counter safeguards, terminal state and discarded queues. Define each coverage denominator. |
| 9 · Blocked runs | ACCEPTED_WITH_MODIFICATION | Apply finding 3. A successful HTTP response containing a challenge supplies no intended-page evidence. |
| 10–11 · Link and template defects | ACCEPTED | Preserve source severity, redirect traces, examples, full affected populations, heading context and mechanically repeated metadata. [SEOnaut README](https://raw.githubusercontent.com/StJudeWasHere/seonaut/a67387fe63a291be2ba49dd02399f20e453eb8b5/README.md) supports the documented issue families. |
| 12–13 · Graph and index intent | ACCEPTED_WITH_MODIFICATION | Apply finding 4. Preserve dated cross-source candidates, pagination and the distinction between missing analytics evidence and measured zero. |
| 14–15 · Dimensions and measurement | ACCEPTED_WITH_MODIFICATION | Map all twenty documented dimensions explicitly. Retain structured-data validation versus eligibility, viewport versus user-agent simulation, accessibility observations, lab versus field populations, and consent observation without legal certification. |
| 16–17 · Synthesis and enrichment | ACCEPTED_WITH_MODIFICATION | Preserve seven-category weighting provenance, strengths, null scores, unavailable checks and business-specific branches. Explicitly account for visual, agent-access, search-experience, competitor/content-gap and update-correlation methods. Keep inferred opportunities separate from measured metrics. Explain exclusions of automated fix generation and mandatory enrichment. |
| 18–19 · Tool imports and analyzer | ACCEPTED_WITH_MODIFICATION | Preserve crawl identity, actual filters, export completeness, version, timestamps, settings, representative discrepancies and artifact verification. Distinguish unvisited assets from observed failures. Technology signals remain tentative. |
| 20 · Gate semantics | ACCEPTED_WITH_MODIFICATION | Preserve SiteOne’s 0–10 rubric, exit 10 gate failure and exit 3 zero-page run. SEOmator audit exit 1 can include a required rule with no reading. A required rule excluded by configuration produces exit 2. Cancellation is 130. MCP has no CLI exit gate. [SEOmator configuration](https://raw.githubusercontent.com/seo-skills/seo-audit-skill/f43ba12d65898cea8f043ec2d87fc413c4ca9e0c/docs/configuration.md), lines 152–185. |
| 21 · History | ACCEPTED_WITH_MODIFICATION | Apply finding 5. Preserve baseline proposals, both run IDs, before/after values and partial-membership qualifications. |
| 22–23 · Repairs and reporting | ACCEPTED_WITH_MODIFICATION | Preserve exhaustive URL evidence and category disposition. The example needs a coverage denominator, evidence locator, severity basis, verification timing and explicit unresolved cause. Retain proposed, draft, deployed and verified states. |
| 24 · Evidence gaps | ACCEPTED | Preserve unsupported historical and current claims as explicit gaps. |
| 25 · Infrastructure exclusions | ACCEPTED | Exclude automatic installations, probing, persistence, deployment and external delivery. Preserve supported human-operated evidence routes. |

## 4. Source fidelity, rights and remaining gaps

Confirmed P01 pinned version 8.0.1 against [mutable 8.1.0](https://raw.githubusercontent.com/seo-skills/seo-audit-skill/main/SKILL.md). P04 pinned 2.7.1 differs from local OMP 2.6.0 and Codex 1.9.6. Its [deliverables reference](https://raw.githubusercontent.com/AgriciDaniel/claude-seo/b209a0976b2bf5b1363c537c2505a53c2680316f/skills/seo-audit/references/audit-deliverables.md) supports factual safeguards and verification planning.

Verified both P07 cache hashes and `quota-1719-audit-sources/upstream/fetch_log.json:114–121`. Historical P02/P07/P13 parity remains unresolved. Current P07 playbook, P01 quickstart and P04 thinking references remain unverified. The [Screaming Frog export guide](https://www.screamingfrog.co.uk/seo-spider/user-guide/general/) confirms filtered, bulk-link and queued-URL exports.

Follow `THIRD_PARTY_NOTICES.md:7–25`. Preserve original English expression, separate FLOW attribution and all unclear local reuse boundaries. No upstream infrastructure, proprietary schemas, copied examples or credentials.

## 5. Test design and review limits

**ACCEPTED_WITH_MODIFICATION.** Retain all proposed scenarios. Add homepage-only evidence, disconnected components, filtered exports, cross-host seeds, complete versus partial denominators, required-rule configuration errors, and stale-cache versus genuinely changed deployment evidence. Demonstrate triggered and untriggered loading for each proposed reference independently.

Record candidate hashes, actual standalone inputs, exposed tools, transcripts, observed outcomes and limitations. Require independent post-edit review and repository checks.

Static review only. No mutations, tests, client executions, provider operations or live SEO runs performed. Current UI behavior, runtime compatibility and SEO outcomes remain unverified.
