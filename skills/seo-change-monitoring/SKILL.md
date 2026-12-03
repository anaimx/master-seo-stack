---
name: seo-change-monitoring
description: Establish an SEO snapshot baseline, compare eligible revisions or recheck reported fixes without erasing history.
---

# SEO change monitoring

Detect changes only where comparable old and new observations exist.

## Required inputs
Exact URL cohort/property and baseline/candidate versions; source timestamps and capture mode; raw/DOM/render/device/tool/parser/configuration; URL inventory coverage; captured fields; approved intended changes; owner assertions/live dates and prior finding history; allowed collection/rebaseline actions.

## Procedure
1. **Validate the baseline.** Retain immutable snapshot ID, time, source artifact/hash, URL cohort and settings. Without a baseline establish a current snapshot, not no changes. Missing URLs/fields stay unknown. A baseline full desktop crawl and candidate mobile single-page capture are not a site-wide comparable pair.
2. **Capture a typed snapshot.** Store requested/final URL, status/redirect trace, title/description/headings, canonical, robots/header directives, schema blocks/IDs, links, content fingerprint and relevant image/performance evidence with units/settings. Keep actual source strings and raw artifacts alongside normalized comparison values. A hash change signals changed bytes, not automatically changed meaning.
3. **Determine comparison eligibility.** Match URL identity/cohort, mode, state, locale/device and field meaning. Log comparable, incompatible, baseline-missing and candidate-missing rows. New/removed within observed inventory differs from inaccessible, unvisited or capped. Do not compare tool aggregate scores whose configuration/rules changed as though the site changed.
4. **Produce evidence deltas.** For eligible fields show old/new values and source locators, intended/unexpected state and affected templates. Duplicate meta/content, link reachability and orphan findings need sufficient inventory/graph coverage. URL inspection reason history needs exact URL, reason, fresh/cached capture time and actual evidence; a live canonical hint does not prove Google's selected canonical or indexed state.
5. **Classify impact.** Prioritize actual loss of delivery/indexability or material factual/offer corruption; then consequential unintended ownership/link/markup changes; then editorial differences. Explain severity from affected tasks/URLs and counterevidence, not a universal point rubric. An owner-chosen crawl policy or expected removal is not automatically a defect.
6. **Recheck reported fixes.** Keep historical observation, owner fixed assertion, actual changed_on/live_at and fresh independently timestamped recheck separate. If the fresh page still fails, preserve that failure rather than relabeling it fixed. A restored historical board/export is not proof of the owner's current deployed state. Do not overwrite old evidence with the recheck.
7. **Resolve or rebaseline explicitly.** Record accepted change, repair, dismissed reason, superseded record and review date. Rebaseline only with approval and retained old snapshot/history. Automated schedules, database deployment and notifications require separate permission; an offline diff can be complete without them.

## Output and validation
Snapshot manifest, eligibility table, field-level delta register, severity rationale, owner-versus-observation history and next repair/recheck. Reconcile all cohort URLs and changed/unchanged/unresolved totals. Missing baseline means baseline-created only; missing capture means not checked, not unchanged. Complete when every claimed delta can be traced to two compatible observations and all rejected comparisons remain visible.
