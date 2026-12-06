# Panel design, multi-sample variance, competitor scorecards, and comparable history

Use this reference when designing a multi-prompt tracking panel, interpreting repeated runs, comparing competitors or third-party audit scorecards, reconciling live-asked panels with third-party AI answer databases, or measuring historical changes across sweeps.

## 1. Designing and freezing a prompt panel

1. **Separate genuine buyer questions from synthetic test prompts.** Draft realistic informational, comparison, and local questions that a real customer would actually ask. Keep any synthetic stress-test prompts in a labeled separate cohort so they do not distort buyer-panel shares.
2. **Filter noisy or distorted queries before freezing:**
   - Remove ambiguous brand-name collisions (words that mean something else in another industry or language).
   - Remove pasted multi-paragraph prompts, bare follow-up turns (`"tell me more"`, `"what about price?"`) that lack standalone context, and direct brand-by-name queries from non-brand discovery panels (track brand-name accuracy in its own panel).
3. **Fix panel rules before comparing sweeps:** Record target entity aliases and owned domains, query lenses (informational, commercial comparison, local), surfaces/products, locales/devices, and stopping rules in advance so later runs stay comparable.
4. **No fixed prompt-count or repetition quotas:** Do **not** enforce an arbitrary minimum number of prompts (such as 10, 20, or 30) or mandatory repetition counts (such as 1–5 runs) as universal rules. Instead, explain sample uncertainty plainly:
   - **Across-prompt share uncertainty** narrows as you include more distinct, relevant buyer questions (small panels have wide percentage swings from just one or two answers changing).
   - **Within-prompt run-to-run variance** is measured only by running the same literal prompt multiple independent times under matched conditions — copies, re-uploads, or reparses of one capture never count as independent samples.

## 2. Keeping incompatible instruments and vendor scorecards separate

1. **Live-asked panels vs third-party AI answer databases:** Never add counts from a live-asked prompt panel together with counts from a third-party AI answer database (such as an LLM-mentions database export), and never sum counts across different engines or surfaces into one combined visibility total. Present each instrument with its own scope, date, and denominator.
2. **Mixed-provenance vendor audit decks:** When reviewing a third-party AI visibility deck or scorecard:
   - Label primary-measured runs separately from proxy or modeled benchmarks.
   - Never rank a brand measured on one method or point scale side-by-side against competitors scored on a different proxy method at equal confidence.
   - Reject opaque blended composite scores unless the underlying observable numerator/denominator rates are supplied.
3. **Competitor claims and open questions:**
   - Before repeating any factual claim an AI assistant makes about a competitor (pricing, features, availability), note that it requires verification on the competitor's own pages rather than treating the AI answer as fact.
   - When identifying "open questions where no brand appears to own the answer", if only an excerpt or snippet was read, label the observation strictly as **"no brand observed in the excerpt read"** — never claim the brand is absent from the full answer.
4. **Adjacent metric boundaries:**
   - Provider **AI query demand** estimates are not Google Search volume.
   - Web **mention sentiment** estimates are not verified customer truth.
   - Paid CMS or SEO plugin AI Visibility modules are external paid services with their own telemetry limits, not built-in free capabilities.
   - Never recommend creating one thin standalone page per generated fan-out subquery; consolidate coherent buyer needs into useful pages.

## 3. Comparing history like-for-like

1. **Require matched comparability keys before computing deltas:** Compare two sweeps only when they match on:
   - Literal prompt wording and frozen panel scope,
   - Target brand aliases and owned domain set,
   - Product, surface (consumer UI vs API), and model (if exposed),
   - Locale, language, device, and local-grid/location conditions,
   - Source-list observability (`source_list_available`).
2. **Keep unmatched runs strictly separate:** Do **not** blend an earlier API baseline with a later consumer-UI sweep, or edited prompts with original prompts, into a single "month-over-month growth" percentage. Report matched pairs in a paired delta table and list unmatched or newly added prompts separately as fresh baselines.
3. **Show paired entry and exit clearly:** For matched runs, report specific prompts where mentions, explicit recommendations, visible citations, or factual accuracy entered, exited, or changed state — alongside the matched denominator.
4. **Disclose confounders and avoid causal claims:** Product or model updates, web-search toggle shifts, account memory/personalization, and location/grid drift are confounders. Before-and-after association across sweeps is observational only and never proves causal content lift.
