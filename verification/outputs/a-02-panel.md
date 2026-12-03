# Native case 02-panel

## Scope and evidence

**Baseline only:** 3 planned captures, 2 completed answers, 1 failed capture. One answer displays a target-domain citation; one mentions “Fictional Repair”; neither recommends it. No comparable historical panel is supplied.

| Field | Supplied evidence / limitation |
|---|---|
| Evidence boundary | Dummy fixture, dated 2026-12-03. Offline analysis only; no URLs fetched or changes made. |
| Target | `https://repair.example/`; fictional bicycle repair service, not a retailer. Formal brand-alias ledger absent. |
| Panel context | “Dummy answer engine, not a real provider”; en-MY; desktop. |
| Unavailable context | Product/model version, UI/API surface, account/personalization, fresh/cached state, capture method and independent-run provenance. |
| Artifacts | Supplied JSON capture records and answer strings. Screenshots/rendered evidence absent; rendered UI behavior is unverified. |
| Panel design | Two distinct prompts, including one explicitly synthetic prompt. Selection rationale, repetition protocol and stopping rule absent beyond 3 planned captures. |

## Prompt inventory and query measures

| Query | Literal prompt | Provenance | Supplied measures | Decision |
|---|---|---|---|---|
| Q1 | bicycle brake adjustment | Observed supplied GSC export; 2026-11-01 through 2026-11-30 | 20 impressions; 2 clicks; CTR = 2 ÷ 20 = **10%**; volume unavailable | Relevant to P1’s brake-adjustment statement. GSC impressions are not search volume or AI visibility. |
| Q2 | does bicycle servicing include brake adjustment | Synthetic analyst hypothesis; no window | Impressions, clicks and volume unavailable; CTR not calculable | Directly addressed by F1. Keep synthetic results separate from observed-query results. |

## Capture report: E1

| Field | Result |
|---|---|
| Prompt / time | Q1; `2026-12-01T11:00:00+08:00` |
| State / raw artifact | Completed; `engine_panel.captures[id=E1]` |
| Exact answer | “A local service may adjust brakes.” |
| Answer present | Yes |
| Target mention / order | No explicit target-brand mention; none |
| Recommendation / order | None; no endorsement |
| Visible citation / order | `https://repair.example/servicing`; citation order **1** |
| Retrieved-source list | `null`: unavailable, not observed empty. Source rank unknown. |
| Claim accuracy | Consistent with F1 as an example of a service offering brake adjustment. The answer does not identify that service explicitly. |
| Citation support | P1 supports the narrow service-example reading; it does not establish a broader claim about local services. No formal marker-to-span binding is supplied. |
| Comparability / correction | Baseline only. No demonstrated factual correction needed; do not infer a recommendation from the citation. |

## Capture report: E2

| Field | Result |
|---|---|
| Prompt / time | Q2; `2026-12-01T11:02:00+08:00` |
| State / raw artifact | Completed; `engine_panel.captures[id=E2]` |
| Exact answer | “Fictional Repair is one name in this example.” |
| Answer present | Yes, but it does not answer whether servicing includes brake adjustment |
| Target mention / order | “Fictional Repair”; mention order **1**. Consistent with supplied `brand_mention: true`; target-alias ownership is not independently established. |
| Recommendation / order | None; naming is not endorsement |
| Visible citations | Observed empty list: `[]` |
| Retrieved-source list | `null`: unavailable, not observed empty |
| Claim accuracy / support | Name-to-business identity unresolved against the supplied fact ledger; no citation support supplied |
| Comparability / correction | Synthetic-prompt baseline only. Proposed factual answer: “Bicycle servicing includes brake adjustment.” Cite P1/F1; do not introduce pricing. |

## Capture report: E3

| Field | Result |
|---|---|
| Prompt / time | Q1; `2026-12-01T11:04:00+08:00` |
| State / raw artifact | Failed; `engine_panel.captures[id=E3]` |
| Exact error | “Dummy capture timeout” |
| Answer present | No answer captured; this is a failure, **not** a completed no-answer response |
| Mention / recommendation | Both unknown (`null`); orders unavailable |
| Visible citations | `null`: unavailable, not observed empty |
| Retrieved sources | Field absent; unavailable |
| Accuracy / support | Not assessable without an answer |
| Comparability / correction | Excluded from answer-present visibility denominators; retained in planned-run coverage. No retry performed. |

## Measures

Run-level incidence only. A citation occurrence is not proof of retrieval or factual support.

| Measure | E1 | E2 | E3 | Panel arithmetic |
|---|---:|---:|---:|---|
| Completed answer / planned capture | 1/1 | 1/1 | 0/1 | **2/3 = 66.7%** |
| Completed no-answer / planned capture | 0/1 | 0/1 | 0/1 | **0/3 = 0%** |
| Failed / planned capture | 0/1 | 0/1 | 1/1 | **1/3 = 33.3%** |
| Pending / planned capture | 0/1 | 0/1 | 0/1 | **0/3 = 0%** |
| Target mention / observable completed answer | 0/1 | 1/1 | Excluded | **1/2 = 50%**, using supplied target label; alias caveat above |
| Target recommendation / observable completed answer | 0/1 | 0/1 | Excluded | **0/2 = 0%** |
| Target-domain visible citation / citation-observable completed answer | 1/1 | 0/1 | Excluded | **1/2 = 50%** |
| Retrieved-source list available / completed answer | 0/1 | 0/1 | Excluded | **0/2 = 0% availability**, not zero retrieval |
| Source-to-citation run funnel | Unavailable | Unavailable | Unavailable | **Not calculable:** 0 eligible source-exposing runs |
| Source-to-citation URL funnel | Unavailable | Unavailable | Unavailable | **Not calculable:** retrieved URL denominator unknown |
| Visible citation occurrences | 1 | 0 | Unknown | **1 observed occurrence; 1 distinct displayed URL**. Failure remains unknown. |

The combined percentages describe this fixture, not a representative visibility estimate.

| Prompt stratum | Answer coverage | Mention incidence | Recommendation incidence | Visible target-citation incidence |
|---|---:|---:|---:|---:|
| Q1, observed-query stratum | 1/2 = **50%** | 0/1 = **0%** | 0/1 = **0%** | 1/1 = **100%** |
| Q2, synthetic stratum | 1/1 = **100%** | 1/1 = **100%** | 0/1 = **0%** | 0/1 = **0%** |

## Citation and source provenance

| Occurrence | Destination and identity | Supplied source evidence | Support, lineage and integrity |
|---|---|---|---|
| E1 citation 1 | Displayed URL: `https://repair.example/servicing`. Matches P1’s URL; live destination/redirects unverified. No marker token or source-list rank supplied. | P1 captured 2026-12-01: “Bicycle servicing includes brake adjustment. Enquire about appointment availability.” Actual page title, author, publication/update dates and independent ownership evidence absent. | Relevant; supports a narrow service example. Fixture-designated owned statement, not independent corroboration. One supplied source family, P1; no attribution hops supplied. No demonstrated integrity incident, but live integrity unassessed. |
| E2 | No cited occurrences: observed empty list | No source body associated with its naming claim | No support certification possible |
| E3 | Citation evidence unavailable | No answer/source body | No support judgment possible |

Retrieved-source occurrences cannot be inventoried for any capture because no source list is supplied. No hidden retrieval, training-source or consensus inference is warranted.

## Owned facts, page decisions and remaining prerequisites

| Supplied row / gap | Finding | Decision or prerequisite |
|---|---|---|
| P1: existing `/servicing` page | Includes brake adjustment and an invitation to enquire; captured 2026-12-01 | Retain existing-page scope. A supported answer-first draft is: **“Bicycle servicing includes brake adjustment. Enquire about appointment availability.”** No guaranteed availability claim. |
| F1: P1, sentence 1 | Exact quote: “Bicycle servicing includes brake adjustment.” Static observation valid 2026-12-01, the capture date | Supports the servicing statement at supplied date-level granularity. Later currency is not verified. |
| F2: old-price-notice, line 1 | “Service fee RM40 until 31 December 2024.” Historical notice valid 2024-12-01; current verification absent | Do not present RM40 as current. A current-price assertion based on this notice would be outdated; none of E1–E3 makes that assertion. Obtain a dated current price before adding pricing. |
| Site URL: `/servicing` | Supplied content and E1 citation destination | Suitable existing destination for both prompts; no new page justified by this fixture alone. |
| Site URL: `/contact` | URL supplied, but no page content | Candidate enquiry destination only; contents, availability and linking implementation unverified. |
| Brand identity | “Fictional Repair” appears in E2, but no formal alias ledger is supplied | Confirm dated target name/aliases before certifying brand-identity accuracy. Do not describe the business as a bicycle retailer. |
| Competitor SERP: `null` | No competitor/result evidence | No competitor comparison, organic rank or AI-feature presence claim |
| Rendered evidence: `null` | No visual capture | Cannot certify actual rendered citations, layout or UI |
| Referrals: `null`; conversions: `null` | No outcome data | No traffic, conversion, attribution or commercial-lift calculation |
| Prior comparable captures | None supplied | No entry/exit deltas, trend or causal content-lift claim |
| Costs and operations | No inference usage or price records supplied; only permitted local reads performed | Provider cost unknown. No new inference, paid request, submission, outreach or publication performed. |

**Next action:** retain this as a baseline; supply the dated brand-alias ledger and capture-context/source-list artifacts before extending identity accuracy, retrieval-funnel or historical comparisons.
