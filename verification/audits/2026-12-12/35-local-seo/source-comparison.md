> This is the initial assessment. The [independent review](findings-review.md) records corrections. Use the [ticket checklist](README.md) for the consolidated findings.

# #35 Local SEO — pre-edit source audit

**Status — Revision required. Independent findings review pending.** The baseline contains important safeguards, but a business owner cannot reliably follow it from an incomplete request through a verified improvement.

## 1. Source-comparison record

### Repository baseline

- Repository `anaimx/master-seo-stack`, inspected HEAD `0117e3378d3ccb5a8dbcbcf41ac1bc7c973b5b99`.
- Historical skill baseline `9c482123c4ca5a1912446cd7ea8e2e4cc1d707d7`.
- `skills/local-seo/SKILL.md:1–37` is the entire folder. Verified canonical-LF SHA-256 `3f96bede799c39286039299125e2d1e9215fc51eb32dd6226678f1160a893382`. No supporting references currently exist.
- Reviewed `issue snapshot:1–146`, supplied `docs/appendix-skill-authoring.md:1–152`, `docs/feature-map.md:22,68,136–141`, `THIRD_PARTY_NOTICES.md:1–25`, `scripts/legacy_skills.json:43–45`, and checker routing at `scripts/check_library.py:433–460`.
- Historical inventory `fd49df7:ana-seo/references/sources.md:31,50,67,137,139,145,196–197,221`, supplied from `fd49df7c7e0da3e08e3e234b07728d285b918869`.

### Historical pins and inspected upstream originals

**P04 — Historical pin** `AgriciDaniel/claude-seo@b209a0976b2bf5b1363c537c2505a53c2680316f`.

Read `skills/seo-local/SKILL.md:1–323`, version 2.7.1. Its current default-branch body matched the pinned Git blob `bbe7a41683835d5bc59aaaec8c2ef019db65b85b`.

Read the following pinned files under `skills/seo/references/` in full.

| File | Lines | Relevant evidence |
|---|---:|---|
| `local-seo-signals.md` | 1–177 | Research qualifications, reviews, citations, feature changes |
| `local-search-behavior.md` | 1–54 | Geographic variability, assistants, local pack distinctions |
| `local-schema-types.md` | 1–193 | Industry patterns, properties, directory selection |
| `local-schema-multilocation.md` | 1–42 | Branch identities and historical markup advice |
| `maps-gbp-checklist.md` | 1–162 | Profile fields, scoring and provider mapping |

Also inspected `skills/seo-maps/SKILL.md:70–104,125–167,181–206,267–284`, `skills/seo/references/maps-geo-grid.md:13–42,69–94` and `skills/seo-hreflang/SKILL.md:74–89`. Current parity of every individual supporting reference remains unverified.

**P23 — Historical pin** `iannuttall/seo@534d90eb9f90fa954153c1c0031bb30293aff04f`.

Read `skills/seo/SKILL.md:1–105` and relevant original `apps/web/src/content/docs/research.mdx:22–23,167–199,251–267,413–417` and `next.mdx:38–44,62–76,82–96,114–127`. The three cached `one23-audit-sources/p23-pin-*` bodies matched their upstream Git blobs.

Current default-branch files matched inspected revision `d46435f045ee5cf2f86ecec7828c8f4f8f2f3020`. Compared the skill changes and `research.mdx:24–25,207–231,406–410`, `next.mdx:169–181`. Profile comparison survives. Current instructions strengthen history retrieval and live readback, and research pricing presentation changed. The prewalk’s current revision is stale. Hosted [research](https://seoskill.dev/docs/research) and [next](https://seoskill.dev/docs/next) also confirm the local workflow. Hosted historical page versions remain unpinned.

### Local source bodies

Paths below use `O = local-sources/source-set-O/` and `A = local-sources/source-set-A/`. SHA-256 prefixes identify the corresponding full inventory hashes.

| Source under O unless marked | Inspected lines | SHA-256 prefix |
|---|---:|---|
| `seo-local/SKILL.md` v2.6.0 | 1–360 | `5a1bbb40efd80658` |
| `local-seo-optimizer/SKILL.md` | 1–184 | `862dc025dcf34f01` |
| `local-seo-optimizer/references/audit-checklist.md` | 1–70 | `a28e9420909fdb45` |
| `local-seo-optimizer/references/rewrite-provenance.md` | 1–40 | `545ffa1654d386e0` |
| `citation-automation/SKILL.md` | 1–172, selected configuration lines omitted | `21561cf360a18f8c` |
| `mass-directory-submission/SKILL.md` | 1–79 | `6e19457fd4e5223a` |
| `mass-directory-submission/references/directories.md` | 1–35 | `a157cf0101821c44` |
| `local-ai-authority-sprint/SKILL.md` | 1–122 | `75dad0f72fdb1543` |
| `local-ai-authority-sprint/references/sprint-pitch-rubric.md` | 1–20 | `d3c3deeadb9bac44` |
| `seo-maps/SKILL.md` | 122–184,207–224,289–306 | `026c7d7a62bf5098` |
| A `teknik-golem/SKILL.md` | 1–38 | `dd322e2cbfd349a4` |
| A `teknik-golem/references/local-evidence-and-maps-boundaries.md` | 1–102 | `09e01abbff108894` |

The five principal local bodies match historical inventory pins. Four available A/O pairs have matching substantive bodies. The five O `seo/references/` counterparts above match P04 after accounting for reference-path substitutions and additional local permission guidance in the GBP checklist.

Separately inspected headings and relevant differences in `local-sources/source-set-C/seo-local/SKILL.md:7–337`, v1.9.6, hash `9bbf61055936522c…`. Its older feature claims and shared-cache requirements should not override the pinned evidence.

**Rights.** Notices report P04’s MIT wrapper, separately licensed FLOW material and P23’s Apache-2.0 software. Local license declarations differ between aliases, and citation automation lacks a declaration. Preserve methods through original English instructions only. Exclude upstream prose, code, prompts, fixtures, commercial assets and personal infrastructure.

## 2. Numbered findings

1. **High — Intake and routing, lines 3–20, 24–29.** The initial inventory obscures the smaller starting requirement. An owner requesting a holiday-hours correction can receive unrelated citation and review work. Introduce realistic requests, identify the business and desired outcome, then select profile, website, citations or reviews. Offer guidance immediately when captures are missing.

2. **High — Evidence collection and recovery, lines 12–20, 37.** The 178-word recovery paragraph and generic profile link leave owners guessing what to provide. Request dated public captures, applicable owner-view fields, page text or HTML and authoritative corrections at the relevant step. Explain redaction, hostile-content handling, connector limitations, exact resume checks and reuse. Preserve separate denial, quota and missing-capability states.

3. **High — Eligibility, privacy and hours, lines 24–25.** Business models are named without actionable applicability rules. Confirm whether customers visit, whether staff receive them during stated hours and where services are delivered. Protect hidden addresses across website, markup and citations. Separate regular, exceptional, seasonal and appointment-only arrangements. Check legitimately distinct departments and practitioners before declaring duplicates. Google’s [representation guidelines](https://support.google.com/business/answer/3038177?hl=en) and [service-area guidance](https://support.google.com/business/answer/9157481?hl=en) support these distinctions.

4. **High — Profile evidence and peer comparison, lines 25, 29, 37.** The baseline correctly separates geographic observations at the end, but lacks an early decision and comparison method. Bind each profile to its entity, record access separately, compare appropriate peers and explain uncertainty. P04’s checklist conflates a provider claim indicator with an advertising badge. [Provider documentation](https://docs.dataforseo.com/v3/business_data/google/my_business_info/live/) and [Google’s advertiser screening guidance](https://support.google.com/localservices/answer/6226575?hl=en) describe different concepts. Neither establishes the requesting user’s edit authority.

5. **High — Website and markup mechanics, lines 24–25.** Generic checks can miss interchangeable location pages, unusable contact paths and incorrect schema. Restore crawlable location URLs, contextual navigation, visible facts, service relevance, local evidence and the city-substitution diagnostic. Treat similar copy as a risk requiring assessment against [doorway guidance](https://developers.google.com/search/docs/essentials/spam-policies). Avoid rigid uniqueness percentages. The pinned `branchOf` recommendation is superseded by `parentOrganization` in [Schema.org](https://schema.org/branchOf). Follow [Google’s LocalBusiness requirements](https://developers.google.com/search/docs/appearance/structured-data/local-business) without exposing private addresses or recommending self-serving ratings.

6. **High — Review integrity and confidentiality, line 28.** Buying and fabrication are prohibited, but selective solicitation, incentives and sensitive replies need explicit handling. [Google’s review policy](https://support.google.com/contributionpolicy/answer/7400114?hl=en) prohibits selective positive solicitation. The [FTC’s own guidance](https://www.ftc.gov/business-guidance/resources/consumer-reviews-testimonials-rule-questions-answers) distinguishes its specific rule from broader potential FTC Act violations. Avoid universal legal claims. Keep healthcare and legal replies free of relationship confirmations and confidential details, with jurisdiction-specific review where necessary. [HHS enforcement evidence](https://www.hhs.gov/hipaa/for-professionals/compliance-enforcement/agreements/manasa/index.html) supports the healthcare concern.

7. **Medium — Execution and completion, lines 26–37.** The state distinctions are valuable, but the 14-field output lacks an example and explicit reconciliation procedure. Require target-specific approval, before/after evidence, independent readback, unresolved blockers and item counts. Separate owner confirmation, submission, platform review, public visibility and verification.

## 3. Capability reconciliation

All dispositions below are proposed. **Independent verdict remains pending for every row.** `B` denotes baseline lines, `M` feature-map lines. Local source abbreviations correspond to the inventory above.

| Capability and exact origin | Disposition | Intended SOP location and rationale |
|---|---|---|
| Purpose and Maps boundary — B3,29, M22, P04:4–7 | RETAINED_INLINE | Step 1. Route spatial ranking to `maps-visibility`, retain owner improvements here. |
| Business facts, objectives, target, conversion and allowed scope — B10,16, P23 next:38–44 | MERGED | Step 1. Collect incrementally. A capture unlocks an evidence-based audit. |
| Evidence gaps, six readiness states, secure setup, denial, quotas, retries — B14–20,37 | RETAINED_INLINE | Steps 1–2. Offline collection first, preserve valid work and validate resumed data. |
| Entity identity, Place ID, source/date, conflicting records — B24,37, optimizer:57–74,153–162 | RETAINED_INLINE | Step 2. Keep ID types distinct and retain conflicting originals. |
| Storefront, service area, hybrid, multiple eligible locations — M136, P04:35–55, B24 | RETAINED_INLINE | Step 2. Apply address/map checks selectively and prevent fictitious locations. |
| Profile name, categories, hours, URLs, description, services, photos, claim/edit evidence — B25, optimizer checklist:5–36 | RETAINED_INLINE | Step 3. Compare visible and authorized fields separately, including exceptions and relevant attributes. |
| Posts, messaging, customer questions, feature availability — P04 signals:132–152 | EVIDENCE_GAP | Step 3. Confirm availability per profile. [Messaging varies by region](https://support.google.com/business/answer/15013580?hl=en). The [Q&A API was discontinued](https://developers.google.com/my-business/content/sunset-dates). |
| Matched peer categories, reviews/photos medians, hours and site gaps — M68,140, P23 research:189–199 | MERGED | Step 3. Restore comparable cohort, sample size and missingness. Keep peer differences descriptive. |
| Grid parameters, comparable history, missing points and cost — M22,68,139, Golem:19–25 | EXCLUDED_OUT_OF_SCOPE | Step 1 handoff. Preserve supplied observations separately. No grid execution or vendor defaults. |
| Contact, mobile booking, directions, titles, headings, service pages, navigation, local links — B25, P04:120–146,202–220 | RETAINED_INLINE | Step 4. Check actual customer journeys and distinguish supplied HTML from measured rendering. |
| Multi-location quality, schema, vertical requirements — M136, P04 schema types:8–193, multilocation:1–42 | DISCLOSED_REFERENCE | Step 4 triggers `references/location-and-industry.md` for multiple locations, specialist sectors or markup. Cover food, health, legal, trades, property and automotive. |
| Directory discovery, originals, normalization, duplicates, stale/wrong entities, capped results — B26, M137, automation:23–42 | RETAINED_INLINE | Step 5. Match entity before normalization, preserve sources and reconcile every submitted record. |
| Eligible local, industry, social, aggregator and regional platforms — directories:3–35, checklist:38–55, P04:158–167 | MERGED | Step 5. Vet activity, suitability, rights and current terms. Check [regional Search differences](https://developers.google.com/search/docs/appearance/overview-regional-differences) when relevant. |
| Controlled updates, verification and maintenance — B27,33,37, automation:35–58, optimizer:110–116 | RETAINED_INLINE | Steps 5 and 7. Preserve `prepared`, `approved`, `submitted`, `verification_pending`, `claimed`, `verified_live`. Require separate merge/removal authority. |
| Reviews, dates, themes, responses, platform differences and anomaly flags — B28, M141, Maps:157–181,207–221 | MERGED | Step 6. Preserve distribution and velocity when evidenced. No arbitrary fraud thresholds or universal retention claims. |
| Genuine questions, operational repair and handoff — M138, sprint:55–64,82–92,110–112, P23 next:62–66 | MERGED | Steps 6–7. Trace questions to customer/search evidence and agree on recheck dates. |
| Ranking rubrics, thresholds, anti-detection, bulk signup, forced indexing, commercial pitches — P04:19–31, automation:44–99, sprint:42–53,66–85,94–109 | EXCLUDED_OUT_OF_SCOPE | All steps. Preserve useful prioritization without importing unsupported mechanisms, infrastructure or guarantees. |
| Owner queue, evidence fields, outstanding decisions and acceptance — B29–37, optimizer:139–162 | RETAINED_INLINE | Step 7. Preserve all fields behind readable findings, with owner, dependency, priority and exact verification. |

**Map correction.** M138 should additionally credit P23 `next.mdx:62–66` for sourced question selection. Its AI-tracking destination has moved to `skills/ai-visibility-tracking/SKILL.md:28–29,96`. M141 remains primarily a Maps responsibility. Preserve the handoff without creating a cross-folder runtime dependency.

## 4. Proposed output and acceptance

Example fictional owner-facing finding:

> **High priority — Saturday closing time.** The owner confirmed 14:00 on 10 December. The dated public profile shows 17:00 and the website shows 14:00. Prepare a profile correction for this branch only. Owner approval is outstanding. Confirm the public listing displays 14:00 after platform review. Geographic ranking remains NOT CHECKED.

Finish by reconciling every requested location, field, page and listing against completed, unresolved, denied or failed checks. Preserve verified zero separately from unknown values.

### Required offline scenarios after amendment

1. **Novice:** Dental clinic cannot find itself on Maps. Guide minimal collection without invented ranking or account facts.
2. **Sufficient:** Confirmed facts, dated profile capture and HTML reveal conflicting hours, phone and interchangeable branch pages. Produce evidence-linked corrections immediately.
3. **Partial/failure:** Website only, denied profile access, capped export, stale conflicting records, wrong entity, hostile review text and exhausted quota. Preserve supported findings and exact recovery instructions.
4. **Conditional loading:** Pair generic single-location and specialist multi-location requests. Demonstrate actual loading and application of the proposed reference only when triggered. Include hidden-address and appointment-only cases.
5. **Resume:** Return corrected, dated evidence after a blocked check. Reject mismatched identities, reuse valid work and maintain approval boundaries.
6. **Unsupported integration:** Offered API key without a connector. Decline secret collection and provide a supported upload route.

Record revision, host/model, fictional inputs, exposed tools, files loaded, observed actions, outputs, criterion verdicts and limitations for each run.

## 5. Gates and limits

The current checker already supports practical SOP migration. The integration owner must remove the legacy manifest entry during integration. The prewalk’s proposed checker prerequisite is obsolete.

Retain the #9 dependency and independent findings-review gate. After authorized amendment, run the library checker, regression suite and diff hygiene checks, followed by independent acceptance.

This was a read-only source audit. Public documentation was inspected on **2026-12-12 UTC**. No files changed, live SEO operations, provider measurements, installation, publication or acceptance tests occurred. Current platform coverage, account permissions, service terms and actual client behavior remain unverified until relevant authorized checks.
