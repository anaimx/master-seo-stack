---
name: structured-data
description: Detect, draft and validate fact-bound structured data and compare a supplied injector with delivered page markup.
---

# Structured data

## Required inputs

Require page URL/purpose, visible page evidence with capture date/mode, owned fact ledger with sources/validity dates, `mode` (audit/author/source-parity), target consumer/feature and allowed operations. Optional delivered HTML/DOM, JSON-LD files, Microdata/RDFa export, injector/template and validator report must retain version/provenance. Current official vocabulary and consumer feature requirements are prerequisites for an eligibility claim, not permission to fetch or publish.

## Prerequisite recovery

Check supplied evidence and the tools this client actually exposes first. Minimum input lets you start the limited deliverable named below. Other Required inputs still apply to conclusions or operations that depend on them. Do supported work within scope without waiting for unneeded upgrades or calling the broader request complete. Report the prerequisite state for the requested output: Ready, Partial, Missing input, Missing capability, Access denied, or Quota exhausted. These are not finding PASS/FAIL; missing measurements stay NOT CHECKED. For each gap, name what is missing, what it blocks and why, and the easiest next action. Give exact export or upload steps when known and exactly what to paste or upload to resume. When public setup or export instructions apply, include the relevant official link from this section or current official docs. For private facts, ask the owner for the specific shareable evidence instead. Never invent tools or data, request keys in chat, or default to buying API access. Use secure setup only if the client supports it; get approval before switching providers, spending, or retrying billable work.

- **Minimum input:** One actual block for syntax review, or visible, sourced page facts for a draft. Identify the intended feature before evaluating its eligibility.
- **Optional upgrades:** Delivered HTML and template source support publisher parity; current consumer rules and a dated validator report support feature checks.
- **Without a connector:** Paste markup and the visible facts, or upload a saved report from [Google's Rich Results Test](https://search.google.com/test/rich-results) if available. Do not submit private URLs or content to a public validator without permission.
- **Access or quota failure:** Ask for a dated block or report from the owner. Review the supplied syntax and facts, leaving delivered output or eligibility not checked rather than assuming a pass.
- **Resume with:** Page URL or identity, mode, intended feature, affected block and property, and the missing source fact, delivered capture or validator report with its date.

## Procedure

1. **Detect every block.** Extract JSON-LD script blocks with block ID/selector, plus Microdata/RDFa entities and parser provenance. Preserve all duplicate entities and publishers; do not keep only the first valid block. Parse JSON strictly, reporting syntax/type errors and empty/placeholder blocks. A supplied template is not delivered markup.
2. **Build the fact ledger.** Pair each proposed property with visible or authoritative owned evidence, retrieval date and applicable validity date. Never invent rating/review/count/price/availability/address/person credentials. Distinguish missing fact, conflicting sources and inapplicable field. For product offers compare visible price/currency/availability with markup and feed at aligned SKU/variant/market/time; parseable JSON does not resolve factual disagreement.
3. **Select types and identity.** Choose the most specific true entity/type and properties that fit the page's actual purpose. Use stable absolute @id and URL references consistently, resolve linked nodes, and distinguish page, organization, author, product and offer identities. sameAs must identify the same entity; about/mentions must refer to actual entities, not keyword stuffing or an invented entity graph. No property alone proves AI citation benefit.
4. **Author concrete output.** Create the actual requested JSON-LD block/file from supported facts, with no template placeholders. Omit unsupported optional fields with reasons; if a required fact is missing, return a blocked draft/field request instead of a falsely complete eligible block. Preserve existing correct publisher output rather than introducing a competing graph. Syntax escaping must prevent content from terminating the surrounding HTML script when embedded.
5. **Validate in layers.** Report separately: JSON parse, vocabulary type/property/range checks, identity/reference consistency, visible-fact agreement and current consumer-required/recommended fields/restrictions. Schema.org semantics do not guarantee a rich result; rich-result eligibility does not guarantee display. Offline validation cannot prove live delivery or factual truth. Record validator/version/date and unsupported feature checks; do not use stale eligibility date tables as current policy.
6. **Check source-to-live parity.** Fingerprint supplied injector/template against delivered blocks using exact type, @id, URLs, property values and distinctive fields. Matching IDs alone do not prove that injector is active. Identify stale offers, plugin conflicts, placeholders, duplicate publisher nodes and differences attributable to another emitter. After an authorized change, compare saved block and delivered DOM field by field; report absent evidence as unverified, not deployed.

## Output

Entity/block inventory, fact/property ledger, layered validation table, source-to-live diff and concrete draft if requested. Fields: `url, capture_mode, block, entity_id, type, property_path, value, fact_source, valid_at, syntax_state, vocabulary_state, factual_state, consumer_state, validator, issue, repair, draft_or_live`.

## Validation and missing data

Completion requires disposition for every block and claimed property, with required-field gaps and all publisher conflicts visible. Without delivered DOM, certify only supplied artifact checks. Without current consumer rules, mark eligibility not checked while retaining syntax/semantic/factual work. No copied vocabulary/example library, invented reviews or publication; supplied injector access grants no deployment authority.
