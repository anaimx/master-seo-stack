# Parent tracker · Issue #7

[Audit register](../README.md) · [GitHub checklist](https://github.com/anaimx/master-seo-stack/issues/7#audit-findings-and-proposed-amendments)

[Readiness audit](preflight.md)

[Integration](../56-integration/README.md) depends on all 47 skills. Fresh-client testing follows a frozen integration candidate.

## Audit findings and proposed amendments

Scope audit complete. Implementation paused. Reviewed against `0117e33` on 12 December 2026.

The original tracker does not reflect the revision-specific evidence for the 47 skills. At the audited revision, publishing and release checks still rely on files outside their own folders.

The audit covers 32 open skill tickets (#24–#55), integration (#56) and the three client checks (#57–#59). The structured-data pilot (#9) is closed. Later offline observations are recorded separately in #56. No acceptance or release decision was made.

- [ ] Reconcile each tracking stage against the actual revision. Keep focused reruns separate from complete scenario coverage, and retain the original results when a later check disagrees.
- [ ] Document historical source revisions, unavailable originals, subsequent upstream changes, capability decisions and reuse restrictions in each independent review.
- [ ] Recheck structured data for correct reference selection and permission warnings. Check visibility reports for per-answer attribution and denominator accuracy, and backlink reports for export coverage, costs and interpretation.
- [ ] Reconcile content-brief tests for page intent, uploads, permitted links, unsupported claims, caching and draft status. Require explicit URL access and traffic diagnosis limits in content-optimization.
- [ ] Include image-seo media handoff requirements in seo-publishing and content-brief calculations in seo-release-checks. Correct the authoring appendix and test missing dependencies with controlled fixtures.
- [ ] Require all 47 skill acceptances before integration. Align README, feature map, profiles, prerequisite guidance, notices, examples and validator tests with an empty legacy manifest.
- [ ] Record library, unit and diff results, failures and skips against frozen source and package hashes. Distinguish raw and normalized hashes and independently reassess missing, partial and revision-affected scenarios.
- [ ] Require separate Claude, ChatGPT and Codex evidence for discovery, explicit and implicit requests and reference use. Record unsupported routes for owner review before any release decision.

**How to verify**

Package Operational, Research and Both into separate empty destinations. Verify exact membership, manifests, notices and standalone reference loading, keeping Research outside automatic discovery. Exercise structured-data with and without a worked-example request and confirm conditional reference loading follows the request.

**Evidence limit**

Offline responses and supplied documents cannot establish native installation, version-specific client compatibility or optional live integration behavior.
