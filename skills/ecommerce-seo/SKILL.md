---
name: ecommerce-seo
description: Audit product, category, offer and marketplace search evidence with variant-level factual reconciliation.
---

# Ecommerce SEO

## Required inputs

Require catalog/URL inventory, SKU/variant identifiers, markets/currencies, actual product/offer facts with validity times, supplied storefront/feed/schema evidence and allowed operations. Optional marketplace/Shopping exports need query/provider/date/depth/caps; platform admin exports need merchant authorization. Current official platform/consumer documentation is required for eligibility or platform-specific claims; a documented Shopify route is not proof of an installed connector.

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
