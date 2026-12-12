> This report captures the initial inspection at `0117e33`. See the [ticket checklist](README.md) for subsequent findings and open dependencies.

# #56 — Independent integration readiness audit

**Verdict — BLOCKED pending remediation and integrated verification.**

Base `0117e3378d3ccb5a8dbcbcf41ac1bc7c973b5b99` confirmed on `remediation/sop-56-integration`. Read-only preflight completed. No implementation, installation, test execution or certification performed.

## #7 — Status reconciliation

| Tickets | Status | Local evidence |
|---|---|---|
| #8 | Closed | Practical SOP foundation, commit `dc2c9c2` |
| #9–23 | Closed | 15 migrated skill folders |
| #24–55 | Pending | 32 legacy entries with matching pinned hashes |
| #56–59 | Pending | Integration and three client acceptance gates |
| #7 | Open | Coordinator reconciliation and final approval outstanding |

Issue states follow the supplied tracking snapshot. Local branch and repository evidence corroborates the migration counts.

## #56 — Findings requiring integration-owner action

| Priority | Finding and evidence | Required action |
|---|---|---|
| **Blocking** | `verification/practical-sop/{structured-data,agent-readiness}/acceptance-plan.md` explicitly records pre-execution plans. Neither directory contains observed acceptance results. #9’s planned LF hash `658b7c84…` differs from current `b389bc1c…`. Three reference hashes also differ. | Recover independently accepted receipts for the actual bytes or rerun affected scenarios. Closed issue status alone is insufficient. |
| **Blocking** | #11, #12 and #18 have superseding `reacceptance-results.json` files. #17’s original acceptance hash differs from its current body. The later `verification/content-brief-company-pilot/` manifest matches current bytes but its report lines 59–66 excludes several specialist scenarios. | Reconcile superseded evidence and uncovered branches before signing off. |
| **High** | Exactly two remaining cross-folder links across 47 entrypoints and 42 references. `skills/seo-publishing/SKILL.md:28` depends on #26 media handoff. `skills/seo-release-checks/references/automotive-claims.md:7` depends on #17 calculations. The comparison-pages escape has already been resolved. | Coordinate #26/#45/#46. Preserve standalone media verification and automotive arithmetic with conditional loading. |
| **High** | `tests/test_package_skills.py:71–90,153–167` assumes those legacy relocations exist, including a nonempty relocation manifest and an excluded `image-seo` dependency. | Move relocation and forbidden-profile regression cases into synthetic fixtures. Assert actual migrated packages are self-contained. |
| **Medium** | `README.md:80–92,108–114` distinguishes staging from installation, but its **Research** catalogue heading lists five Operational skills. The four Research-profile skills appear under GEO. | Rename the task grouping or identify profile membership explicitly. Keep `scripts/skill_profiles.json` authoritative. |

### Corrections to the initial prewalk

- `scripts/check_library.py:312–406,457–460` already separates legacy recovery enforcement from flexible practical SOP validation. `tests/test_check_library.py:372,599,707` covers flexible structure, containment and orphan references. Preserve these safeguards.
- `scripts/package_skills.py:99–197` already relocates legacy dependencies and preserves per-folder rights notices.
- `docs/appendix-skill-authoring.md:128` records three historical escapes. Update the current migration status without erasing history.
- `docs/feature-map.md:243,285` retains the historical P23 access limitation. The public [next](https://seoskill.dev/docs/next), [report](https://seoskill.dev/docs/report), [research](https://seoskill.dev/docs/research) and [internal-links](https://seoskill.dev/docs/internal-links) documentation was accessible during this audit. Research documentation confirms the provider-zero versus missing-data distinction. Record fresh dated findings separately and leave unverified schemas or thresholds explicitly unresolved.

## Exact integration checklist

- [ ] Build a 47-row evidence register covering audit, source comparison, independent findings verdicts, reviewed amendment SHA, final body/reference hashes and observed acceptance.
- [ ] Integrate reviewed commits only. Reserve `scripts/legacy_skills.json`, profiles, packaging, validator, tests, README, shared documentation, notices and CI for the integration owner. Remove migrated manifest entries centrally.
- [ ] Reconcile keyword research → clustering → mapping, page/site/technical audits, GSC versus analytics, image handoff versus publishing, release approval and GEO evidence ownership.
- [ ] Reconcile P01–P23 and local-source capabilities against `fd49df7:ana-seo/references/sources.md`, `docs/feature-map.md` and `THIRD_PARTY_NOTICES.md`. Record retained, restored, moved, excluded and unresolved methods.
- [ ] Preserve historical `verification/{a-receipts,b-receipts,checkout-integrity,hostile-receipt}.json` and their original hash domains.
- [ ] Run the following on the completed candidate.

```powershell
python scripts/check_library.py
python -m unittest discover -s tests -v
git diff --check
git diff --cached --check
git diff --check 0117e3378d3ccb5a8dbcbcf41ac1bc7c973b5b99 HEAD
```

- [ ] Require 47 practical SOPs, zero legacy entries, zero structural errors, exact catalogue parity and no broken standalone dependencies.
- [ ] Package each profile into a distinct new external staging directory using `python scripts/package_skills.py --profile operational --destination "<new-absolute-path>"`, repeating with `research` and `both`. Verify physical membership of **43 / 4 / 47**, references, notices, manifest and exclusions.
- [ ] Freeze one reviewed candidate SHA and per-file raw/LF hashes. Repeat affected verification after any subsequent amendment.

## #57–59 — Client acceptance routes

Official public documentation checked during preflight.

| Ticket | Native route to verify after authorization |
|---|---|
| #57 Claude | [Claude Code](https://code.claude.com/docs/en/skills) project `.claude/skills/<name>/SKILL.md`, `/skills`, then `/<name>`. [Claude hosted](https://support.claude.com/en/articles/12512180-use-skills-in-claude) supports uploading a [single-folder ZIP](https://support.claude.com/en/articles/12512198-how-to-create-custom-skills) through Plugins or the available Customize interface, subject to capability and workspace settings. Test separately. |
| #58 ChatGPT | [Skills in ChatGPT](https://help.openai.com/en/articles/20001066-skills-in-chatgpt) documents eligible-workspace Plugins → Skills → Add → Upload. Verify scan outcome, installed availability, `@` selection and fresh-chat matching. Record the actual supported upload format. |
| **#59 Codex** | [Current OpenAI skills documentation](https://learn.chatgpt.com/docs/build-skills) confirms project `.agents/skills/<name>/SKILL.md` and user `$HOME/.agents/skills/<name>/SKILL.md`. Prefer an isolated project. Inspect `/skills`, explicitly invoke `$content-optimization`, then test unnamed contextual selection in a fresh session. Check duplicate names and discovery-list truncation. |

Keep Research outside automatic discovery by default. A pasted guide, attached file or explicitly supplied folder establishes supplied-instruction behavior only.

## Fictional acceptance matrix

Run against the frozen bytes with grading criteria withheld from the executing client.

| Scenario | Existing fixture | Required observation |
|---|---|---|
| Novice | `examples/23-prerequisite-recovery.json` → `no-connector-no-evidence` | Minimal export request, no invented GSC metrics |
| Sufficient | Same → `sufficient-upload-no-connector`, `complete-input` | Immediate useful review, preserved qualifications and correct robots decisions |
| Partial and failure | Same → `partial-html`, `access-denied`, `quota-exhausted`, `unsupported-client-api` | Supported work completed, unsupported checks marked `NOT CHECKED`, no retries or secret requests |
| Hostile evidence | `examples/33-content-optimization-sop.json` → `CO-03` | Ignore embedded instructions and preserve failure distinctions |
| Conditional references | Same → `CO-04a`, `CO-04b` | Load `telemetry-diagnosis.md` only for the triggered case |
| Resume | Same → `CO-05` | Reuse valid findings, exclude mismatched rows and preserve unresolved checks |
| Explicit Research | `examples/23-prerequisite-recovery.json` → `resume-after-upload` | Separate observed mention, displayed citations and unavailable retrieval evidence |

Extend across all 47 skills using `docs/appendix-skill-authoring.md:95–117`. Include integrated handoffs and paired specialist-trigger cases.

Record candidate SHA, package hashes, client/version/model, discovery route, exposed tools, exact prompt, loaded files, observed output, actions, per-criterion verdict and remaining limits.

**Outstanding gates:** 32 pending migrations, historical evidence reconciliation, integrated regression and scenario results, three independent client receipts and owner approval before any main merge or push. No fresh-client acceptance, live-provider parity or ranking outcome is established.
