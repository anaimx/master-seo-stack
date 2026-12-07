# Historical graph and capture evidence (Common Crawl)

Use this reference only when discovering or verifying historical backlink candidates using public Common Crawl datasets — grounded strictly in Common Crawl's public Web Graph documentation, Index Table documentation, and [Common Crawl overview](https://commoncrawl.org/overview).

Historical Common Crawl snapshots are **sampled historical coverage**, never an exhaustive or live backlink inventory, and **Common Crawl evidence alone never supports a numeric backlink health score**.

## 1. Decode labels, level, and graph direction accurately

1. **Record release metadata:** Always record the exact Web Graph or crawl release identifier (for example, a named release such as `CC-MAIN-2026-47`), graph level (`host` vs `domain`), direction, and any query or export cap.
2. **Decode reverse-domain labels explicitly:** Common Crawl graphs store reversed host/domain labels (for example, `org.example` decodes to `example.org`). Always retain the raw reversed label alongside the decoded name.
3. **Preserve host vs domain level:** At host level, keep subdomain identity intact (`blog.example.org` ≠ `example.org`); do not silently collapse host-level rows into registrable domains.
4. **Distinguish `.graph` vs `-t.graph` storage semantics:**
   - The direct Web Graph (`.graph`) stores **successor** (outgoing link) adjacency lists.
   - The **transpose** graph (`-t.graph`) reverses edges so its adjacency lists store **predecessor** (incoming link) neighbors — reading `successors` on `-t.graph` yields the incoming predecessors pointing to your target node.
   - Always verify and state which graph file (direct vs transpose) produced your rows; never substitute an outgoing neighbor for a missing incoming link candidate.

## 2. Keep Common Crawl evidence layers strictly separate

Each Common Crawl layer proves different things. Never claim a lower-detail layer establishes page-level HTML anchors or `rel` attributes:

| Layer | What it actually contains | What it can prove | What it CANNOT prove |
|---|---|---|---|
| **Web Graph** (`.graph` / `-t.graph`, vertices, rankings) | Host/domain edges plus graph PageRank and harmonic centrality for that release | Historical incoming source-domain/host **candidates** and sampled graph centrality | Page URLs, anchor text, `rel` attributes, live status, Ahrefs DR, or absence of links (a missing node/edge is noncoverage, not zero links) |
| **Index Table** (Parquet / CDX) | Capture metadata and byte-range locators: exact columns `url`, `warc_filename`, `warc_record_offset`, `warc_record_length`, partitioned by `crawl` and `subset` (such as `subset='warc'`) | Where a historical capture is stored (filtered by crawl, domain/URL, HTTP status, and MIME type) | Page content, outgoing links, anchor text, or `rel` attributes (the index is a **locator**, not content proof) |
| **WAT** | Derived metadata JSON (headers and extracted outlink summaries) | Candidate outgoing URLs and derived metadata recorded in that crawl | Complete HTML context or unrecorded attributes — **an absent or `null` `rel` field in WAT means `not observed` (`NOT CHECKED`), never `followed`** |
| **WARC** | Archived original HTTP response headers and raw HTML body | Historical `<a href>`, anchor text, `rel`, and page-level `nofollow` (`meta robots` / `X-Robots-Tag`) **as of that capture date** | Current live link survival (requires separate dated live verification) |
| **WET** | Extracted plain text only | Historical visible body text mentions | HTML `<a href>` tags, destination URLs, or `rel` attributes |

## 3. Locate, retrieve, and validate archived records safely

1. **Gate paid queries and bulk downloads:** Querying Parquet index partitions via paid engines (such as Athena) or downloading bulk corpus files requires explicit user approval and declared cost bounds before execution.
2. **Validate WARC integrity before parsing:** When working with authorized original WARC records, confirm exact `warc_filename`, byte range (`warc_record_offset`, `warc_record_length`), compression framing, and record URL/timestamp identity before extracting headers and HTML links. Reject captured bot-challenge or login-wall shells as page content.
3. **Keep historical observations separate from live verification:** Date every extracted occurrence to its crawl capture timestamp and label its exact layer (`Web Graph`, `Index`, `WAT`, `WARC`, `WET`). If WARC was not retrieved, leave original HTML link attributes unresolved (`NOT CHECKED`). Keep later live HTML checks in a separate timestamped verification column.
4. **Respect separate rights layers:** Code licenses, Common Crawl dataset terms, and third-party archived webpage rights are separate — historical capture availability never grants permission to republish third-party page content.
