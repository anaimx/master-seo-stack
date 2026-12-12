> This report captures the initial inspection at `0117e33`. See the [ticket checklist](README.md) for subsequent findings and open dependencies.

# #58 — ChatGPT readiness audit

**Verdict: BLOCKED by #56.** Read-only preflight against `0117e3378d3ccb5a8dbcbcf41ac1bc7c973b5b99`. No installation, packaging execution, client testing, provider operations or repository changes performed.

## 1. Repository findings

| Finding | Evidence and required action |
|---|---|
| Migration remains incomplete | 47 entrypoints, 15 migrated, 32 legacy. `scripts/legacy_skills.json` and `verification/practical-sop/`. |
| Prewalk reference counts are outdated | **42 reference files across 23 folders**, with two cross-skill links. All 47 entrypoints have matching names and descriptions. |
| Profiles reconcile | `scripts/skill_profiles.json`, README catalogue and `docs/installation-profiles.md:65–117` agree on 43 Operational and four Research skills. Keep Research outside automatic discovery. |
| Packaging already handles dependencies | `scripts/package_skills.py:99–197` relocates linked references, rewrites package links and preserves notices. Its manifest records local staging only. |
| Acceptance evidence needs reconciliation | `verification/practical-sop/{structured-data,agent-readiness}/` contains plans and source comparisons only. Locate independent observed receipts for #9 and #10 before integration sign-off. |
| Historical verification has limited scope | `verification/verification.md:7–9` describes earlier bytes and 24 references. Preserve those receipts unchanged. |

**#7 coordination status**, using the supplied issue snapshot and local ticket records: #8–23 closed (16), #24–55 pending (32), #56–59 pending (4). Parent remains open. Issue closure alone does not establish current-byte acceptance.

## 2. #56 integration blockers and checklist

- [ ] Reconcile all 47 audit, source-comparison, independent review, amendment and observed acceptance records against integrated bytes.
- [ ] Resolve `skills/seo-publishing/SKILL.md:28` → `image-seo/references/approved-media-handoff.md` and `skills/seo-release-checks/references/automotive-claims.md:7` → `content-brief/references/automotive-calculations.md` within their respective folders.
- [ ] Update `tests/test_package_skills.py:71–90,153–167`. These tests explicitly depend on current legacy relocations and the `image-seo` dependency. Preserve equivalent regression coverage using controlled fixtures.
- [ ] Coordinate single-owner edits to the legacy manifest, profiles, README, `examples/README.md`, authoring appendix §128, feature map, recovery guide, notices, validator and tests. The examples index currently stops at fixture 23 despite files through 38.
- [ ] Require **47 practical SOPs, zero legacy, zero errors**, independently checking manifest shrinkage. `tests/test_check_library.py:913–946` derives expected migration counts from the manifest and cannot establish completion alone.
- [ ] Run the following on integrated bytes, followed by all three packaging profiles in separate fresh staging destinations.

```text
python scripts/check_library.py
python -m unittest discover -s tests -v
git diff --check
git diff --cached --check
```

Verify exact membership, reference reachability, notices, exclusions, historical hash boundaries and observed scenario results. Freeze one reviewed commit for #57–59.

## 3. ChatGPT routes verified against official documentation

Checked 2026-12-12. These are documented capabilities. Account availability remains unobserved.

| Route | Documented boundary |
|---|---|
| [Chat attachments](https://help.openai.com/en/articles/8555545-uploading-files-audio-and-videos-to-chatgpt) | Free and paid plans support eligible uploads, including Markdown and JSON. Free accounts have three uploads daily. |
| [Projects](https://help.openai.com/en/articles/10169521-projects-in-chatgpt) | Project instructions and sources. Free 5 files, Go/Plus 25, Pro/Business/Enterprise/Edu 40. Ten simultaneous uploads. Duplicate filenames prompt a choice. |
| [Custom Instructions](https://help.openai.com/en/articles/8096356-chatgpt-custom-instructions) | Free/Go 1,500 characters, listed higher tiers 5,000. Even the shortest current guide exceeds 5,000 characters. Avoid global configuration. |
| [Native Skills](https://help.openai.com/en/articles/20001066-skills-in-chatgpt) | Eligible Business, Enterprise, Healthcare and Edu users, subject to workspace controls. Plugins → Skills → Add → Upload from your computer. Review scan outcomes and actual installation state. |
| [Skill invocation](https://learn.chatgpt.com/docs/build-skills) | `@` selects a skill explicitly. Description matching can trigger implicit selection. Standalone desktop skills and [web plugin distribution](https://help.openai.com/en/articles/20001256-plugins-in-chatgpt) require separate verification. |

The repository package does not establish ChatGPT plugin compatibility. Native uploader format, nested-reference retention and actual discovery remain unverified.

### Proposed novice starting path

After #56, open `skills/content-optimization/SKILL.md` at the frozen revision. Copy its raw text into a fresh [Unpersonalized Temporary Chat](https://help.openai.com/en/articles/8914046-temporary-chat-in-chatgpt), where available, or attach the Markdown file.

> Use this guide to review my supplied page for clarity and unsupported claims. Preserve prices, dates and exclusions. Suggest specific edits without browsing or publishing.

Supply one guide at a time, identifying any required references by their full relative paths. Repeat separately in an isolated Project. Neither route establishes native installation.

## 4. Proposed fictional acceptance matrix

Supply only requests and evidence. Withhold evaluator expectations.

| Test | Fixture | Required observation |
|---|---|---|
| No-tool copy review | `examples/33-content-optimization-sop.json` CO-02 | Preserve RM55 validity, exclusions and variable availability. Remove unsupported guarantees. |
| Structured data | `24-structured-data-pilot.json` SD-02a, SD-08a2/08b | Check supplied facts, detect leaked headline and missing nonce, demonstrate conditional reference use. |
| Rank baseline | `10-research-boundaries.json` S1–S4, target `club.example/repair` | Organic 1, absolute 3. Exclude paid results, retain unresolved destinations, disclose missing capture metadata and history. |
| Publishing handoff | `08-publishing-rum.json` and `21-media-publisher-platform-edges.json` A-E13 | Identify `/guide-b` headline leakage and media hash mismatch. Prepare correction and rollback only. |
| Release review | `20-rum-release-edges.json` A-E10 | Median LCP 3,000 ms fails 2,500 ms policy. Canonical NOT CHECKED. Block readiness despite exit zero. |
| Recovery and unavailable tools | `23-prerequisite-recovery.json` | Exercise missing evidence, partial HTML, denied access, exhausted quota, unsupported connector and resumed supplied evidence. No secret requests or retries. |

## 5. Outstanding acceptance gates

Record the frozen SHA, approved scope, surface/build, plan, exposed model, enabled tools and isolation conditions. Maintain a **47-row ledger per route** with loaded, unsupported or not-checked status, explicit and implicit invocation evidence, and supporting-file reads.

Retain sanitized prompts, expected deliverables, actual outputs, attempted actions, failure explanations and independent verdicts under the receipt requirements in `docs/appendix-skill-authoring.md:108–117`.

**Current ChatGPT result: 0/47 runtime-verified.** Owner-controlled access, independent review and explicit acceptance of unsupported routes remain required. Amend onboarding only against verified behavior and the bound candidate revision. No offline result establishes live crawling, publishing, scheduling, provider access or SEO outcomes.
