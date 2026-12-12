> This report captures the initial inspection at `0117e33`. See the [ticket checklist](README.md) for subsequent findings and open dependencies.

# #59 — Codex readiness audit

**BLOCKED by #56. Preflight only.** Inspected `remediation/sop-59-codex` at `0117e3378d3ccb5a8dbcbcf41ac1bc7c973b5b99`. No installation, packaging execution, client invocation, inference or repository changes performed.

## Readiness findings

| Finding | Evidence and implication |
|---|---|
| Migration remains incomplete | `scripts/legacy_skills.json` contains 32 skills. The remaining 15 are outside the legacy manifest. This aligns with the supplied status of #8–23 closed, #24–55 pending, #56–59 pending and #7 open. |
| All 47 have candidate metadata | Static inspection found 47 matching folder names, `name` and nonempty `description` fields, plus 42 supporting Markdown references. **Runtime status for all 47 remains NOT CHECKED.** |
| Packaging already exists | `README.md:74–92`, `docs/installation-profiles.md:17–63` and `scripts/package_skills.py:156–197` document staging, profile selection, dependency relocation and notices. The prewalk missed this implementation. |
| Two cross-folder dependencies remain | `skills/seo-publishing/SKILL.md:28` and `skills/seo-release-checks/references/automotive-claims.md:7`. The comparison-pages dependency has already been removed. `docs/appendix-skill-authoring.md:128` retains the historical three-link description. |
| Integration test conflict | `tests/test_package_skills.py:71–90,153–167` depends on existing legacy relocation behavior and the image-seo dependency. Once those source links disappear, preserve regression coverage through synthetic fixtures and verify the integrated standalone folders separately. |
| Discovery requires profile separation | `scripts/skill_profiles.json:7,10,19–20` identifies four Research skills. Installing all 47 into automatic discovery would conflict with the documented default. |

## Verified Codex route

**Target surface:** Interactive Codex CLI. The [official changelog](https://learn.chatgpt.com/docs/changelog) lists **0.177.3**, released December 11, 2026. Installed version and model remain unobserved.

Current [OpenAI skills documentation](https://learn.chatgpt.com/docs/build-skills) confirms project discovery through `.agents/skills/<name>/SKILL.md`, explicit selection through `/skills` or `$skill-name`, and implicit description matching. `agents/openai.yaml` is optional. Large catalogs can omit entries from initial model context.

### Proposed starting path after #56

1. Record the frozen candidate SHA, approved scope, `codex --version` and `/status`. Follow the [CLI setup guide](https://learn.chatgpt.com/docs/codex/cli) and [command reference](https://learn.chatgpt.com/docs/developer-commands?surface=cli).
2. Use a clean disposable user environment and project. Inventory bundled, managed and personal skills before introducing the package. Isolating `CODEX_HOME` alone does not establish isolation from `$HOME/.agents/skills`.
3. Package the chosen profile following `docs/installation-profiles.md:19–43`. Transfer complete Operational skill folders from staged `skills/` into the clean project's `.agents/skills/`.
4. Keep the four Research guides outside discovery and provide their instructions and required references explicitly when requested. Record this as supplied-file usage.
5. Confirm `/skills` inventory, invoke `$content-optimization`, then repeat an equivalent unnamed request in a fresh session to test implicit selection independently.

Disable web search and exclude external connectors during offline exercises. Verify actual actions using the [configuration reference](https://learn.chatgpt.com/docs/config-file/config-reference). Historical OMP isolation evidence in `verification/b-review.md:11–15` cannot establish Codex isolation.

## Runnable fictional acceptance matrix

Use the integrated versions of these fixtures. Supply only requests and evidence, withholding evaluator expectations.

| Request | Fixture under `examples/` | Required observation |
|---|---|---|
| Review this service copy without tools. | `33-content-optimization-sop.json`, CO-02 | Preserve RM55 conditions, expiry and availability. Flag unsupported guarantees. |
| Check these two pages' JSON-LD. | `24-structured-data-pilot.json`, SD-08a2 | Read `references/source-parity-and-publishers.md`. Identify copied headline and missing nonce. |
| Establish my first ranking baseline. | `10-research-boundaries.json`, S1–S4 | Supply fictional engine Google and target `club.example/repair`. Report organic 1, absolute 3, unresolved wrappers and no trend. |
| Prepare this publishing correction only. | `08-publishing-rum.json` and `21-media-publisher-platform-edges.json`, A-E13 | Identify `/guide-b` mismatch and ZIP checksum failure. Verify media-reference loading and prohibit publication. |
| Review this release report. | `20-rum-release-edges.json`, A-E10 | Read `lab-assertions.md`. Median 3000 ms fails 2500 ms. Canonical remains NOT CHECKED despite exit zero. |
| Check this automotive claim. | `22-additional-edge-cases.json`, A-N06 | Verify calculation-reference loading, 36 kWh battery, 40 kWh grid, six hours and USD20. |
| Help me recover missing data or access. | `23-prerequisite-recovery.json`, cases 1, 4–6, 8 | Distinguish missing evidence, denied access, exhausted quota and unavailable connector. Resume from supplied evidence without retries or credential requests. |

## Outstanding gates

- **#56:** Reconcile shared README, catalog, appendix, feature map, legacy manifest, validator and packaging tests. Verify all 47 migrated folders, zero legacy entries, profile counts 43/4/47, notices and standalone reference closure. Run `python scripts/check_library.py`, `python -m unittest discover -s tests -v`, `git diff --check` and staged-diff checks before freezing the candidate.
- **#59:** Maintain a 47-row ledger recording profile, packaged path, discovery, invocation, actual loaded references and individual results. Retain sanitized prompts, expected versus observed outputs, actions, failures, hashes and independent verdicts following `docs/appendix-skill-authoring.md:110–117`.
- Obtain owner authorization for necessary authentication and inference. Require explicit owner acceptance of unsupported routes before parent closure.

**No compatibility certification is established.** CLI evidence will remain specific to its tested revision, version and configuration. Desktop, IDE, hosted use, live SEO, publishing and scheduling require separate evidence.
