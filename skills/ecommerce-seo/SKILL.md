---
name: ecommerce-seo
description: Audit product, category, offer and marketplace search evidence with variant-level factual reconciliation.
---

# Ecommerce SEO

## Required inputs

Require catalog/URL inventory, SKU/variant identifiers, markets/currencies, actual product/offer facts with validity times, supplied storefront/feed/schema evidence and allowed operations. Optional marketplace/Shopping exports need query/provider/date/depth/caps; platform admin exports need merchant authorization. Current official platform/consumer documentation is required for eligibility or platform-specific claims; a documented Shopify route is not proof of an installed connector.

## Prerequisite recovery

Check supplied evidence and the tools this client actually exposes first. Minimum input lets you start the limited deliverable named below. Other Required inputs still apply to conclusions or operations that depend on them. Do supported work within scope without waiting for unneeded upgrades or calling the broader request complete. Report the prerequisite state for the requested output: Ready, Partial, Missing input, Missing capability, Access denied, or Quota exhausted. These are not finding PASS/FAIL; missing measurements stay NOT CHECKED. For each gap, name what is missing, what it blocks and why, and the easiest next action. Give exact export or upload steps when known and exactly what to paste or upload to resume. When public setup or export instructions apply, include the relevant official link from this section or current official docs. For private facts, ask the owner for the specific shareable evidence instead. Never invent tools or data, request keys in chat, or default to buying API access. Use secure setup only if the client supports it; get approval before switching providers, spending, or retrying billable work.

- **Minimum input:** One product or category URL, its market and a dated storefront capture. For offer review, identify the variant; with page evidence alone, audit only visible facts.
- **Optional upgrades:** Variant-matched markup and a merchant feed enable parity checks; official validator output and comparable marketplace rows support separate checks.
- **Without a connector:** Paste a product row and its page facts or upload a redacted catalog export. If you already use Shopify, follow its [product export guide](https://help.shopify.com/en/manual/products/import-export/export-products).
- **Access or quota failure:** Ask the merchant for the relevant authorized export, not admin credentials. Use secure client setup only if supported; do not retry, spend, change feeds or test checkout without approval.
- **Resume with:** URL, SKU or variant, market/currency and capture date, plus the missing page, markup or feed rows for that same offer. Keep unverified current stock and merchant eligibility separate.

## Procedure

1. **Bind products and variants.** Map each page/feed/listing to the actual SKU/variant, seller, market and capture time. Separate product-family from variant URLs and clarify which owns search intent. Preserve unavailable/retired variants, aliases and mapping uncertainty. Do not compare different pack sizes/options as the same offer.
2. **Audit product and catalog discovery.** Review factual title/description, useful original product detail, images/alt, specification clarity, availability, shipping/returns information only when actually supplied, and crawlable category/breadcrumb links. Examine status, canonical, pagination and faceted URLs against real distinct usefulness/duplication; reject blanket noindex or canonical-to-category rules for useful variants. Avoid fixed word counts and invented product benefits/safety claims.
3. **Reconcile visible, markup and feed facts.** Compare name/identifier/price/currency/availability across visible page, JSON-LD and merchant feed using aligned variant/time. Parse syntax separately from semantic agreement. In-stock versus out-of-stock conflict remains a factual defect even if every artifact parses. Unsupported ratings/reviews/aggregateRating are omitted, never filled. Record update-lag hypotheses without treating them as established cause.
4. **Validate consumer eligibility separately.** Check actual required/recommended fields and feature restrictions from current official documentation; record validator/version/date. Product/Offer schema and feed acceptance do not guarantee Shopping/rich-result display. Missing validator report stays not_checked. Merchant account, policy and country restrictions cannot be inferred from markup alone.
5. **Compare marketplace gaps and prices.** Preserve literal queries, engine/platform, organic/paid positions, depth and exact product/seller identities. Normalize currency, tax inclusion, shipping, pack size, availability, promotion dates and region before comparison; if a component is missing report conditional price comparison, not cheapest claim. Provider listing count is not total market share, keyword absence from a capped export is not demand absence, and estimated metrics are not first-party sales.
6. **Respect platform and commerce boundaries.** Use merchant-authorized supplied storefront exports and current platform constraints, not invented API fields or runtime parity. For declared commerce discovery inspect [commerce discovery](references/commerce-discovery.md). Profile/capability presence is not functioning checkout or trust. No purchase, booking, cart mutation, feed upload, admin change or protocol implementation is included.
7. **Prioritize repair and verify.** Queue wrong identity/offer facts and inaccessible important product journeys before presentation improvements. Specify the exact page/feed/template owner, field changes and post-publication readback needed. Compare both visible and machine-readable output for at least each affected variant type; a template example is not catalog-wide validation. Complete with all catalog cohorts, conflicts and unknowns accounted for.

## Output

Catalog/variant map, page/category findings, page-schema-feed reconciliation, comparable market gap table and repair queue. Fields include `sku, variant, url, market, captured_at, visible_fact, schema_fact, feed_fact, conflict, consumer_check, source, marketplace_query, comparable_price_components, missing_data, owner, proposal_or_live`.

## Validation and missing data

Reconcile input products/variants and capped records. Never fabricate missing offer/rating/shipping facts, claim live connector access or infer transaction success. With offline artifacts, return useful factual/technical diagnosis and exact missing merchant/validator evidence. Read access is not permission to change catalog, feeds, checkout or spend on marketplace requests.
