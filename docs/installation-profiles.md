# Choose a local skill package

This repository keeps one source library. Packaging selects which guides to copy into a new local staging folder. It does not install a client, change its settings, connect an account, or authorize SEO work.

## Choose the workflow set

| Choice | Contents | Meaning |
|---|---|---|
| Operational | 43 routine workflow guides | Planning, writing, review, diagnostics and source-bound measurement. Not manager approval, independent acceptance, or proven ranking performance. |
| Research | 4 exploratory guides | AI-search question hypotheses, optional factor interpretation, AI-answer panels and citation-source interpretation. Results need explicit qualifications and cannot establish hidden engine behavior or causal gains. |
| Both | All 47 guides | The union, not a more mature or better validated edition. |

**Profile and maturity are separate.** `content-brief` belongs to Operational and is **`offline-pilot-accepted`** for the [independently observed offline scenarios](../verification/content-brief-company-pilot/report.md), with a [source-preservation and nine-dimension review](../verification/content-brief-company-pilot/source-preservation-review.md). Acceptance binds the exact skill raw SHA-256 `9ce361f7199b44d9faf88ea40e2be034be8e56e92da2c68723e7ce35217d4cde`, not later edits. It is not company or manager approval, production/release readiness, live-provider or SEO-outcome proof, native discovery, cross-client compatibility or execution of the unrerun specialist branches. Coordinator integration and release checks remain separate. Other entries carry `repository-guidance-not-outcome-validated`; that label does not override older revision-specific verification receipts or certify current runtime behavior.

The classification is an editorial workflow boundary based on the current skill descriptions, procedures and [feature map](feature-map.md), not a claim that every method in Operational is validated or every paragraph in Research is speculative. For example, ordinary keyword research and historical archive recovery use dated source records and stay Operational. GEO passage clarity can be useful on its own, but its skill also contains optional exploratory factor interpretation, so the complete skill is conservatively Research. The machine-readable source of truth is [skill_profiles.json](../scripts/skill_profiles.json); each entry includes a reason.

## Package locally

Use Python 3.10 or later. No third-party Python packages or network calls are needed. Start in the repository root. Choose a **new destination with an existing parent**, outside this repository and outside your client's skill-discovery locations.

The examples use explicit absolute Windows paths. Replace the quoted destination with a new absolute path on your machine, using an existing staging parent outside this repository and client discovery locations. For example, use the paths below only if `C:/seo-staging` already exists and is suitable; on macOS or Linux, substitute an absolute path under your chosen existing staging parent. Do not use `..` path components or an existing package destination.

```text
python scripts/package_skills.py --profile operational --destination "C:/seo-staging/seo-package-operational"
python scripts/package_skills.py --profile research --destination "C:/seo-staging/seo-package-research"
python scripts/package_skills.py --profile both --destination "C:/seo-staging/seo-package-both"
```

For a terminal choice instead:

```text
python scripts/package_skills.py --interactive --destination "C:/seo-staging/seo-package-selected"
```

Choose `1` / `operational`, `2` / `research`, or `3` / `both`. A normal interactive terminal also offers this choice when `--profile` is omitted. Scripts and AI tool calls should pass `--profile`; they must not assume a repository URL or installation request will open an interactive prompt. Invalid, missing or cancelled input creates no package.

The result contains:

- `skills/<name>/SKILL.md` and the skill's supporting files.
- `LICENSE` and `THIRD_PARTY_NOTICES.md` at package level; each skill also carries `LICENSE` and the same notice text as `THIRD_PARTY_NOTICES.txt` so transferring one folder retains rights information. Notice links describe the source repository and its historical records; they are not runtime dependencies.
- `package-manifest.json` recording the selected profile, per-skill classification/maturity, local-only installation status and relocated supporting references.

The command refuses an existing destination, parent traversal, a missing parent, source/output overlap, symlinks and Windows reparse points. It conservatively rejects paths containing `skills`, `plugins` or common client configuration directory names. That denylist is **not** a universal discovery map: the operator must also avoid custom scan roots configured in their client. Work in a trusted, nonconcurrently modified checkout and destination parent; the command does not claim operating-system sandbox isolation against another process replacing paths during a copy.

### Self-contained references

Some unchanged legacy guides link to another skill's supporting reference. The packager reads actual relative Markdown links and relocates required reference files inside the consuming folder at `references/package-dependencies/<source-skill>/...`, updating only the package copy's link. It retains the reference contents and recursively checks their links. Source bodies and historical receipts remain unchanged.

Dependencies must belong to a skill in the selected set. If an Operational guide ever needs an excluded Research reference, packaging refuses the selection with the exact dependency instead of copying Research content silently. Cross-skill `SKILL.md` dependencies, missing files and links outside the library also fail. Current legacy references for `seo-publishing` and `seo-release-checks` are closed inside their individual packaged folders. The manifest lists every relocated file; packaging is not new semantic acceptance of the source methods.

## Use the package in your actual client

**Default Research use is explicit.** Keep the Research staging folder outside discovery. When wanted, name the exact guide and load or upload that skill folder and its required references for that task. Example: “Use the `geo-query-research` guide for this supplied question set; label generated ideas as hypotheses.” Do not install Research into an automatically discovered location if explicit-only availability is required. Both includes Research, so the same caution applies.

Packaging and installation are different steps. After choosing a set, use the current official instructions for the exact installed client/version and the intended project scope:

- **Claude Code:** [official skills documentation](https://code.claude.com/docs/en/skills) documents project skill folders under `.claude/skills/<name>/`, supporting files and invocation. Review the selected package, then transfer only its selected skill folders when authorized. Research should remain outside discovery unless the user deliberately opts in. Claude Code's `disable-model-invocation` is client-specific, not a portable safeguard; this command neither adds it nor edits settings.
- **Codex / ChatGPT:** [OpenAI's current skills guidance](https://learn.chatgpt.com/docs/build-skills) is the starting point for the product surface and features actually available. Do not assume a CLI filesystem route applies to a hosted chat upload or another account plan. Follow that product's current documented setup rather than inventing a universal installer.
- **Other clients, including OMP and Antigravity:** verify their installed version's own documentation and actual discovery/invocation behavior first. This repository does not certify their install paths, parse behavior or explicit-only controls. If installation is unsupported or unverified, use an explicit paste/upload of the guide and triggered references instead.

The two official documentation pages above were retrieved on 2026-12-10; that is documentation evidence, **not an executed client installation test**. No installer is bundled. No portable frontmatter field is claimed to disable model invocation across clients. These Python packaging checks do not prove any client will discover, load, or follow a guide correctly.

If you ask an AI to install from this repository's link, it should explain Operational / Research / Both first, use your stated choice or ask that one selection question, package only that set to an explicit safe destination, then follow the target client's documented supported installation route within your authorization. It should report what it actually copied and loaded, preserve notices/references, and leave unsupported installation steps unperformed rather than claiming success.

## Complete catalogue

All rows inherit `repository-guidance-not-outcome-validated` unless separately stated. `content-brief` has the exact-revision `offline-pilot-accepted` status and limits above. Neither profile grants crawl, paid-query, publishing or production permission.

| Skill | Profile | Classification basis |
|---|---|---|
| agent-readiness | Operational | Agent access and usability inspection, not citation gains. |
| ai-visibility-tracking | Research | Surface-specific AI-answer panels; no universal visibility or causal measure. |
| backlink-analysis | Operational | Source-bound link inventory and live verification. |
| business-context | Operational | Supplied business facts and scope. |
| citation-source-analysis | Research | Citation support and lineage do not prove retrieval or publisher-influence mechanisms. |
| comparison-pages | Operational | Factual matched comparisons and tradeoffs. |
| competitor-gap-analysis | Operational | Comparable competitor and coverage evidence. |
| content-brief | Operational | Routine writer handoff; offline-pilot-accepted at the recorded skill bytes, not company/production/cross-client approved. |
| content-optimization | Operational | Evidence-bound edits to existing copy. |
| content-writing | Operational | Drafting from supplied facts and scope. |
| custom-extraction | Operational | Source-bound row extraction. |
| domain-recon | Operational | Dated registration and infrastructure evidence. |
| ecommerce-seo | Operational | Storefront, variant and feed reconciliation. |
| geo-content-optimization | Research | Optional factor interpretation and AI-search hypotheses, not proven citation lift. |
| geo-query-research | Research | Synthetic questions and exposed traces cannot reconstruct hidden fan-out. |
| gsc-opportunities | Operational | Comparable first-party search exports. |
| image-seo | Operational | Delivered-image review and rights-aware handoffs. |
| indexing-diagnostics | Operational | URL inspection and delivery evidence. |
| internal-linking | Operational | Internal graph inspection and contextual proposals. |
| international-seo | Operational | Language-region cluster and parity checks. |
| keyword-clustering | Operational | Comparable observed SERPs; lexical groups stay provisional. |
| keyword-page-mapping | Operational | Query-task and page ownership allocation. |
| keyword-research | Operational | Source-labeled demand exports; proposals stay proposals. |
| link-prospecting | Operational | Qualified prospects and truthful unsent outreach. |
| link-reclamation | Operational | Link verification and factual correction requests. |
| local-seo | Operational | Real profiles, locations and citation review. |
| maps-visibility | Operational | Location-bound observations, not guaranteed ranks. |
| organic-analytics | Operational | Supplied outcome exports with attribution limits. |
| page-seo-audit | Operational | One-page delivered evidence. |
| programmatic-seo | Operational | Useful record-driven pages and controlled rollout. |
| rank-tracking | Operational | Matched dated rank observations. |
| real-user-monitoring | Operational | Instrumentation and population reporting with ingestion proof. |
| robots-analysis | Operational | Bot-specific matching, separate from indexing. |
| seo-change-monitoring | Operational | Retained snapshot comparisons. |
| seo-next-actions | Operational | Bounded next actions and handoffs. |
| seo-publishing | Operational | Specifically approved changes and independent readback. |
| seo-release-checks | Operational | Exact-candidate required release predicates. |
| seo-reporting | Operational | Supported results and comparable changes. |
| seo-strategy | Operational | Source-bound roadmap without outcome guarantees. |
| serp-analysis | Operational | Literal query results and page-type evidence. |
| site-seo-audit | Operational | Bounded crawl coverage and template defects. |
| sitemap-management | Operational | Sitemap records, separate from indexing. |
| structured-data | Operational | Markup from visible real facts. |
| technical-seo | Operational | Crawl, rendering and migration diagnosis. |
| url-submission | Operational | Approved submission reconciliation, not indexing. |
| web-archive-research | Operational | Dated historical records, not current-state proof. |
| web-performance | Operational | Scoped lab traces and separately labeled field data. |

## Sources and permissions

The [feature map](feature-map.md) records reviewed source families and consolidation choices. [Third-party notices](../THIRD_PARTY_NOTICES.md) retain attribution and distinguish original repository guidance from separately licensed tools, services, datasets and archived content. [MIT](../LICENSE) covers the original repository-authored material, not the linked sources. A package includes no credentials, paid access, external software, client configuration or permission to redistribute upstream expression.
