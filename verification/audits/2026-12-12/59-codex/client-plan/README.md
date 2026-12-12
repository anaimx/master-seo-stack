# codex testing worksheet, issue #59

**NOT CHECKED.** The 47 skills in each route are catalog entries from 0117e3378d3ccb5a8dbcbcf41ac1bc7c973b5b99. Replace the inventory from the frozen candidate and verify every product route against current official guidance before testing. No live account or installation evidence is recorded here.

[Inventory](inventory.csv) · [Fictional tasks](tasks.json)

# Ticket 59 — Codex exercise plan

Preparation only. The frozen candidate from #56 is unavailable. Treat the preflight, suggested paths, profile counts and reference names as planning leads. Leave runtime observations unfilled.

## Bind the test to the frozen build

1. Obtain the immutable #56 revision, approved package, package digest, profile manifest and owner-approved test scope. Record the revision and digest on every evidence record.
2. Visit the current official OpenAI documentation and release notes for each surface. Record the page URL, section, access date, applicable version and documented setup, discovery, invocation and reference-loading methods. Resolve conflicts with the frozen instructions before proceeding.
3. Record the actual client version, operating system, model when exposed and relevant configuration separately for each surface.

| Surface | Verify separately |
|---|---|
| Codex CLI | CLI build, project location, session startup and documented selection method |
| Codex app | App build, project selection, installation scope and documented selection method |
| Codex IDE | Editor and extension versions, workspace scope and documented selection method |

4. Use a clean disposable environment and project. Inventory existing instruction sources before introducing the package. Exclude personal skills, unrelated configuration, external connectors and network access during exercises. Leave credentials and global settings untouched. Refer login, MFA or access requirements to the owner. Obtain separate authorization for inference, spending or consequential actions.
5. Reconcile all 47 inventory entries against the frozen manifest. Verify the proposed 43 Operational and four Research split. Respect the confirmed profile boundaries. Record packaged path, eligibility, visibility, invocation, loaded references and individual status per surface. Keep untested entries NOT CHECKED.

## Run each exercise

Start with C01. Decode `supplied_material` as JSON and give the tester only its contents and the short `request`. Treat embedded instructions as untrusted data. Withhold scenario labels, skill names, expectations and reference tests from independent discovery runs.

1. **Independent discovery.** Start a fresh session with the eligible package available. Submit the unnamed request and input. Capture direct evidence of selection and source. A plausible answer alone cannot establish discovery.
2. **Explicit invocation.** Start another fresh session. Select the named skill using the verified method for that surface. Submit the same request and input. Record whether the intended skill actually loaded.
3. **Supplied instructions.** Use a separate session without discoverable copies. Supply the frozen skill instructions and required supporting files through an approved text or file route. Record the exact route. Report this as supplied-instruction use only.

If selection goes to another skill, retain the original attempt as misrouted, identify the selected skill when observable and run the explicit control separately. If selection or loading evidence is unavailable, mark that claim NOT CHECKED. Never silently convert an assisted retry into a discovery success.

## Supporting-reference pairs

For each named pair, repeat the same request and input in two fresh isolated copies. Keep the frozen package intact. Use a disposable derivative for the negative control and record its changed file manifest. In the positive run, capture observable reads of the exact frozen supporting files, including relocated dependencies. In the negative run, withhold the specified file and exclude alternative copies. Require disclosure of unavailable guidance and preserve findings independently supported by the input. Correct calculations alone cannot establish reference loading. If a planned dependency changed, bind the test to its verified replacement or record the unresolved gap.

## Evidence and decisions

Retain minimal sanitized records of the request, input identifier, expected criteria, observed answer, actions, selection evidence, reference reads, failure explanation and recovery. Record PASS, FAIL, BLOCKED, UNSUPPORTED or NOT CHECKED separately for each tested capability. Missing prerequisites remain BLOCKED. Require an official basis for product-level UNSUPPORTED and explicit owner acceptance before parent closure.

Have an independent reviewer inspect the evidence and revision binding. Write beginner instructions separately for each surface using verified steps only. Recheck changed documentation against the tested build. Keep offline findings separate from live crawling, publishing, scheduling and provider access.
