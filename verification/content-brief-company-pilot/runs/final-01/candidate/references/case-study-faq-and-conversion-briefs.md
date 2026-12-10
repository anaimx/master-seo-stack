# Case-study FAQs from PAA and conversion landing-page briefs

Read this reference **only** when the brief includes either: (1) a **case-study FAQ built from People Also Ask (PAA)** captures, or (2) a **high-stakes conversion / landing-page brief** requiring SXO alignment, wireframe content-order rules, or persuasion enhancer checks.

## Part 1 — Case-study FAQ from People Also Ask (PAA)

1. **Diff against existing live FAQs first.** Check any current FAQ questions on the target page and reject duplicates before selecting new PAA candidates.
2. **Apply five selection gates to every candidate PAA row:**
   - **Gate 1 — On-topic relevance:** Directly matches the case study's actual subject, service, and audience. Reject off-topic questions cleanly — never "rescue-rewrite" an off-topic PAA into an unrelated question.
   - **Gate 2 — Substantive question and answer state:** Verify the PAA row contains a real question and inspect its captured answer state. Flag label-only snippets, empty expansions, or truncated rows explicitly rather than treating them as verified answers.
   - **Gate 3 — Supported by actual case facts:** Every proposed FAQ answer must come from supplied case facts. Absent metrics or outcomes stay absent, and **never generalize one client's case outcome into a promise for all future clients**.
   - **Gate 4 — Distinct value:** Adds a genuinely distinct reader question not already answered verbatim in the existing FAQ or another selected FAQ row.
   - **Gate 5 — Answered, not deferred:** Reject vague non-answers such as *"it depends — contact us for details."* If the case facts cannot give a concrete, honest answer (or concrete scope boundaries), do not ship a filler FAQ.
3. **Preserve provenance and side-by-side wording:**
   - Show the **verbatim PAA question** alongside any contextualized page question.
   - Label each accepted row explicitly as **`PAA verbatim`**, **`Adapted from PAA`**, or **`Editorial FAQ`**.
   - Tag each answer with its evidence state (`verified from case`, `needs owner confirmation`, or `blocked`).
4. **Audit trail, scope, and language discipline:**
   - **Keep rejected candidates** in a short audit log with a one-clause rejection reason (for example, `live duplicate`, `off-topic`, `label-only / no substantive answer`, or `deferred non-answer`).
   - Treat any requested FAQ count as a target ceiling, **never a quota** that forces weak questions through.
   - Keep the brief's target-page language separate from chat commentary language when they differ.
   - Hold the FAQ strictly to the single supplied case story rather than blending unrelated client stories.

## Part 2 — High-stakes conversion and landing-page briefs

1. **Anchor persuasion in buyer evidence, not spec-sheet guesses:**
   - Map sections to real captured buyer objections, switching risks, and decision criteria rather than listing internal product specs nobody asked about.
   - Choose section order and persuasion flow because they fit the supplied audience evidence, not because a named copywriting framework claims universal uplift.
2. **Enhancer integrity (zero deceptive tactics):**
   - Reject fake urgency, evergreen/resetting countdown timers, fabricated stock scarcity, invented guarantees, unverified trust logos, or cherry-picked review badges.
   - Include only real, dated, verifiable offer conditions and disclosures.
3. **Search-experience (SXO) alignment rubric:**
   - Treat SXO evaluation — matching page-type fit (for example, informational, comparison, service/commercial, product, tool/calculator, hub/category, case study, or local page), checking key experience/content gaps (intent match, answer clarity, trust/proof, media utility, friction, conversion clarity, internal pathways), and scoring persona dimensions — as a **disclosed editorial rubric**, never a search-engine score.
   - Only score dimensions backed by supplied evidence; any unmeasured dimension or unverified persona stays **`null` / `NOT CHECKED`** (never invent personas or synthetic completeness scores).
4. **Static wireframe outline vs rendered viewport truth:**
   - A before-state page outline derived from saved HTML or pasted copy is a **static content-order outline**, **not** a rendered screenshot, visual audit, or above-the-fold measurement.
   - Without rendered desktop/mobile viewport captures, leave viewport and visual layout checks (such as `320px`, `375px`, or `768px` breakpoints, fold placement, tap-target spacing, or visual overlap) explicitly **`NOT CHECKED`**. Do not invent UI QA pass/fail verdicts.
5. **Concrete section, CTA, and proof specificity:**
   - Never write vague placeholders like *"add CTA"*, *"add social proof"*, or *"insert trust bar."*
   - Name the exact user action and supplied destination route (for example, *"Link button to `/demo` to book a 15-minute walkthrough"*) and exact verified proof item. Where proof is missing, **omit the unsupported proof block** from the draftable section and request the exact missing evidence from the owner.
   - Keep copy-brief ownership strictly separate from visual UI design, CSS layout, and frontend runtime implementation.
