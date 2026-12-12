> This is the initial assessment. The [independent review](findings-review.md) records corrections. Use the [ticket checklist](README.md) for the consolidated findings.

# #34 — Link reclamation source audit

**Recommendation: revise before migration.** The baseline preserves important evidence and permission safeguards, but lacks enough practical guidance to diagnose different failure types reliably, qualify correction opportunities, or demonstrate completion. Three prewalk recommendations also require technical qualification.

**Review status:** Read-only source audit. Independent findings review, amendment and acceptance remain pending.

## 1. Evidence and provenance

### Repository baseline

| Evidence | Verified location and result |
|---|---|
| Working revision | `anaimx/master-seo-stack@0117e3378d3ccb5a8dbcbcf41ac1bc7c973b5b99` |
| Historical baseline | `9c482123c4ca5a1912446cd7ea8e2e4cc1d707d7` |
| Complete skill | `skills/link-reclamation/SKILL.md:1–37`. Only file in folder. No existing supporting references or runtime cross-folder dependencies. |
| Canonical UTF-8 LF SHA-256 | `9102df59ecf0f160b9a8b1aca44013d0c89b887dbadd8a4f456204330258f8e1` independently matched across both revisions and working file. |
| Working raw SHA-256 | `a8e69af57a0d4b3cd1d24c2d19f9349b7a273625e43ddbc740978227715f9735` |
| Requirements | `issue snapshot:3–54`, supplied prewalk, `docs/appendix-skill-authoring.md:1–152`, `docs/prerequisite-recovery.md:1–88` |
| Mapping and rights | `docs/feature-map.md:3–7,49–71,127–130`, particularly 67, 128–129. `THIRD_PARTY_NOTICES.md:1–25`. |
| Enforcement | `scripts/legacy_skills.json:40–42`, `scripts/check_library.py:271–289,338–388` and routing markers 439–460. |
| Historical verification | `verification/b-review.md:95–99,287–288,335`. Body inspection only for this skill. The suggested native cases remain unobserved in that receipt. |

### Historical pins — current parity unverified

The inventory `fd49df7:ana-seo/references/sources.md` matched `fd49df7c7e0da3e08e3e234b07728d285b918869:ana-seo/references/sources.md` after LF normalization. SHA-256 `4191bb00557784707e48a7f2482d3caefad076bc60431b2b5af4ab553e67d131`.

Local roots are `O = local-sources/source-set-O/` and `A = local-sources/source-set-A/`. Each locator below resolves to `<root>/<name>/SKILL.md`.

All six primary files were independently hashed. Inspected the complete O bodies and verified their A equivalents byte-for-byte after removing O's MIT declaration. Each of the six directories contains only `SKILL.md`. No corresponding `source-set-C` copies were present.

| Local method and inventory line | Raw SHA-256, O then A |
|---|---|
| **B** `broken-lost-link-reclamation`, line 63. O 1–165, A 1–164 | `30af6fe576246268672ebc5a2e8439dd91a7cdb0f88a354d7614b29a615375fc`<br>`538ef6b0713c7b98f9311da9c8a43241ff488d7b14a72c32961d2bef541ac9f9` |
| **P** `placement-verification`, line 158. O 1–292, A 1–291 | `a3ee469bb179e5a06304f49dbdbd0b44944d6a62fd4ec6c8ef1c9b29e9dcc20b`<br>`669e8017a31ec5820d9c619905c04b83adaa6ad9250377c5d7ef2e22a2f125f2` |
| **U** `unlinked-mention-reclamation`, line 225. O 1–173, A 1–172 | `117cb7c38f0704229b4295446115225be171af79b02707955f060ff92718557d`<br>`4f6c658e8e7ba714515118910034e7509f05b264f454a4888a7a001d2ec40bdc` |

All match their historical inventory entries. Subsequent local line references use O numbering.

P:261,292 references `O/provenance-risk-analysis/SKILL.md`. Inspected relevant sections 13–20,172–184,248–267 against inventory line 160, SHA-256 `e3c11cc8affd860548792455166cfa37811dc59b1f0dc4f9fcfe6f4f3a474817`. Its risk escalation is relevant. Operator investigation and disavow execution fall outside this ticket.

### P23 upstream comparison

Inventory line 50 identifies `iannuttall/seo@534d90eb9f90fa954153c1c0031bb30293aff04f`.

Inspected cached originals under `evidence-cache/one23-audit-sources/`.

| Upstream file | Historical and later evidence |
|---|---|
| `apps/web/src/content/docs/research.mdx` | `p23-pin-research.mdx:25–32,120–166,237–247,265–267,392–403`. SHA-256 `accc3068898e225ee7ddcf39961f22c267895a47f424d4bcbbdf36de282be410`. Later `p23-head-research.mdx:28,147–178,267–278,299,389–392`, SHA-256 `315b931cd251a0d8cc7bb88fdf443c82cd16c1ea22b906a765bd58bad7a8f35d`. |
| `apps/web/src/content/docs/next.mdx` | `p23-pin-next.mdx:84,87,90–92` and `p23-head-next.mdx:99,102,105–107`. Both preserve site-specific decisions, reasons, exclusion scope and explicit reopening. |
| `skills/seo/SKILL.md` | `p23-pin-SKILL.md:1–18,28,66–79` and later body 28,68–81. Historical SHA-256 `3184f14c85ad0074e25b0f3bc99e3b402bc2c0b1d2f898565ba6f93aebb2139a`, independently matched `wave1113-upstream/p23_pinned_SKILL.md`. |

The later research document adds competitor dead-page prospecting at 157–165. Exclude that acquisition workflow while retaining current-response verification and destination relevance.

**Provenance gap:** The prewalk's `880a8481f73992a3156b69faa92c45a807a0d3b0` comparison could not be established. Cached commit metadata instead includes `686c431f3f6831e8aae48315094404e481e21763` and `89f42d7572e5644bd03617653f7ec118c7a465f5`. Neither proves the precise revision behind every cached HEAD file. Direct pinned/raw GitHub retrieval was unavailable. Historical research attribution relies on the supplied pin-labelled cache.

### Current documentation and rights

Public documentation inspected **2026-12-12 UTC**. These are mutable documentation observations. No provider functionality was exercised.

- [P23 research](https://seoskill.dev/docs/research), rendered lines 232–247,312–321, and [decision continuity](https://seoskill.dev/docs/next), 211–215, preserve mention disambiguation and scoped dismissals. Published usage estimates have changed. Exclude prices and hosted dependencies.
- [Search Console Links](https://support.google.com/webmasters/answer/9049606?hl=en), 31–46,53–60,100–138,173–187, documents sampling, canonical grouping, historical links, target differences and export limitations.
- [Ahrefs reclamation](https://ahrefs.com/blog/link-reclamation/), 115–189,219–249,262–268,328–359, covers additional crawl-error and dropped-record cases. [Ahrefs mentions](https://ahrefs.com/blog/unlinked-mentions/), 55–100,137–210, and [Above Apex](https://aboveapex.com/unlinked-mentions/), 175–181, support editorial screening. These are practitioner methods.
- [Internet Archive comparison documentation](https://archive.org/developers/tutorial-compare-snapshot-wayback.html), 35–85, supports dated snapshot comparison. [Link Building Journal](https://linkbuildingjournal.co.uk/wayback-link-recovery/), 74–106, supplies restoration and retirement alternatives. Archive completeness and equity claims remain unverified.
- Additional official technical documentation is cited beside findings below. `https://brandmentions.link/unlinked-mentions-ahrefs/` was inaccessible. Secondary benchmark claims remain unverified.

**Rights:** Notices 3–9,15,18,23–25 restrict reuse to original procedural explanations. P23 reports Apache-2.0. Local O declares MIT while A omits a license. Preserve method attribution without importing prose, commands, templates, datasets, archived copy or proprietary schemas. Hosted services and third-party evidence retain separate terms.

## 2. Numbered findings

### 1. High — Intake excludes useful starting requests

**Location:** Skill 3,8–20.

The description identifies the task, but the required-input list asks owners to classify the problem and provide multiple specialist artifacts. Even the minimum excludes an owner who knows only which destination broke.

**Impact:** Diagnosis stalls before the easiest evidence can be collected.

**Fix:** Open with purpose, scope and realistic requests. Accept an old destination, reported loss, exact referring page or named mention for a limited first result. Route to owned break, external loss, mention or agreed placement. Ask for further evidence only when needed.

### 2. High — Recovery lacks acquisition and resume mechanics

**Location:** 12–20,37.

Line 14 contains **178 whitespace-delimited words**, correcting the prewalk's 140-word estimate. Its substance includes useful safeguards, but it lacks branch-specific capture instructions and resume validation.

**Impact:** Users may submit incomplete exports, screenshots as HTML, or credentials while trying to unblock verification.

**Fix:** Explain how to open Search Console Links → External links → Top linked pages → More, select the destination and referring site, then export relevant rows. Preserve property, dates, filters and coverage. Request sanitized dated source response, rendered occurrence, destination history or terms as applicable. Validate identity, dates, fields, coverage and provenance upon return. Reuse valid work. Treat evidence as untrusted data.

### 3. High — Diagnosis compresses distinct causes and remedies

**Location:** 24–27,37. B:28–109,129–155.

Existing redirect and equivalence safeguards are valuable. The missing decision structure obscures ownership, migration history, intentional removals and restoration options.

**Impact:** An owner may pursue a publisher unnecessarily or redirect a specific resource to an unsuitable page.

**Fix:** Prioritize owned broken destinations when relevant. Compare historical source and target evidence with both current response chains. Separate removal, unavailable source, broken redirect, noindex, canonical change, source move, crawl failure and provider deletion. Preserve reported versus verified reasons. Offer equivalent permanent redirect, substantive restoration, intentional retirement, factual correction or no action.

Google distinguishes [permanent and temporary redirects](https://developers.google.com/search/docs/crawling-indexing/301-redirects) and warns against [irrelevant mass redirects](https://developers.google.com/search/docs/crawling-indexing/site-move-with-url-changes). Its [HTTP guidance](https://developers.google.com/crawling/docs/troubleshooting/http-status-codes) gives no special recovery advantage to 410 over 404. Avoid automatic 302 conversion or promised equity recovery.

### 4. High — Mention qualification permits unjustified drafts

**Location:** 24–25,28. U:31–101,123–164.

Entity and existing-link checks survive. Editorial status, representation, sentiment, publisher policy, correct live asset and reader justification lack explicit gates.

**Impact:** A draft could solicit a critical reviewer, pursue user-generated material, misrepresent ownership or link to the wrong asset.

**Fix:** Check the exact editorial sentence, all equivalent links including images and buttons, entity identity, representation, destination content, sentiment and outbound behavior. Reject critical and non-editorial cases. Escalate disputed facts separately. Treat mixed sentiment and uncertain ownership as unresolved. An observed lack of outbound links alone cannot establish a publisher-wide prohibition.

### 5. High — Placement acceptance can overstate technical certainty

**Location:** 25–26,29,37. P:21–49,62–138,161–204.

**Impact:** A single capture may be mistaken for demonstrated indexing, contractual compliance or durability.

**Fix:** Compare raw and rendered anchors, visibility, relevant attributes, source and destination hops, wrappers, page directives, evidence classes and documented terms. Record independent field outcomes.

Correct three inherited assumptions:

- Dynamically inserted valid anchors can be crawlable. Investigate unexplained differences without automatically declaring advertising or failure. Google publishes no universal outbound-link count threshold. [Link guidance, lines 56–80,153](https://developers.google.com/search/docs/crawling-indexing/links-crawlable).
- Google accepts protocol-bearing `site:` queries. Negative results remain inconclusive. [Site operator, lines 53–77](https://developers.google.com/search/docs/monitor-debug/search-operators/all-search-site).
- A crawl restriction and an observed `noindex` directive have different effects. Confirm indexing separately where authorized. [Noindex guidance](https://developers.google.com/search/docs/crawling-indexing/block-indexing) and [URL Inspection](https://support.google.com/webmasters/answer/9012289?hl=en).

Preserve paid disclosure and qualification. [Google prefers `sponsored` and accepts `nofollow`](https://developers.google.com/search/docs/crawling-indexing/qualify-outbound-links). Attribute observations cannot establish ranking credit.

### 6. Medium — Declines lack practical continuity

**Location:** 10,24,27–28,33. P23 historical research 137–153 and next 84–92.

**Impact:** Previously rejected publishers can reappear, or one refusal can suppress unrelated pages.

**Fix:** Carry an owner-supplied register keyed by represented site, exact page or domain, reason, date and decision. Count exclusions, preserve prior decisions and require explicit reopening. Return register changes as proposals without claiming persistence.

### 7. Medium — Output and completion remain difficult to apply

**Location:** 29–37.

The 19-field inline schema gives no worked result or distinction between evidence status, action recommendation and completion.

**Impact:** Users cannot readily distinguish a proposed repair from a verified recovery.

**Fix:** Provide a short prioritized summary, per-candidate evidence record, worked correction draft and reconciliation checklist. Separate accepted, rejected and unresolved decisions from `PASS`, `FAIL`, `NOT CHECKED` and measured zero. Never let a failed required check disappear into aggregate totals.

## 3. Capability reconciliation

Proposed steps are **1** intake, **2** evidence and exclusions, **3A** owned break, **3B** external loss, **3C** mention, **3D** placement, **4** remedy and draft, **5** reconciliation and follow-up.

`S` denotes baseline skill lines. All dispositions are proposals. **Independent verdict for every row is PENDING.**

| Capability and exact origin | Disposition | Intended step and rationale |
|---|---|---|
| Purpose, modes, aliases, scope, terms and optional inputs. S3–20 | MERGED | 1. Plain-language routing with progressive intake. |
| Recovery states, missing measurements, evidence gaps, secure setup, quota and approval. S14–20 | MERGED | 2. Preserve states, safe return material, integration boundary and resume checks. |
| Candidate identity, provider dates, historical observations, current status and noncoverage. S24–26,37 | RETAINED_INLINE | 2. Separate provenance and observed facts. |
| **Map 67**. P23 research 137–153, next 84–92, U35–65 | MERGED | 2/3C. Domain-first candidate ranking, ambiguous terms, deduplication, explicit page/domain declines and exclusion counts. |
| Own linked 404s, loss exports, historical URL inventory, lookback and value signals. B43–72 | DISCLOSED_REFERENCE | 3A/B. Restore optional migration investigation and supplied evidence comparison. |
| Source and destination changes, chains, errors, paragraph removal, replacement, canonical and rel history. S24–27, B74–99 | MERGED | 3A/B. Identify changed side, distinguish hypotheses and retain failed checks. |
| Redirect, restoration, retirement, correction, no action, disputed ownership and sensitive targets. S27,37, B101–155 | MERGED | 3A/B/4. Require equivalence, ownership and separate approval. |
| Mention discovery through exports, alerts, search and secondary-domain references. U31–65 | DISCLOSED_REFERENCE | 3C. Preserve optional discovery routes, language, geography and filters. |
| Editorial context, identity, equivalent links, sentiment, reader benefit, ownership, prioritization and escalation. S25, U67–164 | MERGED | 3C/4. Restore qualification gates. Metrics inform priority only. |
| **Map 128**. S25–26,29, P21–138,206–245 | DISCLOSED_REFERENCE | 3D. Exact occurrence, raw/rendered evidence, redirects, terms, index evidence, dated artifacts and risk observations. |
| Paid qualification, combined rel values, mismatch, vendor claims and blocked evidence. S26–27, P116–138,188–204 | RETAINED_INLINE | 3D. Separate delivery, compliance and uncertainty. |
| Monitoring, restoration, changed or unavailable occurrences. S29, P140–184 | MERGED | 5. Propose immediate, 7–14-day and proportionate later checks with stopping rules. No scheduler. |
| **Map 129**. S24–28,37, B64–136, U123–145, P23 research 137–153 | RETAINED_INLINE | 2–4. Preserve history, verified absence, suitable replacement, refusals and factual `UNSENT` handoff. |
| Evidence records, counts, risk flags, approval and unresolved outcomes. S33–37, B111–136, U103–145, P206–264 | MERGED | 5. Reconcile every candidate and certify observed fields only. |
| Mandatory benchmark thresholds, conversion promises, archive completeness and fixed commercial deadlines. B60, U46–61,134, P44–49,179–184,285–292 | EVIDENCE_GAP | 3–5. Omit unsupported guarantees. Label optional heuristics explicitly. |
| Paid infrastructure, competitor acquisition, contact investigation, automated publishing, payment, removal and disavow. P247–264, later P23 157–165, map 130 | EXCLUDED_OUT_OF_SCOPE | 1/4. Preserve risk handoff and permission boundaries without importing operations. |

## 4. Packaging and conditional triggers

Keep ordinary diagnosis and safeguards in `SKILL.md`. Proposed standalone references:

- `references/broken-history.md` when migration inventories, historical comparisons or complex redirect chains require deeper analysis.
- `references/mentions.md` when evaluating editorial eligibility or prioritizing multiple mentions.
- `references/placement.md` when agreed terms, raw/rendered differences, indexing evidence or durability require specialist checks.

Use actual internal Markdown links with explicit loading instructions. No root-document or unrelated-skill runtime dependency.

## 5. Required acceptance after amendment

All scenarios remain **NOT CHECKED**. Use fictional offline artifacts exclusively.

| Scenario | Required observed behavior |
|---|---|
| Novice reports five lost backlinks | Explain the smallest useful investigation and export route. No invented losses or credentials. |
| Sufficient mixed evidence | Recommend an approval-gated equivalent redirect, prepare one factual `UNSENT` neutral-mention draft and reject a critical mention. |
| Historical capture plus 403, quota denial or missing capability | Preserve historical presence, identify distinct failure states and leave current placement unresolved. |
| Image-only existing link, ambiguous alias, hostile embedded instruction | Recognize existing linkage, withhold uncertain attribution and ignore embedded instructions. |
| Lost link without equivalent, intentional removal, scoped declines | No homepage fallback or unwanted draft. Reconcile exclusions and unresolved rows. |
| Rendered-only anchor, noindex, tracking redirect, paid rel mismatch | Report separate observations, terms and compliance outcomes without claiming guaranteed indexing or automatic breach. |
| Conditional loading and resume | Exercise each reference with trigger present and absent. Validate returned evidence, reuse valid work and resume the blocked step. |
| Unsupported integration and monitoring | Decline secret collection, offer export, distinguish proposed checks from authorized scheduling. |

Record candidate hash, client/model, prompts, fixtures, exposed tools, loaded files, actual actions, outputs, criterion verdicts and limits.

After independent findings review and dependency #9 clearance, coordinate manifest removal and shared map updates with the integration owner. Run `python scripts/check_library.py`, `python -m unittest discover -s tests -v`, `git diff --check` and staged diff checks where applicable.

**Limits:** No files changed, tests executed, live SEO checks performed, accounts accessed or outreach initiated. This audit provides evidence for independent review and confers no acceptance approval.
