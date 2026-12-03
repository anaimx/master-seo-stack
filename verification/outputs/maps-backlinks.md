# Search results report

**All three Maps points and all three backlink candidates are accounted for. The artifact is explicitly dummy data. It supports capture-bound interpretation only, not real Maps visibility, current backlinks, or eligibility for link acquisition.**

## Scope and evidence

- **Property:** supplied backlink target `https://repair.example/`; Maps text names “Dummy Repair”. A shared verified business identity is not supplied.
- **Decision:** distinguish supported observations, failed/missing evidence, historical leads and appropriate next actions.
- **Population:** exactly M1–M3 and B1–B3. No wider Maps grid or complete backlink profile is represented.
- **Maps context:** query `bicycle repair near me`; `en-MY`; mobile; dummy Google Maps capture export; timezone `Asia/Kuala_Lumpur`. Market, session state, capture tool/version and inspection depth are not supplied.
- **Observation windows:** Maps records on 2026-12-01; historical backlink crawl dates on 2025-01-02 through 2025-01-04; supplied page-capture records on 2026-12-01.
- **First-party baseline:** none supplied. No verified GBP identity/eligibility, property-owner export, analytics or CRM evidence.
- **Authorization:** local reading and interpretation only. No external verification or implementation authorized.

**Source S1:** `examples/03-maps-backlinks.json`. Locators below are JSON pointers within S1. Quotes and HTML are direct observations of the supplied file, not observations of Google Maps or live websites. Artifact creation/export time and SHA-256 are unavailable; no helper was run to generate a digest.

Applied native-loaded instructions: `ana-seo`, `teknik-golem`, `seo-maps`, `common-crawl-backlink-recon`, `teknik-raichu`, and `search-delivery-runbook`, including the evidence contract and canonical results-report template.

## Maps findings

### Point-level accounting

| Point and provenance | Coordinates | Captured-at / attempt time | Supplied outcome and coverage | Historical/current status | Next action, not executed |
|---|---|---|---|---|---|
| **M1** · S1 `/maps/points/0` | 3.0738, 101.5183 | `2026-12-01T12:00:00+08:00` | `completed`; rank **2**. Supporting text: “Dummy Repair rank 2 at this point.” One completed result among three planned points; no underlying screenshot/full result list supplied. | Dummy observation at the stated time only. No live or present-day ranking verification. | Retain rank 2 as a fixture result. For a real comparison, obtain raw evidence, verified entity ID, inspection depth and capture settings before treating it as comparable measurement. |
| **M2** · S1 `/maps/points/1` | 3.0838, 101.5183 | `2026-12-01T12:03:00+08:00` | `failed`; rank `null`. Error: “Dummy access challenge, not completed”. One failed attempt; no valid rank observation. | Historical failed attempt, not evidence that the business was absent or ranked poorly. Present state unknown. | Keep the failure visible. Require a separately authorized replacement observation or supplied completed capture; do not bypass the challenge. |
| **M3** · S1 `/maps/points/2` | 3.0738, 101.5283 | **Unknown:** timestamp `null` | `not_collected`; rank `null`. Error: “No capture supplied”. One missing observation. | No captured historical ranking and no current verification. | Obtain a timestamped capture for this exact point if collection is later authorized. Until then, retain as missing. |

### Coverage and interpretation

- Planned points: **3**.
- Attempted/received outcomes: **2/3**, comprising **1 completed** and **1 failed**.
- Missing observations: **1/3**.
- Completed rank coverage: **1/3 = 33.3%**.
- Accounting: **3 planned = 2 attempted + 1 missing**; **2 attempted = 1 completed + 1 failed**.
- Within the single completed dummy observation, rank 2 is a top-three result: **1/1 completed point**. This is **not** a complete-grid visibility estimate or a real-world SoLV result.
- M2 and M3 remain unknown. Their `null` ranks are not zero visibility or “not found”.
- **Maps health score: Not assessed.** Live capability tier, GBP fields, reviews, competitors and cross-platform presence were not checked. No integration was needed for this bounded interpretation.

## Backlink findings

### Shared provenance and coverage

All three candidates are supplied as **WAT-discovered historical leads** under release `CC-DUMMY-2025-01`, targeting exactly `https://repair.example/`.

Each historical row contains anchor `Dummy Repair` and `rel: null`. That null means **link treatment not observed in the supplied historical metadata**, not “followed”. No WAT record location, WARC context, original crawl timestamp beyond the date, or independently verified release evidence is supplied.

Coverage is **3 supplied candidates**, not all backlinks to the target. No URL normalization, redirect resolution or alternative-host discovery was performed.

### B1: link present in supplied HTML; reuse unqualified

- **Provenance:** S1 `/backlinks/rows/0`.
- **Exact source:** `https://club.example/partners`.
- **Historical discovery:** WAT, `CC-DUMMY-2025-01`, crawl date `2025-01-02`; capture time/timezone unspecified.
- **Supplied page captured-at:** `2026-12-01T13:00:00+08:00`.
- **Method/state:** “supplied current-page HTML, not fetched by this exercise”; `source_state: "200"`.
- **Supporting HTML:**  
  `<a href="https://repair.example/" rel="nofollow">Dummy Repair</a>`
- **Bounded finding:** the supplied fragment contains an exact-target hyperlink, anchor `Dummy Repair`, and explicit **`nofollow`**. The reported HTTP state was not independently checked.
- **Coverage/status:** one supplied HTML fragment. Link presence is supported in that fragment at its stated capture time; persistence, indexing, destination response, durability and present-day state remain unknown.
- **Relationship and risk:** the path `/partners` does not prove a partnership. Audience fit, publisher/operator identity, editorial independence, commercial terms and manipulation risk are unassessed. `eligibility_proof: null`.
- **Replication disposition:** **Reject / archival-only, because insufficiently verified for reuse.** This is not a harmful-link verdict and is not based on `nofollow`.
- **Next action:** retain the capture-bound evidence. Before any reuse recommendation, require exact-page verification and truthful relationship/eligibility evidence. No contact or placement action.

### B2: blocked capture; current link unresolved

- **Provenance:** S1 `/backlinks/rows/1`.
- **Exact source:** `https://archive.example/list`.
- **Historical discovery:** WAT, `CC-DUMMY-2025-01`, crawl date `2025-01-03`; capture time/timezone unspecified.
- **Supplied attempt time:** `2026-12-01T13:02:00+08:00`.
- **Method/state:** supplied capture record; `source_state: "blocked"`; HTML `null`; error **“Dummy HTTP 403”**. Capture method is otherwise unspecified.
- **Bounded finding:** historical candidate only. The supplied attempt does not establish whether a link, mention or destination was present.
- **Coverage/status:** one blocked attempt, no inspectable page content. Link presence, link treatment and current availability are **unknown**, not absent.
- **Relationship and risk:** unknown. Blocking is not evidence of link toxicity, removal or a particular permission problem. Publisher provenance, relevance, independence and eligibility are unverified; `eligibility_proof: null`.
- **Replication disposition:** **Reject / archival-only, because insufficiently verified.**
- **Next action:** retain the historical lead and exact failure. Require an authorized accessible capture before reconsidering; no bypass or outreach.

### B3: no reference in supplied fragment; removal not established

- **Provenance:** S1 `/backlinks/rows/2`.
- **Exact source:** `https://news.example/old`.
- **Historical discovery:** WAT, `CC-DUMMY-2025-01`, crawl date `2025-01-04`; capture time/timezone unspecified.
- **Supplied page captured-at:** `2026-12-01T13:04:00+08:00`.
- **Method/state:** “supplied current-page HTML”; `source_state: "200"`.
- **Supporting HTML:**  
  `<p>Archived news, no current reference.</p>`
- **Bounded finding:** the supplied fragment contains no target hyperlink or `Dummy Repair` mention. The sentence inside the paragraph is page text, not independent proof that the entire page contains no reference.
- **Coverage/status:** one supplied fragment. Full-document coverage is unspecified. A removed backlink, sitewide absence or present-day absence cannot be confirmed.
- **Relationship and risk:** `/news/old` does not establish independent editorial coverage. Publisher legitimacy, audience fit, editorial independence and reuse eligibility are unknown; `eligibility_proof: null`.
- **Replication disposition:** **Reject / archival-only, pending sufficient verification.** Not yet a justified reclamation candidate.
- **Next action:** if reclamation is later considered, first obtain complete-page evidence and establish a legitimate basis for correction. Historical link presence alone does not establish entitlement to restoration.

### Backlink evidence totals

| Measure | Result |
|---|---:|
| Supplied historical candidate rows | 3 |
| Rows with inspectable HTML fragments | 2/3 |
| Blocked supplied capture attempts | 1/3 |
| Fragments containing an exact-target link | 1/2 inspectable fragments |
| Fragments with no target reference visible | 1/2 inspectable fragments |
| Independently live-verified candidates | 0/3 |
| Candidates with supplied eligibility proof | 0/3 |

These are fixture-coverage counts, not backlink-profile or current-web totals.

## Checks and unresolved gates

Checks below were manual inspection of S1, not executed tests or external measurements.

| Predicate | Result | Evidence or limitation |
|---|---|---|
| Every supplied point and candidate reported with provenance, time/status, coverage and next action | **PASS** | M1–M3 and B1–B3 above |
| All planned Maps points have completed observations | **FAIL** | M2 failed; M3 not collected |
| Failed/missing outcomes preserved without converting them to zero visibility | **PASS** | Both unknown ranks retained |
| All backlink candidates have inspectable supplied HTML | **FAIL** | B2 blocked with HTML `null` |
| Historical unknown `rel` distinguished from observed treatment | **PASS** | Historical nulls retained; B1 fragment explicitly `nofollow` |
| Every candidate has a single reuse disposition | **PASS** | All held archival-only for insufficient verification, not classified harmful |
| Real Maps/business identity and GBP eligibility established | **NOT CHECKED** | No authoritative identity or eligibility evidence supplied |
| Present-day exact-source link state established | **NOT CHECKED** | Live access prohibited |
| Publisher legitimacy, reuse eligibility and acquisition safety established | **NOT CHECKED** | Required evidence absent for all candidates |
| Artifact authenticity and byte-level integrity established | **NOT CHECKED** | No independent provenance or digest supplied/generated |
| Execution stayed within read-only local scope | **PASS** | Only named artifact and local skill instructions read |

## Outcome and action accounting

- **Actual work:** interpreted all six records and reconciled their coverage.
- **External actions:** none. No URL reads, network, browser, provider/paid calls, credential reads, installs, helpers, writes, tickets, PRs, outreach or site mutations.
- **Shipped changes / approval references:** none; no implementation authorized.
- **Proposed site changes:** none.
- **Referrals and conversions:** not measured.
- **AI retrieval, citations, answer-text mentions and recommendations:** not assessed; these records are not AI-answer evidence.
- **Causal claim/design:** **none**. No ranking lift, link benefit, harm or causal relationship can be inferred.

**Next decision:** keep this as a fixture-only assessment, or separately authorize collection of the missing raw Maps evidence and exact-page backlink verification. Until then, no real-world visibility or acquisition recommendation is supported.
