---
name: domain-recon
description: Build an authorized domain, registration and operator-history dossier using passive and supplied public evidence.
---

# Domain reconnaissance

## Required inputs

Require exact domain/suffix and ownership/authorization basis, permitted passive sources and any separately permitted live hosts, purpose, date range and allowed operations. Supply available RDAP/WHOIS/DNS/TLS/CT/archive/search exports with capture times. Define sensitive-data handling and report audience. Permission for one domain never extends to its network, neighboring tenants or discovered third-party assets.

## Prerequisite recovery

Check supplied evidence and the tools this client actually exposes first. Minimum input lets you start the limited deliverable named below. Other Required inputs still apply to conclusions or operations that depend on them. Do supported work within scope without waiting for unneeded upgrades or calling the broader request complete. Report the prerequisite state for the requested output: Ready, Partial, Missing input, Missing capability, Access denied, or Quota exhausted. These are not finding PASS/FAIL; missing measurements stay NOT CHECKED. For each gap, name what is missing, what it blocks and why, and the easiest next action. Give exact export or upload steps when known and exactly what to paste or upload to resume. When public setup or export instructions apply, include the relevant official link from this section or current official docs. For private facts, ask the owner for the specific shareable evidence instead. Never invent tools or data, request keys in chat, or default to buying API access. Use secure setup only if the client supports it; get approval before switching providers, spending, or retrying billable work.

- **Minimum input:** Exact domain, question, permitted passive scope and one dated record for a factual finding. Without records, return a scoped evidence request, not a registration or ownership verdict.
- **Optional upgrades:** Dated DNS or certificate exports support a passive inventory; historical captures support chronology. Current host response checks require separate authorization.
- **Without a connector:** Paste a redacted registration result from [ICANN Lookup](https://lookup.icann.org/en/lookup) for a supported suffix, or from the relevant registry, or upload existing scoped records.
- **Access or quota failure:** Stop collection and keep the unanswered checks visible. If registration fields are redacted, leave them unknown; do not get around access limits or expand to neighboring assets.
- **Resume with:** Exact domain and permitted scope, record type, source, date and redacted value. For any live check, supply the exact authorized hosts and operation separately.

## Procedure

1. **Freeze scope.** Record root/hosts, permitted lookup classes, live validation limits and ownership evidence. For an owned-asset audit verify authorization before host enumeration or DNS/security work. For a third-party public due-diligence dossier use only lawful explicitly scoped passive/supplied records; that evidence grants no control or probing rights. Never expand to origin unmasking, takeover or ancestor scans.
2. **Resolve registration precisely.** Use registry/RDAP/WHOIS evidence for the exact suffix, registrar, status, registration/expiry and update dates. Separate available/unregistered, registered, expired, redemption/hold and unknown as actually reported. Availability is a dated observation, not purchase assurance. Redacted registrant is unknown, not absent or secretly identified. Do not expose unnecessary personal data.
3. **Inventory passive hosts and infrastructure.** Merge DNS records, nameservers, CT names, passive host lists and TLS observations with source/time. Deduplicate names without treating expired certificates as active deployments. Classify candidates, DNS-resolving hosts, responding hosts, parked/catch-all and third-party endpoints separately. Wildcard DNS can make arbitrary names resolve; live validation needs approval and does not prove service ownership. Public stack markers are tentative, not exact version or vulnerability proof.
4. **Establish deployment history.** Compare current DNS/response evidence with archived captures and historical registration. Distinguish registered, resolving, responding, archived and historically live; registration alone does not establish launch. A capture miss cannot prove never-live. Date topic pivots and ownership-change claims with exact records; distinguish archive timestamp from publication/update date.
5. **Assess operator/acquisition risk.** Assemble registration/content pivots, analytics/template markers, DNS/IP and link-network chronology. Label observed/inferred/unknown and plausible alternatives such as shared CDN, agency template or syndicated content. Shared infrastructure and redacted WHOIS do not prove common control. Fixed flag counts, blacklist shortcuts and provider DR cannot establish a verdict. Legitimate brand/acquisition due diligence is allowed; concealed expired-domain equity manipulation is not a proposed action.
6. **Handle public exposure observations.** Retain exact public site/path/filetype query, engine/market/depth/time and returned URL when supplied. Search is incomplete discovery, not an index census. If sensitive material appears, minimize/redact evidence and escalate to the owner; do not retrieve leaked credentials/private content, test credentials or bypass access. Complete with a source-backed dossier and unresolved ownership/launch questions.

## Output

`domain_or_host, source, observed_at, record_type, value_redacted, registration_state, dns_state, response_state, archive_state, operator_claim, evidence_class, alternative, confidence_basis, scope_status, next_authorized_check` plus chronology and candidate inventory. Keep denied/unavailable sources and current versus historical records.

## Validation and missing data

Reconcile passive candidates and confirmed states without inventing validation. Unknown WHOIS or failed lookup is not zero/no ownership. No domain purchase/renewal, DNS changes, network scans or vulnerability exploitation. Without live permission, return passive dossier and explicitly unverified host/service states.
