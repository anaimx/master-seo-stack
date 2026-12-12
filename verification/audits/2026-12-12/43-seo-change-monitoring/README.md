# seo-change-monitoring · Issue #43

[Audit register](../README.md) · [GitHub checklist](https://github.com/anaimx/master-seo-stack/issues/43#audit-findings-and-proposed-amendments)

[Source audit and comparison](source-comparison.md) · [Independent findings review](findings-review.md)

The [structured-data pilot](https://github.com/anaimx/master-seo-stack/issues/9) is closed. Keep the [additional observations](../56-integration/rechecks.md) separate from its historical acceptance.

## Audit findings and proposed amendments

Audit and independent findings review complete. Implementation paused. Reviewed against `0117e33` on 12 December 2026.

At `0117e33`, skills/seo-change-monitoring/SKILL.md mixes starting inputs with later requirements and leaves comparison rules underspecified. Incomplete exports can make unresolved findings appear fixed.

- [ ] Require a passing repeat of the same eligible check before closing a finding. Reconstruct inventory and graph coverage independently of filtered exports, accounting for caps, exclusions, skipped checks and omitted unchanged rows.
- [ ] Honor explicit baseline selection or explain newer snapshots skipped for compatibility. Match capture settings, preserve path case and repeated parameters, quarantine collisions and require authorized cross-host mappings.
- [ ] Document all 17 conditional regression checks, including Open Graph loss, first-H1 SequenceMatcher ratios below 0.5, scoped noindex or standalone none, and distinct success-to-error and redirect-to-error transitions.
- [ ] Ignore schema object key and block order while preserving duplicates and array order. Flag matched field p75 deterioration above 20% from positive baselines and Lighthouse declines of at least ten points separately.
- [ ] Guide URL-only requests through representative page selection and dated HTML, header or crawl exports. Freeze one capture as an immutable baseline with raw evidence, fingerprint inputs, algorithms and normalization history.
- [ ] Treat artifacts as untrusted, redact sensitive data, validate destinations, redirects and TLS, preserve six readiness states, revalidate resumed evidence and obtain separate permission for collection, writes, spending, retries and rebaselining.
- [ ] Track weekly inspection reasons for repeated URLs, prioritizing lost clicks and recording sample churn, cache age and indexed versus live evidence. Assess rollouts separately using finalized data, matched weekdays and confounders.
- [ ] Show a dated ledger linking values, sources, intent, impact and reversible decisions. Distinguish owner claims, deployment and independent recheck outcomes, reconciling URL, field and finding totals separately.

**How to verify**

Omit candidate INP and start CLS at zero. Expect unchecked INP, absolute-only CLS change and preserved eligible comparisons. Recheck a claimed repair after deployment and keep persistent noindex open.

**Evidence limit**

Unpinned historical site-audit and crawl-analysis sources prevent exact parity claims.
