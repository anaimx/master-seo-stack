---
name: url-submission
description: Prepare or reconcile an explicitly approved search URL submission batch without treating receipts as indexing.
---

# URL submission

## Required inputs

Require `mode` (prepare/reconcile/execute), engine/service, verified owner/property and host/key scope, original URL list, intended action, explicit allowed operations and requested output. Execution additionally requires exact approved deduped batch, current documented endpoint/eligibility/limits, approved cost/capacity quote where applicable, approval identity/time and an existing authorized credential route. Never request secrets in output. Read access is not permission to submit, spend or publish verification keys.

## Procedure

1. **Check eligibility.** Confirm current platform documentation for the proposed submission type, supported content/action, property/host and key location. IndexNow, sitemap submission and engine-specific indexing APIs are different protocols; do not assume arbitrary pages qualify for restricted APIs. Record missing ownership/key publication as a separate write prerequisite. Validate current accessibility, intended canonical/indexability and ownership of each target using supplied evidence; unknowns remain conditional.
2. **Freeze the batch.** Preserve original URL exactly. Apply only approved normalization, documenting fragment handling, host/case/query decisions; do not merge distinct parameter resources. Build original-to-deduped map, exclusions and reasons. Calculate unique count, documented batch limits, present capacity and exact quote/currency. Return prepare-only artifacts if approval or capacity is absent.
3. **Record the before state.** Attach independent inspection/search evidence with method/time/cache state and limitations. A search miss is not proof unindexed. Baseline unknown remains unknown; do not make a purchase contingent on a fabricated negative check.
4. **Send once when authorized.** Use the approved batch, keep a local request fingerprint and sanitized request/response, task/receipt ID, service time and per-URL dispositions. Do not retry an uncertain POST blindly: timeout or broken connection after dispatch may mean accepted. Use existing task lookup/idempotency only when documented and available; otherwise flag unknown acceptance for owner reconciliation before any resend. No automatic alternative vendor, backlink blast or schedule.
5. **Reconcile service status.** Poll only the documented task within a declared count/time/cost bound. Keep receipt acceptance, processing state and per-URL rejection/error separate. Preserve denied, failed, pending and unknown rows. Maintain orthogonal fields `acceptance_state`, `processing_state`, `indexed_state` so accepted and pending do not double-count. Sum mutually exclusive acceptance rows to unique batch; likewise reconcile processing rows where reported. Stop at bound with unresolved task IDs, not a fictional completion.
6. **Check outcome independently.** Use a separately authorized later inspection, preserving engine/property/time/cache and same URL mapping. Service completed, accepted or submitted is never indexed. Before/after change is an association; indexing may occur without the service. Report an actual cost and outcome only if observed, otherwise quote/unknown.

## Output

Batch manifest with `original_row, original_url, normalized_url, deduped_id, eligibility, exclusion, owner_scope, approved_action`; receipt ledger with `fingerprint, approval, quote, request_time, task_id, acceptance_state, processing_state, error, poll_count`; outcome ledger with `indexed_state, method, checked_at, raw_reason, limitations`. Include totals, sanitized receipts and an exact unresolved/resend decision.

## Validation and missing data

Every original row maps to a unique target or exclusion. Every target remains present through rejection, timeout and pending states. If execution is not authorized, complete a useful validated proposal and approval checklist without network side effects. If task status is unavailable after uncertain dispatch, mark unknown acceptance and stop additional submission. No success claim from HTTP status alone; no indexing guarantee.
