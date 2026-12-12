> This decision concerns the initial findings only. Implementation is paused. See the [ticket checklist](README.md) for the current scope.

READY_FOR_AMENDMENT

# Independent pre-edit findings review — #42 robots-analysis

**Overall verdict — ACCEPTED_WITH_MODIFICATION**

The proposed amendment preserves the core capabilities and addresses substantive technical defects. Proceed within the reviewed scope, subject to the corrections below and the existing #9 dependency. This verdict covers findings and amendment design only.

## 1. Independent evidence verification

Confirmed HEAD `0117e3378d3ccb5a8dbcbcf41ac1bc7c973b5b99`. The entire target folder contains only `skills/robots-analysis/SKILL.md`, 37 lines. Its canonical-LF SHA-256 matches the historical baseline, current commit and `scripts/legacy_skills.json:66–67`.

`0558bb173e5d58a28af5bcd920ec5f86db11ab81343dd1c22dc5ab643c5944c2`

Verified the reported raw hash and normalized equality of `fd49df7:ana-seo/references/sources.md` against `fd49df7`. Inspected `issue snapshot`, the authoring appendix, recovery guidance, notices, checker branches and feature-map rows 41, 94, 103–106, 150 and 157.

Independently confirmed the reported local technical, agentic, access-policy, vendor-matrix, SEO-GEO and older Codex hashes. The cached historical P23 skill hash matches across two copies and its acquisition record.

**Provenance correction.** The [P16 snapshot README](https://github.com/google/robotstxt/blob/22b355ff855419e6a3ff8ff09c0ad7fdb17116f9/README.md) was accessible through GitHub’s rendered view. Its Notes confirm caller-side URL preparation and crawler-specific fallback outside the library. Update the audit’s unavailable-README statement. Historical P16 remains unpinned.

## 2. Numbered findings

### F1 — High — ACCEPTED

`SKILL.md:28–29` contains a decision-changing precedence defect. [P16 robots.cc](https://raw.githubusercontent.com/google/robotstxt/22b355ff855419e6a3ff8ff09c0ad7fdb17116f9/robots.cc), `LongestMatchRobotsMatchStrategy` and `disallow()`, establish processed-pattern byte length and Allow on equal priority.

The audit correctly rejects the prewalk’s byte count. `/page` has five bytes. The proposed `/cart.pdf` case discriminates between formulas. Preserve the distinction between P16 scoring and [RFC 9309 §2.2.2](https://www.rfc-editor.org/rfc/rfc9309.html#section-2.2.2), which recommends Allow for equivalent rules without specifying the complete implementation algorithm.

### F2 — High — ACCEPTED

`SKILL.md:27–29` conflates URL normalization and rule processing. Independently verified `MaybeEscapePattern`, `AllowedByRobots` and [ID_Encoding](https://raw.githubusercontent.com/google/robotstxt/22b355ff855419e6a3ff8ff09c0ad7fdb17116f9/robots_test.cc).

Preserve original URL, actual matcher input and transformed rule separately. Apply RFC unreserved decoding to URI comparison where required. Preserve escaped reserved octets. P16’s rule processing does not generally decode unreserved escapes. Do not describe encoded unreserved characters as intrinsically illegal under [RFC 3986 §§2.1–2.3](https://www.rfc-editor.org/rfc/rfc3986.html#section-2.3).

### F3 — High — ACCEPTED_WITH_MODIFICATION

`SKILL.md:10,19–24` needs the proposed delivery branch. Include these precise distinctions from [Google’s robots specification](https://developers.google.com/crawling/docs/robots-txt/robots-txt-spec) and [RFC 9309 §§2.3–2.5](https://www.rfc-editor.org/rfc/rfc9309.html#section-2.3).

- Google treats 4xx except 429 as absent restrictions. Its 429/5xx progression includes the initial 12-hour stop, subsequent cached-version handling, stopping without a cache, and availability-dependent behavior after prolonged failure.
- Network failures generally stop Google crawling without cached fallback. RFC unavailable responses permit access, while unreachable service initially requires complete disallow.
- Preserve the initial authority through redirects. Distinguish a failed capture from an established crawler response. HTML may contain parseable rules despite failing intended-file validation.

Require dated, appropriately attributed evidence before asserting effective live policy. Keep unresolved delivery states unknown.

### F4 — Medium — ACCEPTED_WITH_MODIFICATION

`SKILL.md:25–27` needs the proposed grouping and implementation distinctions. Add RFC implicit permission for `/robots.txt` itself. Preserve empty specific groups suppressing global fallback, ignored pre-group rules, nonterminating informational records, root-path handling and fragment removal.

P16 `ExtractUserAgent` consumes a leading valid token sequence. Its tolerance extends beyond spaces. `HandleAllow` contains a directory fallback for index-like patterns. Avoid generalizing that behavior to Disallow. The 16,664-byte line buffer reserves one byte for termination. Keep this separate from Google’s 500 KiB file limit. [Google crawler tokens](https://developers.google.com/crawling/docs/crawlers-fetchers/google-common-crawlers) support product-specific fallback.

### F5 — Medium — ACCEPTED_WITH_MODIFICATION

`SKILL.md:33,37` needs actionable purpose-specific decisions. Preserve separate training, search and user-fetch outputs, with dated vendor qualifications. [OpenAI](https://developers.openai.com/api/docs/bots), [Anthropic](https://support.claude.com/en/articles/8896518-does-anthropic-crawl-data-from-the-web-and-how-can-site-owners-block-the-crawler) and [Perplexity](https://docs.perplexity.ai/docs/resources/perplexity-crawlers) establish materially different user-fetch behavior.

Keep Anthropic’s rollout qualified and Google’s planned shared preference support prospective. [Google-Extended](https://developers.google.com/crawling/docs/google-extended) controls specified downstream uses. Avoid carrying forward older local claims about its coverage. Preserve Content-Signal inheritance as an evidence gap.

### F6 — High — ACCEPTED

`SKILL.md:3–20,24,37` creates unnecessary starting friction. Retain the three minimum offline inputs, optional evidence upgrades and six acquisition states. Derive origin when unambiguous. Include sanitized return material, evidence validation, reuse, unsupported integration handling and separate operational approvals.

### F7 — Medium — ACCEPTED_WITH_MODIFICATION

`SKILL.md:29–37` requires a worked decision and explicit completion checks. Preserve all fourteen evidence fields in understandable form. Include no-match explanations without inventing a winning line. For observed crawling, require independently attributable request evidence rather than a user-agent string alone. [Google request verification](https://developers.google.com/crawling/docs/crawlers-fetchers/verify-google-requests) supports that distinction.

## 3. Capability reconciliation verdicts

Rows are numbered in the audit’s submitted order.

| Rows | Verdict | Required treatment |
|---|---|---|
| 1–2 | ACCEPTED | Preserve purpose, scope, minimum evidence and derived origin. |
| 3 | ACCEPTED_WITH_MODIFICATION | Distinguish original-byte hashes from reconstructed pasted-text hashes. |
| 4–5 | ACCEPTED | Preserve recovery, denial, quota, credentials and approval boundaries. |
| 6–7 | ACCEPTED_WITH_MODIFICATION | Apply F3, retaining historical captures and unresolved delivery. |
| 8–10 | ACCEPTED | Preserve grouping, informational directives and specific-token precedence. |
| 11–12 | ACCEPTED_WITH_MODIFICATION | Apply F4 and preserve exact path/query semantics. |
| 13–14 | ACCEPTED_WITH_MODIFICATION | Apply F1–F2 and RFC qualifiers. |
| 15–16 | ACCEPTED | Preserve parser provenance, unsupported cases, discrepancy matrix and cohort comparison. |
| 17 | ACCEPTED_WITH_MODIFICATION | Apply F5 and preserve owner-selected policy. |
| 18 | ACCEPTED | Universal Content-Signal inheritance remains unverified. |
| 19–20 | ACCEPTED_WITH_MODIFICATION | Apply F7 and preserve noindex readability, authentication and indexing limitations. |
| 21 | ACCEPTED | Exclude unrelated infrastructure, probes, scoring and WebMCP. |

Add an explicit reference to P23 historical `SKILL.md:100–102` and feature-map row 284 when discussing removed URLs. Avoid recommending robots blocking to conceal removal status.

## 4. Safeguards, testing and rights

**Test design — ACCEPTED_WITH_MODIFICATION.** Retain the proposed fictional matrix. Add anchor-only precedence, selected empty group versus restrictive wildcard, cross-authority redirect, missing cache, implicit `/robots.txt` permission, contradictory AI preferences and redaction that changes matching evidence. Exercise each proposed reference with and without its trigger. Record actual responses and standalone loading evidence after amendment.

**Rights — ACCEPTED.** Follow `THIRD_PARTY_NOTICES.md:7–18,23–25`. Preserve methods through original English instructions and independently authored fixtures. Exclude upstream implementation, prompts, proprietary material and hosted infrastructure.

**Integration — ACCEPTED.** Checker lines 273–288 and 437–460 confirm dual-track enforcement. Manifest removal belongs to the integration owner. The legacy recovery heading is unnecessary after migration.

## 5. Review limits

Static independent review only. Public documentation inspected December 12, 2026 UTC. P04 pinned access-policy equality, historical P23 hosted content and exact current upstream HEADs remain unverified. The structured-data pilot commit is present in local history. Formal dependency closure was not independently established.

No mutations, parser execution, tests, installation, provider operations, live SEO checks or publication occurred. Final acceptance requires the amended candidate, observed receipts, structural checks and separate independent review.
