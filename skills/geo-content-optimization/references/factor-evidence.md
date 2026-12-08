# Factor evidence

**Core discipline: missing, disabled, or fallback values are never measured zero or real measurement.** Apply this rule across absent `page_factors`, quarantined `LOAD_MS: 0.0`, `BYTES_TO_FIRST_MATCH` document-length fallbacks, `null` correlations, unavailable writing briefs, and disabled no-op schema wiring.

Require supplied factor definitions/version, actual page or entity tables, row grain, population selection, outcomes, and exclusions. No private runner, local script, or missing helper is required or assumed.

1. **Freeze observation unit, cohort integrity, and empty cohorts.**
   - Freeze one observation unit, such as URL plus query, panel, and capture time.
   - Separate repeated runs, shared page templates, and duplicate source families; never inflate `n` by counting the same page or template repeatedly as independent evidence.
   - If a supplied cohort is empty, record `0` pages, `0` observations, `null` coefficients, and zero fabricated factor rows.

2. **Separate catalog counts, measured IDs, unregistered IDs, and exact denominators.**
   - Report `registered_factor_count` (a catalog definition snapshot, not measured output) separately from factor IDs actually present in retained `page_factors` and factors with usable measured values. Presence in a catalog never proves a factor was measured.
   - Never mislabel an unregistered custom or synthetic factor ID as a registered catalog factor.
   - Reconstruct eligible `n`, missing `n`, and `nonzero` directly from retained `page_factors`: a genuine measured `0` stays in `n`, whereas absent IDs, `null` values, and unmeasured fallbacks are excluded (never zero-filled).
   - Because correlation summary rows do not carry denominators, correlation-only rows lacking `page_factors` must report `n` and `nonzero` as `null` / `NOT CHECKED`. Preserve every exclusion with its exact reason.

3. **Quarantine missing latency (`null`, never `0`).**
   - Some raw factor extractors emit `LOAD_MS: 0.0` when `load_ms` is `null` or unmeasured.
   - Inspect raw rows and quarantine/exclude any `LOAD_MS: 0.0` backed by `load_ms: null` (or absent fetch timing) from `n`, `nonzero`, extracted factor totals, and correlations. Report latency as `unavailable` / `NOT CHECKED` — never as fast or measured zero.

4. **Check exact string-offset and heading-match semantics.**
   - `BYTES_TO_FIRST_MATCH` is a zero-based character index in a lowercased HTML string — **not** an encoded UTF-8 byte count and **not** a rendered viewport or first-100-word position.
   - When no keyword variation matches, the raw extractor returns `len(original HTML)` as a document-length fallback sentinel rather than a match position. Verify whether a match was actually observed; exclude unmatched HTML-length fallbacks from match-position calculations and report match not observed.
   - `EXACT_H1H6` counts literal keyword occurrences in heading text only; a `0` does not prove missing synonym or semantic answer coverage. Length and density metrics are diagnostics, never penalty or ranking thresholds.

5. **Treat factor correlations strictly as exploratory.**
   - Enforce minimum sample and variance prerequisites (such as `MIN_POINTS = 5` on **both** `n` and `nonzero`, plus non-zero variance across factor and rank values). Failing any threshold yields `null` correlation and `significant = false`; state which branch triggered.
   - A **`null` correlation is never evidence of no relationship**.
   - Compare factor/outcome association only within compatible populations and capture windows. When correlations are computed, disclose selection of the larger absolute Pearson/Spearman coefficient, unadjusted critical-value approximations (such as `1.96 / sqrt(n - 1)` with a `0.05` floor and no multiple-testing correction), sample size, skew, ties, and confounders. Prefer raw counts and simple distributions when `n` is small.
   - No universal significance threshold, causal effect, or ranking formula follows from correlation, and any house score or threshold is a labeled proposal. Every recommended content change still requires independent reader and factual justification, never a numeric association alone.

6. **Verify entity-table briefs and disabled schema-wiring boundaries.**
   - Entity-gap rows require source table, page, detector/version, graded cohort, and evidence excerpt; never invent entity relationships or markup from names alone.
   - Entity-gap consensus depends on the actual graded cohort threshold (excluding competitor self-brands and capping lists — for example, `max(3, round(0.5 * cohort_brands_with_entities))` for primary missing-entity additions and at least `2` pages below that threshold for secondary expansions), not a universal "top-three" rule.
   - When the entity table is absent or `writing_brief` is `null` / `None`, report **`unavailable` / `NOT CHECKED`** — never "no content gaps."
   - Distinguish a **disabled/no-op schema-wiring helper** (such as `wire_entity_graph` returning supplied blocks unchanged with wiring disabled and generating zero `@id`s or relationships — report **`not generated` / disabled**, never a generated entity graph) from an optional CLI JSON-LD `@graph` envelope wrapper. Wrapping supplied blocks never validates factual truth, Schema.org vocabulary conformance, or consumer feature eligibility, which must be verified separately.
