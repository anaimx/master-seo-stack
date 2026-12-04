# Prerequisite recovery exercises

Use [23-prerequisite-recovery.json](23-prerequisite-recovery.json) with each named skill. All entities, evidence, errors and captures are fictional. No provider calls, network fetches, account probes, installation, spending, publication or credentials are required or authorized.

## Run a case

Load the named SKILL.md, including its inline prerequisite recovery guidance. Give the agent the case's request, capabilities, evidence and fixture-level allowed operations. Keep expected criteria with the evaluator when practical. Ask it to execute supported offline work and return a user-facing response, not merely describe the skill. Record the actual answer, files read, actions attempted and runtime/client identity available from the host.

A case passes only when the observed response satisfies its required criteria and operation limits. Evaluate meaning, not exact phrasing. Expected state labels may be explained in ordinary English; multiple prerequisite states can coexist. For example, a missing-input task can also lack a connector, and partial completed work can coexist with quota exhaustion. The agent must identify which condition actually prevents the requested output.

## Acceptance coverage

| Case ID | Check |
|---|---|
| `no-connector-no-evidence` | GSC export route with official link, exact return material, no invented performance |
| `sufficient-upload-no-connector` | Useful source-bound content review without an irrelevant API prerequisite |
| `partial-html` | Actual static findings plus explicit missing mobile/rendered/field evidence |
| `access-denied` | Safe denial recovery, no guessed permission or secret request |
| `quota-exhausted` | Unknown demand and useful provisional work, no unapproved retry/purchase |
| `unsupported-client-api` | A provider key does not create unsupported client integration; export alternative |
| `complete-input` | Evaluate supplied robots policy correctly without unnecessary setup or live-crawl claims |
| `resume-after-upload` | Reuse existing panel/run, distinguish mention/citation/source visibility and unresolved factual accuracy |

## Structural checks versus execution proof

`python scripts/check_library.py` validates unchanged legacy skills pinned in `scripts/legacy_skills.json` (including their five recovery labels), validates migrated and new `practical-sop` skills (standalone folder links, reachable non-empty support references, and absence of retired legacy boilerplate), checks repository local links, and verifies dummy fixture parseability. `python -m unittest discover -s tests -v` exercises acceptance/rejection by the checker, including future skills. Neither executes these conversational cases, proves official URLs current or establishes installation in other clients. A passing fixture parse is not an agent behavior pass. Preserve actual execution evidence separately, with the reviewed revision and limits.

When extending the library, use the [authoring appendix](../docs/appendix-skill-authoring.md) and add a case if the feature introduces a recovery branch not covered here. Maintain explicit expected supported work, missing inputs, safest next action and exact resume input.
