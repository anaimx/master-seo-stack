# Factor evidence

Require supplied factor definitions/version, actual page/entity tables, row grain, population selection, outcomes and exclusions. No private runner or missing helper is required or assumed.

1. Freeze one observation unit, such as URL plus query/panel/time. Separate repeated runs, templates and duplicate source families; do not inflate n by counting the same page as independent evidence.
2. For each factor report eligible population, measured n, missing n, nonzero count and units/distribution. Zero is a measured value; missing/failed/unsupported is null. A missing latency factor is unavailable, not fast or zero. Preserve exclusions with reasons.
3. Describe actual computation: exact heading match, text occurrence, selector extraction or supplied entity detection. Verify offsets refer to the real substring; a fallback offset is not a match. Exact heading hits do not prove semantic coverage. Entity rows need source table, page, detector/version and evidence excerpt; do not fabricate entity wiring from names alone.
4. Compare factor/outcome association only within compatible population/measurement windows; disclose sample size, skew, ties, multiple comparisons and confounders. Prefer raw counts and simple distributions when n is weak. No universal significance threshold, causal effect or rank formula follows from correlation. Any house score/threshold is a labeled proposal.
5. Export per-factor definitions, population, measured/missing/nonzero counts, association method if justified and uncertainty. Mark disabled/no-op schema wiring as not generated, not a successful output. Recommendations must also have reader/factual justification, not only a numeric association.
