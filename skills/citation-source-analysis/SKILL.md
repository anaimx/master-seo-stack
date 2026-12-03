---
name: citation-source-analysis
description: Trace AI answer citations to exact supported claims, publisher lineage and current source integrity.
---

# Citation-source analysis

## Required inputs

Require raw answer/run context, literal question, citation markers/URLs and exposed source lists, capture times, supplied cited-page evidence and allowed operations. Optional owned facts, historical versions and current official/independent evidence. Distinguish source unavailable from observed empty citation list. A URL in an answer is not permission to fetch, publish or contact its owner.

## Prerequisite recovery

Check supplied evidence and the tools this client actually exposes first. Minimum input lets you start the limited deliverable named below. Other Required inputs still apply to conclusions or operations that depend on them. Do supported work within scope without waiting for unneeded upgrades or calling the broader request complete. Report the prerequisite state for the requested output: Ready, Partial, Missing input, Missing capability, Access denied, or Quota exhausted. These are not finding PASS/FAIL; missing measurements stay NOT CHECKED. For each gap, name what is missing, what it blocks and why, and the easiest next action. Give exact export or upload steps when known and exactly what to paste or upload to resume. When public setup or export instructions apply, include the relevant official link from this section or current official docs. For private facts, ask the owner for the specific shareable evidence instead. Never invent tools or data, request keys in chat, or default to buying API access. Use secure setup only if the client supports it; get approval before switching providers, spending, or retrying billable work.

- **Minimum input:** One literal question and raw answer with its citation markers or visible links. Map occurrences from that alone; source support needs the cited text.
- **Optional upgrades:** Dated cited-page excerpts support claim checks; primary documents and dated versions support lineage and currency, respectively.
- **Without a connector:** Paste the answer and source passages or upload captures. A dated public [Wayback Machine](https://web.archive.org/) copy can support a historical claim, not present-day currency.
- **Access or quota failure:** Ask for a shareable excerpt from the cited version. Leave source support unavailable if the page stays denied or collection stops; a URL or snippet does not settle it.
- **Resume with:** The run date, claim and marker, displayed citation URL, and the missing source excerpt with publisher, capture date and section. If no source list was exposed, say so.

## Procedure

1. **Register every occurrence.** Bind answer claim/span to citation marker, displayed URL, resolved URL if evidenced, source-list rank and run ID. Keep mention/recommendation/retrieved-source/citation roles separate; retrieved does not mean cited. Preserve duplicates and unresolved wrappers/truncated paths rather than invent a canonical URL.
2. **Verify source identity.** Record actual title, publisher/owner evidence, publication/update/retrieval/capture dates and content type. Separate archive replay and current page; a catch-all/challenge is not the cited article. Publication date cannot be inferred from retrieval time. Missing source body yields unverified support, not a negative claim judgment.
3. **Test claim support.** Extract the smallest relevant passage and assess supports/partly supports/contradicts/not addressed/unavailable for the exact answer claim, including units, timeframe, jurisdiction and conditions. Check whether numerical claims have traceable data/denominator. A cited URL does not automatically support the sentence; topical relevance is weaker than entailment. Do not invent a primary citation when secondary text names no verifiable origin.
4. **Build source lineage.** Follow supplied attribution to primary study/record/owned statement when justified, recording each hop and uncertainty. Group syndications, copied passages and shared-origin articles into a source family; two domains repeating one origin are not independent corroboration. Output similarity alone cannot prove model training or hidden retrieval state.
5. **Review currency and integrity.** Compare dated claims with current official and relevant independent evidence, distinguishing vendor rollout from actual publisher adoption and old versus corrected statements. Use [source integrity](references/source-integrity.md) for misleading authoritative-host content, fabricated consensus and reputation incidents. No evidence is a valid result; do not force a verdict.
6. **Prioritize factual repair.** Recommend exact owned clarification, source substitution or draft correction only where supported. Separate source error, answer misquotation, outdated fact and unresolved evidence. Do not plant false claims, fabricate citations or manipulate authority. Report correspondence as UNSENT and publication as proposed until actual evidence exists.

## Output

`run_id, answer_span, role, marker, displayed_url, resolved_url, source_rank, publisher, dates, source_excerpt, support_state, relevance, primary_or_secondary, lineage_hops, source_family, currency, integrity_flag, missing_evidence, proposed_action` plus family-level corroboration count and all unavailable sources.

## Validation and missing data

Reconcile every cited/retrieved occurrence and claimed support judgment to its artifact. Cite exact capture/version and distinguish official from independent evidence. Without original source content deliver a provenance/gap register, not a support certification. No hidden-state/training attribution, automatic outreach, takedown, seeding or publication.
