# Typed tables, sitemaps, logs, text corpora, and public-register joins

Read this reference when the task involves URL decomposition, XML sitemap tables, server-log analysis, weighted text-corpus metrics, regex entity/currency extraction, exact public-register joins, PAA 3-field verification, non-destructive workbook translation, or optional Lighthouse/provider enrichments.

## 1. Non-destructive URL, sitemap, and server-log tables

1. **URL decomposition:** Split URLs into `scheme`, `host`, `path` (and path segments), `query`, and `fragment` **without destructive normalization** (preserve raw URL alongside parsed columns so casing, trailing slashes, and query order remain auditable).
2. **XML sitemap tables:**
   - Preserve sitemap index URL, child sitemap URL, listed `<loc>` URL, raw `<lastmod>` string, and per-file listed counts.
   - Keep missing `<lastmod>` explicitly `null` — never invent or backfill a date.
   - **Listed ≠ live or indexed:** Sitemap inclusion proves only that the XML listed the URL on the capture date, not HTTP 200 status, indexation, or organic traffic.
3. **Server-log tables:**
   - Retain exact timestamp **with timezone**, HTTP method/request path, status code, response bytes, user-agent string, and an explicit count/ledger of **parser errors** (malformed lines stay visible, never silently dropped).
   - **User-agent alone proves no bot identity:** Classify crawlers as *verified bot* only when reverse/forward DNS or official IP-range verification evidence is supplied; otherwise label as *unverified UA claim*.

## 2. Text-corpus weighting, document frequency, and regex spans

1. **Declare corpus rules upfront:** Before counting tokens, state the language(s), stopword list, tokenization rule, regex pattern(s), corpus denominator, and weighting basis. Never silently compare languages or corpora processed under different tokenization or stopword rules.
2. **Separate weighted token share from document frequency:**
   - Preserve stable document IDs `d`, per-document term counts `c(d, t)`, and declared per-document included-token totals `N(d)` computed under the **exact same stopword and token rules**.
   - When document weights `w(d)` are supplied:
     - **Weighted token total** for term `t` = `Σ w(d) · c(d, t)`
     - **Weighted token share** for term `t` = `Σ w(d) · c(d, t) / Σ w(d) · N(d)` (normalize by `Σ w(d) · N(d)` only when reporting weighted token share).
   - **Document frequency (prevalence)** = `(eligible documents containing term t) / (total eligible documents)`.
   - **Never call weighted token share "document prevalence"** (a single long or high-weight document can dominate token share while appearing in few documents).
3. **Regex entity, question, and currency extraction:**
   - Preserve the **exact matched span**, **character/source offset**, **document/record ID**, and **regex pattern** used.
   - A bare currency symbol (such as `$` or `RM`) without explicit market and unit context stays **ambiguous** — never guess USD vs AUD or per-unit vs total price.
4. **Interpret analytic clues honestly:** Term frequency, automated keyphrases, sentiment, syntax, and entity-salience scores are **descriptive analytic clues**, never Google ranking factors or verified customer truth.

## 3. Exact public transaction and register joins

Apply these strict attribution rules when joining catalog or market records to public transaction/registration exports (for example, national vehicle registration or housing datasets):

1. **Exact entity, category, and period keys only:** Join on exact verified maker/model/fuel/category/period keys with an explicit alias ledger when an official mapping is documented. **Never fuzzy-match** badge names, trim codes, or shortened maker strings.
2. **Never allocate grouped totals across individual items:** If a public register groups rows together (such as `"Model X / Model X Hybrid"`), keep the combined row explicitly grouped and **refuse to split** its count across individual models.
3. **Disclose exact date/month coverage:** A partial-year export (for example, `2026-01` through `2026-02`) is a partial-year observation, **never** full-year volume or annualized demand unless explicitly modeled and labeled as an unverified projection.
4. **Separate commercial/fleet channels from consumer retail demand:** Keep corporate, institutional, or fleet registration rows (for example, fleet-channel identifiers such as `Rakan Niaga` in public vehicle registers) cleanly separated from consumer retail counts rather than mixing them into one retail demand proxy.
5. **Isolate future or unreleased entries:** Keep pre-launch, prototype, or unreleased model rows unresolved/separate rather than attributing them to existing live models.
6. **Know the source format boundary:** Public CSV/Parquet bulk downloads are snapshot files, not live OpenAPI endpoints; record file date, schema version, and row counts. Registration counts are **not** search volume, sales intent, or unique buyers.

## 4. PAA 3-field verification and non-destructive workbook translation

1. **People Also Ask (PAA) 3-field separation:** Keep three fields distinct per PAA record: (a) exact question text, (b) expanded answer text, and (c) cited source URL. A question-only list is **not** answer or source evidence. Test **one seed query** to verify field structure before scaling across a list.
2. **Non-destructive workbook translation:** When flagging, filtering, or reconciling rows in a supplied spreadsheet/workbook, **add explicit flag/status columns** (such as `join_status`, `exclusion_reason`, `coverage_note`) rather than deleting source rows. **Never coerce missing or unavailable numeric metrics to `0`** — keep unavailable values `null` / `NOT CHECKED`.

## 5. Optional Lighthouse, video-metadata, and provider enrichments

1. **Lighthouse / lab resource fields:** Keep lab performance fields in a clearly separated layer with exact tool version, device/network throttling, and capture date. Reject obsolete fields (such as legacy PWA scores or deprecated TTI) as current Core Web Vitals, and never treat lab metrics as static-extraction proof.
2. **Paginated video metadata and engagement tables:** Preserve source video/channel IDs, metric definitions, observation window, pagination cursors, and fetch status — never infer search ranking effects from engagement counts.
3. **Third-party provider payload traps:**
   - An `HTTP 200` JSON response from a search/SERP API can still carry an embedded `"error"` field — inspect payload status, not HTTP code alone.
   - Simplified Markdown/summary views often omit structured JSON fields present in the raw payload.
   - Sandbox or dummy API responses are **not** live production data.
   - Historical API or social-endpoint documentation is **not** proof of current endpoint availability, pricing, or access in this session.
