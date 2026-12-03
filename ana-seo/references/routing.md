# Routing dan cleanup overlap

Baca [ana-seo](../SKILL.md) dahulu. Intake, permission, evidence dan delivery diwarisi daripada pemilik di sana; jadual ini hanya menentukan fungsi unik dan hasil. Baca skill melalui `skill://<name>`, bukan path Hermes atau traversal ke dependency. Semua dependencies kekal external. Jika tidak resolve, laporkan dependency missing; tiada install automatik.

## Content dan planning

| Tugas | Skill utama | Fungsi yang dikekalkan dan hasil sebenar |
|---|---|---|
| Strategi business/site baharu atau roadmap | `skill://seo-plan` | Industry template, competitive/content gaps, URL hierarchy, pillars, internal-link architecture, calendar, resource/dependency roadmap dan KPI proposals. Sediakan bahagian strategi yang diminta, bukan jadual metrik rekaan. |
| Brief baharu atau improve-existing, termasuk outline-only | `skill://seo-content-brief` | Pilih mode; beza keep/strengthen dengan add; site relevance dan hub-child coverage; competitor gap/depth/quality rubric; outline per-section, keyword placement, proposed word budgets, information gain, E-E-A-T dan real internal targets. Hasil ialah brief/outline, bukan artikel atau janji outrank. |
| Jenis halaman tidak sepadan dengan intent | `skill://seo-sxo` | SERP backwards page-type classification/consensus, source-bound user stories, tujuh gap dimensions, empat persona dimensions, optional IST/SOLL outline. Simpan rubric penuh dan null untuk dimensi tidak diperiksa; skor SXO berasingan daripada technical health. |
| Existing-page query ownership dan overlap | `skill://on-page-content-optimizer` | Inventory owned URLs, candidate lexical grouping, missing-volume handling, SERP validation, cannibalization dan assignment revise/new/unresolved. Hasil: setiap query input berjejak ke source row atau unresolved disposition; cluster lexical bukan validated intent. |
| Source-locked on-page GEO/AEO edit | `skill://teknik-charizard` | Fact locks, passage/query fit, visible/schema agreement, exact local candidate, capture/source hashes, rollback dan claim assertions apabila membuat factual edit. Gunakan references/helper yang sedia ada hanya bagi tugas authorized; hasil plan/change record dengan before/after, bukan live edit. |
| Demand atau SERP-overlap clustering | `skill://dfs-keyword-demand`, `skill://seo-cluster` | Yang pertama untuk metrik demand bersumber; yang kedua untuk clustering menggunakan pertindihan SERP, bukan sekadar token similarity. Hasil dataset/cluster dengan source dan limitations. |
| Content quality sahaja; comparison/alternative pages | `skill://seo-content`, `skill://seo-competitor-pages` | Pilih quality review atau struktur comparison mengikut ask; jangan jadikan setiap brief audit site penuh. |

**Resolusi overlap content:** ambil intake/fact admission daripada pemilik ana-seo. `seo-plan` memiliki strategi, brief memiliki struktur penulis, SXO memiliki diagnosis page type/persona, optimizer memiliki query-to-owned-URL assignment, Charizard memiliki source-locked proposed edit. Load kedua-dua hanya apabila kedua-dua fungsi diminta. Jika template mencadangkan fixed title length, density, word count atau anchor count, ia writing target/proposal sahaja kecuali ada policy projek yang didokumenkan; bukan hukum ranking. Sample SERP tidak membuktikan tiada pesaing lain atau unique angle yang tiada di seluruh web.

## Audit dan implementation-specific review

| Tugas | Skill utama | Hasil yang perlu dibawa balik |
|---|---|---|
| Satu URL / seluruh site / teknikal sahaja | `skill://seo-page` / `skill://seo-audit` / `skill://seo-technical` | Pilih skop, bukan ketiga-tiga secara default; findings, deterministic check IDs dan bukti. `seo-audit` owns native aggregation apabila dipilih, bukan ana-seo. |
| Sitemap | `skill://seo-sitemap` | Declared berbanding fetched, child outcomes termasuk gagal, URL counts, duplicate/limit/completeness. Fetch failure bukan sitemap bersih. |
| Hreflang / deployment drift | `skill://seo-hreflang` / `skill://seo-drift` | Reciprocity/locale mapping atau perbandingan dengan baseline sebenar. Tanpa baseline, tiada dakwaan regresi bertarikh. |
| JSON-LD daripada fakta halaman | `skill://seo-schema`, `skill://live-schema-authoring`, `skill://offline-schema-validation` | Pilih authoring/validation mengikut input; markup, source alignment dan hasil validator sebenar. Valid schema bukan rich-result guarantee. |
| Ecommerce / programmatic pages | `skill://seo-ecommerce` / `skill://seo-programmatic` | Catalog/product evidence atau quality gates bagi template/data population. CMS/site sedia ada kekal publisher. |
| Image audit / image brief | `skill://seo-images` / `skill://seo-image-gen` | Existing-image findings atau generation plan. Brief bukan generated image. |
| Lab/field performance atau first-party Google metrics | `skill://core-web-vitals-perf`, `skill://seo-google` | Hasil ukuran dengan environment/window/resource, missing capabilities dan lab/field distinction. Skill tidak membekalkan data dengan sendiri. |
| RankLens factor interpretation | `skill://ranklens-contract-discipline` | Predicate/factor evidence dan batas, bukan causal ranking score. |

## GEO dan agent readiness

| Tugas | Skill utama | Hasil yang dikekalkan |
|---|---|---|
| Query fan-out untuk research | `skill://geo-query-fanout-execution` | Query observed dan synthetic hypotheses disimpan berasingan; map hypothesis kepada bukti yang masih diperlukan. |
| Ukur jawapan engine daripada captures | `skill://teknik-venusaur` | Product-specific panel, completed/failed denominators, citations, mentions, recommendations, referrals dan conversions berasingan. |
| Citation/source lineage | `skill://teknik-gengar` | Exact cited URL/source chain dan claim support; mention tidak dijadikan citation. |
| Citability/content readiness | `skill://seo-geo` | Passage/source accessibility findings dan proposals, bukan observed inclusion. |
| Agent boleh membaca/menggunakan site | `skill://seo-agentic` | Discovery/accessibility/task-readiness evidence. Agent usability bukan AI citation visibility. |

## Local, Maps dan backlinks

| Tugas | Skill utama | Fungsi unik dan hasil |
|---|---|---|
| Local profile, NAP, eligibility | `skill://seo-local` | Listing/site consistency dan eligibility findings; bukan geo-grid rank. |
| Maps investigation / grid measurement | `skill://teknik-golem`, `skill://seo-maps` | Golem untuk source-led local diagnosis; seo-maps untuk geo-grid/review/radius data jika diminta. Rekod query, exact location, device/surface, timestamp/timezone, planned/completed points serta semua failed captures. |
| Backlink profile analysis | `skill://seo-backlinks` | Source-specific referring domains, anchors dan gaps; coverage serta tarikh setiap source, bukan complete-web count. |
| Risk audit dan outreach packet | `skill://backlink-audit-outreach` | Inventory reconciliation, page-level risk evidence, dispositions, draft disavow candidate dan prioritized UNSENT outreach queue. Kekalkan enam output fields native; missing evidence kekal unresolved/partial, bukan force harmful verdict. Upload/send ialah tindakan berasingan. |
| Common Crawl historical footprint | `skill://common-crawl-backlink-recon` | Domain/host graph leads, WAT page-link extraction, WARC context bila perlu, release provenance, original/normalized URLs, exact-page verification outcomes dan eligibility/reuse risk. Rujuk dependency proprietary, jangan salin bodynya. Historical atau blocked item tidak menjadi current link/reusable surface. |
| Lost/broken links / unlinked mentions | `skill://broken-lost-link-reclamation` / `skill://unlinked-mention-reclamation` | Evidence packet dan correction proposal, bukan outreach dihantar. |
| Editorial prospecting | `skill://editorial-link-prospecting` | Genuine audience/editorial fit dan risk disqualification, bukan vendor score sahaja. |
| Domain/archive provenance | `skill://domain-registration-lifecycle-ops`, `skill://web-archive-archaeology` | Pilih registration-to-live timeline atau exact archive lookup; index locator bukan kandungan WARC yang sudah dibaca. |

**Resolusi overlap backlinks:** intake/provenance admission kekal di ana-seo dan evidence contract. Risk audit memiliki triage/candidate packet; Common Crawl recon memiliki historical discovery dan verification/eligibility; reclamation/prospecting memiliki tindakan research tersendiri. Jangan ambil recipe fleet-profile, provider fallback, benchmark reply-rate atau automatic sends daripada legacy body sebagai authority. Pertahanan active hostile-link incident menggunakan `skill://negative-seo-defense` tempatan, bukan rujukan profil Hermes dalam audit lama. Tiada deception, fake engagement atau link-network recipe menjadi default execution.

## Provider dan reporting

`skill://seo-dataforseo` ialah route kepada keperluan data paid yang task benar-benar authorize, bukan fallback apabila metrik tiada. Credential/provider execution dimiliki kontrak native yang ditunjuk ana-seo. `skill://search-delivery-runbook` memiliki templates/results; `skill://teknik-raichu` memiliki end-to-end delivery. Ana-seo tidak membuat salinan tracker, approval engine atau state produk SEO Skill.

## Provenance perubahan

Routing 0.1.0 ialah adaptation asal selepas bacaan penuh tujuh combine candidates di atas: seo-plan, seo-content-brief, seo-sxo, teknik-charizard, on-page-content-optimizer, backlink-audit-outreach dan common-crawl-backlink-recon. Ia menyatukan arahan bersama di entrypoint tanpa mengedit atau retire dependencies aktif. Attribution native: seo-plan oleh AgriciDaniel; seo-content-brief oleh puneetindersingh; seo-sxo oleh AgriciDaniel dengan original attribution Florian Schmitz. Baki attribution/version/license/disposition disimpan oleh inventory owner di [sources](sources.md); rujukan bukan relicensing.
