# Search-experience (SXO) and persona gap rubric

Read this reference **only** when checking page-type mismatch against live/supplied SERPs, evaluating the 7 search-experience gaps or 4 persona dimensions, deriving SERP-signal user stories, or drafting an optional IST/SOLL page outline.

**Core boundary:** Every score or classification in this rubric is a **disclosed editorial judgment** grounded in supplied evidence — **never** objective truth, measured user emotion, or a ranking probability.

## 1. Classify page types using the 8-type taxonomy and check SERP consensus

Classify the target page and each supplied SERP result into one of eight primary formats:

1. **Tool / Interactive** (calculator, generator, checker, configurator)
2. **Comparison** (X vs Y, alternatives, structured comparison matrix)
3. **Product** (specific purchasable product/SKU or software plan page)
4. **Local** (city/branch/location-specific service page)
5. **Service** (non-local commercial service offering page)
6. **Hybrid** (substantive informational guide paired with an embedded interactive tool, pricing widget, or direct product selector)
7. **Landing** (focused commercial/lead-generation conversion page)
8. **Blog Post** (informational article, guide, tutorial, or editorial post)

**Tie-break priority when a page blends elements:** Assign the highest-commitment functional format that actually solves the primary user job (for example, an article containing a real working interactive calculator is `Tool / Interactive` or `Hybrid`, not `Blog Post`; a side-by-side matrix with buyer verdicts is `Comparison`, not generic `Blog Post`).

**SERP consensus heuristic:**
- **Strong consensus (e.g., 70%–100% one format across a 10-result SERP):** If the target page uses a different format (for example, a static `Blog Post` against `8/10` `Tool / Interactive` results), flag a **page-type mismatch** and evaluate whether building the matching format or hybrid component is feasible.
- **Mixed SERP (e.g., 40%–60% split):** Multiple formats compete; test depth, proof, and clarity before proposing a full format rebuild.
- **Never force a page-type switch from a single SERP result** and **never** assert false absolutes such as *"a blog post can never rank"* — evaluate the actual supplied SERP distribution and business feasibility.

## 2. Derive user stories strictly from supplied signals (zero forced quotas)

1. **Derive user stories only from actual supplied signals** (such as People Also Ask questions, supplied SERP features, query modifiers, customer objections, or support notes).
2. **Reject arbitrary story and persona quotas:** Do **not** force `3–5` user stories or `4–7` personas when supplied signals do not support them. If only 3 PAA questions are supplied, derive stories strictly from those 3 signals; if audience/SERP signals are missing or insufficient, mark user-story or persona derivation **`NOT CHECKED`**.
3. **Never invent user emotions or synthetic customer research:** Label every derived story with its exact source signal.

## 3. Assess the 7 experience gaps and 4 persona dimensions

### Seven experience gaps (record evidence, proposed repair, and `NOT CHECKED` status per row)
1. **Page type:** Does the format match the dominant observed task?
2. **Depth:** Which concrete buyer questions or decision facts are missing?
3. **UX:** Which observed interactions, controls, or layouts help or obstruct task completion?
4. **Schema:** What factual, visible-content-bound structured data is absent or conflicting?
5. **Media:** What real visual demonstration, table, or diagram is missing?
6. **Authority:** What attributable author, source, or first-hand evidence is verifiable?
7. **Freshness:** Which material facts, dates, or prices are stale?

### Four persona dimensions (editorial judgment only)
1. **Relevance:** Does the page fit the evidence-derived audience need?
2. **Clarity:** Can the reader understand the decision or answer quickly?
3. **Trust:** Are claims backed by verifiable, attributable proof?
4. **Action:** Is there a sensible, non-pushy next step?

### Strict static-HTML vs rendered-UX boundary
- **Static HTML or pasted text cannot prove rendered UX, above-the-fold layout, 10-second visual clarity, mobile responsiveness, or interactive widget behavior.** Without supplied rendered captures or browser evidence, mark rendered UX and visual-clarity checks strictly **`NOT CHECKED`**.

### Optional disclosed editorial weights — strict `null` rule
- Only apply numeric scoring if explicitly requested, and **disclose the rubric, scale, and weights upfront** as an optional house editorial judgment (never objective truth or ranking probability):
  - Optional 7-gap house weights: `Page type 15`, `Depth 15`, `UX 15`, `Schema 15`, `Media 15`, `Authority 15`, `Freshness 10` (sum `100`).
  - Optional 4-persona house weights: `Relevance 25`, `Clarity 25`, `Trust 25`, `Action 25` (sum `100`).
- **Missing dimension = `null` total:** Whenever any scored dimension is `NOT CHECKED` (for example, rendered UX or visual clarity without a rendered capture), keep that dimension `NOT CHECKED` and keep the **composite total strictly `null`** — **never** default missing dimensions to `0` and **never** silently renormalize the remaining points to `100`.

## 4. Optional IST / SOLL outline and rejected upstream traps

- **IST (current) vs SOLL (proposed) outline:** Use only when helpful to communicate a structural repair. Bind every proposed block to supplied business/SERP evidence and mark missing proof explicitly as `[owner proof needed]` — never fabricate testimonials, statistics, or ratings.
- **Explicitly rejected upstream traps:**
  - Never estimate competitor page length from SERP snippets.
  - Never equate the absence of search ads with zero commercial intent.
  - Never treat the absence of an AI Overview citation as proof of an on-page content defect.
  - Never claim an SXO or persona score predicts rankings or traffic.

## SXO rubric exit checks

- [ ] Target and supplied SERP pages are classified cleanly with the 8-type taxonomy and consensus distribution (no false absolutes or single-result overreactions).
- [ ] User stories trace strictly to supplied signals with zero invented stories or forced `3–5` / `4–7` quotas (insufficient signals marked `NOT CHECKED`).
- [ ] Rendered UX, above-the-fold layout, and visual clarity remain `NOT CHECKED` when only static HTML/text is supplied.
- [ ] Any optional numeric weights are explicitly labeled as a disclosed editorial rubric (never objective truth or ranking probability), and any missing dimension keeps the composite total strictly **`null`** (zero silent renormalization).
- [ ] Optional IST/SOLL proposals contain zero fabricated proof placeholders and reject snippet word counts, no-ads = no-intent, and absent-AIO = defect traps.
