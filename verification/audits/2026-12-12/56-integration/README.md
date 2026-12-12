# Integration · Issue #56

[Audit register](../README.md) · [GitHub checklist](https://github.com/anaimx/master-seo-stack/issues/56#audit-findings-and-proposed-amendments)

[Readiness audit](preflight.md) · [Historical acceptance ledger](prior-evidence.md) · [Additional offline observations](rechecks.md)

All 47 skills need revision-specific evidence before the candidate can be frozen. The later offline checks leave 19 cases with unresolved findings.

## Audit findings and proposed amendments

Integration audit complete. Integration paused. Reviewed against `0117e33` on 12 December 2026.

The packaging tests at `0117e33` depend on production cross-folder links. They can break when the guides become self-contained. Historical acceptance also leaves gaps in current-revision scenario coverage.

**Additional offline observations.** On the existing files, 20 of 39 cases passed in full. The remaining 19 had partial or failed results. The exercise covered 38 earlier cases and one new reference-loading case. It does not change historical ticket status.

| Earlier skill | Full passes | What needs review |
|---|---:|---|
| #9 Structured data | 4/15 | Reference selection, source parity, public validation consent and deployment authority |
| #11 AI visibility | 5/6 | Query attribution and sensitivity to small samples |
| #12 Backlink analysis | 2/6 | Export limits, cost boundaries, graph direction and disavowal reporting |
| #17 Content brief | 6/8 | Intake, permitted links and conflicting fixture assumptions |
| #18 Content optimization | 3/4 | URL access and limits of traffic diagnosis |

- [ ] Link each of 47 skills to its audit, source comparison, independent review, reviewed commit, raw and LF-normalized file hashes and observed criterion results. Preserve historical receipts and rerun changed or uncovered cases.
- [ ] Give seo-publishing local image-seo media checks and seo-release-checks local content-brief automotive calculations, both conditionally loaded. Move relocation and forbidden-profile tests to synthetic fixtures.
- [ ] Recheck structured data for source parity, deployment authority, public validation consent and reference selection. Test the worked example both with and without a request for it.
- [ ] Recheck backlink-analysis for Search Console export caps and historical links, billable retry authorization, direct versus transpose graph direction, platform versus operator identifiers, subdomain disavow syntax and continued report visibility.
- [ ] Resolve content-brief fixture conflicts over new versus existing pages and unsupported claims. Check clarification, paste or upload guidance, allowed links, same-session caching and draft versus approval status.
- [ ] Require ai-visibility-tracking to distinguish empty from undisclosed queries per run, verify denominators and explain sample sensitivity. Make content-optimization state URL access and traffic diagnosis limits.
- [ ] Reconcile docs/feature-map.md and notices with historical sources and separately recorded fresh evidence. Document rights and retained, restored, moved, excluded or unresolved methods. Distinguish provider zeros from missing data.
- [ ] Align README with scripts/skill_profiles.json. Clarify keyword, audit, analytics and publishing handoffs in authoring and recovery guidance. Preserve flexible validation, reference containment and orphan checks.
- [ ] Freeze one reviewed revision. Document reproducible packaging and separate Claude, ChatGPT and Codex invocation routes, keeping Research opt-in and distinguishing uploads from persistent installation.

**How to verify**

Run structural, unit and diff checks on the frozen revision. Expect zero legacy entries and self-contained Operational, Research and combined packages with 43, 4 and 47 skills respectively, matching manifests and notices. Replay novice, sufficient, partial and failure cases across handoffs, checking structured-data examples and telemetry references load only when triggered.

**Evidence limit**

Claude, ChatGPT and Codex remain untested and require separate acceptance. Offline observations establish no live provider parity.
