> This is the initial assessment. The [independent review](findings-review.md) records corrections. Use the [ticket checklist](README.md) for the consolidated findings.

# #42 — Robots analysis pre-edit source audit

**Recommendation — revise before amendment.** The existing skill preserves important safeguards and most core matching mechanics. Its precedence calculation can produce incorrect decisions, its encoding instructions combine incompatible interpretations, and its delivery and recovery branches need practical guidance. Independent findings review remains pending.

## 1. Scope and provenance

| Item | Verified evidence |
|---|---|
| Repository | `anaimx/master-seo-stack`, ticket #42 only. Worktree HEAD `0117e3378d3ccb5a8dbcbcf41ac1bc7c973b5b99`. |
| Historical baseline | `9c482123c4ca5a1912446cd7ea8e2e4cc1d707d7`. Git comparison confirmed identical canonical content. |
| Skill | `skills/robots-analysis/SKILL.md:1–37`, entire folder. No supporting files. |
| Raw SHA-256 | `373751229786a132dbb7db4499d7295057a6e89172e901df260cc9747c53542c` |
| Canonical-LF SHA-256 | `0558bb173e5d58a28af5bcd920ec5f86db11ab81343dd1c22dc5ab643c5944c2` |
| Historical inventory | `fd49df7:ana-seo/references/sources.md:31,43,50,177,207` matches `ana-seo/references/sources.md@fd49df7c7e0da3e08e3e234b07728d285b918869` after newline normalization. |
| Repository dependencies | `issue snapshot:1–138`, `docs/appendix-skill-authoring.md:1–152`, `docs/feature-map.md:41,103–105`, contextual rows 94,150,157, `THIRD_PARTY_NOTICES.md:1–25`, `docs/prerequisite-recovery.md:15–48,78–85`. |
| Enforcement | `scripts/legacy_skills.json:66–67`, `scripts/check_library.py:272–288,324–338,376,437–460`. |

The supplied baseline, appendix and ticket were used directly, with local identity and relevant supporting sections checked independently.

### Historical pins and local originals

**HISTORICAL PIN — current upstream parity remains unestablished.**

Local paths below use `O = local-sources/source-set-O/`. SHA-256 values are raw file hashes calculated during this audit.

| Source | Actual body and inspected sections | SHA-256 |
|---|---|---|
| L:seo-technical | `O/seo-technical/SKILL.md:1–96,114–130,254–270,374–389`, v2.6.0 | `524888be4a386900985640a96d67fce3d1aee013a52a8b383fcc56e4d7f98116` |
| L:seo-agentic | `O/seo-agentic/SKILL.md:1–58,67–105,113–115,150–165,171–186,197–209,224–235`, v2.6.0 | `b1c2b2fb22ba93c50e9f641598d5f334ae61a46c1481cbcafd58767989174907` |
| Access policy | `O/seo-agentic/references/access-policy.md:1–137`, complete | `38da2c56aa6be894f523d491d5e4252b1135e938b24c8b4ce033e1a888e5a474` |
| Vendor evidence | `O/seo-agentic/references/vendor-matrix.md:1–6,14–17,37,49–58,78`, dated September 2026 | `17140f2d0649090db1ebc53256d3bf848095c38cb4f6674605485dc0bf68b564` |
| Crawler taxonomy | `O/seo-geo/SKILL.md:185–274`, targeted crawler and product distinctions | `c9c84686d9ca9e687ade05b4a7ee942238125a37039efd582f7330140f01e239` |

Both inventoried local SKILL hashes match exactly. The supporting references lack separate historical inventory hashes. `O/seo/references/omp-integrations.md:85,96,134,146` was sampled for execution boundaries only.

The separate `local-sources/source-set-C/seo-technical/SKILL.md:1–14,36–77,186,193`, v1.9.6, SHA-256 `580520e2db546be7e9246f77b583c3a84d085ba0b4934f52b67caea5ef12e58e`, contains older crawler classifications. In particular, its Perplexity training classification conflicts with [current Perplexity documentation](https://docs.perplexity.ai/docs/resources/perplexity-crawlers). Exclude that outdated interpretation.

**P04.** AgriciDaniel/claude-seo `b209a0976b2bf5b1363c537c2505a53c2680316f`. Inspected [technical skill](https://raw.githubusercontent.com/AgriciDaniel/claude-seo/b209a0976b2bf5b1363c537c2505a53c2680316f/skills/seo-technical/SKILL.md) lines 19–84 and [agentic skill](https://raw.githubusercontent.com/AgriciDaniel/claude-seo/b209a0976b2bf5b1363c537c2505a53c2680316f/skills/seo-agentic/SKILL.md) 36–75,109–121. The pinned access-policy URL was inaccessible. Inspected its [mutable upstream counterpart](https://raw.githubusercontent.com/AgriciDaniel/claude-seo/main/skills/seo-agentic/references/access-policy.md) 1–62 and the complete local reference. Historical reference equality remains unverified.

**P23.** iannuttall/seo `534d90eb9f90fa954153c1c0031bb30293aff04f`. Read `skills/seo/SKILL.md:1–105` through `evidence-cache/wave1113-upstream/p23_pinned_SKILL.md`, SHA-256 `3184f14c85ad0074e25b0f3bc99e3b402bc2c0b1d2f898565ba6f93aebb2139a`. Confirmed acquisition metadata in `fetch_log.json:31–35`, matching second cached copy and pinned README lines 133–135,159–164.

The historical skill addresses business decisions, approvals, continuity and removed URLs. The cached later skill adds context-history handling. Its robots guidance remains substantially unchanged. The [current skill](https://raw.githubusercontent.com/iannuttall/seo/main/skills/seo/SKILL.md) and [hosted crawl documentation](https://seoskill.dev/docs/crawl) lines 160–174 were inspected separately. The latter establishes search/training separation and failed-fetch reporting. Historical hosted-page content and the prewalk’s alleged current HEAD remain unverified.

### Parser and current official evidence

Public documentation accessed **2026-12-12 UTC**. External line numbers below use the retrieved text views, which can omit blank lines. Named sections and test identifiers provide stable secondary locators.

- **P16:** Historical inventory contains an unpinned README. Inspected Google’s parser snapshot `22b355ff855419e6a3ff8ff09c0ad7fdb17116f9`, [robots.cc](https://raw.githubusercontent.com/google/robotstxt/22b355ff855419e6a3ff8ff09c0ad7fdb17116f9/robots.cc) 74–199,202–234,273–290,355–436,501–531,560–649 and [robots_test.cc](https://raw.githubusercontent.com/google/robotstxt/22b355ff855419e6a3ff8ff09c0ad7fdb17116f9/robots_test.cc) 59–253,257–360,369–506. Mutable [README](https://raw.githubusercontent.com/google/robotstxt/master/README.md) 4–21,104–115 and matching implementation sections were checked. Pinned README unavailable. Exact historical version and present HEAD unverified.
- **Standards:** [RFC 9309 §§2.1–2.5,3](https://www.rfc-editor.org/rfc/rfc9309.html), particularly lines 181–217,243–276,279–324. [RFC 3986 §§2.1–2.3](https://www.rfc-editor.org/rfc/rfc3986.html), lines 605–699.
- **Google:** [Robots specification](https://developers.google.com/crawling/docs/robots-txt/robots-txt-spec), updated December 4, lines 70–125,163–250,256–359. [Crawler tokens](https://developers.google.com/crawling/docs/crawlers-fetchers/google-common-crawlers), lines 36–83,220–232. [User-triggered fetchers](https://developers.google.com/crawling/docs/crawlers-fetchers/google-user-triggered-fetchers), lines 35,78–88. [Google-Extended](https://developers.google.com/crawling/docs/google-extended), lines 36–46. [Noindex requirements](https://developers.google.com/search/docs/crawling-indexing/block-indexing), lines 56–60.
- **AI controls:** [OpenAI](https://developers.openai.com/api/docs/bots) 37–53, [Anthropic](https://support.claude.com/en/articles/8896518-does-anthropic-crawl-data-from-the-web-and-how-can-site-owners-block-the-crawler) 49–84, [Perplexity](https://docs.perplexity.ai/docs/resources/perplexity-crawlers) 123–129, [Cloudflare managed robots](https://developers.cloudflare.com/bots/additional-configurations/managed-robots-txt/) 17–32,58–74 and [Google AI guidance](https://developers.google.com/search/docs/fundamentals/ai-optimization-guide) 98–102.

**Rights.** Repository notices restrict reuse to original procedural expression. P16 carries Apache-2.0 headers. P23 reports Apache-2.0 with separate hosted-service terms. Local originals declare MIT. P04’s wrapper and separately attributed FLOW material have different licenses. Do not reproduce upstream prose, implementation, fixtures, prompts or operational infrastructure.

## 2. Numbered findings

### F1 — High — Incorrect precedence calculation

**Location:** `SKILL.md:28–29`, map 103.

Excluding wildcard syntax can reverse a Google-compatible verdict. P16 `LongestMatchRobotsMatchStrategy` at 642–649 scores the matched pattern’s byte length. Its conflict resolution at 518–531 favors Allow on equal priority.

The prewalk miscounts `/page` as six bytes. It has five. Its `/*.html` example therefore fails to distinguish the competing formulas.

**Correction.** For the inspected implementation, score the processed matching pattern including `*` and terminal `$`. Distinguish this implementation detail from RFC 9309’s broader most-octets requirement and recommendation for equivalent rules. Do not score characters consumed by wildcard expansion.

### F2 — High — Encoding instructions mix dialects

**Location:** `SKILL.md:27–29`, map 104.

RFC 9309 §2.2.2 requires decoding percent-encoded unreserved ASCII encountered in the URI. P16 `MaybeEscapePattern`, `AllowedByRobots` and `ID_Encoding` show different caller and rule processing boundaries. A blanket normalization instruction can change the winning rule.

**Correction.** Preserve supplied bytes and original URL. Record the prepared comparison input, rule transformation, dialect and parser version separately. Google’s library escapes non-ASCII rule bytes and capitalizes valid escapes. It expects an appropriately encoded URL and does not generally decode encoded unreserved rule characters. Preserve escaped reserved separators. Flag unsupported or ambiguous cases instead of declaring universal equivalence.

### F3 — High — Delivery evidence lacks actionable classification

**Location:** `SKILL.md:10,17–20,24`, map 105.

The existing unknown-state safeguard is valuable. It lacks enough detail to explain a real discrepancy, including whether the reported response reached the relevant crawler.

**Correction.** Add a conditional delivery procedure covering origin, redirects, final identity, timestamp, cache history and failure duration. Google treats most 4xx responses as absent restrictions, with 429 handled alongside 5xx. Its documented progression includes an initial twelve-hour pause, subsequent cached-policy handling and longer-term availability-dependent behavior. Network failures have distinct handling.

RFC 9309 permits access following unavailable responses and requires initial complete disallow for unreachable service. Preserve these distinctions.

A challenge page returned with 200 cannot establish the intended policy. Google may nevertheless extract parseable directives from HTML. An auditor’s 403 cannot establish Googlebot’s response. Preserve unknown effective policy when evidence is insufficient.

### F4 — Medium — Group selection and parser boundaries are incomplete

**Location:** `SKILL.md:25–27`, map 103–104.

The existing repeated-group and wildcard rules are sound. Missing cases include directives before any group, empty matching groups, fragments, absent paths, unsupported token syntax and crawler-level fallback.

**Correction.** Explain whole-token matching and documented fallback, including Googlebot-Image’s applicable Googlebot token. Distinguish the library’s single-token behavior. Handle `%23` separately from comment syntax. Put Google-specific token tolerance, Allow-side index-file handling and long-line truncation behind a discrepancy trigger. Distinguish the parser’s 8 × 2083-byte line buffer from Google’s documented 500 KiB file limit.

### F5 — Medium — AI-purpose guidance is too abstract

**Location:** `SKILL.md:33,37`, map 105.

An owner cannot reliably translate a request to block training while retaining search access into separate checks.

**Correction.** Add conditional purpose-specific guidance covering training, search, user-triggered access and downstream-use tokens. Preserve owner choice. Explain that Anthropic’s current training-preference rollout gives explicit ClaudeBot rules priority. Google’s announced future shared-signal support must remain prospective. Content-Signal group inheritance remains unverified. Avoid promising citation, ranking or access enforcement.

### F6 — High — Intake and recovery do not meet the migration standard

**Location:** `SKILL.md:3–20,24,37`.

The opening implies that a draft requires capture metadata and operation parameters. It omits realistic requests, explicit untrusted-evidence handling, returned-evidence validation and the unsupported-client boundary.

**Correction.** Start with the requested decision. Accept complete pasted rules, exact URL and identifiable crawler for offline work. Ask which Google product when ambiguous. Offer a root-file retrieval explanation or owner-supplied capture. Request sanitized evidence only. Validate origin, date, coverage and provenance on return. Reuse valid work. Require separate approval for crawling, spending, writes and publication.

### F7 — Medium — Output and completion need a worked decision

**Location:** `SKILL.md:29–37`.

The fourteen-field schema preserves useful evidence but provides no demonstrated explanation or comparison workflow.

**Correction.** Lead with a plain-English decision, followed by selected groups, matching lines, priorities, original and prepared URL, evidence identity, delivery status and limitations. Account for every pair, including unsupported and failed rows. Show proposed changes separately.

## 3. Capability reconciliation

Proposed steps are **S1** intake and scope, **S2** evidence and delivery, **S3** groups and identity, **S4** URL matching, **S5** precedence, **S6** comparison and reporting.

B denotes the baseline skill. M denotes the feature map. All dispositions are proposed. **Every independent verdict remains pending.**

| Capability and origin | Exact locator | Disposition and intended destination | Evidence or rights boundary |
|---|---|---|---|
| Purpose, offline scope, draft versus capture | B3–10, M41 | RETAINED_INLINE S1 | Add ordinary requests |
| Full rules, exact URL/query, bot, origin | B10,16–20, M41 | MERGED S1–2 | Derive origin where possible |
| Bytes, hash, encoding, date, version | B10,17,24,28 | RETAINED_INLINE S2 | Label unavailable original bytes |
| Recovery states, optional upgrades, upload, missing evidence | B14–20 | MERGED S1–2 | Preserve all six acquisition states and `NOT CHECKED` |
| Denial, quota, retries, secrets, permissions | B14,19,37 | RETAINED_INLINE S1–2, S6 | Add safe resume and connector checks |
| Root, scheme, host, port, redirects, status, headers, body | B24, M105 | DISCLOSED_REFERENCE S2 | Current engine evidence required |
| Missing, inaccessible, 429, 5xx, timeout, HTML, cache | B19,24, M105 | DISCLOSED_REFERENCE S2 | Separate historical and effective policy |
| Comments, casing, blank lines, consecutive agents, group boundaries | B25, M103–104 | RETAINED_INLINE S3 | Restore pre-group and empty-group cases |
| Sitemap, unknown directives, Crawl-delay | B25, P16 group tests | RETAINED_INLINE S3 | Preserve engine differences |
| Specific token, repeated groups, wildcard fallback, no group | B26, M103 | RETAINED_INLINE S3 | Preserve specific-group precedence |
| Product fallback, malformed tokens, implementation quirks | P16 README 104–115, tests 217–228,465–506 | DISCLOSED_REFERENCE S3–5 | Version-specific |
| Path case, prefix, literal query, fragment, root, wildcards, anchor | B27, M104 | RETAINED_INLINE S4 | Preserve original and matcher input |
| UTF-8, escape case, reserved and unreserved bytes | B27–29, M104 | DISCLOSED_REFERENCE S4 | Correct dialect separation |
| Longest match, ties, empty rules, default allowance | B25,28, M103 | RETAINED_INLINE S5 | Correct scoring and RFC qualifiers |
| Independent parser, unresolved cases, exact bytes | B28–29 | RETAINED_INLINE S5 | No invented execution |
| Discrepancy matrix and before/after diff | B29,33 | RETAINED_INLINE S6 | Same URL/bot cohort, owner approval |
| AI purposes and content preferences | B33,37, M105, access-policy 9–72 | DISCLOSED_REFERENCE S3 | Dated vendor evidence, owner choice |
| Universal Content-Signal inheritance | vendor-matrix 58 | EVIDENCE_GAP S3 | No confirmed universal semantics |
| Trace, all output fields, unsupported and failed rows | B33–37 | MERGED S6 | Human explanation plus evidence |
| Crawl, indexing, authentication, noindex, llms.txt limits | B37, M41,105 | RETAINED_INLINE S6 | No causal or observed-state inference |
| Hosted accounts, CLI, crawler runs, WAF probes, scoring, WebMCP | P23 12–36, P04 agentic 36–65 | EXCLUDED_OUT_OF_SCOPE | Separate specialist capabilities |

## 4. Proposed acceptance and dependencies

Use original fictional fixtures only. No scenarios were executed during this audit.

| Scenario | Required observed behavior |
|---|---|
| Novice | A URL-only Google question receives a minimal evidence request and safe paste route. |
| Complete offline | For `/cart.pdf`, Allow `/cart` scores five and Disallow `/*.pdf` scores six under P16. Explain the offline denial. Test equal priority, terminal `$`, repeated mixed-case groups, conflicting wildcard, empty directives and query-only changes. |
| Encoding and limits | Exercise raw UTF-8, encoded UTF-8, `%7E`, `%2F`, `%23`, fragments, oversized files, long lines and unsupported dialects. Preserve exact comparison evidence. |
| Partial and hostile | Test 403, 404, 429, 5xx, timeout, redirect loop, HTML challenge, truncated capture, embedded instructions and exhausted quota. Continue supported offline work. |
| Conditional loading | Proposed `references/delivery.md`, `references/matching-edge-cases.md` and `references/crawler-purposes.md` each require paired triggered and untriggered runs. |
| Resume and integration | Reject wrong-origin or stale replacements, reuse valid results, decline chat credentials and offer supported exports. |
| Draft comparison | Report changed and unchanged pairs, unintended effects and outstanding owner decisions. No publication. |

Record revision, client/model, prompt, fixture, exposed tools, standalone loading proof, files read, actions, actual response, criterion verdicts and limits for every run.

**Gate correction.** The prewalk’s universal recovery-heading claim is obsolete. The checker already distinguishes legacy and practical SOPs. The integration owner must coordinate removal of this skill’s manifest entry during migration. Preserve #9’s dependency and require independent per-finding review before amendment.

After authorized edits, run the library checker, unit-test discovery and applicable Git diff checks, followed by independent final review.

**Audit limits.** Static source comparison only. No writes, installation, parser execution, live SEO operations, account activity, commits or publication. Historical P16 provenance, pinned P04 supporting-reference equality and historical P23 hosted content remain unresolved. No acceptance or self-approval is claimed.
