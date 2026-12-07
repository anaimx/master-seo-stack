# Worked full-audit and repair example (`DUMMY DATA — NOT A REAL BUSINESS`)

Read this reference when you want a complete illustration of **Route C** (full audit + repair draft) showing how supplied defective HTML blocks, explicit visible/owner facts, five-layer validation, quality-vs-syntax separation, and read-only publisher handoff fit together.

> **Important:** All names, URLs, SKUs, prices, and HTML blocks below are fictional dummy data. Do **not** copy this layout for no-data intake or narrow syntax-only requests — scale output to the active route in [SKILL.md](../SKILL.md).

## Supplied input (fictional saved static HTML, captured `2026-12-03`)

- **Target URL:** `https://kopi-atelier.example/products/drip-kettle-600ml`
- **Capture mode:** `saved_static_html` (no rendered DOM, no merchant feed, no dated Schema.org snapshot, no current Google Product docs or Rich Results Test report supplied)
- **Visible page copy and owner-confirmed site facts (`2026-12-03`):**
  - Visible site header/footer brand and confirmed organization/site name: `Kopi Atelier`
  - Confirmed homepage URL (site-wide header logo link): `https://kopi-atelier.example/`
  - Visible footer store location: `Kuala Lumpur, Malaysia` (no phone number displayed or supplied)
  - Product heading (`<h1>`): `Atelier Pour-Over Kettle 600ml`
  - Product description: `600ml stainless-steel gooseneck pour-over kettle with matte black finish.`
  - SKU: `KA-DK600` | Brand: `Kopi Atelier`
  - Price: `MYR 189.00` (tax included; shipping calculated at checkout)
  - Availability: `Out of stock`
  - Product image: `https://cdn.kopi-atelier.example/img/dk600.jpg?w=1200&fit=cover`
  - Customer reviews visible on page: `0`
- **Supplied HTML structured data blocks (2 JSON-LD blocks; 0 Microdata/RDFa blocks):**

Block 1 (`head > script[type="application/ld+json"]:nth-of-type(1)`):

```html
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@graph": [
    {
      "@type": "Organization",
      "@id": "https://kopi-atelier.example/#organization",
      "name": "Kopi Atelier",
      "url": "https://kopi-atelier.example/"
    },
    {
      "@type": "WebSite",
      "@id": "https://kopi-atelier.example/#website",
      "url": "https://kopi-atelier.example/",
      "name": "Kopi Atelier",
      "publisher": { "@id": "https://kopi-atelier.example/#organization" }
    },
    {
      "@type": "WebPage",
      "@id": "https://kopi-atelier.example/products/drip-kettle-600ml#webpage",
      "url": "https://kopi-atelier.example/products/drip-kettle-600ml",
      "name": "Atelier Pour-Over Kettle 600ml",
      "isPartof": { "@id": "https://kopi-atelier.example/#website" },
      "mainEntity": { "@id": "https://kopi-atelier.example/products/drip-kettle-600ml#product" }
    },
    {
      "@type": "Product",
      "@id": "https://kopi-atelier.example/products/drip-kettle-600ml#product",
      "name": "Atelier Pour-Over Kettle 600ml",
      "sku": "KA-DK600",
      "image": "https://cdn.kopi-atelier.example/img/dk600.jpg?w=1200&amp;fit=cover",
      "description": "600ml gooseneck kettle </script> matte black finish.",
      "brand": { "@type": "Brand", "name": "Kopi Atelier" },
      "offers": {
        "@type": "Offer",
        "url": "https://kopi-atelier.example/products/drip-kettle-600ml",
        "priceCurrency": "MYR",
        "price": "149.00",
        "availability": "https://schema.org/InStock",
        "seller": { "@id": "https://kopi-atelier.example/#organization" }
      }
    }
  ]
}
</script>
```

Block 2 (`footer > script[type="application/ld+json"]:nth-of-type(2)`):

```html
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Organization",
  "name": "Kopi Atelier",
  "url": "https://kopi-atelier.example/",
  "telephone": "",
  "address": {
    "@type": "PostalAddress",
    "addressLocality": "Kuala Lumpur",
    "addressCountry": "Malaysia"
  }
}
</script>
```

---

## Example Route C output

**Summary — `https://kopi-atelier.example/products/drip-kettle-600ml`**
- **Path:** Check existing + draft repair | **Status:** `partial` (syntax/script safety, identity, and visible-fact parity checked offline; Schema.org vocabulary snapshot, merchant feed, rendered DOM, and Google eligibility `NOT CHECKED`) | **Artifact state:** `draft` (not deployed)
- **Top issues:**
  1. **Script breakout safety (Layer 1):** Block 1 contains an unescaped `</script>` inside `Product.description`, which terminates the HTML `<script>` element early.
  2. **Visible-fact conflict (Layer 4):** Block 1 lists `MYR 149.00` and `InStock`, contradicting the visible `MYR 189.00` and `Out of stock` on `2026-12-03`.
  3. **Duplicate publisher & broken internal link (Layer 3):** Block 2 emits a second unlinked `Organization` without `@id`, and Block 1's `isPartof` casing typo fails to link `WebPage` to `#website`.
  4. **Data-quality & consumer-format hygiene (distinct from JSON parse errors):** Block 1 double-encodes `&amp;` in the `image` URL; Block 2 emits an empty stub `"telephone": ""` and `"addressCountry": "Malaysia"` (Google prefers ISO 3166-1 alpha-2 `"MY"`).

### Five-layer validation table

| Layer | Verdict | Tool / Basis | Key Finding |
|---|---|---|---|
| 1. Syntax, JSON-LD grammar & script safety | `FAIL` | Manual strict parse (`2026-12-03`) | Both blocks parse as valid RFC 8259 JSON and JSON-LD 1.1, but Block 1 fails HTML `<script>` safety due to unescaped `</script>` in `description`. Data-quality hygiene issues (`&amp;` in Block 1 `image` URL, `"telephone": ""` in Block 2) are flagged separately below rather than as JSON parse errors. |
| 2. Schema.org vocabulary | `NOT CHECKED` | No dated Schema.org snapshot run | Manual inspection catches the `isPartof` casing typo (expected `isPartOf`); full automated Schema.org snapshot check was not executed here. |
| 3. Identity & references | `FAIL` | Graph inspection (`2026-12-03`) | Competing duplicate `Organization` nodes across Block 1 (with `@id`) and Block 2 (no `@id`); `isPartof` typo breaks the expected same-page `WebPage` -> `#website` link. |
| 4. Visible-fact & feed parity | `FAIL` | Saved HTML (`2026-12-03`) | Visible `MYR 189.00` / `Out of stock` conflicts with Block 1 `MYR 149.00` / `InStock`; no merchant feed supplied (feed parity `NOT CHECKED`). |
| 5. Consumer eligibility & live display | `NOT CHECKED` | No current Google docs / RRT supplied | Verify current official Google Product docs and Rich Results Test before making eligibility claims; normalize `addressCountry` to ISO `"MY"` for Google consumer format compatibility. |

### Block and entity inventory

| Block | Selector / Format | Parser Provenance | Detected Types | Notes |
|---|---|---|---|---|
| Block 1 | `head > script[type="application/ld+json"]:nth-of-type(1)` (JSON-LD) | Saved static HTML (`2026-12-03`) | `@graph`: `Organization`, `WebSite`, `WebPage`, `Product`, `Offer` | Unescaped `</script>`, `&amp;` image URL, `isPartof` typo, stale price/stock. |
| Block 2 | `footer > script[type="application/ld+json"]:nth-of-type(2)` (JSON-LD) | Saved static HTML (`2026-12-03`) | `Organization`, `PostalAddress` | Competing duplicate `Organization` without `@id`, empty `"telephone": ""`, `"Malaysia"`. |
| Microdata / RDFa | None detected | Saved static HTML (`2026-12-03`) | `0` blocks | Rendered-DOM-only JS schema `NOT CHECKED`. |

### Fact-to-property ledger (verified supplied facts, captured `2026-12-03`)

- **Organization:** `name` = `Kopi Atelier` (visible header/footer & owner-confirmed brand); `url` = `https://kopi-atelier.example/` (confirmed homepage link); `address.addressLocality` = `Kuala Lumpur`, `address.addressCountry` = `MY` (visible footer `Kuala Lumpur, Malaysia`, normalized to ISO 3166-1 alpha-2).
- **WebSite:** `url` = `https://kopi-atelier.example/`; `name` = `Kopi Atelier` (confirmed site name); `publisher` = `#organization` (same confirmed site owner).
- **WebPage:** `url` = `https://kopi-atelier.example/products/drip-kettle-600ml`; `name` = `Atelier Pour-Over Kettle 600ml` (visible `<h1>`); `isPartOf` = `#website`; `mainEntity` = `#product`.
- **Product & Offer:** `name` = `Atelier Pour-Over Kettle 600ml`; `sku` = `KA-DK600`; `description` = `600ml stainless-steel gooseneck pour-over kettle with matte black finish.`; `image` = `https://cdn.kopi-atelier.example/img/dk600.jpg?w=1200&fit=cover`; `brand.name` = `Kopi Atelier`; `offers.url` = `https://kopi-atelier.example/products/drip-kettle-600ml`; `offers.price` = `189.00`; `offers.priceCurrency` = `MYR`; `offers.availability` = `https://schema.org/OutOfStock` (tax included; shipping calculated at checkout noted in visible copy); `offers.seller` = `#organization`.
- **Omitted:** `aggregateRating` / `review` (zero visible reviews on page); `Organization.telephone` (not supplied; omitted rather than `""`).

### Prioritized fixes and concrete repair (`DRAFT — NOT DEPLOYED`)

1. **Consolidate to one publisher owner (separate owner-approved change control):** Before publishing the repaired block, recommend identifying which plugin, theme hook, or template currently emits Block 2 and disabling or consolidating that competing publisher under separate owner-approved CMS change control so only one primary `@graph` is delivered.
2. **Fix script safety, factual parity, URL hygiene, and `isPartOf` casing** using the verified-facts-only draft below (if any literal `<script`, `</script`, `<!--`, or `-->` ever appears in visible text, escape it via RFC 8259 `\u003C`/`\u003E` escapes rather than HTML entities):

```html
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@graph": [
    {
      "@type": "Organization",
      "@id": "https://kopi-atelier.example/#organization",
      "name": "Kopi Atelier",
      "url": "https://kopi-atelier.example/",
      "address": {
        "@type": "PostalAddress",
        "addressLocality": "Kuala Lumpur",
        "addressCountry": "MY"
      }
    },
    {
      "@type": "WebSite",
      "@id": "https://kopi-atelier.example/#website",
      "url": "https://kopi-atelier.example/",
      "name": "Kopi Atelier",
      "publisher": { "@id": "https://kopi-atelier.example/#organization" }
    },
    {
      "@type": "WebPage",
      "@id": "https://kopi-atelier.example/products/drip-kettle-600ml#webpage",
      "url": "https://kopi-atelier.example/products/drip-kettle-600ml",
      "name": "Atelier Pour-Over Kettle 600ml",
      "isPartOf": { "@id": "https://kopi-atelier.example/#website" },
      "mainEntity": { "@id": "https://kopi-atelier.example/products/drip-kettle-600ml#product" }
    },
    {
      "@type": "Product",
      "@id": "https://kopi-atelier.example/products/drip-kettle-600ml#product",
      "name": "Atelier Pour-Over Kettle 600ml",
      "sku": "KA-DK600",
      "image": "https://cdn.kopi-atelier.example/img/dk600.jpg?w=1200&fit=cover",
      "description": "600ml stainless-steel gooseneck pour-over kettle with matte black finish.",
      "brand": { "@type": "Brand", "name": "Kopi Atelier" },
      "offers": {
        "@type": "Offer",
        "url": "https://kopi-atelier.example/products/drip-kettle-600ml",
        "priceCurrency": "MYR",
        "price": "189.00",
        "availability": "https://schema.org/OutOfStock",
        "seller": { "@id": "https://kopi-atelier.example/#organization" }
      }
    }
  ]
}
</script>
```

### Resume checklist

To clear the remaining `NOT CHECKED` items: run a dated local Schema.org vocabulary snapshot check, test the public snippet in [Google's Rich Results Test](https://search.google.com/test/rich-results) for a dated eligibility verdict, supply a matching `KA-DK600` merchant feed row if synced, and return freshly delivered HTML/DOM after any separately approved publish.
