# Native case 02-brief

## Improve-existing content brief

### Page contract

| Field | Decision |
|---|---|
| Status | **Evidence-limited business brief.** Core content is draftable from supplied snapshots; pricing and expanded service claims are blocked. Not SERP-backed. |
| Owner | P1: `https://repair.example/servicing`. Improve this URL; do not propose a competing page. |
| Business role | Fictional bicycle repair service, not a bicycle retailer. Support service enquiries, not bicycle purchases. |
| Reader task | Establish whether servicing includes brake adjustment, then enquire about appointment availability. |
| Audience | People investigating bicycle servicing or brake adjustment. Problem-/solution-aware interpretation is derived, not supplied audience research. |
| Language and market | English. `en-MY` describes the dummy engine panel only; business location and service area remain unconfirmed. |
| Preserve | Both existing statements: servicing includes brake adjustment; visitors may enquire about appointment availability. |
| Change | Make the inclusion answer easy to locate through a question-led heading; separate the appointment enquiry action. No factual expansion without evidence. |
| Scope | Offline brief only. No fetching, drafting a full page, implementation, publication or submission. All evidence is fictional fixture material. |

### Fact and destination dispositions

| Row | Supplied evidence | Disposition and boundary |
|---|---|---|
| P1 | Captured 2026-12-01: “Bicycle servicing includes brake adjustment. Enquire about appointment availability.” | Preserve the useful scope statement and enquiry intent. Snapshot evidence, not current live verification. |
| F1 | P1, sentence 1; supplied static observation, valid 2026-12-01: “Bicycle servicing includes brake adjustment.” | **Use**, attributed to the supplied page snapshot. Does not establish brake replacement, parts, repair methods, bicycle compatibility or outcomes. |
| F2 | `old-price-notice`, line 1; supplied historical notice, valid 2024-12-01: “Service fee RM40 until 31 December 2024.” Current verification absent. | **Exclude from current offer and metadata.** Expired price; do not present RM40 as current, a starting price or an estimate. No need to add historical pricing to this page. |
| Servicing URL | Supplied site inventory includes `https://repair.example/servicing`. | Existing owner and E1 citation destination. Inventory is not evidence of live status or rendered content. |
| Contact URL | Supplied site inventory includes `https://repair.example/contact`. | Proposed internal enquiry destination. Contact methods, functionality and booking capability are unverified. Do not promise instant or confirmed booking. |

### Query and question dispositions

| ID | Literal query and provenance | Arithmetic / limitations | Brief decision |
|---|---|---|---|
| Q1 | “bicycle brake adjustment”; observed supplied GSC export, 2026-11-01 through 2026-11-30 | 20 impressions, 2 clicks; CTR = `2 ÷ 20 × 100 = 10%`. Search volume absent. No query-to-page dimension supplied. | Address naturally within P1’s supported servicing scope. Do not claim P1 received these impressions or clicks, infer standalone adjustment availability, or treat impressions as search volume. |
| Q2 | “does bicycle servicing include brake adjustment”; synthetic analyst hypothesis | Window, impressions, clicks and volume absent. E2’s execution does not turn the question into observed audience demand. | Use as a clear heading because F1 directly answers it. Label its research origin hypothetical, not GSC-, PAA- or customer-observed. |

### Supplied answer-panel evidence

All captures belong to **“Dummy answer engine, not a real provider”**, locale `en-MY`, desktop. They do not establish visibility in any real engine.

| Row | Capture and supplied outcome | Disposition |
|---|---|---|
| E1 | Q1; 2026-12-01 11:00 +08:00; completed. “A local service may adjust brakes.” Visible citation: P1. Brand mention: false. Recommendation: false. Retrieved sources: absent. | Record a visible citation, not a brand mention or recommendation. Answer text is generic; do not derive locality or a new service claim from it. Underlying retrieval and citation support cannot be verified. |
| E2 | Q2; 2026-12-01 11:02 +08:00; completed. “Fictional Repair is one name in this example.” No visible citations. Brand mention: true. Recommendation: false. Retrieved sources: absent. | Record the supplied mention state separately from citation and recommendation. Do not adopt “Fictional Repair” as the approved business name. |
| E3 | Q1; 2026-12-01 11:04 +08:00; failed: “Dummy capture timeout.” Citation, mention and recommendation states: null. | Failed measurement, not a negative result. Exclude from completed-answer outcome denominators. |

| Measure | Calculation | Interpretation |
|---|---|---|
| Completion coverage | `2 ÷ 3 = 66.7%` | Two completed captures out of three planned. |
| Failure share | `1 ÷ 3 = 33.3%` | One failed capture; its answer outcomes remain unknown. |
| Query completion | Q1: `1/2` attempts; Q2: `1/1`. Unique query coverage: `2/2`. | Both supplied queries have a completed capture; Q1 also has a failure. No repeated comparable evidence sufficient for a consensus claim. |
| Visible citation rate | `1 ÷ 2 = 50%` of completed captures | One observed positive among three planned captures, not a measured 33.3% full-panel citation rate. |
| Brand-mention rate | `1 ÷ 2 = 50%` of completed captures | Different capture from the citation-positive capture. |
| Recommendation rate | `0 ÷ 2 = 0%` of completed captures | No recommendations observed in completed captures; failed capture unknown. |
| Outcome attribution | Referrals and conversions absent | No traffic, lead, revenue or content-impact conclusion. |

### Source-bound section contracts

| Order / proposed heading | Reader task and supported answer | Sources / required presentation | Uncertainty and CTA | Acceptance / verdict |
|---|---|---|---|---|
| 1. H1: **Bicycle servicing** | Identify the page as a servicing enquiry page. | P1; supplied business description. Short introduction, no retailer positioning. | Do not imply location, prices, turnaround, specialisms or broader inclusions. | **Draftable.** Preserve service focus without inventing scope. |
| 2. H2: **Does bicycle servicing include brake adjustment?** | Answer directly: bicycle servicing includes brake adjustment. | F1, P1 sentence 1; Q2 is a hypothetical heading source. A short answer is sufficient; no comparison table or media required. | No inference about parts, replacement, guarantees, standalone availability or compatibility. Optional onward prompt to appointment enquiries. | **Draftable.** Answer first; retain F1’s meaning and qualifiers. |
| 3. H2: **Appointment enquiries** | Explain the available next action: enquire about appointment availability. | P1 sentence 2. Proposed link to the supplied `/contact` destination. | CTA: **Enquire about appointment availability**. Contact-page operation and route approval remain unverified. No availability, response-time or booking promises. | **Copy draftable; functional handoff conditional.** Preserve enquiry wording; validate destination before implementation. |
| Not scheduled: current pricing, detailed inclusions, repair process or outcomes | These could support decisions only if verified facts become available. | F2 cannot substantiate current pricing; other supporting evidence absent. | Do not add empty FAQ answers, invented procedures or price estimates. | **Blocked and omitted.** Business owner must supply current approved evidence before expansion. |

### Metadata, value and build handoff

| Element | Specification |
|---|---|
| Proposed title | **Bicycle servicing with brake adjustment** |
| Proposed H1 | **Bicycle servicing** |
| Proposed description | **Bicycle servicing includes brake adjustment. Enquire about appointment availability.** |
| Information value | P1 already contains the inclusion answer. The supported improvement is clearer question-to-answer organisation and an explicit enquiry route, not new expertise, proof or a novel factual claim. |
| Persuasion structure | Direct scope answer → appointment enquiry. Appropriate to the supplied query and sparse evidence; no uplift claim. |
| Internal links | Proposed `/contact` enquiry link only. Retain P1 as the servicing owner; no invented destinations or additional page recommendation. |
| Proof and media | No supplied images, rights, firsthand case evidence, testimonials or video. None required for these narrow sections. Do not fabricate them. |
| Provenance and review | Retain F1/P1 capture provenance in the editorial record. Business/service owner to confirm current inclusion and contact route. Approved author, reviewer identity and brand name are missing; do not invent credentials. |
| Disclosures | Keep the dummy/offline status explicit in the handoff. Exclude expired pricing rather than presenting it with a misleading current-offer disclaimer. No unsupported guarantees or legal copy. |
| Responsive acceptance | At 320, 375 and 768 px, plus desktop: preserve heading order, readable answer text and accessible enquiry link; no horizontal overflow. These are future implementation checks, not observed results. |

### Readiness and missing prerequisites

| Evidence or approval | Effect on this brief |
|---|---|
| Competitor SERP: null; no supplied competitor headings or PAA | No competitor gap, ranking-intent certainty, PAA demand, word-count target or SERP-derived structure. Not required to draft the narrow supported revision. |
| Retrieved sources: null for completed engine captures | No source-integrity verification, citation-support conclusion or engine-derived factual expansion. |
| Rendered evidence: null | No assertion about present layout, accessibility, mobile behaviour or actual CTA visibility. |
| Referrals and conversions: null | No attribution, conversion baseline or uplift forecast. |
| Current service confirmation, location, audience market and detailed inclusions | Business/service owner must supply these before corresponding claims are added. Core snapshot-bound copy remains draftable. |
| Current price and offer conditions | Business owner must supply approved price, effective dates and applicable conditions. F2 is insufficient. Pricing section stays omitted. |
| Contact content, channel, destination approval and functionality | Site/contact owner must verify before implementation. Enquiry wording must not become a booking guarantee. |
| Brand constraints and editorial approval | Approved name, voice and reviewer remain unresolved. Use neutral service wording meanwhile. |
| Final acceptance | Every factual statement maps to supplied evidence; Q2 remains hypothetical; F2 is excluded; failed captures remain unknown; no visibility or commercial uplift promised. Brief approval does not authorize implementation or publication. |
