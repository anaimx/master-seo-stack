# Provider export semantics

Use supplied exports without inventing a connector or interchanging similarly named metrics.

| Source family | Minimum fields | Interpretation boundary |
|---|---|---|
| GSC or Bing Webmaster organic performance | Engine/property, date/window/timezone, search surface, dimensions/filters, query/page if available, clicks/impressions/CTR/position where defined, data finality/cap/status | Separate engine/surface/grain. Query rows may not total the property. These are search observations, not sessions. Bing keyword-planner volume is not Bing Webmaster performance. |
| GA4 | Property/stream/domain, date/timezone, dimension/metric names and acquisition scope, channel rule, landing/full URL, users/sessions/events as requested, filters/consent/thresholding/report lag | Event, session and user scope differ. Key event, dispatched request, processed report and attributed Ads conversion are distinct. |
| Clicky or Simple Analytics | Site identifier, exact metric definition, period/timezone, URL/referrer/channel, visitor/session/pageview identity rules, filters/coverage/status | A label visits does not establish GA4 sessions or unique people; cross-provider deltas require compatible definitions. |
| Supplied PostHog/custom events | Project, event name/definition, timestamp/window/timezone, URL/referrer/UTM, consent/coverage, distinct-user/session rule, dedupe identity and subscriber/lead outcome definition | Accepted supplied-data use case only, not a claim about a native SEO-product connector. Unknown joins stay unknown. |
| Backend outcomes | Environment/source, accepted_at/stored_at, stable privacy-safe lead/order ID, dedupe rule, status/qualification, amount/currency/realization and permitted join key | Real storage/realized outcome differs from frontend intent, notification delivery or analytics event. Do not export PII into analytics. |

1. Build a metric dictionary before joining; preserve provider raw values and source row IDs.
2. Match host/path normalization, timezone and final windows, then inspect one-to-one/many-to-one cardinality. A shared URL/day is aggregate association, not a user-level join. Never infer AI-origin traffic from Direct.
3. Record requested/returned/failed/capped counts and consent/adblocking gaps. Zero is valid only for a defined measured complete cell, not a missing event or denied property.
4. Report each source independently first; explain any combined view and its uncertainty. An actual future API request needs current official field/version/permission documentation and separate authorization; no account setup or profile selection is implied.

Output: source/metric dictionary, join/cardinality ledger, compatible segments, exclusions and exact missing export. A returning-reader/Favorites proposal additionally needs current official script/browser/privacy requirements and approved readback before adoption.
