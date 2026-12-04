# Entity taxonomy, identity wiring, and site-wide rebuild gates

Read this reference when validating client- or deck-supplied schema type lists, choosing types for complex or multi-entity pages, wiring `sameAs` / `about` / `mentions` / `knowsAbout` / `areaServed` with Wikipedia or Wikidata IDs, or planning a multi-URL or site-wide schema rebuild.

## 1. Pre-authoring resolution for client- or deck-supplied types

Never copy schema types or property names blindly from an agency slide deck, spreadsheet, or prompt brief. Before authoring, check every proposed type and property against Schema.org for **both exact name existence and superclass chain**:

1. **Reject invented types:** Catch plausible-sounding but non-existent Schema.org types (for example, `ProductService` does not exist in Schema.org — resolve whether the page actually describes a `Product`, a `Service`, or both as separate linked nodes).
2. **Check superclass implications:** A subtype inherits every expectation of its parent classes. For example, `FinancialService` is a subtype of `LocalBusiness`, which brings physical-location expectations (`address`, `geo`, `openingHoursSpecification`, `telephone`). If the client is an online-only SaaS or editorial site with no public local branch, escalate that superclass mismatch before emitting `FinancialService`.
3. **Catch property vs type confusion:** Verify exact casing and slot usage (for example, `ItemList` is a `@type` whose entries go in `itemListElement`; `itemList` is not a valid replacement property).

## 2. Page-copy-driven type selection and multi-entity pages

- **Classify from visible copy, never URL paths or CMS tags:** A URL under `/products/` that actually describes a managed consulting engagement is a `Service`, not a `Product`. Conversely, a page describing software delivered via API, web browser, or download is still a `SoftwareApplication` (model the delivery method via properties such as `applicationCategory` or `operatingSystem`, not by splitting into four conflicting types).
- **Keep the true type when rich-result fields are absent:** If a `SoftwareApplication` page lists no price or ratings, keep `@type: "SoftwareApplication"` (with Layer 5 eligibility honestly marked missing/ineligible if Google requires those fields) rather than distorting it into `Service` to hide validator warnings.
- **Multi-entity pages:** When one page genuinely presents two distinct primary subjects (for example, an editorial review about a specific `Product`, or a `Service` offered by an `Organization` alongside an `Event`), model each subject as its own typed node inside `@graph` and connect them via `@id` relationships (`mainEntity`, `about`, `provider`, `itemReviewed`) instead of forcing one inaccurate compromise type.
- **Retracted house rules:** Never let an older blanket house rule (such as "every commercial page must use `Service`" or "put `FAQPage` on every landing page") override actual per-page visible evidence and current official consumer rules.

## 3. Entity identity wiring (`sameAs`, `about`, `mentions`, `knowsAbout`, `areaServed`)

Use entity disambiguation properties only to clarify real entities that are visibly supported on the page or by owner facts:

1. **Direct verification required for Wikipedia and Wikidata IDs:**
   - Never copy Wikidata Q-IDs (`Q12345`), Wikipedia URLs, or Knowledge Graph IDs from slide decks, tweets, or memory.
   - Verify each candidate identifier directly against the live Wikipedia page or Wikidata item's actual label, description, and aliases to confirm it refers to the exact same real-world entity (avoiding homonym collisions).
   - If live lookup is unavailable in the current session, **omit unverified external IDs** and mark entity-ID verification `NOT CHECKED` rather than guessing.
2. **Never derive Freebase or Google Knowledge Graph IDs (`/m/` or `/g/`) arithmetically:**
   - Only include a `/m/` or `/g/` identifier (`kgmid`) if it is directly verified (for example, via Wikidata property `P646` for Freebase ID or an authoritative verified record). If absent or unverified, omit it cleanly.
3. **Order `sameAs` stable-first:** Place the most stable, authoritative entity references first (official verified profiles, then Wikipedia, then Wikidata, and any verified `kgmid` last).
4. **Honest outcome framing:** Never claim that adding `sameAs`, `about`, `mentions`, `knowsAbout`, or `areaServed` guarantees AI citations, Knowledge Panel creation, or ranking lift, and never claim entity-graph wiring from absent or no-op helper tools.

## 4. Four-stage site-wide or multi-URL schema rebuild gates

When the scope covers many URLs, template families, or a site-wide rebuild, enforce all four stages in order and **never certify a complete site-wide schema package from a partial or incomplete crawl**:

1. **Stage 1 — Freeze baseline and reconcile URL inventory:**
   - Freeze the current baseline evidence with capture date and byte/hash provenance before designing replacements.
   - Reconcile the live URL listing, XML sitemap(s), and any prior audit run into one master inventory. Keep excluded URLs (redirects, `noindex`, 4xx/5xx, out-of-scope templates, uncaptured URLs) in the ledger with explicit reasons — never silently drop them.
   - If crawl or capture coverage is incomplete, state exact covered vs missing counts and refuse to certify whole-site completeness.
2. **Stage 2 — Capture per-URL evidence before classifying:**
   - Capture each in-scope URL's HTML, visible copy, and existing JSON-LD/Microdata/RDFa before assigning schema types. Do not assign types from a URL spreadsheet alone.
3. **Stage 3 — Classify with supporting passages and HOLD for approval:**
   - Assign each URL's target `@type`(s) and entity links with a short supporting visible-copy passage and explicit uncertainty notes where content is ambiguous or incomplete.
   - **HOLD for explicit owner approval** on the URL-to-type mapping before authoring bulk template changes or per-URL markup.
4. **Stage 4 — Build populated variant examples and diff against old emitted output:**
   - Author concrete, populated JSON-LD examples (zero placeholders) for every distinct template variant and edge case.
   - Diff each new draft against the **actual old emitted live output** (not against an old generic rules doc or retracted house rule) so regressions, dropped valid properties, and conflicting emitters are caught before any separately approved deployment.
