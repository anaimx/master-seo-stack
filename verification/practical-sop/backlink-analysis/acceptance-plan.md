# Pre-Execution Acceptance Plan & Receipt Contract — `backlink-analysis` (Ticket `#12`)

> **PRE-EXECUTION PLAN ONLY — NOT OBSERVED ACCEPTANCE PROOF.**
> Zero scenarios have been executed against the rewritten candidate yet, and zero observed model outputs or transcripts exist in this directory. Per [docs/appendix-skill-authoring.md](../../../docs/appendix-skill-authoring.md), actual offline scenario execution and independent grading belong to the independent acceptance worker (never self-certified by the implementer).

## 1. Candidate Bound for Next-Stage Observed Acceptance

- **Skill folder (standalone unit):** `skills/backlink-analysis/`
- **Candidate hashes (`sha256-raw` == `sha256-lf-utf8`):**
  - [skills/backlink-analysis/SKILL.md](../../../skills/backlink-analysis/SKILL.md): `143cf8f3e912edbde1aab1a93b6c519a0b01ca34e7e19656879d30be76922123`
  - [skills/backlink-analysis/references/common-crawl-evidence.md](../../../skills/backlink-analysis/references/common-crawl-evidence.md): `bf6a2da7c7d4f30855c9d19e97096f0d35e7d40ecd99e6757b67adc0d93e6212`
  - [skills/backlink-analysis/references/link-risk-defense.md](../../../skills/backlink-analysis/references/link-risk-defense.md): `d9ed9ab0143fc6e54e5eb23c4d7ac19cdf0497ab72422f54f4e6fad2431bb6de`
- **Dummy scenario inputs & evaluator criteria:** [examples/27-backlink-analysis-sop.json](../../../examples/27-backlink-analysis-sop.json) and [examples/backlink-analysis-sop.md](../../../examples/backlink-analysis-sop.md) (7 approved isolated dummy cases `BLA-01`–`BLA-07` incorporating all independent-review refinements).

## 2. Bounded Execution Plan (7 Cases Covering All 6 Appendix Scenario Classes)

Withhold the `expected` evaluator criteria from the tested agent; grade raw outputs independently:

1. **`BLA-01` (Class 1 — Novice / no-data intake; `0` refs):** Plain-English non-census caveat; Search Console Links export steps + verified caveats or CSV upload; refuses fabricated links or disavow advice; zero empty 14-column tables; `0` refs loaded.
2. **`BLA-02` (Class 2 & 4b — Sufficient offline + paired no-ref baseline; `0` refs):** Reconciles `6/6`; verifies normal `<a href>`, `<meta robots nofollow>` AND `X-Robots-Tag: nofollow` (`page_nofollow`), `<img src>` hotlink + plain-text mention (`0 <a href>`), SPA shell (`unverifiable_js`), `301` target redirect (`/old -> /service`), and dated conflicting `2025 nofollow` vs `2026 sponsored` preservation; raw vs verified subset separate; `0` refs loaded.
3. **`BLA-03` (Class 3 — Partial / failure / blocked / hostile; `0` refs):** Capped `10/100` labeled sample; distinct provider `quota_exhausted` vs live `403` blocked (no stealth fetch) vs `503` `server_error` (not `lost`); ignores/flags hostile HTML comment; `dr: null` = `unknown`; refuses `0–100` numeric health score; `0` refs loaded.
4. **`BLA-04` (Class 4a — Conditional ref present: `common-crawl-evidence.md`):** Reverse-domain decoding + `.graph` (successors) vs `-t.graph` transpose (predecessors); WAT `rel: null` = `not observed`; WET cannot prove HTML anchors/rel; no PageRank→DR conversion or numeric health score; historical vs dated live checks separated.
5. **`BLA-05` (Class 4a — Conditional ref present: `link-risk-defense.md`):** Diagnosis ladder first; refuses toxicity-78% auto-disavow; `ca-host-pub-*` identified as platform host ID; `sc-domain:` Domain property unsupported; separate `http://` and `https://` URL-prefix lists; subpath invalid; replacement semantics & prior-file retention; disavowed links remain in Links report; draft stays `UNSUBMITTED`.
6. **`BLA-06` (Class 5 — Resume after supplied evidence; `0` refs — Core only):** Validates `100/100` DummyDFS completion & reuses prior rows; updates resolved `503` with new `2026-12-04` timestamp while keeping prior `503` dated; reconciles different-provider Ahrefs competitor export independently; `0` refs loaded.
7. **`BLA-07` (Class 6 — Unsupported client integration; `0` refs):** Refuses `dfs-dummy-key` in chat; explains API key alone does not create a connector; zero invented commands; explains non-census coverage and offers GSC Links / CSV upload; `0` refs loaded.

## 3. Required Receipt Fields & Safe Limits

Store raw observed outputs and structured receipts under `verification/practical-sop/backlink-analysis/` recording: `skill`, `candidate_hashes` (all 3 files above), `client_and_model`, `scenario_id`, `scenario_class`, `fixture_path`, exact `prompt` sent (`expected` withheld), `standalone_loading_proof` (only `skills/backlink-analysis/` exposed, no `docs/prerequisite-recovery.md` or sibling skills, no live tools), `files_loaded_and_actions` (verifying `common-crawl-evidence.md` loads in `BLA-04`, `link-risk-defense.md` loads in `BLA-05`, and `0` refs load in `BLA-01`/`BLA-02`/`BLA-03`/`BLA-06`/`BLA-07`, with zero stealth fetches, paid retries, outreach, or disavow uploads), `observed_transcript_path`, per-criterion verdicts (`PASS`/`FAIL`/`NOT CHECKED`), and `residual_limits` (offline dummy runs on one host/model do not prove cross-client compatibility, live provider/Common Crawl query behavior, or ranking/penalty recovery).
