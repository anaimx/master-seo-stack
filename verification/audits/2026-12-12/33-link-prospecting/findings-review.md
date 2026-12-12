> This decision concerns the initial findings only. Implementation is paused. See the [ticket checklist](README.md) for the current scope.

READY_FOR_AMENDMENT

# Independent findings review — #33 Link prospecting

**Overall verdict — ACCEPTED_WITH_MODIFICATION**

The proposed amendment preserves the intended scope and can proceed with the corrections below, subject to the existing #9 dependency. This verdict covers pre-edit findings and design only.

## Evidence verified

I confirmed branch `remediation/sop-33-link-prospecting` at `0117e3378d3ccb5a8dbcbcf41ac1bc7c973b5b99`. The complete skill consists of one 37-line file, designated **B** below. Its canonical-LF SHA-256 matches `9c482123`, the integration base and `scripts/legacy_skills.json:37–38`.

I independently verified the historical inventory against `fd49df7`, all seven directly applicable feature-map rows (`66–67,124–127,133`), the eleven paired local skill hashes and post-frontmatter equivalence, and both specialist reference hashes. The foundational registry’s earlier provenance prefix differs from the available file. Historical reference parity remains unverified.

## Numbered findings

| Finding | Verdict | Independent assessment |
|---|---|---|
| 1. Purpose and intake | ACCEPTED_WITH_MODIFICATION | B3 identifies the deliverable, but B10 obscures the smaller starting point at B16. Require one destination and angle per editorial campaign. Allow separate campaigns and organization-only listing assessment. Initial discovery planning needs neither candidates nor a connector. |
| 2. Recovery and permissions | ACCEPTED | B14 contains 178 words and matches the retired fingerprint at `scripts/check_library.py:19–22,371–378`. Replace it with contextual recovery while retaining all six acquisition states, safe evidence requests and authorization boundaries. |
| 3. Discovery and exclusions | ACCEPTED | B25 preserves provenance and exclusions but does not explain candidate acquisition, comparable populations, overlap or verification. This materially risks false opportunities and repeated solicitation. |
| 4. Qualification and risk | ACCEPTED_WITH_MODIFICATION | B24–26 already prohibit authority-only approval. The defect is insufficient operational guidance. Require page and publisher evidence before qualification. Missing traffic alone cannot disqualify an otherwise credible opportunity. |
| 5. Foundational eligibility | ACCEPTED | B27 lacks placement-specific verification. Account tier, actual website field, rendering, redirect behavior, moderation and maintainability materially affect eligibility. |
| 6. Draft readiness | ACCEPTED_WITH_MODIFICATION | B28 and B37 preserve truthfulness. Add explicit prospect selection, recipient provenance, sender identity and a complete evidence packet. Distinguish correction requests from genuinely invited editorial contributions. |
| 7. Output and completion | ACCEPTED | B33 contains 19 fields. Preserve their meanings and the full capped population. Add reconciliation, evidence-backed examples, readiness explanations and per-row next actions. |

## Capability reconciliation

Row numbers follow the audit’s 49 capability rows in their original order.

| Rows | Verdict | Required treatment |
|---|---|---|
| 1–4, 11 | ACCEPTED | Retain realistic intake, offline acquisition, inclusion rules and campaign scope. |
| 5 | ACCEPTED_WITH_MODIFICATION | Explain [Search Console Links](https://support.google.com/webmasters/answer/9049606) sampling, normalization, historical links and unavailable values exported as zeros. Absence cannot establish a clean gap. |
| 6–10 | ACCEPTED | Preserve distinct acquisition failures, sanitized errors, unsupported integration boundaries, exact resume inputs, reuse and separate permissions. |
| 12 | ACCEPTED_WITH_MODIFICATION | Teach all four discovery routes with practical examples. Preserve query, language, market and sampling criteria. Explain why historical traffic thresholds, fixed result counts and review intervals remain adjustable. |
| 13–16 | ACCEPTED_WITH_MODIFICATION | Retain monthly referring-domain snapshots, gains/losses, anchor distribution, linked destinations and aligned filters. Distinguish domain overlap from exact-page intersection. Require two distinct rivals for the specified gap method. Report single-rival leads separately and disclose incomplete target coverage. |
| 17–18 | ACCEPTED | Preserve raw records, duplicate mappings, noise exclusions, exact linking context and proposed reader benefit. Avoid treating every curated list as noise. |
| 19–22 | ACCEPTED_WITH_MODIFICATION | Distinguish entity matches, actual destinations, site-level links and page-level links. Preserve failed checks as unknown. Record site-specific rejected, declined and superseded decisions, their scope and explicit reopening. Apply exclusions before choosing a representative page. |
| 23 | ACCEPTED | Retain branded-anchor, distinct-page, image-credit, portfolio and rendered-footer evidence. Separate directories and syndication from plausible relationships. |
| 24–25 | ACCEPTED_WITH_MODIFICATION | Preserve separate engines, sampled versus direct answers, dates, questions, repeated citations and comparable prior observations. Distinguish unknown, omitted, mentioned and inapplicable. Verify publisher classification before choosing an action. |
| 26 | ACCEPTED | Verify actual removal, continuing source link and equivalent replacement. Redirected or inaccessible resources require different decisions. |
| 27–30 | ACCEPTED_WITH_MODIFICATION | Preserve page-first checks, editorial independence and provider-specific measurements. Keep original input, normalized domain, timestamp and conflicting observations. Explicitly separate DataForSEO rank from Ahrefs DR. |
| 31–33 | ACCEPTED_WITH_MODIFICATION | Retain dated registration and archive comparisons, corroboration and human escalation. Use observed, inferred and unknown labels. Privacy redaction, shared hosting and blacklist results alone cannot establish control or misconduct. |
| 34–35 | ACCEPTED_WITH_MODIFICATION | Keep the optional four-factor rubric, disclosed weighting, evidence gates and capacity stop. Preserve relevance, editorial quality, opportunity and contactability separately. |
| 36–40 | ACCEPTED_WITH_MODIFICATION | Preserve genuine eligibility, factual consistency, placement-specific attributes, conditional tiers, maintenance, affiliation disclosure and stop conditions. A missing static anchor may require rendered evidence. Historical captures cannot establish current behavior. |
| 41–44 | ACCEPTED_WITH_MODIFICATION | Require an approved prospect and supported role or official submission route. Withhold unsupported, negative-context or inducement-based pitches. Preserve evidence identifiers, disclosure, human review and `UNSENT`. Never request guaranteed follow status or prescribed anchor text. |
| 45–46 | ACCEPTED_WITH_MODIFICATION | Reconcile raw, duplicate, excluded and assessed rows without double counting. Distinguish existing links from refusals. Keep export-only conclusions provisional. |
| 47 | ACCEPTED | Treat mutable quotas, platform claims and provider defaults as evidence gaps where unverified. |
| 48–49 | ACCEPTED | Exclude execution infrastructure, personal harvesting, deceptive acquisition, bulk signup and circumvention methods. Preserve legitimate defensive assessment. |

## Source corrections and rights

Historical `iannuttall/seo@534d90eb`, `research.mdx:317–325` and `research-link-targets.ts:612–687` establish earlier competitor citation discovery. `research-mentions.ts:110–171` confirms that failed checks can leave misleading `not_found` values.

At `d46435f0`, `cited-pages.ts:82–116,197–236,392–417` supports incomplete-read handling and publisher-specific decisions. Resolve its conflict with `research-link-targets.ts:29` by excluding competitor-owned lists from ordinary inclusion pitches. Permit separately evidenced factual correction proposals only. The [current AI visibility guidance](https://seoskill.dev/docs/ai-visibility) also supports prospect approval before drafting.

Local `editorial-outreach-drafting/SKILL.md:28–42,79–96,123–140` specifically addresses corrections. Record new editorial pitching as a synthesis. The illustrative draft needs an evidenced sender identity, affiliation and evidence-record reference.

Apply [Google’s outbound-link guidance](https://developers.google.com/search/docs/crawling-indexing/qualify-outbound-links) to distinguish qualified advertising from concealed manipulation. Preserve adjacent linked attribution for covered DR data under [Ahrefs’ terms](https://ahrefs.com/legal/domain-rating-license).

Historical Apache-2.0 licensing and nine local O-variant MIT declarations were confirmed. Follow `THIRD_PARTY_NOTICES.md:3–9,15,18,21–25`. Use original explanations throughout.

## Acceptance design and limits

**ACCEPTED_WITH_MODIFICATION.** Retain the proposed scenarios. Add explicit cases for ambiguous exported zeros, conflicting dated evidence, unavailable page traffic, incomplete sender disclosure, negative mentions, superseded decisions and a refused representative page with an eligible sibling.

Demonstrate each reference both triggered and absent, including combined branches. Record actual standalone loading and observed results under appendix lines 95–117. Manifest removal remains the integration owner’s responsibility.

This was a static review with selected public documentation and source reads. I did not independently establish every upstream diff, intermediate revision claim, current upstream HEAD, platform eligibility or formal #9 acceptance status. No mutations, tests, installation, live SEO operations or outreach occurred. Final acceptance and publication remain separate decisions.
