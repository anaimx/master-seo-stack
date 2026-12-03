# Historical graph and capture evidence

Require graph release, host/domain level, target node label, supplied graph/index rows, capture dates and allowed retrieval/budget. Historical sampled coverage is never an exhaustive current backlink inventory.

1. Decode reverse-domain labels explicitly: `org.example` represents `example.org`; retain the original label. At host level keep subdomain identity; do not silently aggregate it to registrable domain. In a directed graph, predecessors are incoming neighbors and successors outgoing neighbors. If working with the transpose, reverse interpretation explicitly. Record release, graph level, direction and query cap.
2. Use incoming neighbors only as source candidates. Graph edges have no page URL, anchor, rel or current HTTP proof. PageRank/harmonic centrality describe that sampled graph, not Ahrefs DR or live authority. A missing node/edge is noncoverage in that release, not proof no links exist.
3. For page evidence, use bounded capture-index rows filtered by crawl/time/domain-or-URL/status/MIME and declared partitions. Preserve URL, timestamp, status, MIME and WARC filename/offset/length. The index is a locator, not content evidence. Do not start a paid query or corpus download without permission and cost bounds.
4. Identify the layer: WARC holds archived response/body, WAT derived metadata/outlinks, WET extracted text. WAT may suggest a destination but not all original attributes; WET cannot establish HTML anchors/rel. For authorized original-record retrieval verify exact locator/range, compression and record identity before parsing response headers/body. Reject challenge/login shells as page content.
5. Record extracted source/target/anchor/rel only from a layer that actually contains it, dated as historical. Keep later live verification separate; absence of WARC means unresolved original link attributes. Respect dataset/service and third-party page rights separately from code licenses.

Export graph candidates, capture locators, evidence layer, original response/artifact, extracted occurrence and current verification state. Never replace a missing incoming page source with an outgoing neighbor or inferred anchor.
