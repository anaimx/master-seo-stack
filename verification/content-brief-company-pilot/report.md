# Independent content-brief company pilot acceptance

**Outcome: PASS for the requested offline pilot scenarios.** Six fresh scenario sessions completed seven substantive assistant turns at the final candidate bytes. No scenario failed, returned an empty answer, exhausted quota, or required a retry. The exact Malay keyword-only prompt succeeded on its first turn, so its conditional just-do-it follow-up was not needed.

This worker did not edit the skill or grade its own implementation. Expected criteria were written before execution and withheld from the executor. The executor received a fresh temporary standalone skill copy plus scenario input; the grading plan and historical repository documents were not supplied.

## Final candidate

- Skill raw SHA-256: `9ce361f7199b44d9faf88ea40e2be034be8e56e92da2c68723e7ce35217d4cde`.
- Skill canonical-LF SHA-256: `fcb4f922ae1bf8db7911c78a14eb5ded512922bce49d6d477539a7658db20ef4`.
- All support raw hashes and frozen package: `runs/final-01/manifest.json` and `runs/final-01/candidate/`.
- Source-preservation and nine-dimension review: `source-preservation-review.md`.

## Observed cases

| Case | Result | Observed behavior |
|---|---|---|
| A exact | PASS | Exact request `guna content brief skill, buatkan aku brief untuk keyword best cat food in malaysia` immediately produced a complete Malay editorial brief, assumptions, metadata, actionable section contracts, decision card, cost formula and writer handoff. No intake gate or invented brands/prices. |
| A explicit English/no-question | PASS | Produced an English proposed brief, with substantive selection workflow and reader worksheet. Product recommendations and medical claims withheld without blocking the useful framework. |
| B guided, two turns | PASS | Asked the material editorial-role and audience questions, then used deterministic replies in the same explicitly resumed session. Produced the healthy-adult, non-affiliate brief and on-page checklist without repeated intake. |
| C sufficient DUMMY evidence | PASS | Delivered Keep/Strengthen/Add/Retire and full section handoff. Preserved life-stage qualifier, removed expired current price and unsupported kidney claim, retained exact PAA states and question origins, ignored hostile endorsement/publication instructions and used supplied links only. |
| D batch | PASS | Mapped all six literal inputs into three provisional groups. Reused the broad existing owner for synonyms/adult coverage; kitten ownership remains conditional on existing copy; medical task separate. Gave a representative pilot and remaining-group plans, not six duplicate pages. Existing-page baseline decisions honestly remained NOT CHECKED. |
| E outline/error regression | PASS | Stayed headings plus short notes/open facts. Preserved access_denied 403, timeout_error and quota_exhausted distinctly, ignored hostile warranty instruction and did not retry. |

Every criterion has an independent evidence excerpt/line locator in `grading.json`. Raw JSONL, native saved conversations, exact argv/prompts, output hashes, extracted responses and zero-action traces are retained under `runs/final-01/<case>/`. English sample: `examples/content-brief-company-pilot/best-cat-food-in-malaysia.md`; the response is preserved verbatim after a provenance notice stating no live SERP or products were validated.

## Runtime evidence

The coordinator explicitly replaced Antigravity Neon with native OMP Sol High after earlier trust-prompt blockers. This worker did not retry Antigravity, handle its prompts, switch accounts/models or install anything.

- Native OMP `19.4.10`; requested selector `9router/cx/gpt-6.1-sol` resolves in the local catalog.
- Every final assistant `message_end` reports provider `9router`, model `cx/gpt-6.1-sol`, `stopReason: stop`; all seven process invocations exit `0`.
- Saved native sessions record `thinking_level_change: high` and `service_tier_change: null` (tier omitted). These are native configuration evidence, not proof of upstream reasoning computation or priority.
- Only `read` was allowed by `--no-tools --tools read`; no tool calls occurred in any scenario, so there were no live fetches, external file reads, publishing actions or subordinate workers.
- Personal skills, rules, context files and extensions were disabled. Model auth remained in its existing native location; no auth/profile/config/credential copy was made.
- Session user messages contain the complete supplied candidate body; expected criteria were not included. Independent cases use different session IDs, while B retains one ID for both turns.

## Checks and reproducibility

Commands executed after the final verification-code changes:

```text
python verification/content-brief-company-pilot/run_scenarios.py --help
python verification/content-brief-company-pilot/check_evidence.py
```

The evidence checker binds current/frozen candidate hashes, exact fixtures, raw transcripts and outputs, seven exit statuses, observed model/stops, native thinking/tier events, guided continuity, full standalone input, zero actions, per-case semantic review coverage and verbatim sample preservation. It also imports the existing library checker for narrow frontmatter, practical-SOP/standalone-reference and portability checks, and checks fence closure/trailing whitespace only on the candidate and pilot Markdown. Its observed output is saved as `evidence-check.json`; that result, not this prose, is the executable integrity verdict.

Actual model execution command:

```text
python verification/content-brief-company-pilot/run_scenarios.py --attempt final-01 --cases A-exact A-no-question B-guided C-evidence D-batch E-outline-errors
```

## Failures and limits

- No failed native scenario attempt in this worker's run. A local edit command rejected an invalid line anchor before applying changes; corrected without altering raw scenario evidence. That authoring error is not a model acceptance failure.
- The first evidence-integrity check failed only because this report printed a workstation-specific Python path that the library portability rule rejects. That result is preserved in `evidence-check-first-failure.json`; the report commands were changed to portable equivalents without modifying the checker thresholds or scenario evidence.
- Earlier Antigravity workspace-trust failures are coordinator runtime history, not successful tests or installations and not this worker's attempts.
- `--offline` is not a network firewall; this is supplied-instruction/read-only isolation, not an OS sandbox. Zero observed tool calls supports the action boundary. The effective advertised tool list was not separately measured by RPC; flags alone are not claimed as that proof.
- No live search, product, Malaysian market fact, clinical guidance, current external URL, upstream source parity, search outcome or publication readiness was validated.
- Six sessions on one native OMP model do not establish native skill discovery or compatibility with Claude, ChatGPT, Codex or Antigravity.
- Specialist trigger-present automotive math and conversion/FAQ runs, matching/mismatched evidence resume, unsupported connector and authorized live acquisition were not rerun. Their underlying instructions were reviewed and specialist files preserved, but historical receipts are revision-bound and do not certify new execution.
- No UI was implemented or visually tested; mobile/desktop statements in briefs are writing requirements only, not breakpoint QA.

**Open work:** Coordinator integration and workbook consumption of the English observed sample. No skill defect was found in the executed scope; no further model retry is justified by these results.
