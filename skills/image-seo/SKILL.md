---
name: image-seo
description: Audit existing images, analyze supplied image-search evidence or brief and verify separately authorized image processing and media delivery.
---

# Image SEO

Separate an existing-image audit, a creative brief, processed output and approved publication.

## Required inputs
Mode (audit, image-search analysis, asset plan, authorized processing/handoff); page/image URLs or actual files; capture and rendered/resource evidence; image purpose and real visual content; source/rights/provenance restrictions; intrinsic/served dimensions, bytes and MIME/encoding if available; responsive markup/currentSrc/viewport; actual LCP evidence; brand/asset requirements and explicit generation/processing/publication authority.

## Procedure
1. **Inventory actual usages.** Record page, image URL/currentSrc, source file, purpose, alt state (missing/empty/text), intrinsic and rendered dimensions, served MIME/encoding, bytes and status. A .jpg URL may serve WebP; inspect response/file rather than extension. Count image usages separately from unique files and preserve failed/unvisited states. Transfer size and decoded pixel cost differ.
2. **Match alt to purpose.** Describe meaningful observed content in context, not keyword lists or guessed entities. Decorative images can have intentionally empty alt; linked controls need an accessible purpose. Missing file/render evidence blocks visual claims. Do not fabricate product capabilities, identify unknown people or generate alt from a filename alone.
3. **Diagnose delivery.** Inspect srcset/sizes and actual selected resource at the relevant viewport/device pixel ratio, intrinsic dimensions/aspect reservation, lazy-loader behavior and crop/quality. A confirmed initial LCP image needs resource-discovery/priority evidence; flag lazy-loading or incorrect sizing only with actual trace/markup context. Do not universally preload all media, require one format or promise a fixed byte saving. Preserve transparency, text legibility and intended appearance.
4. **Analyze search evidence separately.** Keep engine/vertical/query/market/language/device/time/depth, image/thumbnail/source page/domain and raw provenance. Image rank and source-page web rank are different observations. Lens/reference uploads require rights and explicit approval. Current consumer support and attribution/metadata rules must be verified before an implementation claim; no universal JPEG XL or AI-label policy is assumed.
5. **Write a creative brief when needed.** Specify real OG/social/product/editorial purpose, factual subject, brand/reference assets and permissions, aspect/dimensions, required crop/text-safe zones, alt/caption, negative constraints and acceptance. A plan is not a generated image. Missing logos/proof/rights stay missing; do not invent customer assets or imply source media rights from accessibility.
6. **Process only authorized files.** Keep original and candidate paths, transformation settings, dimensions, format, quality/transparency, color/provenance metadata and hashes. For approved generation use the actual authorized provider/cost and reference constraints, then inspect output; no fake fallback or assumed output rights. Compare actual appearance/alpha/text and output bytes/encoding; preserve required copyright/provenance rather than silently stripping metadata. Media/model setup and credentials are outside this method.
7. **Verify approved handoff or publication.** Use [approved media handoff](references/approved-media-handoff.md) for per-file/ZIP manifest parity, immutable version and downloaded readback. Missing rights block publication. For authorized page changes inspect delivered image/alt/selected resource and affected layout; an exported file is not live. Complete with the exact mode's evidence, not a blanket image optimized claim.

## Output and validation
Audit usage table and exact repairs, image-SERP ledger, creative brief or actual processed-file manifest as requested. State observed bytes/format and evidence gaps, not imagined savings. Missing browser/trace limits responsive/LCP claims; unknown rights prevent generation/publication. No paid generation, storage upload, metadata changes or publication without separate explicit task authority.
