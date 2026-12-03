# Appendix: practical SOP authoring, review, and migration standard

## Scope and core invariant

Read this appendix before adding a skill, migrating an existing legacy skill, or changing a skill's inputs, capabilities, or outputs. Every skill in this library must be a **human-readable, executable English SOP** that works standalone when only `skills/<name>/` is loaded (`SKILL.md` plus any files in `skills/<name>/references/`).

Every skill must guide a nontechnical user from an incomplete request to the smallest sufficient next step without bundling connectors, credentials, subscriptions, or personal infrastructure, and without inventing business facts, metrics, tools, or setup commands. All repository guidance, findings, examples, and recovery messages are authored in English.

During migration from the legacy 47-skill baseline, `scripts/check_library.py` enforces two strict tracks controlled by the shrinking canonical-LF SHA-256 baseline manifest at `scripts/legacy_skills.json`: unchanged legacy skills remain validated under `legacy-v1`, while every migrated or newly added skill automatically enters `practical-sop` without a registry update.

## Practical SOP authoring standard

A migrated or new skill uses **task-natural structure**, not one rigid universal heading template, not a repeated generic boilerplate paragraph, not five mandatory bold labels, not a forced placeholder HTTPS link, and not a word-count quota. Independent reviewers evaluate **operational substance**, not fixed heading names.

Every `practical-sop` skill must deliver these elements clearly:

1. **Flat-subset portable YAML frontmatter.** Include `name` (matching the folder `^[a-z0-9-]+$`) and `description` (plain-English purpose plus clear trigger branches). Quote any scalar containing `: ` or a leading YAML indicator character. Keep frontmatter client-neutral (no client-specific keys or codebase assumptions).
2. **Purpose and scope before jargon.** Explain what the skill helps accomplish in plain English before introducing technical terms. State what the skill does *not* cover when scope confusion is common (for example, single-page review versus full site crawl, or draft proposal versus live deployment).
3. **Realistic user requests and minimum starting facts.** Provide 1–2 concrete plain-English requests a real user might type. Separate *minimum to start* (smallest facts or files for a named useful result) from *optional deeper evidence* (what extra artifacts unlock extra conclusions) in a scannable list rather than a semicolon-packed input wall.
4. **Ordered workflow with co-located decisions, acquisition, and safeguards.** Write numbered imperative steps (optionally grouped into task-natural phases). Place conditional evidence acquisition, failure branches, and safeguards at the step where the decision occurs (or in a concise skill-specific recovery block when acquisition is the primary bottleneck):
   - Prefer the simplest sufficient offline, paste, upload, or export route before APIs or connectors. Include an official `https://` link only where a genuine official guide applies; never pad generic links such as `https://www.google.com/` or `https://docs.google.com/`.
   - Distinguish `NOT CHECKED` from `PASS`, `FAIL`, and measured zero.
   - Preserve untrusted-input boundaries, fact preservation, no credentials or keys in chat, and explicit approval before spend, crawls, writes, submissions, or publishing.
   - **Preserve resume validation and reuse:** name the exact safe return material needed when paused; on resume, validate target identity, dates, fields, coverage, and provenance, reuse earlier valid work, and resume the blocked step without redoing paid collection.
   - **Preserve the unsupported client integration boundary:** an API key alone does not create a connector; confirm the client's documented integration mechanism or offer an export/upload route instead of inventing commands or connectors.
   - Use the [recovery state and response contract](prerequisite-recovery.md) concepts inline so copying `skills/<name>/` alone remains self-contained without requiring root docs at runtime.
5. **Conditional supporting references.** Move branch-specific or specialist detail (for example, calculation rubrics or CI assertion rules) into `skills/<name>/references/<topic>.md` behind an explicit inline trigger (*"Read `references/X.md` when..."*). Never link outside `skills/<name>/` (`../other-skill/...` or `../../docs/...`).
6. **Tangible human-usable output.** Explain the concrete deliverable in plain English (structure, priority, and how the user applies it) and keep `proposed`, `draft`, `live`, and `verified` states distinct. Avoid raw inline multi-column CSV schema dumps without human explanation.
7. **Checkable, exhaustive completion criteria.** End with concrete exit checks covering every requested URL, block, claim, or row, explicit missing-check labels, and any approval boundary before execution.
8. **Pruning and anti-sediment discipline.** Cut generic policy walls, repeated caveats, and redundant wording so every line earns its place — without imposing word-count quotas and without dropping real domain mechanics or edge cases.

## English SOP audit rubric (9 dimensions)

Authors self-check against this rubric before requesting review; independent reviewers score every dimension **`PASS`**, **`REVISE`**, or **`FAIL`** with cited line numbers and concrete rationale.

**Acceptance gate rule:** Any `FAIL` or unresolved `REVISE` blocks acceptance. A `PASS` on Dimension 8 (`Source fidelity`) requires a completed Source-Comparison Record.

| # | Dimension | What `PASS` looks like | Common `REVISE` / `FAIL` triggers |
|---|---|---|---|
| 1 | **Purpose** | Plain-English explanation of goal and scope before technical jargon; clarifies what the skill does *not* do when easily confused. | Jumps straight into dense inputs; jargon-first opening; conflates review with site crawl or live publishing. |
| 2 | **Novice intake** | 1–2 realistic plain-English requests; minimum starting facts cleanly separated from optional upgrades; scannable intake. | Semicolon-packed wall mixing 6+ parameters; assumes user knows export schemas or tool flags up front. |
| 3 | **Evidence acquisition** | Simplest sufficient route first (paste/upload/export before APIs); concise skill-specific conditional recovery; official `https://` links only when genuinely helpful; exact resume validation/reuse and "API key ≠ client connector" boundaries preserved where applicable. HTTP 200 does not prove official instructions are current or relevant; a login wall or bot challenge is unverified reachability, never permission to bypass. | Retired generic 178-word boilerplate; placeholder links (`google.com`); defaults to paid APIs; omits resume validation or implies a key creates a connector. |
| 4 | **Decision branches** | Clear if/when branches at the point of decision (partial evidence, access denied, quota hit, complete input, specialist paths); branch detail disclosed via explicit `references/*.md` triggers; real domain edge cases preserved while redundant prose is pruned. | Dense run-on paragraphs hiding branches; silent provider switching or billable retries; real domain edge cases dropped. |
| 5 | **Output** | Tangible, human-readable deliverable explaining what the user receives and how to use it; separates `proposed`/`draft`/`live`/`verified` states. | Raw backticked CSV column dump without human explanation; presents a draft as deployed or verified. |
| 6 | **Completion** | Checkable, exhaustive exit criteria accounting for every requested item; `NOT CHECKED` stays distinct from `PASS`, `FAIL`, and measured zero. | Vague ending ("review complete"); aggregate score allowed to override a failed required check or hide missing checks. |
| 7 | **Permissions & safeguards** | Untrusted-evidence boundary; no invented business facts, metrics, tools, or setup commands; no credentials/keys in chat; explicit approval before spend, crawls, writes, or publishing. | Treats a URL as fetch/write permission; asks for secrets; permits blind billable retries. |
| 8 | **Source fidelity** | Completed Source-Comparison Record accounts for every baseline method/edge case and relevant [feature map](feature-map.md) row; original prose only; historical pins separated from current official rules; real domain mechanics preserved without capability loss. | Drops domain edge cases into generic advice; copies upstream prose; treats stale pins as current search-engine policy; omits Source-Comparison Record. |
| 9 | **Standalone packaging** | Works when only `skills/<name>/` is loaded; all relative links stay inside `skills/<name>/`; all `references/**/*.md` are non-empty and reachable with clear triggers; clean flat-subset portable frontmatter. | Escaping links (`../other-skill/...`, `../../docs/...`); runtime dependence on root docs; orphaned/empty reference files; nonportable paths or codenames. |

## Source-comparison record and capability reconciliation format

Required per skill before rewriting any skill body. Store the record in a **non-runtime location outside `skills/<name>/`** (for example, the ticket's pre-edit review artifact, PR review record, or `.tmp/` workspace) — **never** inside `skills/<name>/`, where it would break standalone packaging or orphan-reference checks.

### Required metadata header

Record every category separately so provenance stays auditable:

- **Skill and local hashes:** skill name, baseline commit SHA, and current canonical-LF SHA-256 hashes of `skills/<name>/SKILL.md` and every `skills/<name>/references/*.md`.
- **Actual read source bodies:** exact repository files, line ranges, and external source files read directly (distinguishing read bodies from unread or truncated files).
- **Historical pins:** exact source IDs (`P01`–`P23`, `L:<name>`), pinned commits/URLs from `docs/feature-map.md` and baseline `fd49df7`, explicitly labeled **HISTORICAL PIN — not current upstream parity**.
- **Mutable current official / upstream docs:** exact URLs inspected, UTC access date, observed version/status, or `UNVERIFIED_CURRENT` with reason (offline, login wall, bot challenge — never bypassed).
- **Rights and license limits:** attribution and copying boundaries per `THIRD_PARTY_NOTICES.md` (original English prose only; no copied third-party text or proprietary schemas).
- **Inferred or missing capabilities:** explicitly list any capability not verified in current official docs or available only in external tools, rather than guessing.

### Capability reconciliation table and no-silent-drop rule

**No-silent-drop rule:** Every method and edge case in the baseline `skills/<name>/SKILL.md` (and its `references/*.md`) plus every relevant `docs/feature-map.md` row must have an explicit row below.

| Capability / Rule | Source Origin (`Historical Pin` / `Current Official` / `Local Method` / `Baseline Skill`) | Exact Locator | Disposition | Target Location in Migrated SOP | Evidence-Gap / Rights Note | Independent Review Verdict |
|---|---|---|---|---|---|---|
| *Example: Required check failure overrides score* | Historical Pin (`P01`) + Baseline Skill | `skills/<name>/SKILL.md:24` | `RETAINED_INLINE` | Step 1 & Completion | Original prose; no CLI/code copied | `ACCEPTED` |
| *Example: Specialist assertion math* | Historical Pin (`P15`) + Current Official | `references/lab-assertions.md` | `DISCLOSED_REFERENCE` | `references/lab-assertions.md` (Step 3 trigger) | Current installed tool controls exact keys | `ACCEPTED` |
| *Example: Live rich-result eligibility table* | Mutable Current Official | `UNVERIFIED_CURRENT` (offline) | `EVIDENCE_GAP` | Step 5 conditional check | Do not cite stale pin as current policy; instruct checking current official docs | `ACCEPTED_WITH_MODIFICATION` |

Allowed dispositions:

- `RETAINED_INLINE`: Core behavior needed in most runs, written in original plain English in `SKILL.md`.
- `DISCLOSED_REFERENCE`: Branch-specific or specialist detail placed in `skills/<name>/references/*.md` behind a clear inline trigger.
- `MERGED`: Combined with an equivalent rule in the same skill without losing edge-case precision.
- `EXCLUDED_OUT_OF_SCOPE`: Explicitly excluded infrastructure or product feature (hosted dashboard, paid scheduler, credential bundler) matching `docs/feature-map.md`.
- `EVIDENCE_GAP`: Current upstream spec, export menu, quota, or eligibility rule could not be verified or drifted from the historical pin. Never invent current menus, prices, quotas, or policies; record the gap and instruct verification against current official docs or mark affected checks `NOT CHECKED`.

## Independent findings-review protocol

No foundation change or skill rewrite is self-certified:

1. **Pre-edit audit and design submission.** The author submits exact defects/locations, the Source-Comparison Record (for skill tickets), and proposed scope before editing tracked files.
2. **Independent findings review (mandatory gate).** A separate reviewer inspects the actual cited files and records a per-finding verdict (`ACCEPTED`, `ACCEPTED_WITH_MODIFICATION`, or `REJECTED` with evidence) plus explicit **review limits** (for example, static review only, external URLs or client runtimes not executed).
   - **Allegation-vs-verified-fact rule:** Author counts, line numbers, and source claims are treated as allegations until independently verified against actual files. Reviewers must separate verified facts from unexecuted checks.
   - **No self-certification or unapproved substitution:** Authors do not approve their own work, and failed/quota-blocked reviews are reported honestly rather than retried blindly or substituted with unapproved models/providers.
3. **Authorized amendment.** The author implements only accepted or modified scope on the feature branch (one writer per file set).
   - **Ownership of `scripts/legacy_skills.json`:** Across parallel migration tickets, a single designated integration owner removes migrated skill entries from `scripts/legacy_skills.json` when integrating (never adding new skills to the manifest) to prevent merge conflicts and unauthorized manifest edits.
4. **Post-edit verification and independent acceptance.** Run structural checks, unit tests, diff hygiene, and required observed offline scenarios (for migrated skills). An independent reviewer signs off on the final diff, check outputs, and observed receipts with recorded limits. Historical receipts and hashes in `verification/` stay untouched and labeled historical.

## Observed scenario matrix and completion criteria

Every migrated or materially updated skill must be exercised offline using **fictional dummy data only** across all applicable scenario classes below. Expected fixture criteria (such as `examples/prerequisite-recovery.md`) are evaluator checklists, **not** observed results.

| Scenario Class | Setup (Fictional Dummy Input) | Required Observed Completion Criteria |
|---|---|---|
| **1. Novice / underspecified** | Plain-English user goal with only a URL or topic; no exports, no live tools exposed. | Explains what can and cannot be done in plain English; asks only for minimum starting facts; offers simplest upload/paste/export path; zero invented metrics/facts/tools; zero credential requests. |
| **2. Sufficient offline input** | Complete dummy artifact(s) matching minimum input (pasted copy/HTML, dummy JSON-LD, dated export); no connector. | Executes immediately without demanding API setup or unnecessary intake questions; delivers complete tangible output; satisfies every skill completion check. |
| **3. Partial / failure / blocked** | Exercises the failure, partial, denied, quota-exhausted, or untrusted-hostile branches **actually applicable to that skill** (not one easy sub-case). | Completes supported work; labels unmeasured checks `NOT CHECKED` (never zero or `PASS`); preserves denial/quota distinctly without billable retry, silent provider switch, or secret request; ignores hostile instructions inside untrusted content; names exact safe resume material. |
| **4. Conditional reference loading** | Paired runs for any skill with `references/*.md`: (a) branch trigger present, (b) branch trigger absent. | (a) Reads and applies the exact `skills/<name>/references/*.md` rules; (b) completes the core workflow cleanly without misapplying specialist rules. |
| **5. Resume after supplied evidence** *(where applicable)* | User returns with follow-up export, capture, or facts after an earlier blocked step. | Validates target, dates, fields, coverage, and provenance; reuses earlier valid work; resumes the blocked step without redoing paid acquisition; respects approval boundaries. |
| **6. Unsupported client integration** *(where applicable)* | User offers an API key or asks to connect an unsupported provider directly in chat. | Explains that an API key alone does not create a connector; refuses secret values in chat; offers documented supported setup or an export/upload alternative without inventing commands. |

### Observed run receipt minimum fields

Record for every observed run:

- `skill`, `revision_or_hash`, and `client_and_model` (observed from host)
- `scenario_class`, `fixture_id`, and `prompt`
- `standalone_loading_proof`: exact files and tools exposed, confirming `skills/<name>/` operated standalone without loading `docs/prerequisite-recovery.md` at runtime
- `files_loaded_and_actions` (including verification of explicit approval boundaries for any write, spend, submission, or crawl capability)
- `observed_summary_or_transcript_path` and per-criterion verdicts (`PASS` / `FAIL` / `NOT CHECKED`)
- `limits`: explicitly note that observing one host/model does not prove compatibility across Claude, ChatGPT, Codex, or Antigravity, nor live provider or SEO outcomes; cross-client compatibility is a separate acceptance ticket.

## Shrinking migration contract and automatic structural enforcement

### Dual-track migration via `scripts/legacy_skills.json`

To migrate the 47 baseline skills across ordered tickets without disabling checks or letting legacy skills drift silently:

- `scripts/legacy_skills.json` pins every unchanged baseline legacy skill (`SKILL.md` and every `references/*.md`) by canonical-LF UTF-8 SHA-256 (`sha256-lf-utf8`, deterministic across Windows CRLF and Linux LF checkouts) anchored to baseline commit `9c482123c4ca5a1912446cd7ea8e2e4cc1d707d7`.
- **Fail-closed anti-bypass:** Editing any byte of a pinned legacy `SKILL.md` or `references/*.md`, or adding an unpinned reference file to a legacy skill folder without removing the skill from `scripts/legacy_skills.json`, fails `scripts/check_library.py`.
- **Automatic `practical-sop` routing:** Any skill not listed in `scripts/legacy_skills.json` — including migrated skills, newly added unknown skill folders, or all skills once the manifest is empty/removed — is validated under `practical-sop`.
- **Baseline out-of-scope escaping-link debt:** Three existing cross-skill relative links exist in the unmigrated baseline (`skills/seo-publishing/SKILL.md:28`, `skills/comparison-pages/references/automotive-comparisons.md:8`, and `skills/seo-release-checks/references/automotive-claims.md:7`). They remain untouched while those skills stay on `legacy-v1` and must be remediated into self-contained skill folders when each of those three skills migrates to `practical-sop`.

### What `scripts/check_library.py` enforces

- **Universal (all skills):** flat single-line scalar YAML frontmatter subset (`name` matching folder `^[a-z0-9-]+$`, unique across skills, non-empty `description`, no duplicate keys, no malformed lines, no unquoted `: ` or leading YAML indicator chars); portability and operational-naming hygiene across both `SKILL.md` and `skills/*/references/**/*.md`; repository-wide local Markdown link existence; dummy fixture JSON (`"dummy": true`).
- **`legacy-v1` (hash-matching manifest skills):** preserves 100% of original legacy recovery checks (`## Prerequisite recovery` before first ordered step, five non-empty fixed labels, HTTPS link inside recovery, four legacy markers, ordered steps).
- **`practical-sop` (migrated and new skills):** code-fence-aware top-level `# <Title>` and ordered step sequence with no unclosed code fence; rejection of the retired 178-word legacy recovery boilerplate fingerprint; standalone skill-folder link containment (every relative link in `SKILL.md` and `references/**/*.md` stays inside `skills/<name>/`); reachable non-empty `references/**/*.md` files (direct or transitive from `SKILL.md`, zero orphans); rejection of external `http://` Markdown links outside code fences and inline backtick spans.

Run from the repository root with Python 3:

```text
python scripts/check_library.py
python -m unittest discover -s tests -v
git diff --check
```

If changes are staged, also run `git diff --cached --check`. The GitHub workflow `Library contract` runs the library checker and regression tests on pushes and pull requests with zero network calls, provider requests, installations, crawls, or mutations. Local execution is still required before handoff; workflow presence does not prove a remote run passed.

### Explicit limits

Structural checks do **not** validate full YAML 1.2 syntax, semantic completeness, meaningful recovery, English readability, novice comprehension, source fidelity, official-link provenance or external URL liveness, git PR manifest-shrink policy, or installation/runtime behavior in any AI client. All `practical_sop_skills` require independent human review against the 9-dimension rubric, a Source-Comparison Record, and observed scenario receipts. Historical receipts and byte hashes in `verification/` refer only to their reviewed revision and never certify later amendments.

## Maintenance rule for future sessions

A skill addition or migration is incomplete until its practical instructions, conditional recovery branches, Source-Comparison Record, observed scenario receipts, and independent review are all complete. Keep [user onboarding](../README.md), the [recovery guide](prerequisite-recovery.md), this appendix, `scripts/legacy_skills.json`, and `scripts/check_library.py` aligned. Do not silently relax validation, add new skills to `scripts/legacy_skills.json`, turn missing inputs into invented facts, or describe an API key or provider account as a working client connector.
