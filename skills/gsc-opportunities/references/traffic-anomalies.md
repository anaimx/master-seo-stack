# Traffic anomaly review

Required inputs: raw query/page/country/device/time rows, data finality, comparable prior windows, event/channel definitions, known campaign/site changes and available logs. This is detection and measurement diagnosis only.

1. Locate the exact discontinuity and denominator: clicks, impressions, CTR, rank, sessions, events or leads. Match final-data windows and inspect partial dates/report lag before judging change. Unknown omitted rows are not zeros.
2. Segment market/device/query/page and brand/nonbrand; compare search surfaces and paid/organic separately. Preserve repeated patterns and raw evidence without identifying an attacker. CTR spikes, short dwell or odd user agents alone do not prove bots, fraud, manipulation or causality.
3. Test ordinary alternatives: demand/news/seasonality, SERP feature/layout change, rank/index/delivery change, tracking/tag/consent/filter change, legitimate campaign/referral and provider/parser drift. GSC has no session identity; analytics identity cannot be inferred across missing joins.
4. If logs are supplied, preserve timezone, status, path, source and verified bot evidence; protect PII. Repetition may justify investigation, not attribution. A before/after association with an update or suspected event is not causal evidence.
5. Return observed anomaly, competing explanations, evidence for/against each, exact missing export and defensive owner action. Do not generate clicks, simulate dwell, retaliate, buy traffic or operate evasion infrastructure. Request separate authority for any live diagnostic change.

Completion: every conclusion names the evidence layer and denominator, and uncertainty remains visible. Missing logs permits an analytics anomaly report, not a verified abuse finding.
