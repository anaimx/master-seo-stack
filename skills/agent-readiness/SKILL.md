---
name: agent-readiness
description: Audit agent-visible access, measured accessibility, Markdown discovery and optional browser tools without implying AI citation readiness.
---

# Agent readiness

## Required inputs

Require target URLs and primary user tasks, owner access/purpose policy, supplied HTTP/raw/rendered/AX evidence with time and browser/version/viewport, optional Lighthouse report and discovery/tool artifacts, and allowed operations. Before platform-specific claims obtain current documented agent token/purpose, standards status and report schema. Analysis is read-only unless separately scoped; no tool invocation may create a consequential state change merely to test discovery.

## Procedure

1. **Interpret Lighthouse only when present.** Record report source/version/date/browser/strategy and actual Agentic Browsing category. Preserve per-audit pass/fail/informative/not-applicable status. Report the exact passed X over counted N using that version's scored applicable audits; exclude informative and N/A. Do not assume a constant denominator or turn missing category/unsupported browser into zero/fail. Keep a supplied category score separate from the X/N audit fraction; this is not a ranking or citation score.
2. **Measure agent usability.** For actual AX/browser evidence inspect primary content, names/roles of links/buttons/inputs, label associations, keyboard focus/order, visibility and disabled/loading/error states. Verify forms have understandable requirements and stable success/error confirmation; avoid submitting real orders/forms without explicit permission. Static semantic markup can suggest defects but is not measured AX, Agent-UX or CLS. Record inaccessible interactions and browser capability limits rather than simulating success.
3. **Separate access and purpose.** Compare actual HTTP/browser content and robots policy with declared training/search/user-triggered agent purposes. Retain bot token, request context, status/redirect/header/body evidence. User-agent matrix requests require approved scope and show only treatment of those unverified requests. Actual agent-block claims need verified-bot logs/identity evidence; a direct 403/challenge is not sufficient. Robots is not authentication; llms.txt/Content-Signal/RSL express proposals or preferences, not guaranteed rights enforcement or Google Search eligibility.
4. **Validate Markdown delivery.** Inspect supplied `Accept: text/markdown` response beside normal HTML for same URL, meaningful content parity, status and Content-Type. If representation varies by Accept, check appropriate `Vary: Accept` and cache behavior evidence; absent Vary means negotiation is not fully validated, not proof of correct caching. Record asset/link resolution and missing content. Test only scoped supplied unknown-URL evidence for a real 404; a catch-all homepage 200 is not a valid Markdown/discovery file.
5. **Inspect optional discovery.** For llms.txt examine actual text/Markdown, site identity, heading/summary and grouped descriptive links; resolve links to intended content and mark stale/unavailable. It is an optional community convention, not a Google requirement. For ai-catalog.json and well-known resources require declared schema/version/current consumer documentation, parse actual bytes and validate real fields/URLs rather than inventing a universal standard. Catch-all HTML 200 fails file identity. Missing optional proposals are enhancement questions, not automatic SEO defects. Commerce profile discovery is a flag only, not checkout validation.
6. **Inspect optional browser tools.** Separate static registerTool call sites from actual runtime tool list; third-party scripts can add tools, and static count is not tool count. Record tool name, description, input schema, handler evidence, documented effects and availability under current browser/standard version. Check bounded validation, meaningful error/success confirmation and user confirmation for consequential actions from existing/safe evidence; do not invoke purchases, messages or mutations as a smoke test. An advertised tool is not a verified handler. Unsupported runtime remains not_checked.
7. **Prioritize and draft.** Fix blocked primary content, unusable names/forms/focus and missing confirmation before optional catalogs/Markdown/tools. Provide concrete evidence-linked proposals using actual site facts; never invent endpoints, tool implementations or adoption/token/traffic gains. Complete when every requested task/surface has a measured, static-only, unavailable or not-applicable disposition.

## Output

`url, task, surface, captured_at, tool_browser_version, evidence_mode, status, accessibility_name_role, confirmation_state, access_identity_basis, purpose_policy, lighthouse_X_N, discovery_format_schema, markdown_headers_parity, runtime_tool_list, handler_confirmation, issue, proposal, missing_evidence`. Include category denominator calculation and missing optional-versus-required distinction.

## Validation and missing data

Reconcile Lighthouse audit states and actual runtime list, preserve failed/denied/unsupported captures, and trace every finding to the measured surface. With static HTML only, deliver semantic/discovery review plus explicit AX/runtime gaps. Without current specification, describe observed bytes and declarations without standards certification. Accessibility, retrieval, citation and working commerce are independent claims. No deployment, rights-enforcement guarantee, purchase or publication.
