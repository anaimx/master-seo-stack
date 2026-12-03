---
name: citation-source-analysis
description: Trace AI answer citations to exact supported claims, publisher lineage and current source integrity.
---

# Citation-source analysis

## Required inputs

Require raw answer/run context, literal question, citation markers/URLs and exposed source lists, capture times, supplied cited-page evidence and allowed operations. Optional owned facts, historical versions and current official/independent evidence. Distinguish source unavailable from observed empty citation list. A URL in an answer is not permission to fetch, publish or contact its owner.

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
