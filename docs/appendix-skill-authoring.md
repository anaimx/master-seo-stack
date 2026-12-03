# Appendix: extending skills without losing prerequisite recovery

## Scope and invariant

Read this appendix before adding a skill or changing an existing skill's inputs, capabilities or outputs. Every skill must guide a nontechnical user from an incomplete request to the smallest sufficient next step, without bundling connectors, assuming personal infrastructure or inventing evidence. All library instructions, recovery messages and examples are authored in English.

This applies to future skills automatically through discovery by `scripts/check_library.py`: it checks every `skills/*/SKILL.md`, not a frozen list of 47 names. The checker and repository CI reject missing recovery sections, required empty fields, missing HTTPS guidance links and recovery instructions placed after the first ordered procedure. They do not generate domain-specific instructions or prove an agent follows them. Authors must supply those instructions and reviewers must exercise them.

## Extension sequence

1. **Identify ownership.** Read the current skill catalog, relevant skill bodies and [feature map](feature-map.md). Extend the existing workflow where the user task is the same. Add a new skill only for a distinct invocation or output, preserving current evidence, authorization and source-rights boundaries.
2. **Choose the smallest valid deliverable.** Name the actual user request and the minimum evidence for it. Separate optional deeper measurements. For example, a source-bound draft does not require an analytics connector; measured traffic analysis does require appropriate observations. A narrower output remains partial if the user requested more.
3. **Keep recovery in the skill body.** Add the exact section and labels below before the first ordered procedure. A user loading only this skill must receive actionable recovery instructions. Root guides may explain the contract, but must not be a hidden runtime dependency.
4. **Write skill-specific recovery.** Explain actual inputs, why they matter, the easiest manual route, relevant official links, failure handling and exact resume material. Use uploads/exports or existing authorized capabilities first. An API route needs a supported client mechanism, separate cost/permission approval and secure credential handling, not merely a link to buy a key.
5. **Update every affected mode.** If adding a new live check, provider, output or implementation step, revise its prerequisites, optional status, recovery route and resume fields in the same change. Preserve valid offline work and mark unsupported conclusions incomplete.
6. **Exercise behavior.** Add or extend a small fictional recovery scenario when the new feature adds a failure mode. Run an authorized agent with only the skill and supplied scenario, inspect the actual answer/actions and compare against the acceptance criteria. Report the client, model, input, actions and limits; an expected answer in a fixture is not an observed result. No live provider or paid inference is implied by this appendix.
7. **Run the gate.** Use the commands below after edits are complete. Repair the instructions rather than removing the field requirements or weakening tests. Update the README catalog/feature map when the task or documented source capability changed. Obtain separate owner approval before publishing, pushing or merging.

## Mandatory inline section

Use heading `## Prerequisite recovery` and these exact nonempty English bullet labels:

| Label | Required meaning |
|---|---|
| `Minimum input` | Minimum evidence for a named valid output; explain when only a narrower result is possible |
| `Optional upgrades` | Extra data or tools and the additional conclusions they enable, not blanket prerequisites |
| `Without a connector` | Actionable paste/upload/export path, or a clear explanation why the actual requested operation cannot run offline; at least one relevant official HTTPS Markdown link |
| `Access or quota failure` | Preserve denied access, partial retrieval and exhausted quota distinctly; retain evidence, avoid silent provider switching or billable retries and give an owner/export recovery route |
| `Resume with` | Exact safe return material: target identity, file/text, relevant dates/filters/fields, permission or sanitized error as needed; validate it before resuming |

Before these bullets, tell the agent to inspect supplied evidence and actually exposed capabilities, deliver supported work, and explain status, missing item, affected output and recommended next action. Use the [recovery state and response contract](prerequisite-recovery.md). Include the essential instruction inline so copying a skill body alone remains useful.

Do not copy one generic block into every skill. A citation review needs original answer spans and source passages; a sitemap review needs XML and URL evidence; publishing needs target/revision/approval and readback. Their recovery requests must differ accordingly. Provider-specific export columns and date semantics remain owned by the relevant skill.

## Acceptance matrix

For each new or materially changed recovery branch, verify the applicable cases:

| Case | Expected user-visible behavior |
|---|---|
| No connector and no evidence | Explain the missing prerequisite and simplest acquisition route; no invented metrics or tool calls |
| Upload sufficient for the task | Perform the supported task without demanding an API or irrelevant setup |
| Partial upload | Use valid rows/evidence and name the exact unsupported output and additional fields |
| Access denied | Preserve the denial and affected target, suggest owner-managed access or export, never ask for credentials in chat |
| Quota exhausted | Keep missing results unknown, stop billable retries and offer existing data or explicitly approved resolution |
| Unsupported client integration | Explain that a key alone cannot create a connector; offer documented supported setup or export |
| Complete inputs and capability | Proceed without unnecessary intake questions; preserve actual operation approval boundaries |
| Evidence supplied on resume | Check scope/date/coverage, reuse earlier valid work and resume the blocked step rather than redoing paid acquisition |

Check official-link provenance, task relevance and current instructions separately. A URL's HTTP 200 response does not prove its instructions are correct. A login wall or bot challenge is unverified reachability, not permission to bypass it.

## Automatic structural enforcement

Run from the repository root with Python 3:

```text
python scripts/check_library.py
python -m unittest discover -s tests -v
git diff --check
```

If changes are staged, also run `git diff --cached --check`. The GitHub workflow `Library contract` runs the library checker and its regression tests on pull requests and pushes. It performs no AI calls, provider requests, installations of connectors, crawl, publication or deployment. Local execution is still required before handoff; workflow presence is not proof a remote run passed. Branch protection is an owner setting, not configured here.

The regression tests create disposable skills, including previously unknown folder names, and prove that missing/empty recovery guidance fails through the real checker API and CLI. The validator also retains existing frontmatter, portability, local-link and fictional-fixture checks.

Structural checks do **not** certify English quality, sufficient data, official-link provenance, current external URLs, provider integration, installation in every client or successful runtime behavior. Preserve that distinction in verification claims. In particular, historical receipts and byte hashes refer to their reviewed revision and do not certify new amendments.

## Maintenance rule for future sessions

A feature is not complete until its recovery instructions and affected acceptance cases are updated alongside its main procedure. Keep [user onboarding](../README.md), the [recovery guide](prerequisite-recovery.md), this appendix and the checker consistent. Do not silently relax the gate, turn a required input into fabricated data, or describe a provider account as a working client integration.
