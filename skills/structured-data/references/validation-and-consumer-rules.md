# Validation layers, offline checks, and consumer rules

Read this reference when running offline Schema.org vocabulary validation, evaluating Google rich-result eligibility or deprecations, checking strict consumer value formats, or handling Rich Results Test and `validator.schema.org` limits.

## 1. Separate what offline checks can and cannot prove

| Check | Valid offline with dated supplied inputs? | Requires current official docs or authorized live tools? | Honest status when live docs or tools are unavailable |
|---|---|---|---|
| Strict RFC 8259 JSON syntax (trailing commas, `NaN`/`Infinity`) & JSON-LD 1.1 document grammar (unique keys; single node object, `@context`/`@graph` map, or valid top-level array of node objects; scalar roots rejected; empty block / `[]` empty/no-entity) | Yes | No | `PASS`, `FAIL`, or `NO RESULT (empty/no-entity)` |
| HTML `<script>` embedding safety (unescaped `<script`, `</script`, `<!--`, `-->`) | Yes | No | `PASS` or `FAIL` |
| Data-quality & encoding hygiene (unreplaced placeholders, unintended empty string `""` stubs, unintended `&amp;` double-encoding in URLs/names, accidental Markdown artifacts — preserving meaningful literal text) | Yes | No | `PASS` or quality `WARN`/`FAIL` (not a JSON parse error) |
| `@graph` container rules, `@context` inheritance, unique `@id`, broken internal `@id` detection (distinct from valid external/cross-page absolute `@id` node references) | Yes (local graph) | External `@id` target dereferencing requires live check | `PASS` or `FAIL` locally; external `@id` targets `NOT CHECKED` unless verified |
| Runtime template expressions (`<?php`, `{{...}}`, `{JSON.stringify(...)}`) | Yes (detection) | Delivered HTML required to validate rendered output | `NOT CHECKED (runtime template expression)` |
| Visible-fact and merchant-feed parity | Yes (using dated capture + feed) | Authorized live capture only if no current capture exists | Complete for capture date; live state `NOT CHECKED` |
| Schema.org vocabulary spelling/IRI existence (hard errors on unknown or misspelled Schema.org terms, respecting permitted external extensions) and open-world `domainIncludes`/`rangeIncludes` hints (advisory warnings, distinct from Layer 5 consumer requirements) | Yes *if* checked against a dated local Schema.org snapshot (for example, `schemaorg-current-https.jsonld`) | Otherwise requires live Schema.org lookup or a single human-paced validator check | `NOT CHECKED (no vocabulary check run)` |
| Current Google or Bing rich-result eligibility, deprecations, and required fields | **No** (consumer rules change; static tables drift) | **Yes** — current official docs and/or dated validator report | `NOT CHECKED (current consumer rules unavailable)` |
| JS-injected structured data and collapsed client-rendered copy | **No** (from static raw HTML alone) | **Yes** — supplied rendered DOM export or authorized browser render | `NOT CHECKED (rendered DOM not supplied)` |
| Live indexing, Search Console Enhancements, Manual Actions, and post-deploy readback | **No** | **Yes** — Search Console export/URL Inspection and freshly delivered DOM | `NOT CHECKED (live delivery / Search Console unverified)` |

## 2. Rights and provenance boundaries for Schema.org

- Cite [Schema.org](https://schema.org/) as an external reference; do not bundle or copy its CC BY-SA 3.0 vocabulary distributions or example libraries into this skill or client deliverables. Note that Schema.org vocabulary/documentation terms differ from its website software license.
- Schema.org vocabulary validity never obligates any search engine to index, read, or display a rich result.

## 3. Offline Schema.org validation traps and calibration

### Hard rate-limit and access rules
- **Never batch-POST to `validator.schema.org`.** Automated POST loops trigger IP-scoped HTTP 429 or 405 `google.com/sorry` blocks that affect subsequent manual checks from the same network.
- Validate bulk or repeated drafts offline against a dated local Schema.org JSON-LD vocabulary snapshot (`schemaorg-current-https.jsonld`) or a local schema checker, reserving `validator.schema.org` for at most a single human-paced sample of public content.
- **Never bypass anti-bot challenges or login walls.** If Google's [Rich Results Test](https://search.google.com/test/rich-results) Code mode presents a Google sign-in modal, stop and hand the user a clean, paste-ready `<script type="application/ld+json">` file/block to test while signed in (public or owner-permitted content only).

### Known offline checker failure modes
When auditing output from a local or custom Schema.org validator, guard against these silent bugs:

1. **Bare-IRI silent skip:** If a validator expects full IRIs (`https://schema.org/Product` or `http://schema.org/Product`) while input uses bare names (`"Product"`), a buggy checker may skip every node and falsely print zero errors.
2. **Plain `Text` in an object-expected slot (open-world hint vs consumer rule):** Under Schema.org's open-world data model, `domainIncludes` and `rangeIncludes` are advisory expectations — plain `Text` values where a `Person` or `Organization` is expected (for example, `"author": "Amina Rahman"` or `"publisher": "Example Brand"`) and multi-type or permitted external-extension combinations are **not** automatically invalid Schema.org. Surface them as advisory warnings / disambiguation improvements in Layer 2, and escalate to a hard failure only when a specific target consumer in Layer 5 requires a structured object or `@id` reference. Always verify exact type/property spelling and IRI before reporting missing vocabulary.
3. **Internal vs external `@id` resolution:** Check local `@id` uniqueness (no conflicting definitions sharing the same `@id`) and flag broken expected internal/same-page references (such as fragment typos like `#orgnization` vs `#organization` or missing same-page linked nodes). Do **not** treat a legitimate external or cross-page absolute `@id` node reference (such as `{"@id": "https://example.com/about#organization"}`) as automatically invalid or dangling merely because no local node defines it — open-world IRI node references are valid JSON-LD 1.1; mark external target resolution `NOT CHECKED` unless verified, and handle any consumer expectation for inline properties on the current page separately in Layer 5.
4. **HTML `<base href>` URL grounding:** When checking relative URLs or comparing JSON-LD URLs against HTML `href`/`src` links, resolve relative HTML paths against any `<base href>` element before claiming a mismatch.
5. **Empty-run `errors=0` bug:** An empty file, unmatched selector, or template-only script block must report `NO RESULT` or `NOT CHECKED`, never `PASS` with `0 errors`.
6. **Placeholder collision on shared `@id`:** Do not let a shared placeholder `@id` (such as `#item` reused across blocks) merge unrelated nodes or mask missing properties.
7. **Negative-control verification:** Before trusting a custom or newly configured local checker, run at least one deliberate invalid control (an invented `@type`, an unknown property, and a broken JSON block) and confirm the checker fails on all three.
8. **Calibrate by error class, not raw count:** Group repeated template errors by root cause/error class rather than comparing raw error counts across different tools or versions. Always record the validator name, version, vocabulary snapshot date, and run date.

## 4. Strict Google value formats and JS rendering caveats

Even when Schema.org allows broad `Text` or loose formatting, Google Search consumers enforce stricter formats on key fields:

- **`addressCountry`:** Use two-letter ISO 3166-1 alpha-2 codes (`"US"`, `"MY"`, `"GB"`) rather than `"USA"` or full country names like `"Malaysia"`.
- **ISO 8601 dates and timezone offsets:** Include accurate timezone offsets (accounting for daylight saving time where applicable) on `datePublished`, `dateModified`, `startDate`, and `priceValidUntil` rather than hardcoding one static offset year-round.
- **`BreadcrumbList` traps:**
  - Labels must come from visible `<h1>` or real site navigation text — never `<title>` tags or URL slugs.
  - `position` must start at `1` in DOM order.
  - Every non-final `ListItem` must include a valid absolute `item` URL.
  - Keep one primary breadcrumb trail per page unless the page genuinely belongs to multiple visible navigation paths.
  - Note that Google simplified mobile breadcrumb display on `2025-01-22` (desktop-focused rich result display); verify current display rules in official docs before setting expectations.
- **Co-typed `VideoGame`:** When marking up a video game for Google Software App eligibility, co-type `VideoGame` alongside `SoftwareApplication` or `MobileApplication` where applicable and check current per-type requirements.
- **JavaScript-generated `Product` and dynamic content caveat:**
  - Google's [JavaScript structured data guide](https://developers.google.com/search/docs/appearance/structured-data/generate-structured-data-with-javascript) warns that dynamically generating `Product` markup with JavaScript can reduce Shopping crawl frequency and reliability for fast-changing prices and availability. Prefer initial server-rendered HTML for time-sensitive `Product` and `Offer` markup.
  - Collapsed accordions or client-rendered detail sections (such as tabbed specs or lazily expanded FAQs) require rendered DOM or authorized capture before certifying visible-fact parity.

## 5. Checking current consumer eligibility and deprecations

Consumer rich-result policies change frequently. **Treat every dated checkpoint below as a prompt to verify current official docs, never as permanent policy:**

1. **Verify Google's live docs before claiming eligibility:** Check the [Google Search Gallery](https://developers.google.com/search/docs/appearance/structured-data/search-gallery), the relevant per-type guide, and [Google Search Documentation Updates](https://developers.google.com/search/updates).
2. **Known historical drift traps (verified against official Google docs on `2026-12-03/04 UTC` — re-verify when live):**
   - **`FAQPage`:** Google retired FAQ rich results for all sites starting `2026-05-07` and removed the FAQ structured data guide in June 2026 (replacing older August 2023 government/health restriction rules). `FAQPage` remains valid Schema.org vocabulary, but do **not** promise Google FAQ rich results. When auditing existing `FAQPage` markup, report it proportionally as valid vocabulary with retired Google SERP feature support rather than an urgent error unless it hijacks another node (such as `#webpage`) or contradicts visible content.
   - **`Article`:** As of `2026-09-08 UTC`, Google's Article guide states there are no strictly required properties (instead, include the recommended properties that fit the page). Older local tables claiming mandatory `headline`/`image`/`datePublished` are outdated — verify the live guide.
   - **`SoftwareApplication`:** As of `2026-09-08 UTC`, Google's Software App guide still lists `name`, `offers.price`, and (`aggregateRating` or `review`) as required properties and `applicationCategory`/`operatingSystem` as recommended, even though some historical Rich Results Test runs observed different error thresholds. Never hardcode either a stale local table or a one-time test quirk as permanent policy; cite both the current official guide and any dated Rich Results Test output separately.
   - **Other retired vs active non-Search consumers:** Distinguish retired Google Search features (`HowTo`, `SpecialAnnouncement`, `CourseInfo`, `EstimatedSalary`, `LearningVideo`, `VehicleListing`, `Practice Problem`) from non-Search or specialized consumers (`ClaimReview` for Fact Check Explorer, `Dataset` for Dataset Search) and still-supported features (`Book Actions`, `QAPage`) by checking current official docs.
3. **Offline fallback when Rich Results Test cannot run:** If current official per-type Google docs are available but Rich Results Test cannot be run (for example, due to a sign-in modal or private page), report honestly either *"missing required property X per current official guide `<URL>`"* or *"documented required properties present per `<URL>`; Google Rich Results Test verdict `NOT CHECKED`"*.
4. **Non-Google consumers (`EVIDENCE_GAP` unless verified):** Do not assume Google's rich-result rules apply identically to Bing, Yandex, or Yahoo. When a user targets another search engine, verify that consumer's current official documentation or mark that consumer's eligibility `NOT CHECKED`.
