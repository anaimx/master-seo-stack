> This decision concerns the initial findings only. Implementation is paused. See the [ticket checklist](README.md) for the current scope.

READY_FOR_AMENDMENT

# Independent pre-edit findings review — #36 maps-visibility

**Overall verdict — ACCEPTED_WITH_MODIFICATION.** The proposed amendment preserves the essential measurement model and appropriately separates grid analysis, profile comparison and place-link verification. Incorporate the corrections below during amendment. This verdict covers the proposed scope only.

## 1. Independently established baseline

- Working revision `0117e3378d3ccb5a8dbcbcf41ac1bc7c973b5b99`. The scoped comparison against `9c482123c4ca5a1912446cd7ea8e2e4cc1d707d7` showed no differences.
- The tracked folder contains only `skills/maps-visibility/SKILL.md` (B), lines 1–38. Its canonical-LF SHA-256 matches `scripts/legacy_skills.json:46–48` at `7bd532e45b0860f5832a0dfd594d37f6ec1022781717b4a866589bc86ee51cf0`.
- `fd49df7:ana-seo/references/sources.md` matches the historical inventory at `fd49df7c7e0da3e08e3e234b07728d285b918869` after newline normalization.
- Pilot #9 has a recorded independent focused reacceptance PASS in `evidence-cache/structured-data-reaccept-report.md:1–6`. Its rewrite commit `02b6282` is in the working base’s history. The earlier adverse closeout report is superseded for those repairs.

## 2. Numbered findings

| Finding | Verdict | Independent assessment and required correction |
|---|---|---|
| 1. Intake | ACCEPTED_WITH_MODIFICATION | B:10 creates substantial friction, although B:14–18 already permits limited work. Distinguish provisional planning from an executable grid. A business, area and search can support planning. Require verified coordinates and identity before measurement. Offer a safe coordinate or selected-profile capture route. |
| 2. Rank evidence | ACCEPTED | B:24–28 leaves rank semantics insufficiently specified. Preserve the surface, actual search, returned correction, result type, rank basis, zoom where applicable, device, depth and completion evidence. Directory results cannot establish Maps positions. Keep sponsored observations separate from organic rankings. |
| 3. Geometry | ACCEPTED | B:25 lacks a usable construction example. Both audited grid algorithms increase latitude south-to-north while the declared output begins northwest. Correct the orientation explicitly. Define square half-width, corner distance and spacing separately. Preserve authoritative supplied coordinates and geodesic exceptions. |
| 4. Missingness | ACCEPTED_WITH_MODIFICATION | B:26–28 contains sound formulas but insufficient reconciliation instructions. The upstream illustration indeed contains 27 top-three cells. Its marked center is also misplaced. Require one resolved observation per planned cell, query and run, retaining conflicting records and task history. |
| 5. Recovery | ACCEPTED | B:14–20,38 lacks explicit return validation and the unsupported-integration explanation required by `docs/prerequisite-recovery.md:17–37,78–84`. Preserve safe error details, existing evidence, separate approvals and exact return materials. |
| 6. Place links | ACCEPTED_WITH_MODIFICATION | B:30 already uses the documented endpoint. The local warning about encoded identifiers does not establish universal failure. Encode parameter values once, preserve the decoded identifier exactly and verify the selected entity independently. A successful fallback cannot prove that the supplied ID resolved. |
| 7. Comparisons | ACCEPTED | B:28–29 needs reproducible cohort selection, field-specific denominators, review sampling and window definitions. Distinguish observed review additions from changes in displayed totals. Retain contradictory evidence and plausible alternative explanations. |
| 8. Deliverables | ACCEPTED | B:32–38 lists outputs without a practical branch-specific example. Present the requested result, supporting evidence, limitations, next action and exhaustive completion checks. The proposed heading arrangement is discretionary. |

## 3. Capability reconciliation

Row numbers below follow the audit’s capability table in order.

| Rows | Verdict | Preservation requirements |
|---|---|---|
| 1–2. Purpose and recovery | ACCEPTED | Keep all six acquisition states, offline-first recovery, validated reuse and secure supported integration boundaries. |
| 3–4. Map 22 and 68 | ACCEPTED_WITH_MODIFICATION | Preserve matched comparisons and owner-facing proposals. Explicitly hand off website and service-area page checks, profile changes and citation corrections. Record `feature-map.md:287` as an adjacent handoff without expanding into internal-link or GEO execution. |
| 5–6. Map 139 and coordinates | ACCEPTED_WITH_MODIFICATION | Preserve provider-specific design differences, multiple keywords on comparable grids and separate branch estimates. A shared domain alone cannot distinguish several locations. Include failed geocoding and privacy-sensitive service-area cases. |
| 7. Cost and acquisition | ACCEPTED | Distinguish planned tasks, requests, quoted costs, recorded charges, queued retrieval and cached reuse. Require approval before billable collection, retries or changes of provider. |
| 8–10. Classification, metrics and history | ACCEPTED_WITH_MODIFICATION | Preserve six cell states, explicit denominators, distribution, optional weighting and directional displays. Apply the additional measurement rules below. |
| 11. Map 140 | ACCEPTED_WITH_MODIFICATION | Preserve ranked-peer discovery, distance, category, attributes, rating, review/photo medians and evidence hierarchy. Density requires a defined area and adequate enumeration. A capped or sampled result supports an observed count only. Retain available supplementary profile observations without mandatory scoring. |
| 12. Map 141 | ACCEPTED_WITH_MODIFICATION | Preserve platform-specific review and NAP analysis, original values, normalization reasons, verified zeroes, unknown fields, response dates and denominator eligibility. |
| 13–14. Maps 142–143 | ACCEPTED | Keep licensed records distinct from website enrichment. Bind rating and count to the same selected entity. Preserve original links, typed identifiers, rewritten URLs, surface-specific outcomes, variants and failed captures. |
| 15–16. Maps 159 and 167 | ACCEPTED | Retain segmented anomaly checks, corroboration, reproducible peer selection, exclusions and omitted-leader review. Broader commercial dossiers remain with their existing owners. |
| 17–18. Exclusions and evidence gaps | ACCEPTED | Exclude unsupported ranking claims, manipulation, private infrastructure, schema generation and automatic execution. Preserve unresolved current permissions and capabilities explicitly. |
| 19. Outputs and completion | ACCEPTED | Reconcile all requested artifacts and outstanding checks. Keep proposed, observed, partial and verified outcomes distinct. |

## 4. Required measurement safeguards

- Freeze the planned population before interpreting results. Reconcile planned, received, missing, valid and invalid observations. Preserve evidence provenance and capture times.
- A completed miss requires demonstrated inspection through the declared depth or documented exhaustion of available results. An incomplete scan cannot establish absence. Insufficient depth for a top-three decision must remain `NOT CHECKED` unless that decision is already established.
- Compare identical definitions and compatible observation windows. For partial repeat grids, disclose each snapshot’s coverage and calculate paired changes only over eligible common points. Preserve unmatched points separately.
- The proposed worked example is correct. Coverage is **7/9**, top-three share **3/7**, appearance **5/7** and found-only mean **4.0**. Zero eligible cells leave shares unavailable. Completed misses alone permit measured zero appearance and leave mean rank unavailable.

## 5. Source fidelity, rights and limits

Directly checked [P04 grid algorithm and illustration](https://github.com/AgriciDaniel/claude-seo/blob/b209a0976b2bf5b1363c537c2505a53c2680316f/skills/seo/references/maps-geo-grid.md), its Maps workflow and relevant supporting reference sections. Historical [P23 research](https://github.com/iannuttall/seo/blob/534d90eb9f90fa954153c1c0031bb30293aff04f/apps/web/src/content/docs/research.mdx) and `next.mdx` match cached Git blobs. The corresponding `d46435f0` bodies retain the principal methods and change usage presentation. Neither revision establishes continuing HEAD parity.

Inspected local Maps, Golem, extraction, browser, URL, anomaly and cohort methods. The OMP Maps source and five reference hash prefixes match the audit’s raw-byte values. Some auxiliary runbook materials were inaccessible, and original practitioner evidence remains unverified.

Official documentation supports [Maps URL fallback and encoding](https://developers.google.com/maps/documentation/urls/get-started), [Places attribution and storage qualifications](https://developers.google.com/maps/documentation/places/web-service/policies), and distinct [Live](https://docs.dataforseo.com/v3/serp/google/maps/live/advanced/) and [queued](https://docs.dataforseo.com/v3/serp/google/maps/task_post/) task semantics. Preserve `THIRD_PARTY_NOTICES.md:9–25` boundaries. Use original English procedures without imported expression, implementations or fixtures.

## 6. Acceptance design and remaining gates

**ACCEPTED_WITH_MODIFICATION.** Retain all six proposed offline scenario classes. Add paired partial histories, shared-domain branches, genuine zero review counts, truncated results, unresolved duplicate tasks and fallback-to-wrong-entity cases. Demonstrate each conditional reference both loaded and unnecessary. Record actual actions, outputs and criterion-level verdicts against the exact candidate.

The checker already supports migration. Integration ownership of manifest removal and shared locator updates remains necessary.

**Review limits:** Static independent findings review only. No mutations, tests, installation, provider execution, account changes, live Maps observations or publication. Final SOP quality, runtime behavior and acceptance remain unassessed.
