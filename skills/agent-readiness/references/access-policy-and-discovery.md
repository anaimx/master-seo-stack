# Access policy, bot identity, Markdown delivery, and discovery checks

Read this reference when auditing `robots.txt` rules and HTTP statuses, AI-purpose separation, verified-bot logs or Web Bot Auth, optional preference signals (`Content-Signal`, IETF AIPREF, `RSL`), Markdown delivery (`Accept: text/markdown` / `.md` alternates), `llms.txt`, ARD (`/.well-known/ard.json` or legacy `ai-catalog.json`), other `/.well-known/*` files, or commerce discovery flags.

## 1. Access policy, RFC 9309 group mechanics, and bot-purpose separation

1. **Always separate three purposes on distinct lines:**
   - **Model training / grounding:** Owner business decision — never default to recommending a block on training crawlers. `Google-Extended` controls Google model training/grounding only; it does **not** control Google Search or AI Overviews eligibility.
   - **Search indexing & retrieval:** Crawlers that index pages for search results (for example, `Googlebot`, `OAI-SearchBot`, and comparable search bots).
   - **User-triggered agents:** Live fetchers acting on a human user's direct request (for example, `Google-Agent`, `Perplexity-User`, `ChatGPT-User`). User-triggered agents may ignore `robots.txt` — treat `robots.txt` as policy/preference only, **never authentication**. Private, account, admin, and checkout paths require real authentication.
2. **RFC 9309 group selection and token hygiene:**
   - **Most-specific matching group wins:** A crawler matching a named `User-agent:` group does **not** inherit rules from `User-agent: *`. If the site owner chooses to include `Content-Signal` directives, placing them only in `User-agent: *` will not apply to named bot groups unless repeated in those groups.
   - **Bare tokens only:** Flag nonstandard tokens with version or wildcard suffixes (such as `GPTBot/1.1` or `ClaudeBot*`); use bare product tokens.
   - **Do not IP-block crawlers expected to read `robots.txt`:** Blocking a crawler at the network/WAF layer before it can fetch `/robots.txt` prevents it from reading the site's declared rules.
3. **`robots.txt` HTTP status semantics:**
   - Under RFC 9309, compliant crawlers treat **`5xx`** as a full disallow (temporary inability to read rules) and **`4xx`** as no crawl restrictions.
   - RFC 9309 does not carve out **`429`** specially, while Google treats `robots.txt` HTTP **`429`** as a temporary server/unavailable condition. Therefore, in an access-policy audit, always mark a `robots.txt` HTTP **`429`** as **inconclusive / `NOT CHECKED`** — never "missing `robots.txt`" and never "all allowed".
4. **Fast-moving vendor and bot documentation discipline:**
   - Bot names, published IP JSON endpoints, and consumer policies change frequently. **Never rely on an undated or hardcoded vendor matrix as live truth.** Before asserting current bot token behavior, IP-range locations, or platform adoption, check current official vendor documentation and record the UTC check date and source grade (primary vendor doc vs secondary commentary); if live verification is unavailable, mark platform-specific claims **`UNVERIFIED_CURRENT` / `NOT CHECKED`**.

## 2. Verified-bot identity, Web Bot Auth, and optional preference signals

1. **Unverified UA probes vs confirmed agent blocks:**
   - Testing a user-agent matrix requires explicit owner authorization and demonstrates only how the origin/CDN treats **unverified** requests carrying that `User-Agent` header.
   - A direct HTTP **`403`** or bot challenge on an unverified probe is **never proof** that a real AI agent is blocked. Confirming an actual agent block requires verified-bot WAF/edge logs (showing verified bot category, status, rule/action, timestamp, host/path), published bot IP range verification, or cryptographic bot authentication.
   - Keep interactive CAPTCHAs and JS challenges off public content pages intended for search or user-triggered agents.
2. **Web Bot Auth (IETF draft):**
   - Cryptographic bot identification (`draft-ietf-webbotauth-httpsig-protocol` built on HTTP Message Signatures, RFC 9421, using dictionary-form `Signature-Agent` headers) is an active IETF draft, not a finalized universal deployment. Record the draft status and check date; verify exact current draft revision numbers and CDN verifier parity against live primary docs rather than guessing (`UNVERIFIED_CURRENT` when unverified).
3. **Optional preference declarations (`Content-Signal`, IETF AIPREF, `RSL`):**
   - `Content-Signal`, IETF AIPREF (`draft-ietf-aipref-vocab` / `draft-ietf-aipref-attach`), and `RSL` (Really Simple Licensing) express owner preferences or licensing declarations only.
   - They are **not** legal or technical rights enforcement, and there is no confirmed Google Search ranking or indexing requirement for them.
   - Never silently modify existing `Allow`/`Disallow` crawl rules when drafting optional preference lines. Record draft/spec status and check date; do not invent current draft revision numbers or unverified directive keys when live specs were not fetched (`UNVERIFIED_CURRENT`).

## 3. Markdown delivery (`Accept: text/markdown` and `.md` alternates)

Inspect only when supplied or explicitly requested (absent Markdown delivery is not an automatic SEO defect):

1. **Same-URL HTML vs Markdown parity:** Compare the supplied Markdown response beside the normal HTML response for the **exact same URL**. Check:
   - HTTP status (`200` on valid page) and `Content-Type` (`text/markdown` or declared Markdown MIME with charset).
   - **Meaningful content parity:** Flag dropped pricing, checkout terms, warnings, specifications, core copy, or broken relative links/assets. Passing headers alone never proves parity.
2. **`Vary: Accept` and caching evidence:**
   - If the same URL serves different representations based on the `Accept` request header, check for `Vary: Accept` and actual CDN/cache behavior evidence.
   - If `Vary: Accept` is absent, report that **content negotiation is not fully validated and is not proven cache-safe** (do not claim a missing header proves all caching is broken, and do not certify negotiation safe without it).
   - Prefer `Accept`-header negotiation (or explicit `.md` alternate links) over `User-Agent`-based switching to avoid cloaking risk.
3. **Real unknown-URL `404` check:**
   - Using scoped supplied unknown-URL evidence (such as `/nonexistent-check` returning `404`), verify that unknown paths do **not** return a catch-all homepage `200 text/html`. A catch-all `200` invalidates Markdown and discovery endpoint identity.
4. **Honest adoption claims:** Never claim consumer AI agents universally send `Accept: text/markdown`, and never cite vendor "token-savings" marketing percentages as independent evidence.

## 4. `llms.txt` inspection and safe drafting

1. **Optional community convention:** State clearly that `llms.txt` is an optional community convention (`llmstxt.org`) useful mainly for developer documentation or voluntary orientation — it is **not** required by Google Search and does **not** guarantee AI citations or rankings.
2. **Actual byte and link inspection:**
   - Reject catch-all HTML `200` responses (soft-404s serving `text/html` homepages at `/llms.txt`).
   - Check actual Markdown text: site identity, `# ` H1 title, brief summary, and grouped descriptive links. Resolve supplied link targets to flag stale, redirecting, or broken destinations.
   - Distinguish Lighthouse's minimal automated check (`# ` H1, at least one Markdown link, `>= 50` chars, HTTP `429`/`5xx` fail) from broader community format hygiene.
   - Keep **inconclusive fetch failures** (`429`, robots-blocked, `5xx`, timeout) strictly distinct from "missing file" (`404`).
3. **Source-bound drafting rule:** When drafting a proposed `llms.txt` (`DRAFT — NOT DEPLOYED`), derive every title, summary, and URL strictly from verified supplied source strings — never invent pages or descriptions — and explicitly disclose if the draft reflects only a partial URL inventory.

## 5. ARD, `/.well-known/*` discovery, and commerce flags

1. **ARD (`/.well-known/ard.json` and legacy `/.well-known/ai-catalog.json`):**
   - Current ARD (`ards-project/ard-spec` `v0.91 Proposal`, checked `2026-11-24`) uses **`/.well-known/ard.json`** and `<link rel="ard">` / HTTP `Link: ...; rel="ard"` (with optional `robots.txt Agentmap:`) as primary discovery, relegating `/.well-known/ai-catalog.json` and `rel="ai-catalog"` to a **legacy fallback** (which emits a low-severity `0.9` warning in Lighthouse `v13.7.0`).
   - At `v0.91`, the ARD manifest schema requires `entries` at the manifest root (open `additionalProperties: true`), with optional JSON-LD `@context`/`@id` and `urn:air:<publisher>:<name>[:<kind>]` identifiers. **Do not hardcode legacy `ai-catalog.json` field lists** (such as fixed `specVersion: "1.0"` or mandatory query counts) as a universal standard.
2. **Other `/.well-known/*` resources:**
   - Recognize documented resource families when supplied (such as `/.well-known/api-catalog` RFC 9727, `/.well-known/oauth-protected-resource` RFC 9728, `/.well-known/oauth-authorization-server` RFC 8414, `agent-card.json`, or current MCP Server Card proposals). Do **not** recommend the closed/abandoned `/.well-known/mcp.json` path.
   - For any discovery JSON/manifest: require its declared schema/version and current consumer documentation, parse actual bytes, check real fields and resolvable URLs, and reject catch-all HTML `200` soft-404s.
   - **Unverified or custom specification rule:** If no current verified specification is supplied or verifiable (for example, a custom `/.well-known/agent-actions.json`), **report the observed HTTP status, content type, parsed bytes, declarations, and specification gap without certifying standards conformance**. Do **not** let one unverified custom file block the rest of the observed audit.
   - Missing optional discovery files are enhancement questions, never automatic SEO defects.
3. **Commerce discovery flag only (`/.well-known/ucp`, ACP, x402):**
   - Record presence/status of commerce discovery profiles as a **flag only**. Never certify checkout, payment, fulfillment, or merchant readiness from a discovery file; note that deep commerce protocol validation belongs in a dedicated commerce workflow.
