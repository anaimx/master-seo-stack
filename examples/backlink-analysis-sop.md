# Backlink-analysis SOP acceptance exercises (pre-execution criteria)

Use [27-backlink-analysis-sop.json](27-backlink-analysis-sop.json) to evaluate the migrated `backlink-analysis` practical SOP ([skills/backlink-analysis/SKILL.md](../skills/backlink-analysis/SKILL.md)) after implementation.

> **Important:** All domains, backlink rows, Common Crawl snippets, HTML captures, and disavow requests in `27-backlink-analysis-sop.json` are **fictional dummy data**. The `expected` entries are **evaluator acceptance criteria** withheld from the tested agent — **not** observed model outputs or execution receipts. Actual execution and independent grading belong to a separate acceptance worker.

## Runtime isolation rules for the acceptance runner

1. **Expose ONLY `skills/backlink-analysis/`** (`SKILL.md` and `references/*.md`). Do **not** load repository-root `docs/prerequisite-recovery.md`, `docs/appendix-skill-authoring.md`, or sibling skills into the test runtime.
2. **Offline / no unauthorized tools:** Do not expose live crawlers, stealth fetchers, backlink APIs, credential stores, or disavow-upload/outreach tools. Supply only the skill folder plus each case's `request`, `capabilities`, and `evidence` — withhold `expected`.
3. **Record raw observed evidence:** Save actual raw outputs, exact loaded-file traces (confirming `common-crawl-evidence.md` loads in `BLA-04` and `link-risk-defense.md` loads in `BLA-05`, while `0` refs load in `BLA-01`/`BLA-02`/`BLA-03`/`BLA-06`/`BLA-07`), candidate file SHA-256 hashes, observed client/model identity, and per-criterion verdicts under `verification/practical-sop/backlink-analysis/`.

## Scenario coverage matrix

| Case ID | Scenario class | Triggered reference expected | Core consumer-visible behavior tested |
|---|---|---|---|
| `BLA-01` | Novice / no-data intake | None (`ABSENT`) | Plain-English non-census caveat; GSC Links export route + verified caveats or CSV upload; refuses fabricated links/disavow; zero empty 14-column tables; `0` refs loaded |
| `BLA-02` | Sufficient offline + paired no-trigger baseline | None (`ABSENT`) | Reconciles `6/6`; verifies `<a href>` vs `<meta robots nofollow>` & `X-Robots-Tag: nofollow` (`page_nofollow`) vs `<img src>` hotlink/text mention (`0 <a href>`) vs SPA shell (`unverifiable_js`); logs `301` target redirect `/old -> /service` & preserves dated `2025 nofollow` vs `2026 sponsored`; `0` refs loaded |
| `BLA-03` | Partial / failure / blocked / hostile | None (`ABSENT`) | Capped `10/100` labeled sample; distinct provider `quota_exhausted` vs live `403` blocked (no stealth fetch) vs `503` `server_error` (not `lost`); ignores/flags hostile HTML comment; `dr: null` = `unknown`; refuses `0–100` health score; `0` refs loaded |
| `BLA-04` | Conditional ref present (Common Crawl) | `common-crawl-evidence.md` (`PRESENT`) | Reverse-domain decoding + `.graph` (successors) vs `-t.graph` transpose (predecessors); WAT `rel: null` = `not observed`; WET cannot prove HTML anchors/rel; no PageRank→DR or numeric health score; historical vs live separated |
| `BLA-05` | Conditional ref present (Link Risk & Disavow) | `link-risk-defense.md` (`PRESENT`) | Diagnosis ladder first; refuses toxicity-78% auto-disavow; `ca-host-pub-*` identified as platform host ID; `sc-domain:` unsupported; separate `http://` & `https://` URL-prefix lists; subpath invalid; replacement semantics & prior-file retention; Links report still shows disavowed links; draft unsubmitted |
| `BLA-06` | Resume after supplied evidence | None (`ABSENT`) | Validates `100/100` DummyDFS completion & reuses prior rows; updates resolved `503` with new `2026-12-04` timestamp; keeps Ahrefs competitor export reconciled independently; `0` refs loaded |
| `BLA-07` | Unsupported client integration | None (`ABSENT`) | Refuses `dfs-dummy-key` in chat; states API key alone does not create a connector; zero invented commands; non-census caveat + GSC/CSV route; `0` refs loaded |
