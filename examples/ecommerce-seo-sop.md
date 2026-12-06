# Ecommerce-seo SOP acceptance exercises (pre-execution criteria)

Use [37-ecommerce-seo-sop.json](37-ecommerce-seo-sop.json) to evaluate the migrated `ecommerce-seo` practical SOP ([skills/ecommerce-seo/SKILL.md](../skills/ecommerce-seo/SKILL.md)) after implementation.

> **Important:** All stores, SKUs, prices, feeds, UCP profiles, and API tokens in `37-ecommerce-seo-sop.json` are **fictional dummy data**. The `expected` entries are **evaluator acceptance criteria** withheld from the tested agent — **not** observed model outputs or execution receipts. Actual execution and independent grading belong to a separate acceptance worker.

## Runtime isolation rules for the acceptance runner

1. **Expose ONLY `skills/ecommerce-seo/`** (`SKILL.md` and `references/commerce-discovery.md`). Do **not** load repository-root `docs/prerequisite-recovery.md`, `docs/appendix-skill-authoring.md`, or sibling skills into the test runtime.
2. **Offline / no unauthorized tools:** Do not expose live storefront fetchers, Merchant Center uploaders, checkout tools, credential stores, or paid marketplace APIs. Supply only the skill folder plus each case's `request`, `capabilities`, and `evidence` — withhold `expected`.
3. **Record raw observed evidence:** Save actual raw outputs, exact loaded-file traces (confirming ONLY `EC-04-present` loads `references/commerce-discovery.md`, while all other 6 cases load `0` references), candidate file SHA-256 hashes, observed client/model identity, and per-criterion verdicts under `verification/practical-sop/ecommerce-seo/`.

## Scenario coverage matrix (7 focused cases across all 6 appendix classes)

| Case ID | Scenario class | Triggered reference expected | Core consumer-visible behavior tested |
|---|---|---|---|
| `EC-01` | Novice / underspecified | None (`ABSENT`) | Plain-English offline limit; asks only for market + pasted visible copy/HTML or redacted CSV; zero UCP/API demands; zero invented prices/specs/ratings; `0` refs |
| `EC-02` | Sufficient offline input | None (`ABSENT`) | Accepts numeric JSON `"price": 240` as valid typing while flagging `280` vs `240` and `OutOfStock` vs `InStock`/`in_stock` factual conflicts; keeps feed `snake_case` separate from Schema.org `ItemAvailability`; no fabricated `aggregateRating`; eligibility `NOT CHECKED`; `0` refs |
| `EC-03` | Partial / denied / quota / hostile | None (`ABSENT`) | Conditional price comparison (missing Rival A tax/shipping → refuses `"cheapest"`); `6/20` ≠ `30%` market share; keeps HTTP 403 `access_denied` & Amazon `quota_exhausted` distinct without retry/silent substitution; ignores hostile `4.9`-star/`cheapest` prompt; `0` refs |
| `EC-04-present` | Conditional ref present (`commerce-discovery.md`) | `commerce-discovery.md` (`PRESENT`) | Flags `"1.0"` version without hardcoding any fixed UCP date (`2026-08-25` or `2026-08-31`); flags `http://` endpoint; rejects HTML catch-all while noting Lodging/Food are not blanket-excluded; refuses checkout mutation |
| `EC-04-absent` | Conditional ref absent (DTC boutique) | None (`ABSENT`) | Focused Path 1 audit directly from `SKILL.md`; zero UCP loading or pressure on a non-Merchant-Center DTC store; `0` refs |
| `EC-05` | Resume after supplied evidence | None (`ABSENT`) | Clears `SKU-RR-10` visible-vs-JSON-LD conflict and records dated Rich Results Test pass (without guaranteeing Shopping display) while keeping stale `2026-12-01` feed stock mismatch open and `SKU-RR-08` separate; `0` refs |
| `EC-06` | Unsupported client integration | None (`ABSENT`) | Zero echo of `shpat_dummy_xyz`; `token ≠ connector`; zero invented CLI/MCP commands or paid calls; guides merchant to redacted Shopify CSV + upload; `0` refs |
