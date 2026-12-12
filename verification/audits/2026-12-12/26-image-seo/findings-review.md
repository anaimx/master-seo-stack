> This decision concerns the initial findings only. Implementation is paused. See the [ticket checklist](README.md) for the current scope.

READY_FOR_AMENDMENT

# Independent pre-edit findings review — #26 image-seo

**Overall verdict — ACCEPTED_WITH_MODIFICATION**

The proposed amendment addresses the ticket outcome and preserves the principal capabilities, subject to the corrections below. This verdict covers amendment scope only. Final acceptance remains outstanding.

## 1. Baseline and dependency verification

Verified `anaimx/master-seo-stack` at `0117e3378d3ccb5a8dbcbcf41ac1bc7c973b5b99` on `remediation/sop-26-image-seo`.

Both skill files match the reported canonical-LF SHA-256 values and `scripts/legacy_skills.json:13–16`. The skill folder, feature map and notices have no differences against `9c482123c4ca5a1912446cd7ea8e2e4cc1d707d7`. The historical inventory matches `fd49df7c7e0da3e08e3e234b07728d285b918869` byte-for-byte.

**Pilot dependency established from local evidence.** Commit `02b628248a6effe706ac17b52aa25d5e3fb954c9` is in the base ancestry. All five current pilot file hashes match `evidence-cache/structured-data-reaccept-report.md:19–23`, whose independent verdict is PASS. This later evidence resolves the pending regression review recorded in `verification/practical-sop/structured-data/source-comparison.md:12`. GitHub issue status was not independently checked.

## 2. Numbered findings

| Finding | Verdict | Independent assessment |
|---|---|---|
| 1. Purpose, intake and branching | ACCEPTED | `SKILL.md:3–11,17–18,24–30` confirms mixed prerequisites and insufficient routing. Infer the requested deliverable and stop after satisfying it. Preserve the existing distinction between proposals, markup and observed accessibility. |
| 2. Recovery and permissions | ACCEPTED | Line 15 contains 178 whitespace-delimited words. Replace the generic paragraph while preserving all six recovery states, exact return material, validated reuse, untrusted-input handling and separate operation approvals. |
| 3. Existing-image diagnosis | ACCEPTED_WITH_MODIFICATION | Lines 24–26 already establish several correct principles. Restore practical evidence collection and interpretation without treating loader signatures, CSS declarations, preload differences or CDN headers as conclusive performance findings. |
| 4. Specialist handoff | ACCEPTED_WITH_MODIFICATION | Line 30 creates ambiguous default routing. The reference itself already limits its applicability at line 3. Explicitly gate loading on approved-set packaging, parity, archive or restoration. Ordinary publication verification must remain independently accessible. |
| 5. Search analysis | ACCEPTED | Lines 27 and 33 preserve provenance but provide insufficient comparison mechanics. Add comparable denominators, separate result surfaces and distinguish observed absence from unavailable evidence. |
| 6. Brief, processing and provenance | ACCEPTED_WITH_MODIFICATION | Lines 28–29 and 33 support the proposed expansion. Preserve verified pricing, actual usage, working-copy protection and consumer-specific metadata rules. Separate inspection from authorized modification. |
| 7. Output and completion | ACCEPTED | Lines 30–33 lack sufficient item-level closure and practical examples. Include prioritized actions, affected usage, supporting evidence, unresolved checks and retest criteria proportionate to the request. |
| 8. Migration dependency | ACCEPTED | `scripts/check_library.py:19–22,273–287,365–406` confirms fingerprint, manifest and reachability enforcement. Manifest removal belongs to the integration owner. No validator relaxation is warranted. |

## 3. Capability reconciliation

The following verdicts cover all 69 capability rows by `source audit` line number.

| Rows | Verdict | Preservation requirements |
|---|---|---|
| 86–89 | ACCEPTED | Preserve separate audit, planning, generation, processing and approved archive outcomes. |
| 90–94 | ACCEPTED_WITH_MODIFICATION | Preserve per-page checks, export provenance, plugin transmission boundaries and vertical-specific evidence. Restore the omitted details below. |
| 95–101 | ACCEPTED | Retain minimum intake, recovery, reuse, credential safety and independently authorized page and image-host acquisition. |
| 102–107 | ACCEPTED_WITH_MODIFICATION | Preserve contextual alternatives and literal attribute states. Correct the functional/complex-image source attribution below. |
| 108–110 | ACCEPTED | Count usages, distinct resources and variants separately. Disclose redirect deduplication, capture limits and unobserved dynamic content. |
| 111–114 | ACCEPTED_WITH_MODIFICATION | Separate response declarations, byte identification, transfer evidence and decoded cost. Require comparable measured trials for savings estimates. |
| 115–122 | ACCEPTED | Preserve responsive selection, layout reservation, loader inspection, LCP evidence, selective priority, optional decoding, fallbacks and JPEG XL uncertainty. |
| 123–124 | ACCEPTED_WITH_MODIFICATION | Existing social and structured-image audits require an explicit route independent of creative planning. |
| 125–129 | ACCEPTED | Preserve search provenance, comparable coverage, missing-result semantics and transmission permissions. |
| 130–137 | ACCEPTED_WITH_MODIFICATION | Retain creative direction, factual constraints, actual crop verification, cost controls, failure handling and post-generation inspection. Include actual usage reporting. |
| 138–143 | ACCEPTED_WITH_MODIFICATION | Preserve approved copies, variants, visual inspection, metadata translation and readback. Explicitly distinguish absent, unreadable and unsupported metadata. |
| 144–150 | ACCEPTED_WITH_MODIFICATION | Preserve the complete baseline handoff and strengthen archive safety and restoration checks below. |
| 151–152 | ACCEPTED | Separate publication authority, delivered-page inspection and exhaustive completion. |
| 153–154 | ACCEPTED | Exclude private infrastructure and preserve the historical delivery-source evidence gap. |

## 4. Required corrections and missing facts

- **Accessibility.** P07 `docs/SEO-PLAYBOOK.md:123–127` discusses decorative images and does not substantiate the complex-image rule. Cite the [W3C alt decision tree](https://www.w3.org/WAI/tutorials/images/decision-tree/) instead. Include surrounding text, functional destination, redundancy, meaningful embedded text and detailed equivalents. Review repeated alternatives, placeholders and contradictory titles contextually (`P07 README.md:923–932`).
- **Delivery.** P04 `scripts/parse_html.py:343–355` permits a MIME fallback and derives size from Content-Length. Neither establishes independently verified encoding or actual transferred bytes. `Vary: Accept` signals possible negotiation. Confirm variants through evidence. Apply [responsive preload guidance](https://web.dev/articles/preload-responsive-images) and [LCP guidance](https://web.dev/articles/optimize-lcp) without assuming duplicate downloads or measured layout shifts.
- **Coverage and planning.** Preserve P08 `README.md:75–78,175–177,205–216,287–290` media fields, selector provenance, bounded scope and duplicate handling. P11 `readme.txt:366–374` identifies external image transmission. P04 `agents/seo-image-gen.md:41–57` additionally supports a prioritized page-to-asset plan using available traffic evidence and estimated costs.
- **Metadata.** Preserve verified creator, credit, copyright, source and licensing fields. Apply [WebP metadata capabilities](https://developers.google.com/speed/webp/docs/riff_container), [Google Images licensing guidance](https://developers.google.com/search/docs/appearance/structured-data/image-license-metadata) and [Merchant Center AI requirements](https://support.google.com/merchants/answer/14743464?hl=en) within their respective scopes. P04 `scripts/iptc_ai_label.py:72–116` conflates timeout and absence. Prevent that false conclusion.
- **Handoff.** Retain exact relative paths, manifest/review bindings, variant identity, collision refusal, unchanged permissions and independent downloaded hashes. Validate archive paths before extraction and restore into a fresh destination. Distinguish requested ZIP parity from individual-only delivery. Keep unrelated originals, credentials and evidence artifacts outside the delivery package.

## 5. Acceptance design and review limits

**Acceptance plan — ACCEPTED_WITH_MODIFICATION.** Add paired trigger-present and trigger-absent observations for every new reference, sufficient creative planning, successful metadata readback, an existing social-preview audit, hostile instructions, quota denial and corrected-evidence resume.

Fixture A-E13 supplies a discovery timestamp, insufficient for causal attribution or quantified improvement. A-N08 supplies member bytes, insufficient to demonstrate actual ZIP extraction or remote readback. Require separate evidence for those operations. Record standalone exposure, candidate hashes, actual responses, actions and per-criterion outcomes under appendix lines 95–118.

Independent inspection covered the complete baseline, pinned local image bodies and selected supporting sections, both archive methods, cached P07/P08/P11/P21 bodies, and public P04 source sections at `b209a0976b2bf5b1363c537c2505a53c2680316f`. The P11 revision comparison confirms changes outside the cited image functionality. Historical D remains unavailable. Historically unpinned revisions, current provider capabilities and platform compatibility remain qualified gaps.

Apply `THIRD_PARTY_NOTICES.md:7–25`. Use original English procedures, preserve separate licensing boundaries and infer no media or service rights.

**Static independent review only.** No mutations, tests, provider execution, installation, publication or final acceptance performed.
