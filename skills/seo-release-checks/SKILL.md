---
name: seo-release-checks
description: Gate an exact SEO release candidate with required predicates, repeatable lab assertions and source-safe publication checks.
---

# SEO release checks

Decide readiness for a named candidate, not an aggregate site-health score.

## Required inputs
Candidate revision/build, exact target/environment and representative URLs/templates; authorized operations and production approval owner; explicit required predicates/budgets and warn/error policy; source facts/claim ledger; preimage/rollback; existing check configurations and versions; all raw runs/coverage; publisher/schema/metadata ownership and affected conversion/consent surfaces.

## Procedure
1. **Freeze the candidate and gate policy.** Bind checks to revision, build/branch, URLs and page states. Separate local/staging approval from production authorization. Record required rules, scope, numeric/item/category assertions, resource budgets, severity and missing-audit behavior. A required failure or required not-checked condition cannot be rescued by a high aggregate score. Tool exit code meanings require that tool/version's documentation; do not confuse gate failure, execution error and cancellation.
2. **Inspect page delivery and facts.** Check actual response/status/redirects, robots/meta/X-Robots-Tag, canonical, title/description/H1, viewport, social images, hreflang, links/fragment targets, schema/visible facts, dates and image loading in scope. Missing response is not a missing element. Capture bot challenges/429 as not checked, not healthy. Duplicate/orphan/site-wide claims require adequate complete inventory/graph. Indexability is not indexed state and robots is not staging access control.
3. **Run controlled existing lab gates.** Keep exact form factor/throttling/state/readiness and all runs. Choose median, optimistic or pessimistic aggregation explicitly; optimistic is best-case, not median. Per-URL assertion matrices, score versus numeric/item limits and resource budgets are distinct. Warn does not fail CI, error does, off does not check. Missing audit is unmeasured, never automatic pass. See [lab assertion semantics](references/lab-assertions.md).
4. **Review content and conversion safety.** Verify source-to-claim/number attribution, visible disclosures, actual contact/lead destination, preserved consent and correct domain/property instrumentation ownership. Separate form visual response, backend acceptance and storage; approved isolated fixtures only, no default live leads/alerts. Automotive claims use [automotive claim gate](references/automotive-claims.md), not generic finance/stock requirements for every business. Do not certify legal compliance from a checklist.
5. **Verify publisher/template parity.** Inspect the emitted output, not merely an editor success message. Check at least two contrasting bound records for copied example titles/schema and conflicting plugin/component owners. Keep generated organization/breadcrumb values tied to real source labels, not hostname/slug invention. Parseable markup is not factual agreement or consumer eligibility. Schema, canonical, redirects and feeds need their relevant owner decisions.
6. **Confirm rollback and readback.** Identify exact approved target, affected records/files, preimage/version, stop criteria and independent delivered checks. A successful redirect trace does not supply missing mapping approval, query-preservation decision or rollback. For actual UI changes verify 320/375/768 px and affected interaction/long content without clipping; static HTML cannot provide visual proof. Do not deploy merely to test access.
7. **Issue the verdict.** Report PASS, FAIL or NOT CHECKED for every required predicate with evidence/reason; overall ready requires all required predicates passing on this candidate plus explicit authorization for the next operation. Preserve failed/denied runs and scope limits. Complete with approve-next-operation, scoped repair or exact missing-input verdict, not an invented live release.

## Output and missing data
Candidate-bound gate table, raw artifacts/configuration, aggregation calculation, claim/publisher checks, rollback/readback plan and exact verdict. Missing configuration permits a proposed gate, not a passed CI run. A local report is not publication; public upload and CI integration changes require permission. All checks cover configured conditions only, never automatic ranking, accessibility or field-CWV assurance.
