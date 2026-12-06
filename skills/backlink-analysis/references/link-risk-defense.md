# Link-risk defense and conservative disavow preparation

Use this reference only when investigating suspected negative SEO, unnatural-link risk, coordinated link-network footprints, a Google Search Console manual-action notice, or preparing an unsubmitted disavow candidate.

**A traffic drop, a link spike, or a third-party "toxicity score" alone is never a penalty diagnosis or a reason to disavow.**

## 1. Run the diagnosis ladder before blaming links

1. **Rule out technical, indexing, and measurement causes first:** Check DNS/hosting/dangling CNAME issues, `robots.txt` or `noindex` regressions, site migrations/redirect errors, canonical mismatches, analytics/tracking breaks, and core-update or seasonality timing before attributing traffic loss to backlinks.
2. **Separate confirmed notices from hypotheses:** Preserve the exact text and date of any actual Google Search Console Manual Action or Security Issue notice separately from suspected algorithmic correlation. A `site:` query returning zero results is **not** standalone proof of deindexation or a penalty.

## 2. Corroborate network footprints and rule out false positives

1. **Group evidence across independent signals:** Record dated observations across DNS/IP history, registration history, analytics/ad/template markers, content or domain pivots, and link chronology.
2. **Test benign alternatives before alleging common control:** Shared hosting, shared CDNs/WAFs, standard agency templates, and legitimate content syndication create coincidental overlap.
   - **Separate platform-injected IDs from operator IDs:** On hosted platforms (such as Blogspot/Blogger), host-injected publisher IDs like `ca-host-pub-*` belong to the platform host, **not** to a shared site owner — never confuse `ca-host-pub-*` with a personal operator `ca-pub-*` ID.
   - Constrain tag/ID pattern matching strictly so incidental strings do not false-match, and sanity-check suspicious markers against an unrelated control set of normal sites before calling them a unique footprint.
   - **Redacted WHOIS means `unknown`**, never concealed malice. Stop attribution at the corporate or vendor entity level — never perform personal doxxing.

## 3. Review links cautiously and apply official Google Disavow rules

1. **Review exact links and context:** Separate disclosed paid/sponsored/UGC links and harmless scraper directories from deceptive editorial link schemes. Record removal attempts or outreach correspondence **only when legitimately authorized and actually performed** — never fabricate removal logs or complaints.
2. **Apply a high bar for disavow candidates:** Per Google's official [Disavow links to your site](https://support.google.com/webmasters/answer/2648487?hl=en) guidance, disavow is an advanced feature intended **only** when a considerable number of spammy, artificial, or low-quality links have caused — or are likely to cause — a manual action (and removal was attempted where feasible).
   - **Never auto-disavow** based on low DR, link spikes, or arbitrary vendor toxicity thresholds (such as a "toxic ratio > 10%" rule). Require documented unnatural-link or manual-action evidence plus explicit owner policy approval.
3. **Follow every verified Google Disavow Tool constraint (`answer/2648487`):**
   - **URL-prefix properties only:** Google's Disavow Tool **does NOT support Domain properties (`sc-domain:...`)**.
   - **Protocol and child-property scope:** Separate `http://` and `https://` URL-prefix properties each require their own disavow list. A list uploaded to `example.com` also applies to child properties (such as `m.example.com`).
   - **Valid entry syntax:** Exact full source URLs (max **2,048 characters per URL**) or `domain:` entries for a domain or subdomain (`domain:example.org` or `domain:sub.example.com`). **Subpaths cannot be disavowed** (`example.com/bad-folder/` is invalid syntax). Justify any domain-level entry because it excludes every URL on that domain.
   - **File format limits:** Plain `.txt` file encoded in **UTF-8 or 7-bit ASCII**, comment lines starting with `#`, deduplicated, zero secrets, max **100,000 lines** (including blank lines and comments) and **2 MB**.
   - **Replacement, error, and timing rules:**
     - **Uploading a new file replaces the existing disavow list** for that property — always inspect and retain the owner's prior disavow file before drafting an update so valid past exclusions are not wiped out.
     - **Syntax errors fail upload immediately without replacing the prior list.**
     - Accepted uploads take **weeks** to take effect as Google recrawls the web.
     - **Disavowed links continue to appear in the Search Console Links report** — do not expect the Links report to drop disavowed domains as confirmation.
4. **Keep drafts strictly unsubmitted:** Label every candidate file **`DRAFT — UNSUBMITTED — OWNER APPROVAL REQUIRED`**. Uploading a disavow file and submitting a reconsideration request (with original issue, documented actions, receipts, and unresolved links) are separate owner-approved actions, and neither guarantees traffic recovery.

### Compact unsubmitted disavow candidate preview (`DUMMY DATA — NOT SUBMITTED`)

```text
# DRAFT — UNSUBMITTED — OWNER APPROVAL REQUIRED
# Target URL-prefix property: https://repair.example/ (upload separate list for http:// if verified)
# Prior disavow file reviewed and merged: NONE_SUPPLIED (confirm before upload to avoid overwriting)
# Exact-URL exclusion (single deceptive advertorial page on otherwise normal site)
https://mixed-blog.example/paid-widget-post-2026
# Domain-level exclusion (documented spam link-farm network; subdomain syntax also supported)
domain:spam-network.example
domain:links.spam-host.example
```

## 4. Hard exclusions

Never build PBNs or link farms, conceal network footprints, exploit expired-domain link equity, fabricate reviews/clicks/complaints, or run offensive negative SEO attacks.
