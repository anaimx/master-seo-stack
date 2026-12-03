# Commerce discovery

Use only for a supplied or explicitly scoped declared commerce profile, including a UCP declaration. Require exact discovery URL/profile bytes, publisher identity, capture time, declared protocol/version and allowed operations. Before judging validity, obtain the current official specification for that version; rollout/partner claims must be dated and independently checked.

1. Verify the response is the declared profile, not a catch-all HTML homepage or challenge. Preserve status, headers, bytes and publisher. A well-known path alone does not establish protocol support.
2. Parse against the declared version/schema and list actual capabilities, endpoints, authentication/interaction requirements and unresolved references. Validate endpoint schemes and publisher consistency without sending credentials or invoking actions.
3. Distinguish declaration validity, endpoint reachability and functioning commerce. Only separately approved safe read requests may establish reachability; a 200 response is not a successful quote, checkout, payment or refund. Never use a mutation as a discovery check.
4. Identify trust, authorization, privacy and consequential-action confirmation prerequisites as unknown unless evidenced. Do not promise safety, partner adoption, search benefit or agent interoperability from presence alone.
5. Export `profile_url, version, publisher, captured_at, parse_state, capabilities, endpoint, documented_operation, reachability_evidence, unknowns, proposal` with each check's provenance. Missing optional profile is an enhancement question, not automatically a search defect.

No checkout implementation, purchase, booking, payment, account setup or deployment. Agent usability audits may flag discovery; this procedure owns protocol-specific interpretation, not a fabricated live transaction test.
