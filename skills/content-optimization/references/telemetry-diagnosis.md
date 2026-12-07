# Telemetry, CTR, decay, and scroll diagnosis

Read this reference **only** when diagnosing CTR underperformance, traffic decay, competing-URL overlap, or GA4 scroll-depth and funnel exports before proposing copy edits. Never blame page copy until measurement hygiene, traffic mix, and instrumentation checks pass.

## 1. Lock matched windows, cohorts, and denominators

1. Compare identical **final** date windows (avoid incomplete/preliminary days) with matched query, `pagePath`, device, country, and campaign/source filters.
2. **Segment before interpreting:** Separate paid campaigns, organic search, and distinct `pagePath` templates so one campaign spike or template anomaly does not distort the page average.
3. **Check for baseline contamination:** In smaller sites or newly launched pages, confirm whether internal team or QA test visits inflate early session and scroll counts.
4. **Search Console export caveats:** Account for row truncation in Search Console exports and Google's documented unavailable-to-zero behavior (where displayed unavailable entries export as `0` and need context before being read as measured zero).
5. **Context-dependent small-sample caution:** State the exact session, click, or impression count upfront. Low-volume windows (such as dozens of sessions) are directional clues at best — never treat small noisy samples as statistically reliable proof of copy drop-off, and do not enforce a single arbitrary universal session cutoff across all sites and contexts.

## 2. Diagnose CTR, decay, and competing URLs

1. **Check external search changes first:** Before rewriting copy for a traffic or CTR drop, inspect intent shifts, SERP feature additions (AI answers, local packs, ads, shopping units), average position changes, and tracking/site changes. Google core-update timing alone is correlation, never proven cause.
2. **Own-high-CTR non-brand comparator (before rewriting titles/descriptions):**
   - Inspect the site's **own** non-brand pages that achieve higher CTR than their average position predicts (filtering out tiny-click noise).
   - **Multi-page pattern rule:** Look for repeatable title/snippet patterns shared across **multiple** outperforming pages — do **not** blindly imitate a single outlier page that only wins high CTR because it ranks for one unique niche model or query.
3. **Competing-URL overlap:** Multiple URLs receiving impressions for similar queries is a **candidate to investigate**, not automatic cannibalization harm. Check whether each URL serves a distinct intent or audience before recommending consolidation or title changes.

## 3. Audit GA4 scroll-depth and funnel instrumentation

Before reading scroll numbers as reader engagement, verify the exact event definition (`scroll` vs `percent_scrolled`), custom-dimension registration date, consent/host/source/device coverage, and whether counts are **event counts** or **user/session denominators**. Flag these five instrumentation traps explicitly:

1. **Non-backfilling custom dimensions:** GA4 custom dimensions only record data **from the date they are registered onward** — earlier dates in a window lack those values. Never treat pre-registration gaps as zero scrolling.
2. **`(not set)` and Enhanced Measurement 90% double-counting:** Default GA4 Enhanced Measurement fires a 90% `scroll` event without custom `percent_scrolled` values, producing `(not set)` rows alongside custom 25/50/75/90% triggers and distorting totals.
3. **Cumulative milestone overlap:** Scroll thresholds (25%, 50%, 75%, 90%) are cumulative — a reader reaching 90% also fires 25%, 50%, and 75%. Never sum milestone counts or treat them as mutually exclusive cohorts.
4. **Missing or inverted milestones = degraded collection:** If intermediate milestones are missing or a deeper milestone exceeds a shallower one (for example, `75% > 50%` or `90% > 75%`), classify the dataset as **degraded collection** — not measured reader drop-off.
5. **Subpage template script gaps & high-scroll/low-conversion cross-checks:** Verify whether custom scroll tracking fires across all subpage templates (not only the homepage). Where scroll depth is high but form submissions are low, inspect form visibility, field friction, offer mismatch, or broken submission events before rewriting the top headline.

## 4. Map scroll bands to confirmed rendered DOM sections

1. Translate scroll percentages (`25%`, `50%`, `75%`, `90%`) into actual page sections **only** when a confirmed rendered DOM section map or viewport layout is supplied.
2. If rendered section positions are not supplied, mark section-band attribution **`NOT CHECKED`** — never guess which paragraph sits at 25% or 50% scroll depth.

## 5. Run the Hypothesis-Challenge Protocol

When an owner or stakeholder supplies a pre-existing assumption (for example, *"visitors leave because our hero headline is too long"*), test it directly against the measurement audit and assign one explicit verdict:

- **`Supported`** — Clean, sufficient data directly aligns with the hypothesis and rules out obvious tracking/mix confounders.
- **`Partly right, wrong cause`** — A real symptom exists, but evidence points to a different mechanism (such as traffic mix, form placement, or offer mismatch rather than headline length).
- **`Unsupported`** — Small sample size, degraded instrumentation, unverified section layout, or contradicting data prevents confirming the assumption.

## 6. Scoped copy action and causal limit

Propose the smallest targeted copy or title experiment **only** where evidence is clean and actually points to copy (for example, testing a title structure grounded in multiple high-CTR own-site pages). Record the post-live comparison window and active confounders, and state plainly that before/after metric movement shows **association, not proven causal uplift**.
