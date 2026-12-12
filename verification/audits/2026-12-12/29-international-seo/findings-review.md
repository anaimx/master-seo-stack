> This decision concerns the initial findings only. Implementation is paused. See the [ticket checklist](README.md) for the current scope.

READY_FOR_AMENDMENT

# Independent pre-edit findings review — #29 International SEO

**Overall verdict — ACCEPTED_WITH_MODIFICATION**

The proposed amendment addresses substantive execution defects while preserving the baseline’s international SEO capabilities. The corrections below are required for the amendment. This review clears the findings stage only. The ticket’s #9 dependency and subsequent acceptance gates remain separate.

## 1. Independently verified evidence

Reviewed repository `anaimx/master-seo-stack` at `0117e3378d3ccb5a8dbcbcf41ac1bc7c973b5b99`.

- **B** — `skills/international-seo/SKILL.md:1–37`, the complete folder. Confirmed canonical-LF SHA-256 `af5bd1fd287368cbf6f5a06448c8b0e3eac64f31ab6756657feef0f3543491ac`, identical to `9c482123` and the legacy manifest.
- **A/F** — Authoring appendix, ticket, relevant feature-map rows including 18, 117–118, 166, 193 and 261–265, recovery guidance, notices and cited validator sections. Confirmed `fd49df7:ana-seo/references/sources.md` matches the historical `fd49df7` inventory.
- **P04** — [Pinned specialist](https://github.com/AgriciDaniel/claude-seo/tree/b209a0976b2bf5b1363c537c2505a53c2680316f/skills/seo-hreflang), version 2.7.1. Independently confirmed HEAD and all five reported file hashes. Inspected the specialist body and reference differences against the local bodies.
- **O/C** — Inspected `source-set-O/seo-hreflang` 2.6.0 and `source-set-C/seo-hreflang` 1.9.6 through full reads and differential comparison. Reported hashes agree. Historical inventory line 193 pins O’s entrypoint only.
- **P07** — Confirmed current HEAD `2a9f25f7adcb33148c2fa3004924adbaa42cdfc3` and matching cached README, playbook and license bytes. [Playbook §4](https://github.com/nurkamol/seo-audit/blob/2a9f25f7adcb33148c2fa3004924adbaa42cdfc3/docs/SEO-PLAYBOOK.md#4-multilingual) supports the switcher finding. Historical P07 revision remains unavailable.

## 2. Numbered findings

| Finding | Verdict | Reason and required correction |
|---|---|---|
| 1 | ACCEPTED | B3–16 assumes technical vocabulary before establishing purpose. Separate existing-page review, drafting and localized-experience requests. |
| 2 | ACCEPTED | Independently counted 178 words at B14. Replace the generic recovery paragraph with practical capture instructions for each publisher, including sanitized evidence, timestamps and coverage. |
| 3 | ACCEPTED | B14–20 contains useful safeguards but omits explicit hostile-input handling, crawl authority and complete resume validation. Preserve existing protections alongside the additions. |
| 4 | ACCEPTED_WITH_MODIFICATION | B24–26 needs concrete validation. Distinguish malformed syntax, unsupported consumer codes, audience mismatches and formatting conventions. Preserve original advertised URLs before resolving or comparing them. |
| 5 | ACCEPTED_WITH_MODIFICATION | B26 and B37 need worked reciprocal and canonical decisions. Separate the approved cluster completeness requirement from the search engine’s treatment of individual pairs. |
| 6 | ACCEPTED_WITH_MODIFICATION | B25 and B28 lack operational selection and generation guidance. Include method-specific examples, migration sequencing and delivery checks without imposing unsupported publisher thresholds. |
| 7 | ACCEPTED | B27 compresses substantial specialist methods. Restore actual switcher destinations, comparable translation evidence, freshness, market-specific facts and qualified reviewer involvement. |
| 8 | ACCEPTED_WITH_MODIFICATION | F117 requires regional feature guidance. Make this conditional on the requested market and business role. Avoid requiring regional research before an ordinary annotation audit. |
| 9 | ACCEPTED_WITH_MODIFICATION | B33 contains 17 fields. B29 and B37 already impose meaningful completion obligations. Preserve those obligations and demonstrate them through a readable worked result with reconciled coverage. |

## 3. Capability reconciliation

The following verdicts cover every pending capability row in `source audit:80–128`.

| Audit lines | Verdict | Required treatment |
|---|---|---|
| 80–84 | ACCEPTED | Preserve independent audit, three publisher methods, conditional localization, provenance, approvals and separately confirmed locale/slug decisions. |
| 85 | ACCEPTED_WITH_MODIFICATION | Compare body language, HTML `lang`, self-annotation and available `Content-Language`. A multilingual header may contain the matching primary language. Disagreement is diagnostic evidence. |
| 86 | ACCEPTED | Report inspected coverage and unreachable or uncollected targets explicitly. |
| 87 | ACCEPTED_WITH_MODIFICATION | Include post-release capture identity and freshness. Distinguish a recorded switcher destination from observed interaction. |
| 88–93 | ACCEPTED | Preserve limited one-page work, all six acquisition states, unresolved errors, safe recovery, reuse and operational approvals. |
| 94 | ACCEPTED_WITH_MODIFICATION | Report absence only within inspected publishers. Retain P04:287’s investigation of other language signals before recommending implementation. |
| 95–96 | ACCEPTED | Establish actual equivalence and audience independently of paths or inferred location. |
| 97–98 | ACCEPTED_WITH_MODIFICATION | Apply the consumer-specific code distinctions below. Include replacement advice only when intended targeting is established. |
| 99–104 | ACCEPTED | Preserve optional generic and fallback mappings, raw extraction, publisher conflicts, self-reference and directed returns. |
| 105–107 | ACCEPTED_WITH_MODIFICATION | Separate canonical preference, declaration discrepancies, redirect chains, crawl restrictions and indexing evidence. |
| 108–111 | ACCEPTED | Preserve cross-domain ownership boundaries and valid HTML, response-header and sitemap implementations. |
| 112 | ACCEPTED_WITH_MODIFICATION | Count sitemap URL entries separately from alternate children. Include both size limits and applicable submission ownership conditions. |
| 113–117 | ACCEPTED | Retain conditional migration, structural comparisons, navigation, history and length screening with the proposed evidence qualifications. |
| 118 | ACCEPTED_WITH_MODIFICATION | Preserve optional 30/30/25/15 weighting only with reproducible allocations and complete evidence. Otherwise report null. |
| 119–120 | ACCEPTED | Preserve qualitative market review, generic fallback and locale-format validation without fabricated cultural scores or business facts. |
| 121–122 | ACCEPTED_WITH_MODIFICATION | Keep translation indicators and human review. Reject automatic abuse, authorship, exemption and indexing prescriptions. |
| 123–125 | ACCEPTED | Retain dated architecture and regional guidance plus owner-approved drafting and reconciliation. |
| 126–127 | ACCEPTED_WITH_MODIFICATION | Require check-level evidence, severity justification, coverage arithmetic and independent reinspection of delivered versions. |
| 128 | ACCEPTED | Exclude native runners, automatic cache writes and delegation infrastructure. Preserve legitimate supplied-evidence reuse. |

## 4. Mandatory technical corrections

- **Codes.** Google supports script qualifiers and case-insensitive values. `be` means Belarusian. `es-LA` targets Laos. Unsupported region qualifiers such as `UK`, `EU` and `UN` do not establish intended targeting. Include `es-419` as an unsupported Google example. [Localized versions](https://developers.google.com/search/docs/specialty/international/localized-versions) and [IANA registry](https://www.iana.org/assignments/language-subtag-registry/language-subtag-registry).
- **Reciprocity.** Count expected directed relationships from the approved map. Record present, confirmed missing and unmeasured relationships separately. A truncated counterpart capture cannot prove omission. Other reciprocal pairs can remain processable.
- **Canonicalization.** Preserve distinct translations. Evaluate genuine same-language duplicates against owner intent and preferred URLs. Avoid claiming every mismatch automatically invalidates every annotation. [Canonical guidance](https://developers.google.com/search/docs/crawling-indexing/consolidate-duplicate-urls).
- **Publishers.** Matching declarations create maintenance risk. Contradictory declarations require explicit repair. Preserve the 50,000-URL and 50 MB uncompressed limits, excluding alternate children from URL counts. [Sitemap guidance](https://developers.google.com/search/docs/crawling-indexing/sitemaps/build-sitemap).
- **Regional claims.** Confirmed South African hotel and flight aggregator and supplier features contradict P04’s EEA-only statement. Recheck eligibility when relevant. [Regional documentation](https://developers.google.com/search/docs/appearance/overview-regional-differences).
- **Localization.** Retain O `content-parity.md:31–68,83–118` safeguards. Dates and length differences support investigation. Preserve approved market differences and trace suspected omissions to actual passages. Translation indicators alone cannot establish [scaled abuse](https://developers.google.com/search/docs/essentials/spam-policies).

## 5. Test design, rights and limits

**Test design — ACCEPTED_WITH_MODIFICATION.** Retain all nine proposed scenarios. Add matching duplicate publishers, same-language duplicate canonicalization, incomplete counterpart captures and a resumed wrong-target export. Exercise all three draft formats. The existing fixture’s `reciprocal_links_pass` value requires independent evidence. Separate confirmed currency disagreement from formatting and missing reviewer evidence.

Use explicit conditional Markdown links for each supporting reference. Require paired loading evidence, standalone operation, actual observed responses and the receipts specified in A95–117. Manifest removal and shared feature-map corrections remain integration-owner responsibilities.

**Rights — ACCEPTED.** Preserve source attribution and the restrictions in `THIRD_PARTY_NOTICES.md:7–25`. Use original English procedures and fictional examples. Exclude copied tables, prompts, code, fixtures and infrastructure. FLOW remains separately licensed.

**Review limits.** Static review and public source verification on 2026-12-12 UTC. The quality-rater PDF remains `UNVERIFIED_CURRENT`. No candidate amendment, tests, installation, live SEO execution, provider operations, repository mutations or publication approval occurred.
