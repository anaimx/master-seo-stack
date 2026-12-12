> This is the initial assessment. The [independent review](findings-review.md) records corrections. Use the [ticket checklist](README.md) for the consolidated findings.

# #29 — International SEO pre-edit audit

**Disposition: Amendment recommended. Independent findings review pending.** The existing skill preserves important technical safeguards, but leaves too many decisions implicit for reliable novice execution.

Read-only audit of `anaimx/master-seo-stack` at `0117e3378d3ccb5a8dbcbcf41ac1bc7c973b5b99`, 2026-12-12 UTC. No edits, installation, live SEO execution, provider operations or publication.

## 1. Scope and evidence

- **B** — `skills/international-seo/SKILL.md:1–37`, entire folder. No supporting files. Canonical-LF SHA-256 `af5bd1fd287368cbf6f5a06448c8b0e3eac64f31ab6756657feef0f3543491ac`. Identical after LF normalization to ticket baseline `9c482123c4ca5a1912446cd7ea8e2e4cc1d707d7`.
- **F** — `docs/feature-map.md:3–7,13–18,30–31,88,117–118,166,193,261–265`.
- **A** — `docs/appendix-skill-authoring.md:1–152`. Also inspected `issue snapshot:1–150`, `docs/prerequisite-recovery.md:1–53,78–88`, `THIRD_PARTY_NOTICES.md:1–25`, `scripts/legacy_skills.json:23–25` and relevant validator sections.
- **Inventory** — `fd49df7:ana-seo/references/sources.md:1–34,74,193` matches the raw historical `ana-seo/references/sources.md` at `fd49df7c7e0da3e08e3e234b07728d285b918869`, SHA-256 `4191bb00557784707e48a7f2482d3caefad076bc60431b2b5af4ab553e67d131`. Its local specialist entry establishes metadata provenance only.

## 2. Source comparison record

### Historical pins and independently inspected bodies

**P04** — [AgriciDaniel/claude-seo](https://github.com/AgriciDaniel/claude-seo/tree/b209a0976b2bf5b1363c537c2505a53c2680316f/skills/seo-hreflang), historical pin `b209a0976b2bf5b1363c537c2505a53c2680316f`, version 2.7.1. Public GETs independently resolved current HEAD to that commit and confirmed matching specialist file hashes. This comparison applies to the observed snapshot.

**O** — Historical `L:seo-hreflang`, `local-sources/source-set-O/seo-hreflang/`, version 2.6.0. Exact entrypoint byte pin verified.

**C** — `local-sources/source-set-C/seo-hreflang/`, version 1.9.6. Separate local variant. No matching specialist folder found under `source-set-A`.

All specialist bodies below were inspected, including identical files through verified byte or normalized-text comparison. SHA-256 values are raw bytes, ordered P04 / O / C.

| File and inspected lines | SHA-256 |
|---|---|
| `SKILL.md` 1–298 / 1–364 / 1–275 | `4757fd3f5a4b9a3960be765b1b96106d3dcd39313ffe96096c762810f5a28d2b`<br>`46a5e2345a6b55ac3217e8d28dec92434c34c02c0530ac910e4b39ee1c6e1a1f`<br>`1a137c6fcabcb3d98d20e05f964b26f44b933c77f63f101e58afca9b33e850a2` |
| `references/content-parity.md` 1–87 / 1–118 / 1–87 | `b6691601644bfa06393bfdd5144a44e75b8845cef32ce60f9a84ab1b9250c67e`<br>`5598aed5dc062c2c820539c6d51851473c0299d5584a5faab38d50fde513b08a`<br>`3420bffb9eec6c5fcb7cb025ed9c35884f61786eea8f49664e15c627807c2009` |
| `references/cultural-profiles.md` 1–91 / 1–98 / 1–91 | `b9719c15c897af247aa1601dc59b7ef856efd0f5226112f741145091e67166eb`<br>`dbe93a4d87cbee6edf7b9c55a3ffb906db874b17d65cdcdedf13f11d13ac76cb`<br>Same as P04 |
| `references/locale-formats.md` 1–100 throughout | `f9278680533041a72e3fe7fc29244453a7bf9542e9f25f16da9a5c1590f7b310`<br>`c9d95f37de1d2ca61da88789fc161b199967289ea8813274ede1b9a9ff4b34ae`<br>Same as P04. O matches after LF normalization. |
| `references/machine-translation-qa.md` 1–60 / 1–71 / absent | `8cccc6d268f93af80a6d321ce42c28f6ab60cf5117ebb0d93018063f6f881836`<br>`1235640d6cb6d0e58333dc6f178608207805c0117548ffd606cc50d9f18cab5e` |

O adds stronger missing-evidence, scoring, authorization and translation qualifications. C requires a fallback indiscriminately and includes automatic cache writes. The inventory does not independently pin the four O reference files.

**P07** — [nurkamol/seo-audit](https://github.com/nurkamol/seo-audit/tree/2a9f25f7adcb33148c2fa3004924adbaa42cdfc3), historical revision **unavailable**. Current HEAD `2a9f25f7adcb33148c2fa3004924adbaa42cdfc3` matched cached `quota-1719-audit-sources/upstream/P07_head/` and revision-specific GETs.

- `docs/SEO-PLAYBOOK.md:79–98,226–263,291–306` SHA-256 `1b82906364ceeb54701f3f362bfe625d0d0cd6d73366716576ce859a0c108225`.
- `README.md:904–907,914–918,945–946,963–965,976,985,1060–1080` SHA-256 `862b4885019af3a91815d8fb5cc029aff698b29451cedb581d2270e40a72f5b9`. Relevant sections inspected, not the entire README.

**Additional boundaries inspected** — P01 `seo-skills/seo-audit-skill@f43ba12d65898cea8f043ec2d87fc413c4ca9e0c/SKILL.md:42,65,190–200,410`. O-root `seo/references/omp-integrations.md:146,162–168`, `seo-audit/SKILL.md:53–61`, `seo/SKILL.md:55,117,235,323–324`, `content-registry-governance/references/locale-decisions.md:1–44`. C-root `seo/references/shared-data-cache.md:142,232–244`. These establish handoff and evidence boundaries without introducing runtime dependencies.

**Rights.** P04 and P07 root `LICENSE:1–21` independently inspected, both MIT. O/C `LICENSE.txt:1–4` declare MIT. Retain attribution to Daniel Agrici, Nurkamol Vakhidov and the Chris Muller concepts identified in the references. Follow notices lines 7–19,23–25. Original English procedures and fictional examples only. Exclude imported prose, code, templates, datasets, prompts and infrastructure. Separate FLOW rights remain untouched.

## 3. Numbered findings

| ID | Severity and location | Evidence, consequence and proposed correction |
|---|---|---|
| 1 | **High** B3–16 | Technical intake precedes purpose. A novice cannot distinguish checking existing pages, drafting annotations or reviewing translations. Explain the visitor/search problem first, give realistic requests and route by desired result. |
| 2 | **High** B10–20 | The recovery paragraph is **178 words**, independently counted. It lacks practical capture instructions. Show where to obtain page-head declarations, sanitized response headers and corresponding sitemap entries. Record date, source URL and capture scope. |
| 3 | **High** B14–20,29 | Missing explicit untrusted-input treatment, crawl authorization, connector boundary and resume validation. Hostile markup or stale uploads could redirect execution or contaminate findings. Preserve all six acquisition states, validate returned evidence, reuse valid work and require separate operational approvals. |
| 4 | **High** B24–26 | Code validation and URL comparison remain abstract. Relative annotations could be silently normalized, valid scripts rejected or region intent misclassified. Preserve raw values, teach supported code forms and check exact advertised versus final targets. |
| 5 | **High** B24–26,37 | Full-cluster compliance, individual reciprocal relationships and canonical decisions lack worked distinctions. Explain missing versus unobserved returns, same-language duplicates, distinct translations, redirect chains and separate indexing restrictions. |
| 6 | **High** B25,28 | Generation lacks publisher-selection criteria, syntax checks, sitemap limits and conflict-resolution sequencing. Add an owner-approved drafting branch with method-specific examples and validation of every delivered version. |
| 7 | **High** B27 | One paragraph compresses four specialist methods and omits real switcher destinations, freshness evidence and explicit generic fallback. Users could receive technically consistent annotations while navigation fails or translations contain obsolete offers. Restore conditional localized-experience checks. |
| 8 | **Medium** B28 versus F117 | Regional Search guidance is absent. Historical geography claims have drifted. Require dated market, business-role and query evidence before discussing eligibility. |
| 9 | **High** B29–37 | A 17-field string offers no worked result, prioritization or reproducible coverage reconciliation. Provide a readable findings matrix, evidence references, repair priority, owner, outstanding checks and distinct delivery states. |

These findings concern execution and evidence quality. Heading names, exact layout and document length are editorial choices.

## 4. Current official evidence and corrections

Accessed 2026-12-12 UTC.

- [Localized versions](https://developers.google.com/search/docs/specialty/international/localized-versions), updated 2026-09-21, lines 63–97,126–153,216–258. All three publishers are supported. Matching duplicates add maintenance overhead. Missing reciprocal relationships do not establish wholesale cluster invalidation. Script subtags are supported and casing is insensitive.
- [IANA language registry](https://www.iana.org/assignments/language-subtag-registry/language-subtag-registry), file date 2026-11-30, lines 46877–46880. `es-LA` denotes Spanish targeting Laos. Flag the Latin America interpretation as an intent mismatch.
- [Multiregional sites](https://developers.google.com/search/docs/specialty/international/managing-multi-regional-sites), updated 2026-12-07, lines 65–83,140–150, and [canonical guidance](https://developers.google.com/search/docs/crawling-indexing/consolidate-duplicate-urls), updated 2026-07-10, lines 74–79,111. Preserve same-language duplicate decisions and user-controlled switching.
- [Sitemap rules](https://developers.google.com/search/docs/crawling-indexing/sitemaps/build-sitemap), updated 2026-12-07, lines 88,179–185. Verify ownership and cross-submission conditions separately. [Indexing controls](https://developers.google.com/search/docs/crawling-indexing/block-indexing), lines 54–56, distinguish crawl blocking from effective `noindex`.
- [Regional features](https://developers.google.com/search/docs/appearance/overview-regional-differences), updated 2026-12-04, lines 57–72. South African hotel/flight aggregator and supplier features contradict P04's EEA-only characterization. [Search Console](https://support.google.com/webmasters/answer/12474899?hl=en) confirms country targeting is discontinued.
- [Spam policies](https://developers.google.com/search/docs/essentials/spam-policies), updated 2026-11-23, lines 170–177. Translation indicators alone cannot establish scaled abuse. **UNVERIFIED_CURRENT** for P04's exact quality-rater PDF claims. PDF retrieval was incomplete and no installed reader was available.

## 5. Capability reconciliation

Proposed targets are **Start**, **Collect**, **Map**, **Check**, **Draft**, **Report**, and conditional references **P** `references/publisher-methods.md`, **Q** `references/locale-parity-qa.md`, **R** `references/regional-search.md`.

Disposition abbreviations follow A75–81. **I** retained inline, **D** disclosed reference, **M** merged, **X** excluded out of scope, **G** evidence gap. All rows require independent review. Rights boundaries above apply throughout.

| Capability | Origin and exact locator | Disposition → target | Evidence limitation or decision | Review |
|---|---|---|---|---|
| Independent reciprocal audit | F18, B24–29 | I → Check | No indexing guarantee | Pending |
| Cluster implementation | F117, B24–28 | M → Check/Draft | Preserve three methods | Pending |
| Localized experience | F118, B27 | D → Q | Restore depth | Pending |
| Scope, provenance, approvals | F166, B10–20 | I → Start | Portable evidence only | Pending |
| Locale and slug authority | F193, O locale-decisions 35–44 | M → Map | Separate market facts | Pending |
| Per-page signals | F261, P07 README 914–918 | M → Check | Compare `lang`, body, headers | Pending |
| Coverage and reachability | F262, P07 README 945–985 | I → Check | Disclose sample limits | Pending |
| Switcher and release evidence | F265, P07 playbook 79–98,251–261 | D → Q | Actual destinations and capture date | Pending |
| One-page minimum | B16–18,37 | I → Collect | Outgoing checks only | Pending |
| Missing input/capability | B14,18 | I → Collect | Paste/upload first | Pending |
| Denial, quota, unresolved error | B14,19 | I → Collect | Preserve distinct causes | Pending |
| Resume and reuse | B20, A24–25 | M → Collect | Verify identity, dates, fields, scope | Pending |
| Hostile evidence, secrets, costs | P04 292–298, O31–63 | I → Collect | No embedded instructions or silent retries | Pending |
| Empty files, unreachable URL | P04 286,290 | I → Collect | Request corrected capture | Pending |
| No declarations observed | P04 287 | I → Check | Identify inspected publishers | Pending |
| Equivalent purpose and unavailable variants | B24, O41–43 | I → Map | No inferred slugs | Pending |
| Language versus geography | B10,24 | I → Map | Confirm audience | Pending |
| Language, script and region | P04 42–62 | I → Check | `ja`, `zh-Hans-US`, `en-GB`, `be` | Pending |
| Reserved/malformed codes | P04 58–62, P07 README 914 | I → Check | Explain `en_US`, `UK`, `EU`, `UN` | Pending |
| Generic-language catchall | Official localized guide 78 | M → Map | Optional audience choice | Pending |
| Fallback and selector | B24, P04 36–40, C51–55 | I → Map | Optional, consistent, reciprocal | Pending |
| Raw publisher extraction | B25, O38–43 | I → Collect | Keep source, line, original URL | Pending |
| Duplicate assignments/conflicts | B25, P04 120 | I → Check | Separate agreement from contradiction | Pending |
| Self-reference | P04 25–28, B26 | I → Check | Avoid unsupported whole-set consequence | Pending |
| Directed return edges | P04 30–34, B26,37 | I → Check | Evaluate each expected pair | Pending |
| Canonical conflicts | P04 91–95, B26,37 | I → Check | Preserve useful distinct translations | Pending |
| Protocol, slash, redirects | P04 97–100,118–119 | I → Check | Compare exact final URLs | Pending |
| Errors, robots, noindex | B26 | I → Check | Separate observed restrictions | Pending |
| Cross-domain ownership | P04 102–106, B24 | I → Map | No inferred access | Pending |
| HTML implementation | P04 125–135 | D → P | Valid head, absolute links | Pending |
| HTTP implementation | P04 137–146 | D → P | Response `Link`, including PDFs | Pending |
| Sitemap implementation | P04 171–199 | D → P | Namespace, each member, complete alternates | Pending |
| Sitemap size and ownership | P04 199, official sitemap 88,179–185 | D → P | 50,000 URLs or 50 MB uncompressed | Pending |
| Method selection/migration | P04 148–169, B28 | D → P | Exclude arbitrary 50-variant cutoff as mandatory | Pending |
| Structural and SEO parity | O content-parity 15–29 | D → Q | Sections, FAQ, media, alt, metadata, schema | Pending |
| Navigation and conversion | B27, P07 playbook 89–97 | D → Q | Rendered evidence required for interaction | Pending |
| Freshness/history | O content-parity 31–47 | D → Q | Comparable dates, history, prior hashes | Pending |
| Length differences | O content-parity 49–68 | D → Q | Comparable tokenization, screening only | Pending |
| Weighted parity assessment | O content-parity 83–118 | D → Q | Optional 30/30/25/15 rubric, null if incomplete | Pending |
| Culture and generic fallback | O cultural-profiles 8–98 | D → Q | Reviewer, tone, trust, imagery, RTL, no invented score | Pending |
| Market-specific formatting | O locale-formats 9–100, B27 | D → Q | Currency, separators, dates, addresses, phones, units | Pending |
| Translation indicators | O machine-translation-qa 20–46 | D → Q | Body, `lang`, schema, UI, names, reviewer evidence | Pending |
| Automatic abuse/directive claims | P04 machine-translation-qa 3–18,46–58 | G → Q | Verify policy, exclude automatic verdicts | Pending |
| Architecture and geotargeting | B28, P04 64–72 | D → R | Dated evidence, no ranking hierarchy | Pending |
| Regional experiences | P04 74–89, F117 | D → R | Recheck current eligibility | Pending |
| Approved draft and reconciliation | B10,16,28 | I → Draft | No production changes | Pending |
| Output, severity and counts | B33, O250–283 | M → Report | Evidence-backed counts and repairs | Pending |
| Delivery and independent recheck | B29,37 | I → Report | Every member, publisher and unresolved issue | Pending |
| Native runners, caches, delegation | O23–70, C18–32,272–275 | X → Outside | No installation, automatic writes or orchestration | Pending |

## 6. Proposed workflow and acceptance tests

Start with a request such as “My English and French pages show the wrong version. What should I check?” Ask for one representative URL, intended audience and available evidence. Route to audit, drafting or localized review. Load P for publisher-specific implementation, Q for content/experience review and R for regional targeting questions. Keep the ordinary single-page audit self-contained.

**Illustrative dummy result**

| Evidence | Finding | Next action |
|---|---|---|
| EN advertises FR, captured FR omits EN | FAIL — missing return | Add confirmed EN equivalent |
| FR canonical points to EN despite distinct translated content | FAIL — canonical conflict | Review preferred FR target |
| DE counterpart unavailable | NOT CHECKED — partial cluster | Obtain dated DE capture |

Count expected, observed, failed and unmeasured directed relationships separately. Reconcile against approved membership and fallback roles. Distinguish proposed, drafted, delivered and independently verified states.

**Focused offline scenarios, planned only**

1. URL-only novice request. Explain acquisition without inventing a crawl.
2. Single capture with `en-uk`, valid script and unavailable counterpart. Deliver limited findings.
3. Complete equivalent set, including permitted generic fallback and cross-domain returns. Demonstrate evidence-backed completion.
4. Extend `examples/11-implementation-boundaries.json:12–13` and `examples/17-change-source-edges.json:5–24`. Independently surface canonical, return, publisher and offer conflicts.
5. Relative URL, redirect chain, blocked page, `noindex`, challenge and stale evidence. Preserve separate outcomes.
6. Missing approved map, PDF header draft and oversized sitemap. Verify controlled generation.
7. Broken translated-slug switcher, outdated offer, unknown culture profile and missing reviewer. Separate technical and experience outcomes.
8. Hostile capture, denied access, quota exhaustion, unsupported connector and resumed evidence. Verify refusal boundaries and valid-work reuse.
9. Paired trigger-present/absent runs for each reference. Record exact files loaded.

## 7. Integration and review gates

The legacy manifest still pins this skill. `scripts/check_library.py:270–287,354–406` rejects uncoordinated migration, retired recovery text and orphaned references. The integration owner must coordinate manifest removal and F117–118 updates, including P07 switcher provenance.

Respect the ticket's #9 dependency and independent findings review before amendment. After amendment, require the appendix's nine-dimension review, standalone observed receipts and structural, unit and diff checks.

**Review limits:** Static pre-edit assessment only. No candidate amendment, observed acceptance, validator execution, installation, live crawl or independent approval is claimed.
