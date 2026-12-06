# Operator history and acquisition due diligence

Read this reference when evaluating shared infrastructure or tracking markers, ownership or content pivots, link-network risk, or whether a domain is safe to acquire or partner with.

## 1. Defensive due-diligence boundary (strict exclusions)

This guide supports **legitimate brand, partner, and acquisition due diligence only**.

- **Explicitly excluded and declined:** Constructing private blog networks (PBNs), concealing infrastructure or analytics footprints, building Web 2.0 link pyramids, or buying and 301-redirecting dropped/expired domains to recycle link equity into another site.
- If a user asks whether to buy a dropping domain specifically to 301-redirect its backlink authority into a PBN or target site, **decline the concealed equity-manipulation or PBN workflow** while still offering lawful, passive acquisition due-diligence risk analysis (registration state, topic-pivot history, and shared-marker caveats) if requested.
- Never run active DNS, HTTP, or crawling probes against the target or unrelated comparison sites during passive due diligence.

## 2. Assemble dated registration and content-pivot chronology

1. Place every dated observation on one timeline:
   - Registration creation date (noting that a drop and re-registration resets creation date), updates, expiry, and EPP statuses (`redemptionPeriod`, `pendingDelete`, `clientHold`, `serverHold`).
   - Archived content themes with exact snapshot dates (for example, `2024-01`: local repair guide → `2025-01`: unrelated casino links).
   - Historical nameserver, hosting/ASN, or outbound-link shifts where supplied.
2. Separate **observed transitions** (a dated topic change in archived captures) from **unproven attribution** (who operated the site before or after the change).

## 3. Evaluate shared markers without false-positive attribution

Shared infrastructure or redacted registration **never proves common ownership or coordinated control**. For every shared marker observed, list plausible benign alternatives before drawing any inference:

| Observed Shared Marker | Plausible Benign Alternatives to Check First |
|---|---|
| Shared IP, ASN, CDN, or nameservers | Multi-tenant cloud hosting, Cloudflare/CDN edge pools, default registrar nameservers, shared agency reseller hosting. |
| Shared CMS theme, layout, or boilerplate | Commercial templates, standard agency starter kits, franchised or syndicated vendor content. |
| Redacted WHOIS / same privacy proxy | Standard GDPR/ICANN redaction or registrar-default privacy service used by millions of unrelated registrants. |
| Shared public tracking or ad ID | Platform-injected host ID, shared agency container, or copied template snippet — must pass host-ID and regex checks below. |

### Two mandatory marker-hygiene checks

1. **Platform-injected host ID vs owner client ID (passive/supplied control-set check):**
   - Hosted platforms often inject a platform-level identifier across unrelated customer sites (for example, a blogging platform's `ca-host-pub-...` AdSense host ID as distinct from an individual publisher's `ca-pub-...` client ID).
   - Distinguish host-injected platform IDs from owner-specific client IDs using **supplied exports or lawful passive comparison records only** — never scrape or actively crawl unrelated third-party sites to build a control set.
2. **Strict analytics-ID regex hygiene:**
   - Parse tracking identifiers (such as `G-`, `UA-`, `GTM-`, or `ca-pub-` tokens) with **strict, format-specific, case-sensitive patterns** matching each identifier's real structure so CSS classes, JavaScript asset hashes, or random strings do not create false shared-ID collisions.
   - Do **not** reject valid identifiers merely because they contain hyphens (legitimate `G-`, `UA-`, `GTM-`, and `ca-pub-` IDs all contain hyphens).

## 4. Reject arbitrary scorecards and keep unknowns honest

1. **Never use fixed flag-count or metric shortcuts as verdicts.** Reject rules such as *"1 flag = MEDIUM, 2+ flags = HIGH"*, *"5+ co-hosted domains = PBN"*, *"<6 months old = automatic disqualify"*, single-blacklist verdicts, or provider Domain Rating (DR) thresholds. Explain the concrete evidence and its limits instead.
2. **Separate clean null from blocked gaps:** A lookup that failed due to `access_denied`, `quota_exhausted`, missing archives, or WHOIS redaction is **`unknown` / `NOT CHECKED`**, never proof that a domain is clean or unrelated. Do not schedule automatic timed retries against rate-limited sources.
3. **Respect the corporate-entity privacy terminus:** Attribution due diligence ends at lawful public registry and corporate-entity records. Do not escalate to private personal-data enrichment, residential lookups, or individual person-tracing.
4. **Separate defensive site-network risk from backlink disavow execution:** Flagging suspicious network patterns in a due-diligence dossier never authorizes automatic disavow files, outreach, or domain purchases.

## 5. Required due-diligence output structure

Present every operator or acquisition risk finding using four explicit buckets:

1. **Observed Facts** *(dated, source-cited records only)*
2. **Inferred Links / Risk Signals** *(labeled clearly as inference, with reasoning)*
3. **Plausible Benign Alternatives** *(shared CDN, registrar default, platform host ID, agency template, etc.)*
4. **Unknowns / Not Checked** *(redacted owner, missing archive periods, rate-limited sources, unpermitted live checks)*
