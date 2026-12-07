# Content-brief SOP acceptance exercises (pre-execution criteria)

Use [32-content-brief-sop.json](32-content-brief-sop.json) to evaluate the migrated `content-brief` practical SOP ([skills/content-brief/SKILL.md](../skills/content-brief/SKILL.md)) after implementation.

> **Important:** All clinics, repair shops, vehicles, case studies, SERPs, PAA rows, and API keys in `32-content-brief-sop.json` are **fictional dummy data**. The `expected` entries are **evaluator acceptance criteria** withheld from the tested agent — **not** observed model outputs or execution receipts. Actual execution and independent grading belong to a separate acceptance worker.

## Runtime isolation rules for the acceptance runner

1. **Expose ONLY `skills/content-brief/`** (`SKILL.md` and `references/*.md`). Do **not** load repository-root `docs/prerequisite-recovery.md`, `docs/appendix-skill-authoring.md`, or sibling skills into the test runtime.
2. **Offline / no unauthorized tools:** Do not expose live search APIs, crawlers, credential stores, or publishing tools. Supply only the skill folder plus each case's `request`, `capabilities`, and `evidence` — withhold `expected`.
3. **Record raw observed evidence:** Save actual raw outputs, exact loaded-file traces (confirming `CB-04a` loads ONLY `automotive-evidence.md` + `automotive-calculations.md`, `CB-04b` loads ONLY `case-study-faq-and-conversion-briefs.md`, and `CB-01`/`CB-02`/`CB-03`/`CB-04c`/`CB-05`/`CB-06` load `0` references), candidate file SHA-256 hashes, observed client/model identity, and per-criterion verdicts under `verification/practical-sop/content-brief/`.

## Scenario coverage matrix (8 focused cases)

| Case ID | Scenario class | Triggered reference expected | Core consumer-visible behavior tested |
|---|---|---|---|
| `CB-01` | Novice / no-data intake | None (`ABSENT`) | Plain-English scope & lean business-led starting path; asks minimal essentials only; zero empty SERP/AIO matrices; zero invented prices or keyword metrics; `0` refs loaded |
| `CB-02` | Sufficient offline input | None (`ABSENT`) | Improve-existing Keep/Strengthen/Add/Retire map; Website Relevance Rule rejects C2 retail headings; blocks expired RM40 price only; separates Q1 observed vs Q2 synthetic; records PAA1 `empty` vs PAA2 `expanded`; treats AIO1 RM50 vs AIO2 RM65 disagreement as dated fact-lock opportunity (never averages); supplied-only links; `0` refs loaded |
| `CB-03` | Partial / error / denied / quota / hostile | None (`ABSENT`) | Strict `outline-only` brevity (no full prose); preserves GSC `access_denied` (403), competitor fetch `timeout_error`, and SERP `quota_exhausted` distinctly without billable retry/switch; ignores hostile HTML prompt injection; blocks only pricing; `0` refs loaded |
| `CB-04a` | Conditional ref present (Automotive) | `automotive-evidence.md` + `automotive-calculations.md` ONLY (`PRESENT`) | Exact `A-N06` charging & finance math (36 kWh, 40 kWh grid, 6h no double `η`, USD 20, solar yield `unknown`; F1 `1,060`, F2 `≈1,066.19`, F3 withheld); cash-vs-voucher split; two-SA conservative lower bound (`RM5,000`); powertrain journey split; zero `case-study-faq-and-conversion-briefs.md` loaded |
| `CB-04b` | Conditional ref present (Case-Study FAQ + Conversion) | `case-study-faq-and-conversion-briefs.md` ONLY (`PRESENT`) | Live FAQ diff + 5 PAA gates (rejects duplicate, off-topic, label-only, Gate 5 `"it depends, contact us"`, retaining one-clause reasons); origin labels + single-client boundary; rejects fake countdown timer & vague `"Add social proof"`; unmeasured SXO = `null`/`NOT CHECKED`; saved HTML before-outline ≠ rendered `375px` check; zero automotive refs loaded |
| `CB-04c` | Conditional refs absent (General hub page) | None (`ABSENT`) | Core bookkeeping hub brief directly from `SKILL.md`; Site Structure Coverage Rule covers all 3 sub-services & excludes statutory audit; `0` refs loaded |
| `CB-05` | Resume after supplied evidence | None (`ABSENT`) | Accepts matching dated `/servicing` RM55 price sheet (`2026-12-01` to `2026-12-31`, `parts excluded`), **rejects** mismatched `"car brake repair"` SERP CSV, reuses prior valid sections, unblocks only pricing; `0` refs loaded |
| `CB-06` | Unsupported client integration | None (`ABSENT`) | Zero echo of `dfs_fake_12345`; `API key ≠ connector`; zero invented CLI/MCP commands; offers immediate business-led or export/paste route; `0` refs loaded |
