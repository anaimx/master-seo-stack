---
name: robots-analysis
description: Determine bot-specific robots matching and distinguish an offline policy result from live fetch or index state.
---

# Robots analysis

## Required inputs

Require `origin`, complete tested URL including query, crawler product token, raw robots bytes/artifact and capture time, `policy_mode` (supplied draft/live captured), and `allowed_operations`. Live interpretation also needs retrieval status, redirect trace and headers. Require the intended engine's current fetch/error documentation before classifying unavailable robots delivery. A matcher alone does not implement network policy.

## Prerequisite recovery

Check supplied evidence and the tools this client actually exposes first. Minimum input lets you start the limited deliverable named below. Other Required inputs still apply to conclusions or operations that depend on them. Do supported work within scope without waiting for unneeded upgrades or calling the broader request complete. Report the prerequisite state for the requested output: Ready, Partial, Missing input, Missing capability, Access denied, or Quota exhausted. These are not finding PASS/FAIL; missing measurements stay NOT CHECKED. For each gap, name what is missing, what it blocks and why, and the easiest next action. Give exact export or upload steps when known and exactly what to paste or upload to resume. When public setup or export instructions apply, include the relevant official link from this section or current official docs. For private facts, ask the owner for the specific shareable evidence instead. Never invent tools or data, request keys in chat, or default to buying API access. Use secure setup only if the client supports it; get approval before switching providers, spending, or retrying billable work.

- **Minimum input:** The full supplied robots text, exact URL including query, and crawler product token. This permits an offline policy decision for a supported dialect.
- **Optional upgrades:** Status, redirect trace, headers and timestamp support live delivery interpretation. A versioned parser result helps resolve uncertain encoding cases.
- **Without a connector:** Paste the whole robots file or upload its original bytes; consult [Google's robots.txt documentation](https://developers.google.com/search/docs/crawling-indexing/robots/robots_txt) for Google behavior only.
- **Access or quota failure:** Keep 403, 429 and other failed fetches as delivery evidence, not policy results. Ask for the last authorized capture and test it offline as historical, not current.
- **Resume with:** Full rules, exact origin and tested URL, crawler token, capture date and draft/live label; for live interpretation, add the actual status, redirects and headers.

## Procedure

1. **Validate delivery and identity.** Record exact robots URL, file hash/encoding, status, redirects, content type and body identity. A homepage/challenge returned as 200 is not a valid robots file. Keep absent file, inaccessible response, connection error and rate limit distinct. For 429/5xx/timeouts retain unknown effective live policy unless the engine-specific documented cache/failure behavior and relevant history are known. An offline supplied body can still be tested even when live delivery is unknown.
2. **Parse groups.** Remove comments introduced by unescaped `#`, parse directive names case-insensitively and preserve path value case. Consecutive User-agent lines before rules form one group. Treat a later User-agent after rules as a new group. Empty Disallow does not block everything; empty path directives add no restriction. Unknown directives are informational, not path rules. Sitemap is not a user-agent permission rule; Crawl-delay support differs by engine.
3. **Select the matching groups.** For Google-style evaluation match the crawler's documented product token case-insensitively, choose the most specific applicable agent token, and combine rules from repeated groups matching that selected token. Use `*` only if no specific applicable group exists; never merge wildcard restrictions into selected specific rules. Identify dialect and documentation/version. Other consumers may differ; unsupported token selection stays unresolved rather than pretending universal behavior.
4. **Match exact path and query.** Evaluate URL path plus query from its root; do not lower-case paths, discard query or decode reserved octets into separators. Compare UTF-8 bytes under REP percent-encoding semantics: percent-encoded unreserved ASCII can be normalized to its character; reserved/non-ASCII octets retain the encoded comparison meaning required by the matcher. Normalize hexadecimal escape case without changing the resource. Rules use `*` for any sequence and a terminal `$` for end-of-match; ordinary rules match a prefix. A literal `?` belongs to the query comparison, not a regex operator. Preserve original and matcher input side by side.
5. **Resolve precedence.** Among matching Allow/Disallow rules select the greatest path specificity (matching rule's literal octet length excluding wildcard syntax); Allow wins equal specificity. No applicable nonempty rule means allowed by that supplied policy. Report selected group, winning line, competing matches and reason. An independent Google-compatible parser may resolve implementation-specific encoding cases; record its version and results, do not claim parser execution when only reasoning from a file.
6. **Exercise discrepancy cases.** Include repeated case-varied bot groups, equal Allow/Disallow, conflicting wildcard, path case, UTF-8/percent encodings, escaped reserved octets, query-only changes, star, end-anchor and empty directives in the proposed test table. If the supplied matcher cannot resolve a case, mark unsupported and preserve exact bytes. Compare draft versus existing results for the same bot/URL set before any separately approved publication.

## Output

`url_original, matcher_input, bot_token, dialect, artifact_hash, capture_or_draft, retrieval_state, selected_groups, matched_rules, winning_line, allowed_offline, live_policy_state, explanation, unsupported_case` plus a proposed robots diff if requested. Keep training/search/user-triggered agent purposes separate; owner policy choices are not inferred from a ranking objective.

## Validation and missing data

Completion requires disposition for every URL/bot pair, including failed fetch and unsupported encoding rows. Do not equate allowed with observed crawling, blocked with deindexed, or robots with authentication. Noindex must be readable to be processed; robots blocking can prevent that. llms.txt, Content-Signal and training tokens are not substitutes for engine-specific indexing controls. No file write or publication is authorized by analysis.
