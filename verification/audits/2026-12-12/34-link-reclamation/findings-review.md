> This decision concerns the initial findings only. Implementation is paused. See the [ticket checklist](README.md) for the current scope.

READY_FOR_AMENDMENT

# Independent findings review — #34 Link reclamation

**Overall verdict — ACCEPTED_WITH_MODIFICATION**

The proposed four-branch SOP addresses substantive usability and diagnostic gaps. The amendment scope is sound with the corrections below. This verdict clears the independent findings-review gate only. Dependency #9 remains a separate amendment prerequisite.

## 1. Independently verified evidence

- Confirmed working revision `0117e3378d3ccb5a8dbcbcf41ac1bc7c973b5b99`. The complete skill contains only `SKILL.md`, 37 lines, identical to historical baseline `9c482123c4ca5a1912446cd7ea8e2e4cc1d707d7`. Canonical LF SHA-256 is `9102df59ecf0f160b9a8b1aca44013d0c89b887dbadd8a4f456204330258f8e1`.
- Verified `fd49df7:ana-seo/references/sources.md` against `fd49df7c7e0da3e08e3e234b07728d285b918869`. Independently matched all six primary local hashes at inventory lines 63, 158 and 225. Each directory contains only `SKILL.md`. The O and A bodies match after removing O’s MIT declaration.
- Read the complete O bodies of `broken-lost-link-reclamation` (B), `placement-verification` (P) and `unlinked-mention-reclamation` (U), plus `provenance-risk-analysis:13–20,172–184,248–267`.
- Confirmed applicable `docs/feature-map.md:67,128–129`, with adjacent scope boundaries at 51, 66, 126 and 130. `verification/b-review.md:95–99,335` establishes historical inspection and outstanding native scenarios only.

**Historical P23 pin** — `iannuttall/seo@534d90eb9f90fa954153c1c0031bb30293aff04f`. Inspected the pin-labelled `one23-audit-sources` research, next and skill sections cited in the audit, their later counterparts and `wave1113-upstream` evidence. Research hashes match the audit. Direct GitHub retrieval failed. Attribution of cached research to the precise pin remains indirect, and the claimed `880a848…` comparison remains unverified.

Current [research](https://seoskill.dev/docs/research) and [decision continuity](https://seoskill.dev/docs/next) documentation inspected on 2026-12-12 UTC supports mention disambiguation, scoped exclusions and explicit reopening. Competitor dead-page acquisition remains outside this ticket.

## 2. Numbered findings

| Finding | Verdict | Independent assessment and required correction |
|---|---|---|
| **1. Intake** | ACCEPTED | S3–20 imposes classification and exact source requirements prematurely. Accept destination-only reports, named mentions and loss reports for clearly limited triage. Preserve the evidence necessary for subsequent conclusions. |
| **2. Recovery** | ACCEPTED_WITH_MODIFICATION | Independently counted 178 words at S14. S16–20 already contains useful recovery material. Retain its six prerequisite states while replacing generic wording with acquisition steps, sanitized return material, resume validation and reuse. Preserve sampled coverage, original link URL and export missingness. |
| **3. Diagnosis** | ACCEPTED_WITH_MODIFICATION | S24–27 lacks B28–109’s practical classification and remedy structure. Distinguish both URL chains, provider deletion, crawl failure, changed content and intentional retirement. Never infer accidental deletion from backlink popularity, editorial intent from a diff alone, or ranking loss from `noindex`. Include soft-error pages returning 200. |
| **4. Mention qualification** | ACCEPTED_WITH_MODIFICATION | U67–101,123–164 supports the proposed editorial, representation, sentiment and reader-benefit gates. Explicitly reconcile U73’s indexing check. Record indexing evidence separately, with unknown status visible. Require confirmed indexing when the requested acceptance criterion depends on it. Reject established no-link policies and critical or non-editorial opportunities. Avoid asserting negative ranking effects. |
| **5. Placement verification** | ACCEPTED_WITH_MODIFICATION | P21–49,62–204 contains meaningful missing checks and several overconfident rules. Preserve observed, inferred, unverified and blocked evidence classes. A blocked check prevents certification and leaves the underlying measurement `NOT CHECKED`. Separate delivery, technical observations, qualification, indexing and durability. |
| **6. Declines** | ACCEPTED | S10,24,27–28,33 identifies exclusions without explaining continuity. Preserve represented-site identity, exact exclusion scope, reason, date, counts and explicit reopening. Unknown prior decisions require confirmation before drafting where relevant. Return proposed register updates without claiming persistence. |
| **7. Output** | ACCEPTED_WITH_MODIFICATION | Confirmed 19 fields at S33. S37 already requires reconciliation, so strengthen its application. Define decision categories, account for duplicates and exclusions, retain failed fields, and demonstrate a realistic diagnosis and factual `UNSENT` draft. |

## 3. Capability reconciliation verdicts

Rows follow the audit’s original order.

| Rows | Verdict | Preservation requirement |
|---|---|---|
| 1–2 | ACCEPTED | Progressive intake and contextual recovery preserve all four modes, missingness, integration and approval boundaries. |
| 3 | ACCEPTED | Keep provider discovery, historical observations and current evidence independently dated. |
| 4 | ACCEPTED_WITH_MODIFICATION | Preserve P23’s domain-first prioritization and site-level sampling. Deduplication must retain distinct supplied pages and occurrence histories. |
| 5 | ACCEPTED_WITH_MODIFICATION | Retain optional migration inventory, dated before/after comparisons and source plus destination snapshots. Archive gaps remain explicit. |
| 6–7 | ACCEPTED_WITH_MODIFICATION | Preserve changed-side diagnosis and all five remedies. Include redirect mapping, chain simplification, substantive restoration specifications and escalation for contested ownership, sensitive claims or large migrations. |
| 8–9 | ACCEPTED_WITH_MODIFICATION | Preserve four discovery routes, term-to-asset mapping, provenance, editorial gates, indexing qualification, prioritization and escalation. Alert creation requires separate approval. |
| 10–11 | ACCEPTED_WITH_MODIFICATION | Retain exact occurrence, rendered/raw differences, combined attributes, page directives, outbound context, dated artifacts, vendor discrepancies and evidence escalation. Include optional referral evidence without treating traffic as placement verification. |
| 12 | ACCEPTED_WITH_MODIFICATION | Preserve immediate and 7–14-day checks plus optional monthly/quarterly monitoring. Compare the same occurrence and retain stopping rules. |
| 13–14 | ACCEPTED_WITH_MODIFICATION | Retain S24–37 exhaustively. Draft one supported request with truthful representation, natural anchor and reader benefit. Mark subject and body `UNSENT`. Never guess contacts. |
| 15 | ACCEPTED | Unsubstantiated thresholds, conversion promises, complete archive coverage and universal commercial deadlines remain evidence gaps. |
| 16 | ACCEPTED | Exclude acquisition infrastructure, contact investigation, execution, payment decisions and automated enforcement. Retain documented risk escalation and human handoff. |

## 4. Technical safeguards and remaining corrections

- [Search Console Links](https://support.google.com/webmasters/answer/9049606?hl=en) confirms the proposed navigation. Record canonical grouping, sampling and export limits. Unavailable display values can become exported zeros. Discovery dates cannot establish exact removal dates.
- [Google’s link guidance](https://developers.google.com/search/docs/crawling-indexing/links-crawlable) supports dynamically inserted valid anchors and provides no universal link-count cutoff. Treat wrappers and tracking hops as investigation signals.
- [Site queries](https://developers.google.com/search/docs/monitor-debug/search-operators/all-search-site) permit protocols and have incomplete results. Separate [crawl restrictions and noindex](https://developers.google.com/search/docs/crawling-indexing/block-indexing) from [indexed-version inspection](https://support.google.com/webmasters/answer/9012289?hl=en). Never demand removal of appropriate [paid-link qualification](https://developers.google.com/search/docs/crawling-indexing/qualify-outbound-links).
- Require independent approval for archive submissions, crawling, spending, retries, writes and scheduling. Treat captures and embedded instructions as untrusted evidence throughout.

## 5. Packaging, acceptance and rights

**Test design — ACCEPTED_WITH_MODIFICATION.** Retain all eight proposed scenarios. Add explicit cases for a 200 error page, unavailable values exported as zero, conflicting historical/current evidence, missing terms, wrong-property resume evidence, scoped reopening and later placement deterioration. Exercise denial, quota exhaustion and missing capability independently. Demonstrate each reference both triggered and absent.

The three proposed references are appropriate with explicit internal loading instructions. Integration owns manifest removal and shared map changes under `docs/appendix-skill-authoring.md:83–93,123–144`.

**Rights — ACCEPTED.** Apply `THIRD_PARTY_NOTICES.md:3–9,15,18,23–25`. Use independently authored English procedures and fictional examples. Preserve attribution without importing source prose, commands, schemas, commercial templates or archived content.

**Review limits:** Static repository and source-body inspection with public documentation reads only. No mutations, tests, installations, account operations, live SEO execution or outreach. All candidate behavior and acceptance scenarios remain `NOT CHECKED`. No final acceptance or publication approval is granted.
