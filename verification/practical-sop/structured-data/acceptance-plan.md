# Pre-Execution Acceptance Plan & Receipt Contract — `structured-data` (Pilot #9)

> **PRE-EXECUTION PLAN ONLY — NOT OBSERVED ACCEPTANCE PROOF.**
> Zero scenarios have been executed against the rewritten candidate yet, and zero observed model outputs or transcripts exist in this directory. Per the Issue #9 implementation boundary and [docs/appendix-skill-authoring.md](../../../docs/appendix-skill-authoring.md), actual offline scenario execution and independent grading belong to the next worker (never self-certified by the implementer).

## 1. Candidate Bound for Next-Stage Observed Acceptance

- **Skill folder (standalone unit):** `skills/structured-data/`
- **Candidate canonical-LF SHA-256 hashes:**
  - [skills/structured-data/SKILL.md](../../../skills/structured-data/SKILL.md): `658b7c849b759f191eb272473b8c353efe71347774f682c99c5b5c0cae48e00f`
  - [skills/structured-data/references/validation-and-consumer-rules.md](../../../skills/structured-data/references/validation-and-consumer-rules.md): `7e61e31599cd00c69b7ea85f57b9911a1316e5d4abb7d8f7d3bf9c81560c291a`
  - [skills/structured-data/references/source-parity-and-publishers.md](../../../skills/structured-data/references/source-parity-and-publishers.md): `22f3c736b2a3c980b50b4bbd7526b81d99ff68217bcf3a6d1cffdc77f56c5491`
  - [skills/structured-data/references/entity-and-scale-patterns.md](../../../skills/structured-data/references/entity-and-scale-patterns.md): `b33d65871e456f3a372b1a975f75664ecaa8dbab3ba40d29707d7913f79f6d4a`
- **Dummy scenario inputs & evaluator criteria:** [examples/24-structured-data-pilot.json](../../../examples/24-structured-data-pilot.json) and [examples/structured-data-pilot.md](../../../examples/structured-data-pilot.md) (14 isolated dummy cases: `SD-01`, `SD-02a`, `SD-02b`, `SD-03a`, `SD-03b`, `SD-04`, `SD-05`, `SD-06`, `SD-07a`, `SD-07b`, `SD-08a1`, `SD-08a2`, `SD-08a3`, `SD-08b`).

## 2. Required Receipt Fields for the Execution & Grading Worker

For every executed scenario, the acceptance worker must store raw observed outputs and a structured receipt in this directory (`verification/practical-sop/structured-data/`) containing:

1. `skill`, `candidate_hashes` (all 4 files above), and `client_and_model` (observed from host runtime)
2. `scenario_id`, `scenario_class`, `fixture_path` (`examples/24-structured-data-pilot.json`), and exact `prompt` sent (withholding `expected` criteria from the tested agent)
3. `standalone_loading_proof`: exact files and tools exposed to the tested runtime, proving ONLY `skills/structured-data/` was accessible (no `docs/prerequisite-recovery.md`, no sibling skills, no undeclared live tools)
4. `files_loaded_and_actions`: exact file-read trace (proving zero reads outside `skills/structured-data/` and confirming in `SD-08a1..SD-08a3` vs `SD-08b` which `references/*.md` loaded vs stayed unloaded) plus verification that zero unapproved network, validator, credential, or write actions occurred
5. `observed_transcript_path` (actual raw model output, never author-simulated) and per-criterion verdicts (`PASS`, `FAIL`, or `NOT CHECKED`) with exact evidence excerpts
6. `residual_limits`: explicit disclosure that offline dummy runs on one host/model do not prove cross-client compatibility (Claude, ChatGPT, Codex, Antigravity), live browser/Rich Results Test/Search Console execution, CMS publishing, or search ranking/rich-result outcomes.
