---
name: link-reclamation
description: Verify placed, broken or lost links and unlinked mentions, then prepare accurate correction requests.
---

# Link reclamation

## Required inputs

Require `mode` (placement/broken/lost/mention), brand/entity aliases, exact source and current/old target candidates, provider/history/capture evidence with dates, agreed placement terms when applicable, declined-source register and allowed operations. Optional owned replacement-page inventory, archive captures and supplied live HTML. Read evidence does not authorize outreach, redirects, removal or disavow.

## Procedure

1. **Reconcile candidates.** Preserve provider detection dates, exact source/target, old observations and current checks separately. A provider lost/not_found state is a candidate, not proof the link disappeared; distinguish source missing, source unavailable, provider noncoverage and link absent from a captured page. Apply prior page/domain declines before requesting correction.
2. **Verify the current occurrence.** Use supplied or authorized page evidence to record final status/URL, exact href/target, anchor/rel, visible location/context and capture time. A blocked fetch is inconclusive; a dated archive proves only historical placement. For mentions disambiguate the actual entity and inspect whether it already links, including image/button occurrences; index absence cannot establish an unlinked page.
3. **Diagnose the break or loss.** Trace source and target redirects/errors, changed slug, removed paragraph, new rel, wrong target or replaced content. Keep target redirect history and rel observations by date. Placement acceptance compares observed fields to documented terms, with purchased links disclosed/qualified rather than disguised. Provider index presence is not current placement proof or index inclusion proof.
4. **Choose the correct remedy.** Select an existing genuinely equivalent replacement by purpose/content; record unresolved or no-equivalent cases. Redirect proposals require ownership and separate approval; do not route all old URLs to homepage or unrelated assets. If an intentional editorial removal or refusal is established, respect it rather than invent entitlement. Rel changes are not automatically breach without actual terms.
5. **Draft factual correction.** Mark `UNSENT`, identify source page, actual issue and precise supported replacement. Explain a reader benefit and include evidence only as needed. Do not fabricate prior relationships, legal obligations, harm, payment or a live fix. Preserve no-contact and declined outcomes.
6. **Monitor only within approved scope.** Define proposed recheck date, field-level acceptance and stopping rule. Actual scheduled jobs, notifications and sending are separate actions. Later compare same occurrence/status/href/rel/context with dated evidence and record restored/still-lost/changed/unavailable, not automatic success from one 200 response.

## Output

`candidate_id, mode, source_original, source_final, old_target, proposed_target, provider_state, historical_evidence, current_artifact_time, mention_identity, href_anchor_rel_context, observed_issue, terms_comparison, remedy, decision, declined_scope, draft_unsent, next_check, approval_state` plus accepted/rejected/unresolved totals.

## Validation and missing data

Reconcile every candidate; keep failed and denied checks visible. Certify only fields actually observed. Without current body evidence, deliver historical diagnosis and exact verification request; do not call a page unlinked or a placement live. Without an equivalent owned destination, leave replacement unresolved. No automatic outreach, redirect, purchase, disavow or removal request.
