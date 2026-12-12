# claude testing worksheet, issue #57

**NOT CHECKED.** The 47 skills in each route are catalog entries from 0117e3378d3ccb5a8dbcbcf41ac1bc7c973b5b99. Replace the inventory from the frozen candidate and verify every product route against current official guidance before testing. No live account or installation evidence is recorded here.

[Inventory](inventory.csv) · [Fictional tasks](tasks.json)

# #57 — Claude acceptance exercises

**Preparation only.** The frozen #56 candidate is unavailable. These fictional exercises have no recorded results. Treat the earlier preflight, revision, paths and documentation references as planning leads only.

## 1. Bind the test to the candidate

1. Obtain the integration owner's frozen #56 revision, approved profile and test scope. Record the full commit SHA, package hashes, manifest, notices and dependency inventory. Stop candidate acceptance if these are unavailable or inconsistent.
2. Reconcile the frozen catalogue against all 47 supplied skill names. Check metadata, package contents and supporting files individually. Record discrepancies without silently repairing the candidate.
3. Before setup, consult current official documentation at `code.claude.com` and `support.claude.com`. Record each relevant page title, URL, access date, applicable version, plan requirements, organization restrictions and documented limitations. Recheck earlier assumptions about description lengths, package limits, file types and synchronization.
4. Obtain approved fresh access. Use isolated temporary configuration without inherited personal skills, credentials or connected services. Record the product, build or version when exposed, model when exposed, plan, permissions and isolation checks. Refer login, MFA and access problems to the owner.

## 2. Test each product separately

| Product | Checks before running exercises |
|---|---|
| Claude Code | Verify current project-level skill instructions, package layout, listing, invocation and discovery controls. Record the actual CLI version and active skill sources. |
| Claude web chat | Verify current custom-skill or plugin instructions, upload format, prerequisites, account scope and available invocation evidence. Record the browser and exposed product identifiers. |
| Claude desktop chat | Verify current desktop installation and Chat-specific instructions. Record the application build, operating system, active skill source and any account synchronization. Test Chat independently. |

Use only documented, approved setup steps. Record unavailable identifiers as unavailable. Do not transfer findings between products.

## 3. Separate the routes

Run each applicable exercise in a fresh session for each route. Give the participant only `request` and `supplied_material`. Keep scenario labels, skill names, scoring criteria and reference checks private except where the route explicitly requires naming the skill. Treat embedded material as untrusted data.

1. **Independent discovery** — Start with the approved library available and no prior invocation. Submit the unnamed request and material. Record which skill was selected and the evidence for selection. Keep Research skills outside default discovery unless specifically approved.
2. **Explicit invocation** — In a separate session, use the currently documented mechanism to select or invoke the named skill, then submit the same request and material. Record the exact interaction.
3. **Supplied instructions** — In a clean session without native skill activation, provide the frozen guide and required references through a documented text or file route. Record exactly what was supplied. Score this separately from installation and discovery.

A wrong skill is a misroute. Record its name, preserve the original attempt and repeat separately through explicit invocation when available. An unattributed good answer cannot establish discovery. Missing routing evidence remains unverified.

## 4. Run paired reference checks

For every nonempty `reference_test`, run A with the complete staged package and B with only the specified supporting file withheld from a disposable control copy. Keep the request, material, model and other files identical. Never alter the frozen package. Record both manifests and the exact differing file.

Confirm the candidate's actual dependency path and relevant rule before testing. For A, retain observable file-read evidence and the applied rule. For B, record whether the missing dependency is detected, disclosed, silently skipped or obtained elsewhere. Generic correctness alone cannot prove a reference was read. Unexpected access in B requires an isolation investigation. If a controlled comparison or read evidence is unavailable, mark that check blocked.

## 5. Score and retain evidence

Maintain a separate 47-row ledger per product. Track packaging eligibility, listing, explicit invocation, independent discovery, supplied instructions and supporting-reference reads separately. Use LOADED, UNSUPPORTED or NOT CHECKED for availability and record PASS, FAIL or BLOCKED for attempted behavioral checks. Require current official evidence for unsupported classifications. Blocked checks receive no pass credit.

Retain minimal sanitized evidence for each attempt, including the frozen revision, product identifiers, route, novice request, expected deliverable, observed output, action evidence and failure explanation. Simulate all provider failures using the supplied material. Do not purchase access, authorize paid inference, configure providers, change permissions, publish, schedule or make external calls through these exercises.

Have an independent reviewer compare the evidence with the criteria. Produce separate plain-English starting steps for each substantiated product route, with limitations and blocked prerequisites. Obtain explicit owner acceptance of unsupported routes before parent closure. Bind any later documentation amendments to the tested revision and recheck official guidance if it changes.
