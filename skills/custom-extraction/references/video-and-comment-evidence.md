# Video and comment evidence

Read this reference whenever extracting spoken claims, visual proof stills, or audience objection themes from videos and comment exports.

## 1. Preserve video identity and transcript ground truth

1. Record exact `video_id`, URL, title, channel, language, publication date, capture time, and usage rights/restrictions.
2. **Title and thumbnail are discovery evidence only — never proof of spoken claims.**
   - Low-resolution or heavily compressed thumbnails trigger aggressive visual hallucination and cannot confirm small text, specs, or spoken statements.
   - Missing transcript or audio blocks any verbatim quotation: record the exact missing video/segment rather than inventing or paraphrasing unverified speech.
   - For material quotations drawn from auto-generated transcripts, flag auto-caption uncertainty and require review against actual audio before publication.

## 2. Extract and triage video claims safely

1. For each claim candidate capture:
   - exact timestamp interval,
   - verbatim original-language quote (plus faithful translation if requested, flagging any translation ambiguity),
   - speaker/source stance and surrounding conditions or caveats.
2. **Classify evidence type explicitly:** separate (a) official product/manufacturer specification, (b) observable physical/ergonomic fact, (c) measured reviewer test (retaining test conditions and units), and (d) subjective opinion. Never upgrade a reviewer's statement into an official OEM fact.
3. **Domain-general claim triage buckets:**
   - **Verify against primary/official specs first:** Cross-check numeric specs, pricing, warranty terms, and technical claims against primary official product documentation before citing them as settled fact.
   - **Keep reviewer tests and subjective claims attributed:** Retain the reviewer's identity, date, and test conditions when keeping measured or experiential claims.
   - **Scope competitor name-drops carefully:** When repurposing reviewer proof for owned marketing or ad copy, exclude competitor brand name-drops rather than lifting them verbatim into promotional copy (keep attributed competitor references intact only in neutral comparative research ledgers).
4. **Authorized high-quality stills only:** Capture full-quality stills only from authorized video evidence, identify the exact visible feature supporting the claim, and never rely on OCR of stylized/hardcoded CJK or decorative subtitles as unverified ground truth. A still can support a visible physical detail — never invisible performance specs or spoken opinions.

## 3. Reconcile comment exports without coverage illusions

1. For every extracted comment preserve: `comment_id`, `video_id`, permitted author identifier (redacted if privacy requires), published/updated timestamp, raw text, language, like count, `parent` / reply identity (`root` vs reply), capture timestamp, and source status.
2. **Reconcile counts and structure:**
   - Deduplicate by `comment_id` and track fetched pages, continuation cursors, capped/truncated pages, deleted/disabled threads, and failed requests.
   - Note that a platform's displayed total `comment_count` frequently differs from the extracted array length (due to hidden replies, deleted posts, moderation, or separate root-vs-reply paging). Report root comments and replies separately.
   - **Access failure ≠ zero comments:** If a comment page fails to load (`access_denied`, `quota_exhausted`, disabled comments, or timeout), mark that page **`NOT CHECKED` / `unknown`**, never `0 comments`.

## 4. Theme coding, word boundaries, and engagement bias

1. **Apply strict word-boundary matching for short tokens:** Short domain tokens (`<=3` characters, such as `EV`, `RM`, `AI`, or `UX`) **must** use word-boundary matching so ordinary substrings (such as `"every"` matching `"ev"`, or `"karma"` matching `"rm"`) do not inflate theme counts.
2. **Separate presenter praise from buyer signal qualitatively:** Top-liked comments on review videos are frequently applause for the presenter, jokes, or channel loyalty rather than real product objections or buyer questions. Evaluate comment substance qualitatively rather than relying on arbitrary like-count, claim-count, or view-count cutoffs.
3. **State bias and denominator clearly:** Report distinct comment counts and distinct video counts per theme alongside the exact corpus denominator and any sort/language/reply-thread bias.
4. **Limits of comment evidence:** Likes measure engagement inside the captured sample, not representative population prevalence. Comments are not verified ownership, randomized survey respondents, or confirmed customer truth.

## 5. Deliverable and rights boundary

Deliver a source-bound quote/still table and deduplicated theme rollup with reusable timestamps/comment IDs, translation caveats, coverage limits, and publication-rights status. Missing publication rights blocks public reuse (editorial/rights approval required), not internal evidence review; missing corpus completeness blocks exhaustive audience claims. No unauthorized scraping, proxy/cookie bypass, identity enrichment, outreach, or transcript fabrication is implied.
