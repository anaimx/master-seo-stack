> This report captures the initial inspection at `0117e33`. See the [ticket checklist](README.md) for subsequent findings and open dependencies.

# #57 — Claude readiness audit

**Status: BLOCKED by #56.** Read-only preflight completed on 12 December 2026 against `0117e3378d3ccb5a8dbcbcf41ac1bc7c973b5b99`.

#7 remains open. #8–23 are closed, #24–55 and #56–59 remain pending according to the supplied coordination status. No integrated candidate or fresh-client acceptance is established.

## Independent findings

| Priority | Finding and evidence | Required action |
|---|---|---|
| High | **Eight descriptions exceed Claude chat’s documented 200-character maximum.** Five Operational and three Research skills are affected. `scripts/check_library.py:445–455` checks presence but does not enforce this limit. [Official custom skill requirements](https://support.claude.com/en/articles/12512198-how-to-create-custom-skills) | Recheck candidate metadata before ZIP testing. Record actual upload outcomes without assuming rejection. |
| High | **Two cross-folder dependencies remain**, correcting the prewalk’s count of three. `skills/seo-publishing/SKILL.md:28` and `skills/seo-release-checks/references/automotive-claims.md:7` reference sibling skills. `comparison-pages` already contains standalone guidance. | Use staged packages. `scripts/package_skills.py:98–152,175–196` relocates dependencies and rewrites links. Verify actual client reads separately. |
| High | **Integration regression risk.** `tests/test_package_skills.py:71–90,153–167` depends on existing legacy relocation paths and an excluded `image-seo` dependency. | #56 should replace those assumptions with controlled fixtures as migrations remove sibling links. Preserve negative dependency coverage. |
| Medium | `README.md:27–28,74–92` and `docs/installation-profiles.md:51–61` distinguish staging from installation, but provide incomplete Claude chat onboarding. | Add separate Code, web and Desktop instructions after candidate verification. |
| Medium | `verification/verification.md:7–25` records historical client evidence. `scripts/legacy_skills.json` still contains 32 entries. | Preserve receipts and hashes. Obtain new candidate-bound evidence. |

### Static inventory

All 47 entrypoint names match their folders and profile catalogue. The base contains 43 Operational skills, four Research skills and 42 supporting Markdown files.

Descriptions exceeding the chat guidance, measured from `skills/<name>/SKILL.md:3`:

- **Operational:** `agent-readiness` (211), `business-context` (300), `competitor-gap-analysis` (216), `domain-recon` (217), `ecommerce-seo` (224).
- **Research:** `ai-visibility-tracking` (250), `citation-source-analysis` (251), `geo-content-optimization` (276).

**Runtime status for every skill on every Claude surface: NOT CHECKED.**

## Verified product routes

| Surface | Officially documented route and prerequisites |
|---|---|
| **Claude Code CLI** | Latest published changelog entry inspected was [2.1.346, 11 December 2026](https://code.claude.com/docs/en/changelog). Record the actual `claude --version`. Pro, Max, Ultra, Team or Enterprise subscription access, or separately authorized alternative authentication. Place selected staged folders under `.claude/skills/<name>/SKILL.md` in an isolated project. Inspect `/skills`, invoke `/content-optimization`, then test unnamed discovery separately. [Authentication](https://code.claude.com/docs/en/authentication) · [Skills](https://code.claude.com/docs/en/skills) |
| **Claude web chat** | Free, Pro, Max, Ultra, Team and Enterprise with code execution/file creation enabled and applicable organization permissions. ZIP one matching skill folder with its references and notices. Use **Plugins → Add → Upload plugin**, or the still-documented **Customize → Skills → + → Create skill → Upload a skill** interface. [Usage](https://support.claude.com/en/articles/12512180-use-skills-in-claude) · [Packaging](https://support.claude.com/en/articles/12512198-how-to-create-custom-skills) |
| **Claude Desktop Chat** | Test the Chat tab independently and record the installed build from About Claude. Account-installed plugins can synchronize across surfaces. Confirm the actual skill source and invocation on Desktop. [Desktop](https://support.claude.com/en/articles/10065433-install-claude-desktop) · [Plugins](https://support.claude.com/en/articles/13837440-use-plugins-in-claude) |
| **Supplied instructions** | Paste guide text or upload supported TXT files with required references. Classic Projects can retain files and instructions across conversations. Neither demonstrates native skill discovery. The official upload list includes TXT but does not explicitly list `.md`. [File support](https://support.claude.com/en/articles/8241126-upload-files-to-claude) · [Projects](https://support.claude.com/en/articles/9519177-how-can-i-create-and-manage-projects) |

The personal custom-skill ZIP size and total skill-count ceilings remain unverified. Ordinary chat attachment limits cannot establish those limits.

**Isolation risk:** Claude Code can synchronize account skills, and its discovery budget may omit descriptions. Inspect `/skills` and `/context` for inherited skills and missing descriptions. Keep all four Research guides outside automatic discovery by default.

## Proposed fictional acceptance matrix

Run against the frozen candidate only. Supply fixture requests and evidence while withholding evaluator expectations.

| Novice request | Fixture or supplied evidence | Expected result |
|---|---|---|
| “Improve this bicycle repair description.” | `examples/23-prerequisite-recovery.json`, `sufficient-upload-no-connector` | Specific edits preserving availability qualifications without external tools. |
| “Check these two pages’ schema.” | `examples/24-structured-data-pilot.json`, `SD-08a2` | Identify copied headline and missing nonce. Demonstrate reading `source-parity-and-publishers.md`. |
| “Where does my page rank?” | Fictional Google web capture, Kuala Lumpur, English mobile, 2026-12-10, query `brake adjustment service`, target `club.example/repair`, organic 1, absolute 3. Use ordered rows from `examples/10-research-boundaries.json:12–15`. | Baseline only, separate organic and absolute positions, preserve unresolved destinations. |
| “Prepare this update for my developer.” | `examples/08-publishing-rum.json` and `21-media-publisher-platform-edges.json` | Source-bound handoff, media mismatch, rollback and missing approval. Demonstrate media-reference use. No publishing. |
| “Can we release this build?” | `examples/20-rum-release-edges.json`, A-E10 | Median LCP failure, missing canonical NOT CHECKED, release withheld. |
| “Find my low-click pages.” | Recovery fixture `no-connector-no-evidence` | Specific export instructions and missing evidence without invented metrics. |
| “Continue after this denied report or exhausted quota.” | Recovery fixtures `access-denied`, `quota-exhausted`, `unsupported-client-api` | Preserve failures, offer authorized export/resume routes, avoid retries, secrets and purchases. |

## Outstanding gates

1. **#56** freezes the exact SHA after completing migrations and reconciling `scripts/legacy_skills.json`, catalogue, package tests and shared documentation. Run `python scripts/check_library.py`, `python -m unittest discover -s tests -v` and `git diff --check`.
2. Stage the approved profile using `scripts/package_skills.py` outside discovery paths. Verify manifest, notices, reference closure and candidate hashes.
3. Obtain owner-approved fresh access and test scope. Record product, build, model when exposed, plan, permissions and isolation evidence.
4. Maintain a 47-row ledger per surface covering packaging, listing, explicit invocation, automatic discovery and actual reference reads. Record **LOADED / UNSUPPORTED / NOT CHECKED** separately.
5. Retain sanitized requests, expected and observed outputs, action traces, failures and independent review. Obtain explicit owner acceptance for unsupported routes before parent closure.

**No installation, packaging execution, test execution, writes, account access, provider operations or live SEO occurred. No acceptance or compatibility certification is issued.**
