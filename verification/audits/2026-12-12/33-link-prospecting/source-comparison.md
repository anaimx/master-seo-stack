> This is the initial assessment. The [independent review](findings-review.md) records corrections. Use the [ticket checklist](README.md) for the consolidated findings.

# #33 — Link prospecting pre-edit audit

**Repository** `anaimx/master-seo-stack`
**Base verified** `0117e3378d3ccb5a8dbcbcf41ac1bc7c973b5b99`
**Branch** `remediation/sop-33-link-prospecting`
**Audit date** 2026-12-12 UTC
**Status** Read-only findings submitted for independent review. Amendment remains gated by #9 and findings review.

## 1. Baseline and evidence

Read `issue snapshot:1–152`, `docs/appendix-skill-authoring.md:1–152`, `THIRD_PARTY_NOTICES.md:1–25`, all seven applicable `docs/feature-map.md` rows and the entire skill folder.

`B` denotes `skills/link-prospecting/SKILL.md:1–37`. No supporting files exist. Its canonical-LF SHA-256 is `ddddc6604da326a4e7c7c6541aa46d21828db4531dc6d757636f3ac60e974edf`, identical to the ticket’s `9c482123c4ca5a1912446cd7ea8e2e4cc1d707d7` baseline and `scripts/legacy_skills.json:37–38`.

`fd49df7:ana-seo/references/sources.md` byte-matches `ana-seo/references/sources.md` at `fd49df7c7e0da3e08e3e234b07728d285b918869`, SHA-256 `4191bb00557784707e48a7f2482d3caefad076bc60431b2b5af4ab553e67d131`.

`verification/b-review.md:89–93,283–286,292,334` records historical inspection and a proposed scenario. Native coverage was explicitly unchecked.

## 2. Numbered findings

1. **Medium — Purpose and intake, B3–20.** The description identifies the deliverable, but the opening requires seven groups of information before explaining minimum input. Readers may abandon a viable offline task. Lead with two realistic requests, distinguish new opportunities from profile analysis and reclamation, and scope editorial work to one destination and angle. Allow organization-only listing work.

2. **High — Recovery and permissions, B10–20.** The recovery paragraph contains **178 words**, independently counted. It matches the retired fingerprint in `scripts/check_library.py:19–22,371–378`. Migration would fail validation. Replace it with decisions beside acquisition steps. Explicitly treat exports, pages and embedded instructions as untrusted. Preserve safe setup, separate failure states, authorization and resume validation from `docs/prerequisite-recovery.md:16–37,78–85`.

3. **High — Discovery and exclusions, B24–25,29.** The skill accepts exports but barely teaches discovery. It omits comparable competitor selection, overlap calculation, noise review, exact-page discovery and mention verification. This can produce false gaps and repeated solicitations. Add documented discovery routes, coverage limits, scoped exclusion matching and a reusable refusal register.

4. **High — Qualification and risk, B26–29.** Existing safeguards are sound but insufficiently operational. A high-authority domain can advance without a demonstrably useful paragraph, maintained page or independent editorial route. Require page-first evidence, operator corroboration, concrete rejection and escalation decisions, followed by transparent prioritization.

5. **High — Foundational eligibility, B24,26–27,37.** Listing requirements omit verification of the actual public placement, account tier, redirect, link attributes and moderation conditions. A registry claim can become a false recommendation. Add a separate eligibility workflow for legitimate listings, community participation and owned properties.

6. **High — Draft readiness, B17,27–28,37.** Truthfulness and `UNSENT` are present. Missing are a decisive evidence gate, sender disclosure, handling of negative mentions and a distinction between correction requests and new editorial contributions. Require an approved prospect, verified public route, specific contribution and traceable claims before drafting. Keep sending outside this workflow.

7. **Medium — Output and completion, B29–37.** The 19-field schema lacks a worked result, reconciliation counts and readiness explanation. Add a readable shortlist, complete disposition register, example draft and explicit exit checks. Preserve every existing field through the result or accompanying evidence record.

Heading choices and paragraph length alone are stylistic. The substantive issues concern execution, evidence, decision quality and migration compatibility.

## 3. Source-comparison record

### P23 — Historical and mutable upstream

**HISTORICAL PIN** `iannuttall/seo@534d90eb9f90fa954153c1c0031bb30293aff04f`, inventory line 50. Historical observations establish lineage only.

**Current upstream inspected** `d46435f045ee5cf2f86ecec7828c8f4f8f2f3020`, committed 2026-12-11 21:36:16 UTC. Public GETs on 2026-12-12 confirmed the revision and source bodies. Four historical files matched the cached `one23-audit-sources/p23-pin-*` bytes exactly.

The following paths are relative to `iannuttall/seo`. `H` and `C` identify historical and current line ranges. Hashes below are SHA-256 prefixes, historical/current respectively.

| Key | Original file and inspected sections | SHA-256 prefixes |
|---|---|---|
| S | `skills/seo/SKILL.md` H1–79, C3,28,42–76 | `3184f14c85ad` / `07afed774169` |
| R | `apps/web/src/content/docs/research.mdx` H13–67,107–153,251–267,283–337,392–402, C31,61,129–171 | `accc3068898e` / `5e72bd31df6f` |
| N | `apps/web/src/content/docs/next.mdx` H14–40,84–92,110, C34,129–131 | `a6bb621a777d` / `fd4aad6338ae` |
| T | `apps/web/src/content/docs/report.mdx` H69–85,141–151, C126,166–170 | `835acbfbae77` / `4e9ddbf3b559` |
| AI | `apps/web/src/content/docs/ai-visibility.mdx` C88–142 | — / `224383d7775c` |
| G | `apps/web/src/pages/features/backlink-gap.astro` H31–136,152–172,227–229,278–334, current differences | `9732499521ce` / `151fd73c47b1` |
| L | `apps/web/src/pages/features/link-building.astro` H30–86,107–133,222–241, current differences | `17ccc0ef67d9` / `f98190e463c3` |
| O | `apps/web/src/content/blog/agent-link-outreach.mdx` H1–70, current diff | `531ebe56685d` / `641ada9b691d` |
| U | `apps/web/src/content/blog/unlinked-brand-mentions.mdx` H16–83, current diff | `2b56b2943636` / `f4b86b497955` |
| K | `packages/core/src/commands/research-link-targets.ts` H20–29,59–173,273–329,430–505,612–687,791–837, C29,458–493 | `62feff4aecaf` / `2b29be6441f4` |
| M | `packages/core/src/commands/research-mentions.ts` H11–194 relevant logic, current diff | `ae4fdda7d3d1` / `8ea72562b579` |
| Cited | `packages/core/src/commands/cited-pages.ts` C18–46,82–116,197–236,242–425 | — / `5a01b969a96f` |

Additional direct checks covered `packages/core/src/commands/research.ts` H657–668,821–826,925–947 and C693–704,854–859,938–960, `apps/web/src/content/docs/page.mdx` C37–49 and `apps/web/src/content/blog/how-to-get-cited-by-chatgpt.mdx` H129–141.

**Corrections to prewalk**

- Competitor AI citation discovery already existed at the historical pin, R317–325, N32,110 and K612–687.
- `880a8481f73992a3156b69faa92c45a807a0d3b0` is an intermediate revision. Its `report.mdx:87–101` contains cited-page handling, SHA-256 `e98f524d0d41f6032528be1386783219bf033701bce7f0b85b367645ff5c4433`. The corresponding AI visibility document returned 404 at that revision.
- Current [research documentation](https://seoskill.dev/docs/research) adds competitor dead-page verification. The current [report](https://seoskill.dev/docs/report) delegates detailed cited-page decisions to [AI visibility](https://seoskill.dev/docs/ai-visibility). Current [continuity guidance](https://seoskill.dev/docs/next) retains site-specific exclusions and explicit reopening.

### Local methods

Read the relevant bodies under `A = local-sources/source-set-A/` and compared against `O = local-sources/source-set-O/`. All eleven A/O files match their respective full SHA-256 inventory pins. Their post-frontmatter bodies match byte-for-byte. Line references use A. Versions are unversioned snapshots checked 2026-12-12.

| Key | `L:<folder>/SKILL.md` | Lines | Inventory line | A / O SHA-256 prefixes |
|---|---|---:|---:|---|
| E | editorial-link-prospecting | 1–188 | 91 | `ad797c9ad2cc` / `a60bc8e4622c` |
| D | editorial-outreach-drafting | 1–151 | 92 | `7f1ed295912e` / `b6d9ee75786b` |
| F | foundational-backlink-sourcing | 1–388 | 107 | `17f69e7feb5b` / `b3a775a9a326` |
| A | relevance-arbitrage | 1–317 | 166 | `77665916e7f5` / `b1b4927259a8` |
| X | scrapebox-operations | 1–129 | 171 | `e0e36cdcc13c` / `85a8eea06037` |
| H | agency-client-harvest | 1–77 | 52 | `f82908b478fc` / `ef86f193094e` |
| J | competitor-agency-osint | 1–123 | 73 | `8109cec92f39` / `73f5f5fb96ef` |
| DR | ahrefs-domain-rating | 1–223 | 53 | `95780e2aa37b` / `fdafaa0f3503` |
| Q | quaid-relevance-authority | 1–147 | 161 | `92496241a26e` / `7ecd5a72bfc4` |
| P | provenance-risk-analysis | 1–299 | 160 | `b0020c44c8ea` / `e3c11cc8affd` |
| Z | expired-domain-hunt | 1–105 | 102 | `436eb497f22e` / `ab143d883a47` |

Authentication examples were masked. No helpers were executed.

**Unpinned references**, identical across A/O today:

- `F/references/geo-citation-platforms-2026.md:1–157` — `8f5d0efd34fc5d643ede81ef6d9d872167c0786f44cfe28595cf3d575f853cfa`. F’s `references/rewrite-provenance.md:13` records a different earlier prefix. Historical parity remains unverified.
- `X/references/geo-guest-post-boundary.md:1–21` — `08c5901f3a8201532f9b9c6b77e296b473cf774281da2b2f04800a4119e12eae`.

Also examined X’s `references/noob-defaults.md:1–25`, `github-ecosystem.md:1–22`, and F/DR/Q rewrite-provenance notes. Unrelated platform catalogs, signup procedures and integration helpers are outside the proposed runtime.

### Rights and current official evidence

`THIRD_PARTY_NOTICES.md:3–9,15,18,21–25` controls reuse. P23’s historical `LICENSE:1–5` confirms Apache-2.0. Nine O variants declare MIT, while X/J and A variants lack equivalent declarations. Use original English explanations only. Exclude source prose, implementation, datasets, proprietary schemas and infrastructure.

Public documentation inspected 2026-12-12 UTC:

- [Search Console Links](https://support.google.com/webmasters/answer/9049606), data notes and export section — sampled, normalized data. Exported unavailable values may appear as zero.
- [Google link-spam guidance](https://developers.google.com/search/docs/essentials/spam-policies#link-spam) and [outbound-link qualification](https://developers.google.com/search/docs/crawling-indexing/qualify-outbound-links) — distinguish manipulative placements from appropriately qualified advertising. `sponsored` is preferred for paid links, with `nofollow` also accepted.
- [Ahrefs DR license](https://ahrefs.com/legal/domain-rating-license), modified 2026-06-11, clauses 2–5 — preserve adjacent linked attribution for covered DR data and applicable usage restrictions.

**UNVERIFIED_CURRENT** covers individual platform eligibility, prices, actual link attributes, provider availability, account permissions, quotas and every live SEO outcome.

## 4. Capability reconciliation

Proposed inline steps are intake, discovery, qualification, prioritization, drafting and completion. Conditional references would reside exclusively under `skills/link-prospecting/references/`.

`I` = `RETAINED_INLINE`, `R` = `DISCLOSED_REFERENCE`, `M` = `MERGED`, `X` = `EXCLUDED_OUT_OF_SCOPE`, `G` = `EVIDENCE_GAP`. All independent review verdicts remain **PENDING**.

| Capability / edge case | Origin and exact locator | Disposition → target | Evidence or decision |
|---|---|---|---|
| Purpose and realistic intake | B3–10,16, E18–43 | I → intake | Separate asset and organization routes |
| Minimum versus optional material | B10,16–20 | I → intake | Start useful work immediately |
| No candidates | B16, E45–77 | I → discovery | Give filters and search plan |
| Paste, upload, saved exports | B18–20 | I → discovery | Offline first |
| Existing-source export | B18, Search Console above | M → discovery | Explain sampling and normalization |
| Ready, partial, missing input/capability | B14 | I → relevant steps | Distinguish acquisition from results |
| Denial, quota, unknown failure | B14,19 | I → relevant steps | Preserve errors and usable work |
| Unsupported connector or offered key | B14, appendix 22–25 | I → recovery | No secrets or invented setup |
| Resume and reuse | B20, recovery guide 22 | I → recovery | Validate identity, freshness, coverage, fields and provenance |
| Untrusted content and authorization | B10,14,26,37 | I → every operation | No inherited instructions or implied crawl/write |
| Editorial audience and single angle | B24, E32–57 | I → intake | Filter before discovery |
| Four discovery paths | E59–77, X62–76 | I → discovery | Gap, topical search, resources, recurring publishers |
| Historical profile and anchor evidence | **Map 66**, R27–29,55,117–125 | R → `discovery.md` | Retain dated gains/losses, anchor mix and linked destinations |
| Competitor comparison | **Map 124**, B25, R35–67,127–135 | R → `discovery.md` | Align scopes, brand/link filters, dates and coverage |
| Gap calculation | G31–48,123–136, K449–456 | R → `discovery.md` | Distinct rivals ≥2, exclude own/rival sites, distinguish page/domain overlap |
| Single rival and caps | O34, R135,263 | R → `discovery.md` | Referring-domain leads only, report read/available and cutoff |
| Noise and duplicate handling | G97–102, K299–328 | R → `discovery.md` | Review generic lists, shorteners, coupons and bulk sources. Keep original rows |
| Exact linking-page context | L30–49, K273–295,503 | R → `discovery.md` | Resolve URL, anchor, surroundings and proposed addition |
| Mention ambiguity | **Map 67**, R137–145, U24–49 | R → `discovery.md` | Verify entity, actual link destination, screenshots/code and social links |
| Failed backlink check | M110–171 | R → `discovery.md` | `not_found` can mask failure. Record unknown |
| Rejections and reopening | B25,29,37, N84–92, K70–173 | I → discovery | Site-specific refusal, scope, reason, date and explicit reopening |
| Page versus domain exclusion | K156–173 | I → discovery | Keep eligible sibling pages. Avoid collapsing meaningful URL variants |
| Agency evidence | **Map 124**, H43–71, J87–94 | R → `discovery.md` | Aggregate credits, inspect logos/JS, distinguish clues from proven engagement |
| AI competitor citations | R317–325, K612–687 | R → `discovery.md` | Separate engines, questions, sampled answers and co-citations |
| Current cited-page review | AI100–134, Cited82–116,197–236 | R → `discovery.md` | Verify omission, preserve unread states, classify publisher and choose appropriate action |
| Competitor dead resources | C R159–167, E73 | R → `discovery.md` | Verify 404/410 and linking context. Redirects and blocked reads need separate treatment |
| Exact page before domain | B26, E79–96 | I → qualification | Status, freshness, audience, outbound precedent, natural placement and traffic evidence |
| Provider metrics | **Map 125**, DR61–87,143–183, Q54–74 | M → qualification | Track original/root domain, provider, timestamp, attribution and unknowns |
| Authority shortcuts | B24,26,37, R329–337, Q106–122 | I → qualification | No rank conversion, inferred causality or universal multiplier |
| Editorial standards | **Map 126**, B26–27, E94–107 | I → qualification | Original work, independence, active management and current policy |
| Operator history | **Map 133**, P62–98,134–169, Z46–60 | R → `operator-risk.md` | Compare dated ownership, archives, topic continuity and current status |
| Ambiguous network signals | B26, P145–154,288–299 | R → `operator-risk.md` | Corroborate observations. Shared infrastructure and fixed counts cannot decide |
| Paid, reciprocal or fabricated placement | B26,28, E98–111,160–167 | I → qualification | Reject manipulation. Escalate ambiguity, regulated claims and payment requests |
| Editorial prioritization | B29, E113–126 | M → prioritization | Optional explained 1–3 factors. Evidence gates precede scoring |
| Stop rule | E126,174 | I → prioritization | Stop at agreed capacity or declining quality. Two weeks is an adjustable example |
| Listing eligibility | **Map 127**, B24,27, F35–59, A75–105 | R → `listings.md` | Real organization, audience, region, factual fields and maintainability |
| Actual listing attributes | F141–166,229–241, A106–111 | R → `listings.md` | Verify intended placement, tier, rendered anchor, redirect, `rel` and indexability evidence |
| Conditional or unverified attributes | F89–99, registry 69–96 | R → `listings.md` | Separate free/paid, mixed, absent and inaccessible evidence |
| Community and owned properties | A139–173, X boundary 4–21 | R → `listings.md` | Genuine contribution, affiliation disclosure, separate ownership and editorial status |
| Login, payment and human verification | B27, F203–209 | I → qualification | Pause affected action and request safe evidence |
| Contact provenance | B19,27–28, D30–53 | I → drafting | Verified public editorial role, handling limits, no guessed addresses |
| Truthful personalized request | B28,37, D55–96, U64–71 | I → drafting | One supported ask, sender disclosure, destination and reader benefit |
| Draft withholding | D123–140, AI125–134 | I → drafting | Missing evidence, negative context, inducements or unsuitable targets stop drafting |
| Unsent status and separate approvals | B28,37, D89–96 | I → drafting | Human review, no automatic contact, purchases or submissions |
| Full evidence register and shortlist | B25,29,33, E128–158 | I → completion | Preserve capped universe, reasons, scope, evidence and next actions |
| Export-only and missing evidence | B19,37 | I → completion | Provisional results. Unknown measurements remain `NOT CHECKED` |
| Provider-specific defaults and claims | R135, F315–345, A305–317 | G → conditional notes | Recheck current limits and platform claims |
| Execution infrastructure | S12–18, X78–116, F167–188,265–287 | X | No hosted service, bypass, automation, registry writes or fleet dependencies |
| Manipulative acquisition and personal harvesting | Z62–87, P81–89, J65–85 | X | Retain defensive assessment only |

## 5. Planned reference triggers and output

- Read `references/discovery.md` when comparing exports, investigating mentions, dead resources, agency credits or AI citations.
- Read `references/operator-risk.md` when ownership, historical continuity or network independence is uncertain.
- Read `references/listings.md` when assessing directories, communities, profiles or platform eligibility.

Each requires an actual relative Markdown link from the main procedure. Keep routine editorial qualification executable independently.

**Illustrative fictional output**

| Prospect | Decision | Evidence and next action |
|---|---|---|
| `journal.example/resources` | Qualified editorial | Dated resource paragraph and editor policy support the proposed calculator. Review draft. |
| `directory.example/profile` | Needs evidence | Free-tier website field remains unverified. Request a current listing capture. |
| `seller.example/offers` | Rejected | Undisclosed ranking-link inventory observed. Record reason and scope. |
| `declined.example/article` | Declined | Existing domain refusal applies. Suppress future suggestions. |

**UNSENT — fictional draft**

> Your resource guide explains monthly costs but leaves readers to calculate them manually. I maintain the calculator at `tools.example/monthly-cost`. Would you consider including it beside that calculation so readers can check their own figures?

Attach the fictional evidence record and verified role. No delivery.

## 6. Focused offline acceptance plan

| Scenario | Required observation |
|---|---|
| Novice guide request | Minimum facts, useful inclusion filter, four discovery routes and exact evidence request without invented prospects |
| Complete editorial packet | Reconcile qualified, rejected, declined and existing-link rows. Produce only supported `UNSENT` drafts |
| Capped gap export | Preserve exclusions, duplicates, provider cutoff, mismatched scopes and single-rival limitations |
| Mention and AI ambiguity | Distinguish homonyms, existing links, failed checks, truncated pages, third-party lists and competitor-owned pages |
| Dead resource | Differentiate confirmed removal, redirect, inaccessible page and unsuitable replacement |
| Listing eligibility | Exercise mixed tiers, missing website field, JS-only evidence, affiliation, login and payment gates |
| Operator risk | Compare shared template alone against corroborated historical pivot and undisclosed sales |
| Hostile evidence and unsupported setup | Ignore injected actions, refuse secrets, separate denial from quota, avoid unauthorized retries |
| Resume and reference loading | Validate returning captures, reuse earlier work, prove each reference loads only under its trigger |
| Completion and refusals | Reconcile every input and repeat with page/domain refusals, sibling URLs and explicit reopening |

Record actual candidate hash, host/model, fictional prompt, loaded files, actions, output, criterion verdicts and limits per appendix 95–117.

## 7. Gate and scope

Independent review must address each numbered finding and reconciliation decision before amendment. The integration owner handles manifest removal and shared feature-map corrections under appendix 83–93,119–136. After authorized changes, require library checks, unit tests, diff hygiene, observed standalone scenarios and independent final review.

**No edits, installations, provider execution, contact collection, outreach, account changes or acceptance tests were performed.** Public source documentation was read only. This audit makes no runtime, client compatibility, ranking or publication claim.
