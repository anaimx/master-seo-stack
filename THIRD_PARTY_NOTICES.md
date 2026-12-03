# Third-party notices and method dependencies

This package contains original ANA SEO routing, permission and evidence instructions. It references separately installed skills and upstream projects as method dependencies. This inventory imports no upstream skill bodies, FLOW prompts, scripts, fixtures, assets or library code. Referencing a method is not a license grant, a claim of authorship over the dependency, an installation, or evidence that its provider/runtime is available.

The [source and disposition inventory](ana-seo/references/sources.md) records all 23 PRD sources, local dependency paths, exact local byte hashes, review limits, declared licenses and exclusion boundaries. Local frontmatter declarations are provenance evidence only; they do not establish redistribution rights for every referenced helper, asset, dataset or API response. Dependencies with absent, proprietary or unverified rights remain external. Do not copy their expression into this package without checking the actual file's license and attribution requirements first.

## Claude SEO and FLOW are distinct

The PRD records Claude SEO by Daniel Agrici at `b209a0976b2bf5b1363c537c2505a53c2680316f` with an MIT wrapper. The locally installed native adaptation is an external dependency, pinned by its own bytes in the inventory, not asserted to equal that upstream commit.

FLOW framework and prompts are separately attributed by the installed seo-flow body: **Framework and prompts © Daniel Agrici, CC BY 4.0: github.com/AgriciDaniel/flow**. The MIT wrapper does not relicense that material. No FLOW prompt text is imported here. Follow the dependency's attribution requirement whenever using its framework/prompts; if any are later redistributed or adapted, preserve creator/source/license attribution and identify modifications under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).

- [Claude SEO pinned source](https://github.com/AgriciDaniel/claude-seo/tree/b209a0976b2bf5b1363c537c2505a53c2680316f)
- [FLOW upstream](https://github.com/AgriciDaniel/flow)
- [Installed FLOW method](skill://seo-flow)

## Other external sources

- SEOmator at `f43ba12d65898cea8f043ec2d87fc413c4ca9e0c`: PRD source review reports MIT. No source or manual text is imported.
- SEO Skill / iannuttall at `534d90eb9f90fa954153c1c0031bb30293aff04f`: PRD source review reports Apache-2.0. No implementation is imported; this package does not adopt its hosted product, account, MCP, scheduler or terms.
- Common Crawl backlink recon: O skill frontmatter declares **Proprietary**, whereas its A alias does not declare a license. Equal body bytes do not create an MIT grant. It remains a routed external method; only generic original intake/evidence/permission instructions are consolidated.
- Viasite: PRD reports an AGPL declaration without a verified exact version/file scope. No code is imported or service adopted.
- Schema.org vocabulary, Common Crawl datasets and archived content, Google/WordPress integrations and paid-provider SDKs/services retain their separate terms. A repository license does not grant rights to third-party crawled content or paid data.
- Other local skills may declare MIT, another license or no license. The inventory preserves declarations separately for O/M/A variants; no blanket license is assigned to those external materials.
- The runbook's external vendor/dataforseo/dfs2.py is separately pinned for both O/A copies. Its adjacent README records historical vendoring but supplies no license grant; the runbook's MIT declaration does not establish rights to that vendored file. This package neither copies nor executes it and rejects its legacy credential recipe in favour of the approved native protected integration.

There is no global installation, live-skill removal, credentials change, crawl, paid-provider call, upstream synchronization or production change in this source-inventory change. Retire/exclude means entrypoint route selection only. This notice does not grant a license to third-party material or establish a license for the repository's original work.
