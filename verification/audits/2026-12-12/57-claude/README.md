# Claude · Issue #57

[Audit register](../README.md) · [GitHub checklist](https://github.com/anaimx/master-seo-stack/issues/57#audit-findings-and-proposed-amendments)

[Readiness audit](preflight.md) · [Client test plan](client-plan/README.md)

Waiting for the [frozen integration candidate](../56-integration/README.md) and approved test access. The worksheet contains fictional exercises.

## Audit findings and proposed amendments

Readiness audit complete. Fresh-client tests have not run. Reviewed against `0117e33` on 12 December 2026.

The baseline checker does not flag eight descriptions over 200 characters. Their eligibility for Claude chat needs verification. Two cross-folder dependencies also complicate individual installation.

- [ ] Require the frozen integration revision, reconciled catalogue, approved profile and test scope before acceptance. Verify staged package hashes, manifests, notices and dependencies against that revision.
- [ ] Confirm the current metadata rules for each Claude surface. Check all 47 skills, including the eight longer descriptions. Record actual upload results separately from static eligibility concerns.
- [ ] Verify relocated references for seo-publishing and seo-release-checks. Replace legacy path assumptions in tests/test_package_skills.py with controlled fixtures preserving excluded-dependency failure coverage.
- [ ] Add separate beginner instructions to docs/installation-profiles.md for Claude Code project folders, web skill ZIPs and Desktop Chat, documenting current official plan, permission and synchronization requirements.
- [ ] Use isolated fresh sessions, record product versions, exposed models and active skill sources, exclude Research skills from default discovery and refer access barriers to the owner.
- [ ] Maintain separate 47-skill inventories per product covering packaging, listing, explicit invocation, attributed unnamed discovery, supplied instructions and observed reference reads. Never count supplied text or files as installation.
- [ ] Exercise offline text review, schema, rank baselines, prepare-only publishing and release decisions. Simulate missing evidence, unavailable tools, denied access and exhausted quotas without spending, retries or external actions.
- [ ] Independently review sanitized requests, expectations, outputs, actions and failures. Bind guidance to the tested revision, withhold pass credit for blocked checks and require official evidence and owner acceptance for unsupported routes.

**How to verify**

Repeat the schema exercise with and without source-parity-and-publishers.md in a disposable control. Require observable reference use, copied-headline detection and missing-nonce detection in the complete package. Investigate unexpected control access. For the supplied release report, expect the median loading-time failure, unchecked canonical status and release withheld.

**Evidence limit**

The frozen integration candidate is unavailable. Claude Code, web chat and Desktop Chat remain separately untested.
