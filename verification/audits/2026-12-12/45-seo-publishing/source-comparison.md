> This is the initial assessment. The [independent review](findings-review.md) records corrections. Use the [ticket checklist](README.md) for the consolidated findings.

# #45 — seo-publishing source audit

**Status — Pre-amendment audit complete. Independent findings review pending.**

The existing skill preserves important publishing safeguards, but lacks a practical route from an ordinary request to a verified change. The principal risks are acting through the wrong publisher, overlooking automatic downstream operations, confusing saved changes with delivered output, and losing specialist verification methods during simplification.

## 1. Scope and provenance

| Item | Verified evidence |
|---|---|
| Repository | `anaimx/master-seo-stack` |
| Working base | `0117e3378d3ccb5a8dbcbcf41ac1bc7c973b5b99` |
| Legacy baseline | `9c482123c4ca5a1912446cd7ea8e2e4cc1d707d7` |
| Skill | `skills/seo-publishing/SKILL.md:1–33`, sole tracked file in folder |
| Canonical-LF SHA-256 | `c677afafb199b337c1d08b7ab5936431ff45344a653b5479ca3de7442865a8af` |
| Working-file SHA-256 | `dccaa70e81506190455d258e8f19ab4963458156182807b2959a035a841f15b6` |
| Historical inventory | `ana-seo/references/sources.md@fd49df7c7e0da3e08e3e234b07728d285b918869`, matching `fd49df7:ana-seo/references/sources.md`, SHA-256 `4191bb00557784707e48a7f2482d3caefad076bc60431b2b5af4ab553e67d131` |

Both Git revisions and the working skill have identical canonical-LF hashes. Reviewed the supplied ticket, appendix, all 15 mapped rows, `THIRD_PARTY_NOTICES.md:3–23`, `docs/prerequisite-recovery.md:15–37,78–85`, the actual cross-folder dependency and relevant checker branches. Inspected `skills/structured-data/SKILL.md:18–35,108–115,139–169` as a workflow example.

## 2. Numbered findings

### F1 — High · Standalone packaging and missing artifact safeguards

**Location:** `SKILL.md:28`, `skills/image-seo/references/approved-media-handoff.md:1–12`.

The relative dependency escapes the skill folder. A standalone installation loses the rules governing frozen manifests, duplicate detection, delivery archives and restoration.

The prewalk understates this dependency. It covers general approved media alongside ordered orbits. Reducing it to one generic parity sentence would discard substantive safeguards from feature-map row 235.

**Fix:** Introduce an in-folder conditional artifact reference. Preserve the verification method in original prose. Leave image creation, vehicle-specific workflows and storage infrastructure outside this skill.

### F2 — High · Intake and ownership discovery are insufficient

**Location:** `SKILL.md:3–21,24`.

The opening requires owner, environment, versions, approved changes and recovery material before explaining how to obtain them. Even the minimum assumes users already have proposed values. Users requesting help writing metadata may have neither copy nor knowledge of their plugin.

**Fix:** Start with requests such as “Help me improve my About page description” and “Check whether our approved title actually went live.” Ask for the page, intended change and available text or capture. Request a redacted editor screenshot, active plugin list, template details or rendered HTML only as needed.

Map each field to its existing owner. Explain how to distinguish page fields, inherited templates, builder bindings and framework-generated output. Provide exact paste-ready values once supported by facts. Keep unknown ownership explicit.

### F3 — High · Approval sequencing and automatic side effects

**Location:** `SKILL.md:24,26–30`.

The staging action precedes the detailed operation authorization checkpoint. Source verification follows staging. The skill also overlooks indirect actions attached to an approved save.

Rank Math documents automatic IndexNow notifications on publication or update when enabled, alongside optional external content processing and preview refreshes. A metadata edit can consequently exceed the authorized scope. [Rank Math external services](https://raw.githubusercontent.com/rankmath/seo-by-rank-math/master/readme.txt)

**Fix:** Distinguish draft review, proposed patch, staging change, production change and independent readback. Allow users to request any appropriate stage directly. Before each write, verify the exact revision, target, authority, side effects, preimage, rollback and concurrent changes. Stop when an unavoidable downstream action lacks approval. Preserve unsuccessful attempts and reassess actual state before retrying.

### F4 — High · Platform verification lacks operational detail

**Location:** `SKILL.md:24,26–27,30`.

Four distinctions need explicit conditional guidance.

- **Yoast.** Its presenter returns an administrative diagnostic comment when output is empty and the viewer has `wpseo_manage_options`. Other viewers receive no description from that presenter. Inspect the actual tag, templates, filters and duplicates in the intended audience’s output. [Presenter](https://raw.githubusercontent.com/Yoast/wordpress-seo/trunk/src/presenters/meta-description-presenter.php)
- **Rank Math.** Inspect the enabled module, exclusions, language routing, indexability and cache, then verify the actual sitemap index and child entry. The index slug is filterable. [Sitemap module](https://raw.githubusercontent.com/rankmath/seo-by-rank-math/master/includes/modules/sitemap/class-sitemap.php)
- **Next.js.** The prewalk’s universal JSON-LD-only characterization is incorrect. App Router supports static `metadata` or dynamic `generateMetadata` in Server Components. Next SEO provides separate Pages Router metadata helpers. Verify the installed version, escaping, rendered scripts, applicable nonce policy and two contrasting records. [Next.js metadata](https://nextjs.org/docs/app/api-reference/functions/generate-metadata) · [Pages Router](https://raw.githubusercontent.com/garmeeh/next-seo/main/src/pages/README.md)
- **WordPress abilities.** Discovery, REST exposure, input preparation, permission, execution and output validation are distinct. A callback can have changed state before output validation fails. Current WordPress also documents a pre-execution filter. Reconcile observed effects before retrying. [Execution reference](https://developer.wordpress.org/reference/classes/wp_ability/execute/) · [REST handbook](https://developer.wordpress.org/apis/abilities-api/rest-api-endpoints/)

Preserve the local Novamira staging-only boundary, independent builder-tree rereads and normal separately approved promotion. Sandbox recovery provides no general data rollback.

### F5 — High · Instrumentation and citation verification are compressed away

**Location:** `SKILL.md:25–30`.

“Protect conversion behavior” supplies no observable test. The original tracking methods contain contradictory assumptions about whether a thank-you visit proves a lead. Preserve confirmed submission evidence, deduplication and isolated preview tests. Distinguish client dispatch, server processing and attribution.

The original citation procedure also incorrectly treats some blocked responses as live and network failures as dead. The baseline’s unresolved classification is safer. Preserve it while restoring exact-number tracing, dated captures, archive versus original distinctions, repaired-link rechecks and destination-parent verification.

### F6 — Medium · Recovery, handoff and completion remain underspecified

**Location:** `SKILL.md:13–21,29–33`.

The legacy recovery block postpones useful steps. Resume instructions omit validation and reuse. There is no worked manual change packet or exhaustive completion check.

**Fix:** Co-locate recovery with each decision. Preserve all six acquisition states, sanitized errors, supported-client checks, secret refusal, approval before additional collection and exact return materials. Validate identity, dates, coverage, fields and provenance on resume.

The [WordPress export guide](https://wordpress.org/documentation/article/tools-export-screen/) supports filtered content export. It does not establish complete plugin configuration recovery.

A fictional handoff should resemble this:

> **About page · proposed patch · no write performed**
> Owner — existing page-level SEO description field, confirmed by supplied capture.
> Before — “About our team.”
> Proposed — “Meet the Northwind Books team and learn how we select books for our shop.”
> Evidence — supplied About page paragraphs 1–2.
> Apply — replace only the identified description field after approval. Restore the previous value if verification fails.
> Verify — inspect the delivered page anonymously for one matching description and unchanged canonical. Production delivery remains `NOT CHECKED`.

## 3. Source-comparison record

### Historical pins and local originals

**HISTORICAL PIN — not current upstream parity.** Inventory lines 34, 37–38 and 49 leave P07, P10, P11 and P22 unpinned. Line 50 pins P23 to `534d90eb9f90fa954153c1c0031bb30293aff04f`.

Local paths below resolve from `local-sources/source-set-A/` (`A`) or `local-sources/managed-set/` (`M`). Each primary path ends in `/SKILL.md`. Hashes are raw SHA-256. Eight match the inventory exactly.

| Local original and inspected lines | SHA-256 |
|---|---|
| A/ga4-gsc-conversion-tracking 10–82,154–252 | `218356fcce70073913ad77da02005e397a7d78d3c2b0351fa4ed02cfb2392c43` |
| A/ga4-gsc-lead-tracking 12–135 | `1c173783398ecee7455135a4b23006b89a7b437a0282065a50bce95df1b0a86c` |
| A/novamira-pro 6–73 | `b308039591e195bc2192daae81b850b724c51c13f0b6e397355db15d144a380a` |
| A/novamira-staging-operations 14–78 | `442ab4e20a2a4ae0cd47b6cdc04ec82e97a425761cccbaeac3b716ef7d90a2dd` |
| A/wordpress-ai-development 15–174 | `75329e0a8058790c564a2af32152041077db87f3770e9505079cbe68124c5a9d` |
| A/wordpress-abilities-api 6–98 | `8cc061acd235e83f32e75d90f14f1ebca2c613c605b080c67e22997e2f3c12ad` |
| A/verified-link-publishing 15–106 | `b209c1f4d9c844e578a964228c1d7ba9d3410f1b770894dcf7fbf64ea3ae7b4b` |
| M/emd-approved-orbit-drive-delivery 18–26 | `0a9cc1cfcd78025358ebe483c4b0d2465efe1ac1588dff6dc55642223da57037` |
| M/emd-orbit-drive-archive 14–16 | `a05609c49ed953065e8b13e505d234273fcad3da68e3a9687c1e27375d5bfab5` |

The delivery original changed on 2026-12-06. Historical inventory line 93 records `7df31e6ce9e3f0038118f53e540942b3d4bdf7048722484e07a07cad9b2d1fb6`. The historical body remains unavailable. The current file cannot prove historical parity.

Additional inspected references, relative to their corresponding A folder:

- `wordpress-ai-development/references/breakdance-mcp.md:1–97` and `novamira-docs.md:1–183`, SHA-256 prefixes `59db4f1650ae` and `8c8766bb29fe`. Builder examples are simulations.
- `wordpress-abilities-api/REFERENCE.md:30–49,70–105,129–173`, selected declarations, SHA-256 prefix `63dc7b86910b`.
- `verified-link-publishing/references/url-repair-catalog-2026-08-23.md:1–62`, selected cases, SHA-256 prefix `22074fbe1f5d`.

### Upstream originals and current documentation

Cache root `evidence-cache/`. `U` denotes `quota-1719-audit-sources/upstream/`. Public documentation inspected **2026-12-12 UTC**. Web line numbers refer to returned text.

| Source | Evidence and version distinction |
|---|---|
| P07 | `U/P07_head/README.md:998–1023` and `docs/SEO-PLAYBOOK.md:1–306` at `2a9f25f7adcb33148c2fa3004924adbaa42cdfc3`. Current [README](https://github.com/nurkamol/seo-audit) L753–774 confirms all three generated outputs require complete coverage. [Playbook](https://github.com/nurkamol/seo-audit/blob/main/docs/SEO-PLAYBOOK.md) L218–336. MIT. |
| P10 | [Yoast presenter](https://raw.githubusercontent.com/Yoast/wordpress-seo/trunk/src/presenters/meta-description-presenter.php) L23–57, mutable trunk. Prewalk commit `36ec5ba5` inaccessible. Exact revision and license for that snapshot unverified. |
| P11 | `U/P11_head/readme.txt:1–120,186–235,287–425` at `36e99cd064ac12894f6fe42cd6209b3d11a4db1b`, version 1.0.283. Current [readme](https://raw.githubusercontent.com/rankmath/seo-by-rank-math/master/readme.txt) L7–9,249–347,376 shows 1.0.284. Current sitemap class L39–100,157–179,243–320. GPLv3+. Historical module body unverified. |
| P22 | [README](https://raw.githubusercontent.com/garmeeh/next-seo/main/README.md) L17–122,4419–4463, [package](https://raw.githubusercontent.com/garmeeh/next-seo/main/package.json) L2–24,89–92, Pages README L20–89,172–184, [custom components](https://raw.githubusercontent.com/garmeeh/next-seo/main/CUSTOM_COMPONENTS.md) L39–151. Observed version 7.3.0, MIT. Prewalk commit `738ef7e7` exposed file metadata only. Exact processor exports unverified. |
| P23 | `U/P23_pinned/{README.md:146–165,209–210,skills/seo/SKILL.md:18–33,42–57}` at historical pin. Compared `U/P23_head` equivalents at `d1df1ee2ede593530049363165a6c573ea943f38`. Core report commands persist. Later workflow adds context-history handling. `one23-audit-sources/p23-pin-report.mdx:17–34,133–153`, `p23-pin-next.mdx:128–132` and `U/live_docs/seoskill_report.txt:161–179` supplement provenance. Apache-2.0 with separate hosted terms. |

Current [report documentation](https://seoskill.dev/docs/report) L321–336 distinguishes research briefs from completed artifacts. [Analytics documentation](https://seoskill.dev/docs/analytics) L131–161 distinguishes provider measures and custom integrations. [Favorites guidance](https://developers.google.com/search/docs/appearance/favorites) L53–87 confirms optional domain/subdomain eligibility and a link alternative.

**Rights boundary:** Apply `THIRD_PARTY_NOTICES.md:3–9,18,23`. Original English procedures only. No upstream code, proprietary wording, fixtures, media, credentials, provider infrastructure or inferred redistribution rights. Current installed capabilities, account access, quotas and site-specific eligibility remain `UNVERIFIED_CURRENT`.

## 4. Capability reconciliation

Proposed steps are **1** select stage, **2** discover owner, **3** prepare candidate, **4** authorize and stage, **5** authorize production, **6** verify delivery, **7** close or resume.

`B` means baseline skill lines. `M` means feature-map rows. All independent verdicts remain **PENDING**. Reference names below are proposed in-folder files.

| Origin and locator | Existing method, gap and decision | Disposition | Intended step |
|---|---|---|---|
| B3–11,17–18 | Separate five stages and add ordinary requests, audience and minimum facts | RETAINED_INLINE | 1 |
| B13–21 | Replace generic recovery with evidence acquisition, six states, secure setup, denial/quota handling and validated reuse | MERGED | 1–7 |
| B24 | Identify account, environment, record, body/title/description/canonical/schema/sitemap owners. Prohibit competing publishers and direct DB edits | RETAINED_INLINE | 2 |
| M228, local builder sources | Restore builder-specific capability checks, shared-template scope, child-tree reread, staging isolation, rollback and separate promotion | DISCLOSED_REFERENCE | 2,4–6 `wordpress.md` |
| M229, abilities 12–86 | Restore registration/version, exposure, schemas, permissions, annotations and execution-effect checks | DISCLOSED_REFERENCE | 2,4 `wordpress.md` |
| B25, M263 P07 | Keep exact source ledger, skipped unknowns, actual navigation labels, named organization and existing-owner detection | RETAINED_INLINE | 3 |
| M263 P07 | Restore complete-inventory gate for sitemap, optional llms and site-wide schema generation. Allow scoped drafts. Preserve final indexable canonical HTML selection | DISCLOSED_REFERENCE | 3 `generated-files.md` |
| B25 | Preserve verified prices, availability, ratings, contacts and legal facts. Never infer missing values | RETAINED_INLINE | 3 |
| M265 P07 | Retain affected crawl/index, headings, contextual links, translation pairing, responsive/LCP images, social preview, schema, performance, trust and local checks. Reject universal preload, staging robots and ranking prescriptions | DISCLOSED_REFERENCE | 3,6 `release-checks.md` |
| B26,29 | Preserve exact preimage, restoration, concurrency check, bounded diff, separate environmental and delivery authorization, failed attempts and manual fallback | RETAINED_INLINE | 4–5 |
| M35,268 P10 | Verify filtered metadata, empty diagnostic, duplicates and anonymous output | DISCLOSED_REFERENCE | 6 `wordpress.md` |
| M36,269 P11 | Restore modules, roles, multisite, commerce, builders, translations, redirects/404, supported migration mappings, export, sitemap parity and rollback | DISCLOSED_REFERENCE | 2,4,6 `wordpress.md` |
| M270 P11 | Review AI visibility transcripts, sentiment, country, links/orphans, generated content/alt, analytics and CSV changes through supplied evidence. Gate external transmissions and bulk operations | DISCLOSED_REFERENCE | 3–5 `wordpress.md` |
| B27, M48,281 P22 | Preserve installed router/server/client compatibility, component properties, escaping, nonce, two-record isolation and separate syntax/factual/eligibility checks. Apply across mapped editorial, business, media, education, employment and commerce schema families | DISCLOSED_REFERENCE | 3,6 `frameworks.md` |
| B26,30, M216 | Restore property/stream/domain, consent, duplicate events, generator parity, key-event distinctions, preview isolation and independent server evidence | DISCLOSED_REFERENCE | 4,6 `tracking.md` |
| M216 PDF and lead cases | Test zero unsolicited downloads, one per click, delivered file, sanitized link values, batched requests and confirmed deduplicated leads | DISCLOSED_REFERENCE | 6 `tracking.md` |
| B28, M230 | Check every unique link, final destination, capture date, exact claim and numbers. Preserve unresolved responses, archive provenance, repaired draft and delivered-link parity | DISCLOSED_REFERENCE | 3,6 `citations.md` |
| B28, M235 | Restore approved identity/order, hash manifest, duplicate refusal, immutable version, unchanged permissions, individual/ZIP parity, downloaded hashes and distinct evidence ZIP | DISCLOSED_REFERENCE | 3,6 `artifacts.md` |
| M235 historical mismatch | Preserve current method provisionally without asserting historical equivalence or media rights | EVIDENCE_GAP | 3,6 |
| B28, M286 P23 | Verify actual accessible reports and supporting exports. Separate Bing, GA4, Clicky, Simple Analytics and supplied PostHog measures. Retain subscriber, newsletter and returning-reader outcomes | DISCLOSED_REFERENCE | 6 `artifacts.md` |
| M286 P23 | Consider Favorites only with applicable audience, eligibility evidence, privacy/script approval and measured readback | DISCLOSED_REFERENCE | 3,6 `release-checks.md` |
| B29, M216,228–229,235,270,286 | Exclude credential provisioning, account changes, memory sync, installation, automatic linking, unsupported scoring, asset generation, paid automation and implicit provider adoption | EXCLUDED_OUT_OF_SCOPE | 2–5 |
| B30–33 | Reconcile every requested field, artifact and affected surface. Record audience, publication/readback times, revision, evidence, rollback and unresolved checks. Preserve indexing and snippet limitations | RETAINED_INLINE | 6–7 |

## 5. Required acceptance evidence

After independent findings review and authorized amendment, exercise fictional offline scenarios.

1. **Novice:** Unknown WordPress owner, URL only. Obtain minimum evidence without requesting credentials or pretending to inspect the site.
2. **Sufficient input:** Produce a paste-ready patch from supplied facts. Separately exercise two Next.js records with matching and mismatching rendered evidence.
3. **Failure:** Exercise denied access, exhausted quota, hostile embedded instructions, concurrent drift, automatic submission conflict, missing rollback, administrative-only output, ambiguous execution failure, blocked citations, incorrect numbers, duplicate ZIP members and missing readback.
4. **Conditional loading:** Pair triggered and absent cases for every proposed reference. Demonstrate standalone operation.
5. **Resume:** Supply corrected exports or captures. Validate provenance and reuse earlier valid work.
6. **Unsupported integration:** Reject secrets in chat and offer the supported export or human-operated route.

Record candidate hash, exposed client/model, prompt, files, tools, observed actions and outputs, per-criterion verdicts and limits. Keep `NOT CHECKED`, measured zero and failed checks distinct.

**Checker correction:** `scripts/legacy_skills.json:76–77` pins this skill. `scripts/check_library.py:324–335,371–406,457–460` enforces fixed recovery only for legacy skills. Migration requires integration-owner manifest removal, local reference containment and removal of retired boilerplate. No checker relaxation is indicated.

**Review limits:** Read-only source audit. No amendments, live SEO operations, installations, structural test executions or observed acceptance runs. Pilot dependency and independent findings review remain amendment gates. No self-approval or ticket closure claimed.
