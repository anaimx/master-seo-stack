# Commerce discovery (declared protocols and UCP)

Read this reference **only** when a merchant explicitly asks about Universal Commerce Protocol (UCP) or agentic checkout, or supplies a `/.well-known/ucp` profile capture. Do **not** load this reference for routine product/category audits or pressure non-Merchant-Center stores to adopt UCP — a missing optional commerce profile is an enhancement question, not automatically an SEO defect.

Never hardcode a fixed UCP specification release date as current policy. Always verify date-based `YYYY-MM-DD` versions and current capability requirements against live official documentation at [ucp.dev](https://ucp.dev/) and the [Google Merchant UCP guide](https://developers.google.com/merchant/ucp).

## 1. Confirm a real declared profile (not an HTML catch-all or challenge)

1. Require exact discovery URL (commonly `/.well-known/ucp`), raw profile bytes, HTTP status, headers summary, publisher identity, capture timestamp, and allowed read-only scope.
2. **Reject HTML catch-alls and challenges:** Confirm the response is a genuine declared JSON commerce profile — an `HTTP 200` returning the site's HTML homepage catch-all or an anti-bot challenge is **invalid / not a UCP profile**, never valid protocol support.
3. A well-known URL path alone does **not** establish protocol support or live transaction capability.

## 2. Validate version format, capabilities, endpoints, and safety

1. **Check date-based version format:** UCP uses `YYYY-MM-DD` date-based versioning. Flag literal semver placeholders such as `"1.0"` as **invalid version format**, and check the declared `YYYY-MM-DD` version against current official [ucp.dev](https://ucp.dev/) documentation rather than assuming any historical release date is latest.
2. **Inventory declared structure without executing actions:**
   - Parse declared integration paths (such as Native vs Embedded checkout), capabilities (for example, Catalog, Cart, Checkout, Identity Linking, Order), endpoints, authentication/interaction requirements, and any unresolved schema references.
   - **Enforce endpoint scheme and origin hygiene:** Require `https://` endpoints — flag plain `http://` endpoints as insecure/non-compliant. Check publisher/domain consistency and guard against non-public or SSRF-target endpoints (private IPs, localhost, internal hosts) without sending credentials or probing them.

## 3. Assess commercial relevance fairly (Tier 1 / Tier 2 / Tier 3)

Evaluate whether UCP is relevant to the merchant's actual business before recommending implementation:

- **Tier 1 (High relevance):** Transactional ecommerce stores already participating in (or targeting) Google Merchant Center and supported agentic-shopping surfaces.
- **Tier 2 (Emerging / vertical expansion):** Transactional verticals undergoing protocol expansion — including **Lodging / hospitality and Food / dining** (do **not** blanket-exclude Lodging or Food businesses from UCP; verify current vertical eligibility against official docs).
- **Tier 3 (Low / not applicable):** Purely informational, non-transactional, or DTC sites without Merchant Center participation — never pressure these sites to implement UCP as an SEO prerequisite.
- **Keep partner and rollout claims dated:** Treat announcements about broader ecosystem features (such as Universal Cart, AP2, ACP, or third-party AI shopping integrations) as dated, mutable rollout claims requiring independent current verification.

## 4. Separate declaration, reachability, and functioning commerce

1. **Declaration validity ≠ reachability ≠ functioning checkout:** A valid `/.well-known/ucp` JSON file does **not** prove endpoints are reachable, transactions succeed, merchant trust is established, or search rankings will improve.
2. **Strict no-mutation boundary:** Only separately approved safe read requests can evaluate endpoint reachability — and even an `HTTP 200` read response never proves a working quote, cart, checkout, payment, booking, or refund. **Never** run cart additions, checkout submissions, purchases, bookings, payments, or account changes as a discovery check.
3. **Keep unverified trust prerequisites `unknown`:** Mark merchant trust standing, authorization flow, privacy controls, and consequential-action confirmation prerequisites as **`unknown`** unless directly evidenced.
4. **Scope boundary with general agent usability:** General agent-readiness audits may note whether a commerce profile exists, while this reference owns commerce-protocol interpretation without fabricating live transaction tests.

## 5. Deliverable structure

Deliver a concise protocol discovery table covering `profile_url`, `captured_at`, `publisher`, `parse_state` (`valid_profile`, `invalid_version`, `html_catch_all`, `challenge`, `missing`), `declared_version` (checked against current `ucp.dev`), `declared_capabilities`, `endpoints_and_scheme_checks`, `reachability_evidence` (`NOT CHECKED` offline), `trust_and_confirmation_unknowns`, and `proposal` (read-only recommendations only — zero checkout mutation, feed upload, or deployment).
