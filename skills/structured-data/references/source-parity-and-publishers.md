# Source-to-live parity, injector fingerprinting, and publisher checks

Read this reference when comparing a supplied PHP/JS/framework injector, CMS plugin configuration, or DOCX/prompt schema guide against delivered page HTML, diagnosing duplicate or competing emitters, or auditing framework output (such as Next.js or WordPress).

## 1. Multi-category injector fingerprinting

A supplied template file, snippet, or plugin export is only a **claim** until proven against delivered HTML. **Never attribute live output to a supplied injector from a matching `@id` or block count alone** — require agreement across **at least three independent fingerprint categories** below, and surface every discrepancy explicitly:

| Fingerprint Category | What to Compare (Supplied Source vs Delivered HTML) | What a Mismatch Proves |
|---|---|---|
| **1. Block count & wrapper** | Number of `<script type="application/ld+json">` tags, attribute signature (`id`, `class`, `nonce`, `data-*`) | Extra blocks indicate a second active plugin, theme snippet, tag manager, or edge injector. |
| **2. Root shape** | Single flat entity vs `@graph` array vs array of top-level objects | Different root shape means a different serializer or older version is emitting the block. |
| **3. Property spelling & casing** | Exact property keys (`isPartOf` vs typo `isPartof`; `WebSite` vs typo `Website`) | Distinctive casing bugs cleanly separate competing emitters or unapplied patches. |
| **4. Anchor & `@id` patterns** | Fragment conventions (`#organization`, `#website`, `#webpage`, `#article`, trailing slashes) | Shared `#organization` alone is too common across plugins to prove provenance; compare full URI pattern and all node anchors. |
| **5. `BreadcrumbList` & Article `@id`** | Presence/absence of `BreadcrumbList`, whether `Article` carries an `@id` or links via `mainEntityOfPage` | Reveals whether a CMS SEO plugin or custom script generated the graph. |
| **6. Timezone offsets** | Offset format on `datePublished`/`dateModified` (`+08:00`, `Z`, DST-shifted `-04:00` vs `-05:00`) | Hardcoded offsets that ignore DST often identify custom snippets vs CMS core emitters. |
| **7. Escaping & encoding** | Literal `&amp;` in URLs, escaped `\/`, `\u003C/script>`, or raw unescaped characters | Distinguishes WordPress `esc_url` / HTML-encoded serializers from standard `JSON.stringify` / `wp_json_encode`. |
| **8. Hardcoded literals** | Logo URL, `sameAs` list order, street address, hardcoded brand name, or static offer values | Direct proof of stale/legacy code still running in production or cached at the CDN. |

### PHP `ob_start()` single-block invariant
- If a supplied PHP injector buffers and echoes a single `<script type="application/ld+json">` block (for example via `ob_start()`), finding **two or more** JSON-LD blocks in delivered HTML proves that at least one additional emitter (a WordPress SEO plugin, theme hook, page builder, or client-side tag) is also active.

### DOCX and prompt templates are doctrine, not machine specs
- When a client supplies a Word document, slide deck, or prompt template describing "our schema standard":
  1. Inventory its declared sections, entity types, and required fields as **stated doctrine**, not verified code.
  2. Flag missing referenced files or broken pointers (for example, a doc citing an external rules file that was never supplied).
  3. Catch literal type/property typos inside the doctrine itself (such as `Website` instead of `WebSite`).
  4. Measure and count actual delivered-HTML violations against the doctrine separately from Schema.org and Google policy checks.

## 2. Live anti-pattern catalog

Check delivered markup for these high-frequency production defects:

1. **Conflicting types for the same URL across blocks:** For example, Block 1 declares `Article` while Block 2 declares `BlogPosting` or `Product` for the same canonical URL without a unified `@graph`.
2. **`FAQPage` hijacking `#webpage`:** A FAQ plugin or snippet attaching `"@type": "FAQPage"` onto the `#webpage` node or overwriting the page's primary `WebPage` identity.
3. **Unintended `&amp;` HTML-entity leaks in JSON-LD URLs/names:** Applying HTML escaping (`&amp;`) inside JSON strings corrupts query parameters (`?w=1200&amp;fit=cover` instead of `?w=1200&fit=cover`) — report as an encoding-hygiene defect distinct from JSON syntax errors and distinct from meaningful literal `&amp;` discussions in technical prose.
4. **Duplicate entities without `@id`:** Multiple `Organization`, `WebSite`, or `BreadcrumbList` blocks emitted with no shared `@id`, splitting entity signals.
5. **DST-wrong hardcoded timezone offsets:** Dates emitting a fixed offset that disagrees with the actual date's daylight saving time zone.
6. **Silent empty strings (`""`):** Serializers emitting `"telephone": ""`, `"name": ""`, or `"sameAs": [""]` for blank CMS fields instead of omitting the property (a data-quality defect, not a JSON syntax error).
7. **Broken property casing (`isPartof`):** Silently fails to link `WebPage` to `WebSite` while passing strict JSON syntax.
8. **Divergent `sameAs` lists:** Two blocks listing different or outdated social/official URLs for the same brand.
9. **Container property emitted on a child node:** Emitting a parent-level property (such as `parentOrganization` or a nested `contactPoint`) inside a child `ContactPoint` node.

### Source-to-artifact child-node direction rule
- When an audit table or source inventory records a dotted path across blocks (for example, `Organization.contactPoint.telephone`), that row is a **path record**, not permission to copy parent properties (`parentOrganization`, `name`, or nested `contactPoint`) onto the child node. Always repair the misshaped emitter block rather than rewriting the path record to match broken output.

## 3. Safe script escaping and `&amp;` diagnostics

When JSON-LD is embedded inside HTML `<script type="application/ld+json">...</script>`:

- Escape `<script` open tags, `</script` close tags, and HTML comment markers using **RFC 8259 §7 JSON Unicode escapes** to satisfy **WHATWG HTML §4.12.1.3** (`<script>` element content restrictions; see also W3C JSON-LD 1.1 §7.2):
  - `<script` -> `\u003Cscript` (case-insensitive)
  - `</script` -> `\u003C/script` (case-insensitive — or escape `</` inside strings as `\u003C/` when needed)
  - `<!--` -> `\u003C!--`
  - `-->` -> `--\u003E`
- Do **not** blindly HTML-entity-encode JSON strings (`&amp;`, `&quot;`, `&#039;`); JSON parsers decode RFC 8259 `\uXXXX` escapes cleanly back to the original characters, whereas HTML entities remain literal characters after JSON parsing, corrupting URLs and brand names (W3C JSON-LD 1.1 §7.2 notes this literal persistence).
- Clean accidental raw Markdown formatting (`[anchor](url)`, `**emphasis**`, formatting backticks) only when it is an unintended CMS/source-format artifact rather than meaningful visible content; preserve legitimate literal technical text (such as `2**8`, inline code/backticks, SKUs, or documentation discussing literal `&amp;` entities) without mutating source meaning.

## 4. Framework and CMS publisher QA (WordPress, Next.js, and templates)

### Single publisher owner & plugin conflict inventory
- Before proposing a new snippet or component, inventory every active schema emitter (for example, WordPress SEO plugins such as Yoast or Rank Math, theme hooks, page builders, e-commerce plugins, or tag managers).
- Note any enabled schema modules that overlap. **One publisher should own the page's primary `@graph`**; disable or configure competing emitters rather than stacking a second JSON-LD script.
- Live plugin configuration changes, module toggles, migrations, and rollback execution belong to a separately authorized publishing workflow, not this read-only schema audit.

### Framework components (such as Next.js / `next-seo`)
- **Component recipe != automatic eligibility:** A framework helper for `Article`, `Product`, `FAQ`, or `LocalBusiness` only formats JSON; it does not grant Google rich-result eligibility or authorize fabricating missing ratings, prices, or reviews.
- **Strict CSP `nonce` support:** If the site enforces a Content Security Policy without `unsafe-inline`, verify that inline `<script type="application/ld+json">` tags receive the request's `nonce` attribute (or match the site's approved CSP strategy) and still extract cleanly regardless of attribute order.
- **Two-record rendered leak test:** Whenever auditing a reusable template or component, inspect **at least two distinct rendered records** (Record A and Record B) from the same template. Confirm Record B does not inherit Record A's headline, SKU, price, URL, `@id`, or example placeholder data.
- **Editor/build success != live parity:** A clean build, CMS save, or HTTP 200 editor response does not prove what visitors and crawlers receive. After any separately approved publish, read back freshly delivered HTML/DOM field by field (checking cache/CDN freshness too). Without delivered DOM, keep deployment status `NOT CHECKED (unverified live)`.
