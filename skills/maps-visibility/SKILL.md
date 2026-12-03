---
name: maps-visibility
description: Measure location-bound Maps visibility, compare matched business profiles and verify place-link identity.
---

# Maps visibility

## Required inputs

Require target identity (`name`, address/location, platform, Place ID or documented CID/feature ID), literal keywords, market/language/device, timestamps, supplied grid/listing/review records or explicit paid-query approval, and allowed operations. Grid mode additionally needs center coordinates, geometry, north orientation, size/spacing or radius, result depth and cost cap. Profile comparison needs declared peer cohort/radius and evidence sources. Place URL verification needs required desktop/mobile surfaces. ID types are not interchangeable without a verified mapping.

## Prerequisite recovery

Check supplied evidence and the tools this client actually exposes first. Minimum input lets you start the limited deliverable named below. Other Required inputs still apply to conclusions or operations that depend on them. Do supported work within scope without waiting for unneeded upgrades or calling the broader request complete. Report the prerequisite state for the requested output: Ready, Partial, Missing input, Missing capability, Access denied, or Quota exhausted. These are not finding PASS/FAIL; missing measurements stay NOT CHECKED. For each gap, name what is missing, what it blocks and why, and the easiest next action. Give exact export or upload steps when known and exactly what to paste or upload to resume. When public setup or export instructions apply, include the relevant official link from this section or current official docs. For private facts, ask the owner for the specific shareable evidence instead. Never invent tools or data, request keys in chat, or default to buying API access. Use secure setup only if the client supports it; get approval before switching providers, spending, or retrying billable work.

- **Minimum input:** One business name and location, and a dated selected profile capture for an identity check. A rank observation also needs the literal query, position and location context.
- **Optional upgrades:** Use explicit grid geometry and depth for territory estimates, peer scope for profile comparison, or verified Place ID and desktop/mobile captures for link validation.
- **Without a connector:** Paste a result table or upload the visible profile capture. For link drafting, consult the [official Maps URLs guide](https://developers.google.com/maps/documentation/urls/get-started); a link opening the map shell is not verification.
- **Access or quota failure:** Analyze existing cells and show measured coverage, not a territory verdict. Use only supported secure setup, never keys in chat; no paid queries or retries without approval.
- **Resume with:** Business and verified identifier, date and artifact. For a grid, add literal query, planned coordinates, device, depth and missing-cell statuses; for a link, add the missing surface capture.

## Procedure

1. **Bind identity and capture quality.** Match name/address/site/identifier before accepting ranks or review counts. A same-named different business is identity_mismatch, not target rank. An open map shell is not profile proof: bind detail-panel name/address/ID and review count to the visible selected entity. Separate licensed/exported core listing data from official-website enrichment; retain duplicate/failure rows. Pilot records are not production-complete. Current platform retention/terms and documented provider fields are prerequisites; no hidden API or unrestricted contact-harvesting assumption.
2. **Freeze grid design.** Store all cell latitudes/longitudes, row/column and north-up orientation; explicit coordinates are authoritative. For a small proposed grid with spacing in kilometres, use row offsets north/south and column offsets east/west from center, accounting for longitude scale by cos(latitude); use geodesic calculation for wide/polar/antimeridian grids. Record coordinate method/units and actual generated points. Radius and spacing differ, so 3x3/7x7 defaults are not interchangeable mandates. Check unique coordinates and intended coverage before any authorized queries.
3. **Classify every cell.** Preserve literal query/context, depth, time, fresh/cached/queued state, target identity, observed rank and result artifact. Use `found`, `not_found_within_depth`, `error`, `queued`, `identity_mismatch` or `unmeasured`. A completed identity-matched result with no target within depth is not an error and does not mean absent everywhere. Do not assign arbitrary worst rank to failures.
4. **Compute denominators explicitly.** Let eligible measured cells be found plus completed not_found_within_depth. Report top-three share as found ranks <=3 divided by eligible measured cells, with numerator/denominator and total planned cells. Report measurement coverage eligible/planned separately and all excluded states. Average rank uses found cells only with its n; do not silently assign depth+1 to missing targets. If a business-weighted grid is requested, disclose weights and parallel unweighted counts; no synthetic precision or universal visibility score.
5. **Compare like-for-like history and peers.** Require same identity, literal queries, coordinates/spacing, depth, market/device and compatible time/caching/provider conditions for rank deltas. Different geometry yields separate snapshots, not a clean delta. Define peer inclusion by actual category/location/radius, distinguish POI proximity from Maps rank, and compare profile category/hours/site/description plus median review/photo counts only among eligible known peers; state n and missing values. Unknown claim status remains unknown and website hours are not verified profile hours. No field ranking weights inferred.
6. **Review reviews and NAP.** Compare dated counts, velocity over explicit periods, distributions/themes and owner response dates by platform. Repetition/timing anomalies are flags, not proof fraud or harm. Preserve Google/Bing/Apple/OSM source distinctions and original versus normalized NAP. Platform storage rights require current checks; do not invent a blanket retention rule.
7. **Verify place URLs on required surfaces.** For a verified Place ID, draft `https://www.google.com/maps/search/?api=1&query=<percent-encoded-name>&query_place_id=<percent-encoded-place-id>`. Do not substitute CID/feature ID without identity mapping. Verify actual selected identity on desktop and mobile/app only where evidence exists; desktop success alone leaves mobile unverified. Missing mobile evidence is not a fabricated No results found.

## Output

Grid manifest, per-cell evidence/status table, coverage/top-three/found-rank measures, comparable-delta decision, profile/peer matrix, review/NAP register and place-link surface results. Keep provider cost quoted/actual, cached and pending states, source/time and all failed cells. Recommendations are proposals, not live GBP edits.

## Validation and missing data

Reconcile cells to geometry, numerator to eligible cells and peer medians to included rows. Retain all identity mismatches and missing IDs. With a partial grid, return measured share and coverage, not complete territory rank. Without current platform permission or query approval, analyze supplied records only and provide a proposed grid. No query spend, scraping guarantee, review manipulation or profile write follows automatically.
