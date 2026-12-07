# Enterprise first-party evidence and access onboarding brief

Use this reference only when preparing a first-party evidence request or read-only access onboarding brief for an enterprise or technical client team.

## 1. Request read-only invites or bounded exports first

1. **Never ask for passwords, API keys, shared logins, or broad write/admin rights** (no DNS, WAF, CMS, or Search Console Owner write permissions for read-only discovery).
2. **Offer a bounded export fallback for every access item:** Where security policy delays read-only invites (such as Search Console Restricted User or Cloudflare read-only dashboard access), specify the exact bounded export the client team can pull themselves.
3. **Name an accountable client owner and approval path:** Assign every evidence item and follow-up decision to a named accountable client role/owner with an explicit approval path — **never** use vague placeholders like `"web team"` or `"IT"` as owners, and keep client implementation/approval accountability separate from agency recommendations.

## 2. Specify every evidence request to the field level

For each requested first-party dataset, list exact fields so the client does not have to guess:

- **Property / environment** (exact hostname/property, production vs staging),
- **Dashboard or log source location**,
- **Metrics and dimensions**,
- **Date window and timezone** (for example, UTC or Pacific Time),
- **URL cohort and active filters**,
- **Row grain and completeness limit** (row caps, sampling rate),
- **Exact export format and fallback**.

### Core enterprise evidence blocks (include only what the decision needs)

- **Google Search Console:** Crawl Stats, Sitemaps status, cohort URL Inspection results, and 90-day Search Performance exports (noting property vs page aggregation and separate Queries/Pages export limits).
  - **Never assume `/sitemap.xml` exists or is authoritative:** Discover the actual sitemap path(s) from `robots.txt` or Search Console's Sitemaps report before treating a `/sitemap.xml` `404` as a missing sitemap.
- **CDN / WAF edge events and HTTP logs:** Request **edge events / edge HTTP logs** (not origin logs alone) with `timestamp`, `host`, `URI/path`, `HTTP status`, `WAF rule/action`, `verified-bot category`, `ASN`, and `edge/origin/cache status`.
  - **Origin logs miss edge blocks:** Requests blocked, challenged, or rate-limited at the CDN/WAF edge never reach the origin server, so origin logs alone cannot diagnose crawler blocking.

## 3. Enforce strict attribution and non-spoofing rules

1. **Keep browser observations separate from direct HTTP fetches:** A direct `curl` or scripted fetch returning HTTP `403` is **not** proof that Googlebot or verified AI crawlers are blocked.
2. **Never spoof bot User-Agents as a crawler test:** Do **not** set `User-Agent: Googlebot`, `GPTBot`, or `ClaudeBot` on an unverified client request and report the result as a valid crawler test — modern WAFs check verified-bot IP ranges and reverse DNS/cryptographic signals, so spoofed UAs trigger false blocks. Confirm real crawler treatment through Search Console Crawl Stats, URL Inspection, or verified-bot CDN/WAF edge logs.
3. **Mark hidden internals `not publicly attributable`:** Private origin architecture, database state, internal routing rules, and unreleased security rules stay explicitly **`not publicly attributable`** until confirmed by first-party evidence.
4. **Public visibility never proves private operations:** Public search rankings, traffic estimates, or visible pages cannot establish private business outcomes, conversion rates, or internal operational health.
