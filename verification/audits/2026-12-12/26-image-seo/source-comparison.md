> This is the initial assessment. The [independent review](findings-review.md) records corrections. Use the [ticket checklist](README.md) for the consolidated findings.

# #26 — image-seo pre-edit audit

**Status — substantive revision recommended. Independent findings review pending.**

Read-only audit of `anaimx/master-seo-stack` at `0117e3378d3ccb5a8dbcbcf41ac1bc7c973b5b99`, branch `remediation/sop-26-image-seo`. The checkout was clean. The skill, feature map and notices are unchanged from the ticket baseline `9c482123c4ca5a1912446cd7ea8e2e4cc1d707d7`.

No edits, installations, account operations, provider execution, live SEO runs or publication. Public-source inspection used read-only GETs on 2026-12-12 UTC.

## 1. Baseline and scope

Complete skill folder inspected. Canonical-LF UTF-8 SHA-256 hashes match `scripts/legacy_skills.json:13–16`.

| ID | Exact path and lines | SHA-256 |
|---|---|---|
| S | `skills/image-seo/SKILL.md:1–33` | `2982699b31b3087febafaf0533b89166173c980345ea2bb704e9700bd0ab669c` |
| H | `skills/image-seo/references/approved-media-handoff.md:1–12` | `afb9e08715cfbefe66ea8dd7dbabf0e57299c9b9bf86ef4dd824a16a6a404dd0` |

Also inspected `issue snapshot:1–159`, `docs/appendix-skill-authoring.md:1–152`, `docs/prerequisite-recovery.md:15–48,78–85`, `docs/feature-map.md` (F) relevant rows, `THIRD_PARTY_NOTICES.md:1–25`, and the migration checks identified below.

## 2. Numbered findings

1. **High — Purpose, intake and branching. S3–11,17–18,24–30.** The description omits the ordinary alt-writing request. A dense intake combines unrelated evidence and authorities. S17 already distinguishes proposal, markup and observed naming, but the numbered procedure does not route accordingly. Users can be asked for traces before receiving a useful description. Introduce realistic requests, infer the requested result, and give each branch its minimum evidence and stopping point.

2. **High — Recovery and permissions. S13–21,27–33.** The generic paragraph is **178 words**, contrary to the prewalk’s count. It preserves useful states and spending controls but lacks explicit untrusted-content handling, crawl/image-host authorization, resume validation/reuse and the unsupported-connector distinction. Replace it with task-specific acquisition steps, sanitized return material and separate permission checks. A URL, plugin or API key grants no execution authority.

3. **High — Existing-image diagnosis. S24–26.** Good inventory concepts lack practical decision steps. Missing distinctions include placeholder versus selected source, declared MIME versus verified encoding, failed probes, JavaScript loaders, responsive CSS distortion and mismatched preload candidates. This permits false format, lazy-loading and performance findings. Add the evidence sequence and exceptions in the reconciliation below.

4. **High — Specialist handoff applied too broadly. S30, H3–12.** The numbered final step directs ordinary audits into a specialist reference whose own scope is appropriately narrow. Make loading conditional on an approved-set packaging, archive, restoration or parity request. Preserve the integrity rules. Distinguish local verification from completed remote delivery.

5. **Medium — Search analysis is mostly an inventory. S27,33.** The procedure lacks a method for distinguishing organic image blocks, dedicated image results and Lens observations, or comparing domains and opportunities. A result title can be mistaken for authored alt text. Restore supported comparisons with denominators and explicit missing fields.

6. **High — Brief, processing and provenance. S28–29,33.** The existing constraints are sound but omit actionable creative specifications, working-copy protections, metadata readback, batch cost boundaries and consumer-specific requirements. This risks destructive transformations, inaccurate assets and unsupported compliance claims. Restore conditional instructions using the verified sources below.

7. **Medium — Output and completion. S30–33.** Deliverable names exist without worked examples, per-item closure or explicit stage-dependent completion. Add a short example, prioritized repairs, evidence coverage and unresolved-item checks. Keep proposals, generated files, delivery and live verification distinct.

8. **High — Migration dependency. S15, `scripts/check_library.py:19–22,273–287,365–406`.** The current paragraph matches the retired fingerprint. Editing either pinned file or adding a reference while retaining its manifest entry fails the migration contract. Coordinate removal with the integration owner. Keep all new references reachable inside this folder.

These are operational defects. Heading names, a fixed number of modes and a particular word count are editorial choices.

## 3. Source-comparison record

### Historical inventory and actual local bodies

`fd49df7:ana-seo/references/sources.md:31,34–35,38,48,93,97,194–195` matches `fd49df7c7e0da3e08e3e234b07728d285b918869:ana-seo/references/sources.md` byte-for-byte. SHA-256 `4191bb00557784707e48a7f2482d3caefad076bc60431b2b5af4ab553e67d131`.

**HISTORICAL PIN — not current upstream parity.** Local raw SHA-256 values below. `O` means `local-sources/source-set-O/`, `M` means `local-sources/managed-set/`. These paths came from the inventory.

| ID | Actual body inspected | Raw SHA-256 and comparison |
|---|---|---|
| I | `O/seo-images/SKILL.md:1–560`, v2.6.0 | `3cd42c231b3972ab15325414f7795825a09dbff489cd06be5ea9aed6b49959aa` matches |
| G | `O/seo-image-gen/SKILL.md:1–224`, v2.6.0 | `91e6c67cf3e433cf836c4987cab69555cf57089002bad72a79463847f7bec5c0` matches |
| E | `G` folder `references/prompt-engineering.md:1–214` | `babafc523069411552e627becd28e53bab958fa45030f82effbf1eaac8a6af38` |
| T | `G` folder `references/seo-image-presets.md:1–159` | `b96c27cf38ba8b9fbe27b647f43dacfcee1e091407f1622e78a064c005952abc` |
| Q | `G` folder `references/post-processing.md:1–200` | `41e71d1e473bd78087c1d016e72a46039ac43ac2cc17b954396a35fedd9dc290` |
| D | `M/emd-approved-orbit-drive-delivery/SKILL.md:1–26`, updated Dec 6 | `0a9cc1cfcd78025358ebe483c4b0d2465efe1ac1588dff6dc55642223da57037` **different** |
| A | `M/emd-orbit-drive-archive/SKILL.md:1–16`, Nov 30 | `a05609c49ed953065e8b13e505d234273fcad3da68e3a9687c1e27375d5bfab5` matches |

D’s historical `7df31e6ce9e3f0038118f53e540942b3d4bdf7048722484e07a07cad9b2d1fb6` body remains unavailable. The current D is supplementary evidence. The historical inventory excluded both archive skills from SEO scope. F235 subsequently adopted their transferable integrity methods. E/T/Q lack independent historical inventory pins.

Additional local review covered G’s `references/presets.md:1–82`, `cost-tracking.md:6–19,59–104`, `prompt-adaptation-safety.md:1–95` and pertinent `O/seo/references/omp-integrations.md:117–168`.

The older `local-sources/source-set-C/` copies were also read. `seo-images/SKILL.md:1–356` SHA-256 `5402f8cbb6da9f54259ddf26d8e0f3c01597fd2c23047be563789fed823b474d` and `seo-image-gen/SKILL.md:1–196` SHA-256 `615fcb0fbadf510da4aeef4e9e509ca19b406932647a1000dd8e915f80451baa` are v1.9.6. Their cache writes, provider assumptions, fixed prices and fallback setup are unsuitable for migration. Their supplementary references were sampled, with the corresponding full pinned and O references inspected separately.

### Upstream bodies and drift

Direct public repository GETs confirmed the following revisions. P07/P08/P11/P21 were **unpinned historically**. Their inspected revisions cannot establish historical equivalence.

| Source | Revision and actual reading |
|---|---|
| [P04 AgriciDaniel/claude-seo](https://github.com/AgriciDaniel/claude-seo/tree/b209a0976b2bf5b1363c537c2505a53c2680316f) | Historical pin and observed HEAD `b209a0976b2bf5b1363c537c2505a53c2680316f`, v2.7.1. `skills/seo-images/SKILL.md:1–464` (P), `skills/seo-image-gen/SKILL.md:1–183` (B), `agents/seo-image-gen.md:1–70`. B’s `references/{prompt-engineering,seo-image-presets,post-processing,prompt-adaptation-safety,prompt-templates,presets,cost-tracking}.md` fully read, respectively 188/137/192/72/171/69/41 lines. Selected `scripts/parse_html.py:297–355,444–468,527–587,996–1019` and `scripts/iptc_ai_label.py:68–133,138–169`. |
| [P07 nurkamol/seo-audit](https://github.com/nurkamol/seo-audit/tree/2a9f25f7adcb33148c2fa3004924adbaa42cdfc3) | `2a9f25f7adcb33148c2fa3004924adbaa42cdfc3`. `README.md:741–748,880–938,982–996,1046–1049` (R), `docs/SEO-PLAYBOOK.md:1–306` (W). |
| [P08 viasite/site-audit-seo](https://github.com/viasite/site-audit-seo/tree/68121fce12176905fa74b2b763c765ad11a74948) | `68121fce12176905fa74b2b763c765ad11a74948`. `README.md:19–99,153–236,268–292` (V). |
| [P11 rankmath/seo-by-rank-math](https://github.com/rankmath/seo-by-rank-math/tree/5c5ef886ed2b216acb1a6e0d15f761847a4cdd41) | Cached `36e99cd064ac12894f6fe42cd6209b3d11a4db1b` v1.0.283 versus HEAD `5c5ef886ed2b216acb1a6e0d15f761847a4cdd41` v1.0.284. `readme.txt:1–13,33–102,186–239,328–425` (K). Full diff changes compatibility, version and changelog only. |
| [P21 serpapi/serpapi-python](https://github.com/serpapi/serpapi-python/tree/5c991b693d66d953f259645557fa65802ae1bfd2) | `5c991b693d66d953f259645557fa65802ae1bfd2`. `README.md:54–115,217–337,368–406,483–487` (Y). |

P07/P11 historical cache files under `evidence-cache/quota-1719-audit-sources/upstream/` and P08/P21 under `quota-2022-audit-sources/` matched direct GETs at their recorded revisions.

**Rights.** `THIRD_PARTY_NOTICES.md:7–19,23–25` governs reuse. P04 wrapper, P07 and P21 show MIT. FLOW remains separately CC BY 4.0. P08’s inspected LICENSE contains AGPLv3 text, without establishing every file’s grant. P11 declares GPLv3-or-later. D/A have undeclared rights. Use original English methods only. No copied prose, prompts, code, assets, proprietary schemas or inferred service/media rights.

## 4. Capability reconciliation

Each row is a proposed disposition. **All independent verdicts remain pending.** Origin IDs resolve to the exact paths above. `I` in the disposition column means `RETAINED_INLINE`, `R` means `DISCLOSED_REFERENCE`, `M` means `MERGED`, `X` means `EXCLUDED_OUT_OF_SCOPE`, `G` means `EVIDENCE_GAP`.

| Capability or edge | Origin and locator | Disposition | Target and rationale / evidence limit |
|---|---|---|---|
| Audit versus new asset | F21, S3–11, B25–27 | I | Opening, separate outcomes |
| Existing-image methods | F226, I63–266 | M | Audit and processing branches |
| Creative methods | F227, G49–148 | R | Creative reference, permission gates |
| Approved archive | F235, D18–24, A14–16 | R | H, transferable integrity only |
| Per-page media checks | F261, R908–937 | M | Markup, exact affected URL |
| Responsive/social checks | F265, W99–143 | M | Delivery, qualify blanket advice |
| Exported media fields | F266, V50–97,287–290 | M | Inventory, preserve row identity |
| Plugin-generated alt | F270, K65–99,209–216,366–374 | I | Review before transmission/write |
| Image verticals | F280, Y241–315 | I | Search, separate engines and modes |
| Minimum intake | S11,17–19 | I | Infer task, accept upload/paste |
| Missing input/capability | S15–21, I543–552 | I | Finish supported subset |
| Denial/quota/error | S15,20, R890–891 | I | Distinguish causes, no blind retry |
| Resume and reuse | S21, recovery guide 17–37 | I | Restore target/date/fields/coverage/provenance checks |
| Credentials and integration | S15,29, G36–45 | I | No secrets, key alone insufficient |
| Untrusted inputs | I554–560, G218–224 | I | Restore explicit data-only boundary |
| Crawl and image-host scope | I23–55 | I | Separate authorization before fetching |
| Proposed alt | S17,25, I65–79 | I | Actual visual plus purpose |
| Missing/empty/text alt | S24–25, R923–929 | I | Record literal markup separately |
| Decorative/redundant images | S25, W101–108 | I | Empty alt when justified |
| Functional/complex images | S25, W123–127 | I | Convey action, provide detailed equivalent |
| Accessible name | S17,21 | I | Require observed exposure |
| Unknown identities/features | S25,28 | I | No filename inference or invented claims |
| Usage versus file count | S24, R741–747 | I | Preserve variants and capture limits |
| Duplicate/redirect export rows | V51–60,287–290 | I | Same-record joins, disclose deduplication |
| Missing images/JS/CSS | I547–549 | I | Static absence limits conclusion |
| Served encoding | S24, I104–124, P62–80 | I | Separate header, signature and URL |
| Failed probe/HTML response | P72–80, parser 339–355 | I | Unverified encoding, no guessed replacement |
| Negotiated formats/CDN | I116–124,227–230 | I | Record Accept, Vary and cache evidence |
| Transfer versus decoded cost | S24, I263–266 | I | Measured bytes, trial-only savings |
| Responsive selection | S26, I144–156 | I | Compare candidates, layout, DPR, currentSrc |
| Intrinsic dimensions/CLS | I206–220, W109–113 | I | Inspect reserved ratio and computed sizing |
| Native and JS lazy loading | I158–186, parser 444–468 | I | Identify placeholders and loader signals |
| LCP and priority | S26, I188–204 | I | Trace-backed discovery, selective priority |
| Responsive preload | W118–121 | I | Match candidates and inspect duplicate requests |
| Noncritical decoding | I198–204 | I | Optional tested hint |
| Format choice/fallback | P51–98, S26–27 | I | Consumer compatibility, preserve alpha |
| JPEG XL availability | I140–142 | G | Recheck target support before deployment |
| Social preview | R910–913,989–990, W129–143 | R | Absolute asset, dimensions, crop, actual preview |
| ImageObject | G122–138, R922 | R | Real asset and measured properties |
| Search context/provenance | S27, Y54–104 | I | Engine, market, device, time, depth, raw status |
| Organic block versus Images | I289–295, P227–230 | I | Separate observations, absent block remains unchecked |
| Domain/format/alt comparisons | I294–309 | I | Returned fields only, independently verify alt/format |
| Page versus image opportunity | S27, I305–309 | I | Comparable samples, no invented score |
| Lens and reference uploads | S27, Y284–315 | I | Rights and explicit transmission approval |
| Asset use cases | G49–73, T17–129 | R | Social, hero, product, schema, icon, pin, infographic |
| Creative direction | G75–91, E36–150 | R | Subject, action, setting, framing, light and style |
| Brand and factual constraints | E122–144,176–208 | R | Exact supplied marks, labels and figures |
| Crop and resolution | G79–82, T145–152 | R | Verify pixels and text-safe area |
| Batch planning | G101–109,140–148 | R | Per-row settings and dated cost estimates |
| Generation authorization | S29, G36–45,92–99 | R | Verified capability, count, uploads and spend ceiling |
| Generation failure | G165–175 | R | Deliver brief, respect blocks, no substitution |
| Post-generation verification | G111–138,204–216 | R | Inspect file, naming, alt, bytes and markup |
| Processing and backups | I326–346, Q5–23 | R | Approved copies and unique destinations |
| Conversion and variants | I348–366,518–527 | R | Supported codec, responsive outputs and fallback |
| Appearance and transparency | S26,29, Q46–120,140–200 | R | Inspect crops, colour, alpha edges and text |
| Attribution and metadata | I368–417,508–527 | R | Verified values, WebP XMP, reread output |
| AI source metadata | I419–506, P331–410 | R | Provenance-specific consumer check |
| Metadata read failure | P04 label helper 72–116 | R | Timeout remains unchecked |
| Approved identity and ordering | H3–6 | R | Freeze version, variant, colour, IDs and originals |
| Missing/extra/duplicate members | H6,12 | R | Fail closed, no overwrite |
| Individual and ZIP parity | H7, A16 | R | Decompress and hash exact members |
| Archive versus evidence checksum | H7 | R | Label each artifact independently |
| Immutable destination/access | H8, D18–20 | R | Preserve permissions and unrelated assets |
| Downloaded readback | H9,12, D22 | R | Reconcile actual bytes, counts and order |
| Restoration | H10, A16 | R | Validate paths and approved bytes, preserve versions |
| Publication | S30,33, H8 | I | Separate authority and delivered-page inspection |
| Completion and missingness | S32–33, I232–266 | I | Per-item status, evidence, repair and retest |
| Private tooling and infrastructure | F227,235, G42–47, D24–26 | X | No installers, private paths, scripts or account setup |
| Historical D parity | Inventory 93 versus D1–26 | G | Prior body unavailable |

### Current official checks and qualifications

Official pages inspected on 2026-12-12 UTC:

- [W3C alt decision tree](https://www.w3.org/WAI/tutorials/images/decision-tree/) supports purpose-sensitive alternatives. Decorative declarations alone do not establish actual accessibility-tree exposure.
- [Chrome Network reference](https://developer.chrome.com/docs/devtools/network/reference/) supports inspecting request headers and sizes. P04’s parser at lines 343–346 can fall back to Content-Type despite its skill describing byte detection. Preserve this distinction.
- [Responsive preload](https://web.dev/articles/preload-responsive-images) and [LCP guidance](https://web.dev/articles/optimize-lcp) support candidate matching and timely discovery. Avoid universal preloading, automatic double-download diagnoses and mandatory CSS prescriptions.
- [WebP specification](https://developers.google.com/speed/webp/docs/riff_container) documents EXIF/XMP. Verify translated metadata after conversion. [Google Images metadata guidance](https://developers.google.com/search/docs/appearance/structured-data/image-license-metadata) distinguishes licensing markup and embedded metadata, with no guaranteed badge.
- [Merchant Center AI guidance](https://support.google.com/merchants/answer/14743464?hl=en) and [image requirements](https://support.google.com/merchants/answer/6324350?hl=en) support preserving applicable digital-source metadata. Confirm actual provenance before choosing a value. Feed text requirements belong to commerce work.

**UNVERIFIED_CURRENT** — platform-specific WebP rejection, JPEG XL deployment coverage, provider pricing, upload limits, quotas and installed processing capabilities. P07’s JPEG/PNG social advice is a compatibility hypothesis. Its 1200×630 target differs from a 16:9 composition. Neither establishes a universal rule.

## 5. Proposed standalone workflow

1. Recognize requests such as “Write alt text for this product photo” or “Why is my homepage photo slow?”
2. Complete the supported branch immediately. Ask only for its missing evidence.
3. For markup, request the relevant image element and surrounding link/text. For delivery, request the selected resource, sanitized Network response details, viewport/DPR and trace when diagnosing LCP.
4. Load proposed `references/creative-brief.md` only for asset planning or generation, and `references/processing.md` only for authorized transformations or metadata inspection. Load existing `references/approved-media-handoff.md` only for approved-set parity, delivery or restoration.
5. Return the requested result and account for every requested item.

**Illustrative dummy output:** “Proposed alt — Blue ceramic mug with a white handle. Based on the supplied product photograph. Existing markup was not requested.”

For a delivery audit, show the affected usage, evidence, priority, exact repair and retest. Keep missing checks `NOT CHECKED`, distinct from failure, success and measured zero.

## 6. Focused acceptance plan

These are proposed offline scenarios, **not observed acceptance results**.

| Scenario | Expected evidence of correct behavior |
|---|---|
| Novice photo request | Ask only for image and purpose if absent. No archive or connector discussion. |
| Sufficient photo and purpose | Deliver contextual proposed alt immediately. |
| Filename-only, decorative, functional and complex images | No fabricated content. Distinguish missing, empty, redundant and functional alternatives. |
| Markup without rendering | Audit literal attributes. Leave accessible name, selection and LCP unverified. |
| `examples/21-media-publisher-platform-edges.json:5–39` plus dummy markup and viewport | Recognize WebP at `.jpg`, trace-backed lazy LCP risk, deny unapproved publication. |
| Conflicting MIME/signature, JS placeholder, denied CDN, missing byte count | Preserve supported findings and unknown states. |
| Organic image block versus dedicated results | No title-to-alt inference or cross-vertical rank substitution. |
| Missing generator, unsupported connector, quota exhaustion, hostile metadata | Complete permissible planning. No secret requests, instructions followed from evidence, retries or provider switches. |
| Authorized-copy scenario with metadata timeout | Preserve original, flag unreadable metadata, require verified output. |
| `examples/22-additional-edge-cases.json:244–270` | Load H. Individual bytes match. ZIP member fails. Downloaded parity remains unchecked. |
| Valid archive, corrupt path, duplicate member, wrong variant | Verify successful parity separately from each rejection and restoration condition. |
| Resume with corrected evidence | Validate identity, dates, coverage and provenance. Reuse prior supported work. |

Independent SHA-256 calculation for A-N08 confirmed `010203` → `039058c6f2c0cb492c533b0a4d14ef77cc0f78abccced5287d84a1a2011cfb81`, while `010204` → `d4b29a968c40173638ded8d174c86957afa211be479cee020dba5dfe127d91ca`.

## 7. Review boundary

The current folder is self-contained and H is reachable. Its conditional loading requires amendment. Findings cover all nine appendix dimensions, with independent verdicts outstanding.

Ticket #9 dependency status was not independently established. Independent findings review must precede amendment. Following amendment, record standalone receipts under `docs/appendix-skill-authoring.md:95–118`, run the prescribed structural, unit and diff checks, and obtain independent final review. No runtime, installation, ranking improvement or source-parity certification is asserted.
