# Lighthouse Agentic Browsing interpretation

Read this reference when a supplied Lighthouse JSON or audit report includes (or is expected to include) the `agentic-browsing` category, before calculating fractions, explaining per-audit scoring traps, or describing optional paths.

## 1. Category reality and version boundaries

- **Experimental status:** As verified in `GoogleChrome/lighthouse` `v13.7.0` (`2026-12-02`), the `agentic-browsing` category is explicitly marked as *still under development and subject to change*. Always let the **supplied report's own version, gather mode, and audit list** govern your calculation — never assume a constant audit list or fixed denominator `N`.
- **Lab-only evidence:** Lighthouse captures a controlled synthetic run for one URL, form factor (`mobile` or `desktop`), browser build, and timestamp. It is **not** Chrome User Experience Report (CrUX) field data, not a multi-page crawl, and **not** a search ranking or AI citation score.
- **Missing category or unsupported browser:** If a report comes from an older Lighthouse build without `agentic-browsing`, or a browser runtime without WebMCP support, mark the missing category or unsupported audits **`NOT CHECKED`** (or preserve `notApplicable` where the report emits it) — never turn missing coverage into `0` or `FAIL`.
- **Gather mode matters (`navigation` vs `snapshot`):** In `v13.7.0`, `agentic-browsing` declares support for `navigation` and `snapshot` modes, while the `webmcp-*` audits declare **`navigation` mode only**. A `snapshot` report naturally has a smaller applicable denominator `N`.

## 2. Exact `X/N` fraction math vs weighted category `score`

Lighthouse renders `agentic-browsing` with `categoryScoreDisplayMode: "fraction"` while also emitting a numeric weighted mean at `categories["agentic-browsing"].score`. Always keep the two numbers separate and show your denominator math:

1. **Exclude from `N`:**
   - Audits with `scoreDisplayMode` of `notApplicable`, `informative`, or `manual`, plus hidden-group audits.
   - Preserve `informative` audits separately in your breakdown (they surface useful diagnostics such as registered tool counts or partial WebMCP form coverage, without changing `N`).
2. **Include in `N` (counted applicable audits):**
   - `binary` and `numeric` audits that ran and produced a score.
   - `error` audits (`scoreDisplayMode: "error"`), which count in `N` as **failed** (never silently dropped).
3. **Pass threshold for `X`:**
   - An applicable counted audit counts in `X` only when `showAsPassed` is true: `Number(audit.score) >= 0.9` for `binary` and `numeric` audits, and `false` for `error`.
   - Any counted audit with `score < 0.9` (including `0` and `0.5`) or `scoreDisplayMode: "error"` counts in `N` as **failed**.
4. **Why `X/N` and weighted `score` diverge:**
   - A `0.9` warning score (such as `ard-schema` using legacy `ai-catalog.json`) **passes `X/N`** (`0.9 >= 0.9`) while lowering `categories["agentic-browsing"].score` below `1.0`.
   - Conversely, a `0.5` warning score (such as `webmcp-schema-validity` warnings) **fails `X/N`** (`0.5 < 0.9`) while contributing `0.5` to the weighted mean.
   - Always report both `X/N` (with exact lists of passed, failed, error, informative, and notApplicable audits) and `categories["agentic-browsing"].score` separately when present.

## 3. Audit-by-audit mechanics (`v13.7.0` checkpoint; verify against supplied report)

In `v13.7.0`, `agentic-browsing` includes 7 weight-1 audit refs. Check the supplied report's actual `audits` object to verify how that build scored each one:

1. **`agent-accessibility-tree`:**
   - Runs a focused subset of **33 axe rules** targeting controls, names, roles, labels, and interactive structure useful to browser agents.
   - Intentionally excludes several general WCAG checks such as **color contrast, heading order, and landmarks**. Passing `agent-accessibility-tree` does **not** certify full WCAG compliance or full Lighthouse Accessibility.
2. **`cumulative-layout-shift`:**
   - Measures synthetic lab layout shift for that run (not field CrUX CLS). High lab CLS disrupts pointer/coordinate targeting and element stability for browser agents.
3. **`llms-txt`:**
   - Checks whether `/llms.txt` is reachable and meets Lighthouse's minimal format check (an `# ` H1 heading, at least one Markdown link `[label](url)`, and at least 50 characters).
   - **HTTP status precision (`v13.7.0`):** HTTP **`429`** and **`>= 500`** return a **binary fail (`score: 0`)** — distinct from `scoreDisplayMode: "error"` (runtime gatherer failure), though both count as failed in `N`. Other `4xx` statuses (such as `404` when absent) return **`notApplicable`**.
   - Note the distinction from `robots.txt`: in general access-policy audits, a `robots.txt` HTTP `429` stays inconclusive (`NOT CHECKED`), whereas Lighthouse `v13.7.0`'s `llms-txt` audit scores HTTP `429` as `score: 0`.
4. **`ard-schema`:**
   - Checks ARD discovery in priority order: `robots.txt` `Agentmap:` directive, HTML `<link rel="ard">`, HTTP `Link: ...; rel="ard"`, and `/.well-known/ard.json` — then checks legacy `rel="ai-catalog"` / `/.well-known/ai-catalog.json` as a fallback.
   - **Scoring nuance (`v13.7.0`):** Legacy `ai-catalog.json` discovery or non-fatal warnings score **`0.9`**, which **passes `X/N`** (`>= 0.9`) while reducing the weighted category `score`. Unadvertised `4xx` (including `429`) returns **`notApplicable`**, whereas an explicitly advertised ARD URL that fails to load or fails schema validation returns **`score: 0`**.
5. **`webmcp-registered-tools`:**
   - Always **`informative`** when WebMCP is supported in the browser (`notApplicable` when unsupported or in non-navigation mode).
   - Emits a warning when more than **`40`** tools are registered (`MAX_RECOMMENDED_TOOLS = 40`).
6. **`webmcp-form-coverage`:**
   - **`notApplicable`** when WebMCP is unsupported, in non-navigation mode, or when 0 forms exist.
   - Stays **`informative`** while any form lacks both `toolname` and `tooldescription`, and flips to a **`binary` pass (`score: 1`)** only when **100% of forms** are annotated (expanding `N` by 1).
7. **`webmcp-schema-validity`:**
   - **`notApplicable`** when WebMCP is unsupported, in non-navigation mode, or when 0 tools and 0 schema issues exist.
   - Scores **`1`** when clean, **`0.5`** on warnings, and **`0`** on errors. **Trap:** because `0.5 < 0.9`, a single schema warning counts as a **failure in `X/N`**.

## 4. Variance and optional paths

- **Run-to-run timing variance:** Client-side scripts may register WebMCP tools asynchronously after load, and CLS can fluctuate across runs. If two runs disagree, record both runs and capture conditions rather than averaging away a failure.
- **Optional "paths" are choices, not targets:** Choosing to ship clean accessible HTML without `llms.txt`, ARD, or WebMCP is completely valid. A site with `2/2` (`agent-accessibility-tree` + `cumulative-layout-shift` passing, optional proposals `notApplicable`) is not defective because `N` is smaller than a site exposing optional discovery or WebMCP layers.
