# Getting unstuck without bundled connectors

Skills supply instructions. Your AI client supplies the model and any tools it actually exposes. You supply business facts, evidence and permission. There is no mandatory paid API, shared account, credential bundle or automatic connector installation.

## Start with the task, not the setup

Tell the agent what you want to achieve, the website or topic, the intended audience/market and what it may do. You do not need to understand an export schema first. The agent should read the selected skill, inspect the materials already supplied and explain the smallest missing prerequisite in ordinary English.

Example request:

> Use page-seo-audit for my website. Start with the evidence and tools available here. If you cannot complete a check, explain what is missing, what you can still review, and the simplest way for me to continue. Ask before spending money or changing anything.

A URL is a target, not proof the client can retrieve HTML, render a page, access analytics or publish a fix. Opening this GitHub repository does not install its skills or establish those capabilities. Use your client's supported file/skill loading mechanism; if unavailable, supply the relevant SKILL.md and any references it requests as files or text. Do not promise persistent installation from a pasted link.

## What the agent should do

1. Read the selected skill's intake and conditional recovery guidance before acting (migrated practical SOPs place missing-input and recovery branches beside the relevant steps; unchanged legacy skills use a **Prerequisite recovery** section). Match inputs to the requested output, rather than blocking a simple review on optional advanced measurements.
2. Inventory existing uploads, pasted text, prior valid captures and actually exposed tools. Verify scope and permissions without probing accounts, credentials or paid services just to discover whether they work.
3. Choose the simplest sufficient route: supplied material first; an existing authorized client capability next; a new account/API only when necessary and explicitly chosen. Do not collect again when an existing valid export answers the question.
4. Complete supported work and label its limits. Keep unavailable checks separate from observed failures or measured zero. If a smaller deliverable changes the user's requested scope, offer it as partial work, not completion of the original request.
5. For each missing prerequisite, state the affected output, exact next action and exact return material. Ask only the question that unblocks the next step, not a long technical intake form.
6. On return, validate target, dates, fields, coverage and provenance, reuse valid work and resume the blocked step. An upload or connector setup is not proof the requested data is now available.

## Recovery states

Use a task-level state and individual prerequisite states when several conditions coexist. These are acquisition states, not replacements for the skills' PASS/FAIL/NOT CHECKED result labels.

| State | Meaning | Next action |
|---|---|---|
| `ready` | Evidence and authorized capabilities suffice for the requested stage | Execute the scoped procedure without unnecessary setup |
| `missing_input` | A necessary fact, file, capture or date range is absent | Ask for the exact material and explain how to obtain it |
| `missing_capability` | This client cannot perform the required fetch, render, query or write | Offer paste/upload/export or documented supported client setup |
| `access_denied` | An attempted authorized operation was denied | Preserve the error, identify target/account without secrets and request appropriate owner access or an export |
| `quota_exhausted` | Credits, billing quota or a documented rate limit prevented completion | Preserve the provider message; offer existing evidence, an approved later retry or owner-managed quota resolution |
| `partial` | Some requested outputs have evidence; others do not | Deliver the supported findings and separate recovery instructions for remaining outputs |

Do not label every network failure access denied, infer a permission from a credential name or treat an empty response as exhausted quota. Record unknown errors as unresolved, with the original safe error details. A successful HTTP request alone does not establish a successful provider task.

## User-facing response contract

Include these fields in plain language, not necessarily JSON:

- **Status:** task state and the affected step or output.
- **What I can do now:** supported work already completed, or the useful work possible without the missing item.
- **What is missing and why:** specific evidence/capability and which conclusion depends on it. Separate required items from optional upgrades.
- **Recommended next action:** one simplest sufficient route with short steps and a relevant official link when applicable.
- **Alternative:** an existing export, pasted content or supported connection if it materially reduces friction. Do not force a provider choice.
- **Return with:** exact file/text/fields, target identity, date range and safe error details needed to resume. Never request an API key, password or token in chat or an upload.

Example:

> **Status: missing_input.** I cannot identify low-CTR opportunities from a domain alone because I do not have its Search Console performance data. I can explain the method now, but cannot report measured opportunities yet.
>
> **Next action:** open [Google Search Console](https://search.google.com/search-console), select your verified website and open its search performance report. Choose the dates and filters you want analyzed, then use its export action. See Google's [direct report export instructions](https://support.google.com/webmasters/answer/12919797). If the interface has changed, follow the current official instructions rather than a guessed menu.
>
> **Return with:** the Queries and Pages exports, the selected property, dates and active filters. Separate exports do not establish query-to-page pairs; that analysis needs a matching combined export. Remove private fields you do not want analyzed. If you already have a supported read-only connection in this client, it can supply the same evidence instead. No API key is required for the export route.

## Common evidence routes

These are optional routes, not bundled integrations or endorsements. The selected skill defines the exact input needed. Check current official documentation before giving detailed setup steps, client-specific claims, prices or permission advice.

| Need | Simplest route | Official starting point |
|---|---|---|
| A page's text or static signals | Paste text for content-only review; upload HTML for markup review | [Chrome desktop save-page help](https://support.google.com/chrome/answer/7343019?hl=en&co=GENIE.Platform%3DDesktop) |
| Search clicks and impressions | Export the relevant Search Console report | [Search Console direct export help](https://support.google.com/webmasters/answer/12919797) |
| Website analytics | Export the relevant GA4 report with dates and filters | [GA4 export help](https://support.google.com/analytics/answer/9317657) |
| Keyword estimates | Upload an existing provider export; distinguish estimates from observed clicks | [Google Keyword Planner](https://ads.google.com/home/tools/keyword-planner/) |
| Backlink observations | Upload a link export; it is not a complete census | [Search Console Links report](https://support.google.com/webmasters/answer/9049606) |
| Lab page performance | Share a real report and its tested URL/time/device | [PageSpeed Insights](https://pagespeed.web.dev/) |
| AI visibility | Supply literal prompts, original answers, dates, surface/model when known and visible citations | [ChatGPT conversation export help](https://help.openai.com/en/articles/7260999-how-do-i-export-my-chatgpt-history-and-data) |
| A provider API, only if actually needed | Use that provider's official documentation and your client's supported secure connection settings | [DataForSEO API documentation](https://docs.dataforseo.com/v3/) and [SerpApi documentation](https://serpapi.com/search-api) are examples, not required subscriptions |
| WordPress changes | Supply an export/draft for offline review or use an explicitly authorized existing CMS connection | [WordPress export help](https://wordpress.org/documentation/article/tools-export-screen/) |


Search Console's report export can truncate rows; retain its coverage limits and active filters. Google also documents that displayed unavailable values can become zeros in the downloaded file: ambiguous exported zeros need source context rather than automatic interpretation as measured zero. A browser-saved page is a saved capture, not necessarily the original server response; label its evidence mode accurately.
Text uploads cannot prove HTML metadata or browser behavior. Screenshots cannot establish raw headers. Consumer AI answers and provider API answers describe different surfaces. Manual uploads preserve their capture scope and do not become independent repeated samples.

## Safe connection guidance

- Reuse the user's existing provider or export when suitable. Explain required data and coverage before mentioning subscription or API setup.
- Link directly to official setup, access, export or pricing documentation appropriate to the user's chosen route. If browsing is unavailable, label the link as a documented starting point whose current steps are unverified. Do not invent current prices or exact menus.
- Explain that obtaining an API key does not connect it to every AI client. Confirm that client's documented integration mechanism before offering installation instructions. Where no supported mechanism exists, use exports instead of an invented connector or terminal command.
- Credentials belong in the provider/client's secure authentication interface, never the conversation, repository, fixture, screenshot or exported report. Ask for sanitized operation outcomes, not secret values.
- New paid collection, retries that may bill, crawling, account changes, submissions and publication need their own scope and approval. A recovery message is not permission to perform them.

## Limits

Guidance makes missing prerequisites actionable; it does not make unavailable tools run, guarantee account access or certify every client. Official links can move. Check them during maintenance and disclose failed verification without bypassing access controls. For future changes, follow the [skill-authoring appendix](appendix-skill-authoring.md).
