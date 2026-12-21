# Running this as a support workflow

## What a real pilot would need

The current script is an offline prototype. It reads an invented JSON file and produces a JSON queue; it has no live inbox, authentication, ticket lookup, interface, editing, approval, sending or monitoring. For a real pilot at the client's reported 1,800 emails per week (about 257 per day on average), the team would need:

1. A secure inbox integration and access-controlled review queue, with a reliable way to find the original message and avoid processing the same email twice.
2. A current ticket lookup, recorded check time and a reliable identity/authorization check. Route ambiguous identities, stale or unavailable data and uncertain cases to a person without a draft.
3. A review screen that puts urgent cases first and shows the source status, check time, explanation and proposed draft. Agents should be able to edit, approve or reject suggestions. A human-approved action should be required before any reply is sent.
4. Security controls for personal information, retention, access, audit history and vendor data sharing, plus monitoring and a clear fallback if integrations fail.
5. A representative, human-labelled offline evaluation followed by a supervised pilot. Track unsafe drafts, missed urgent cases, agent edits and review time separately. Compare time with and without suggestions on similar cases; don't infer savings from draft coverage.

## Rough cost illustration

The current local script has **no model API or subscription charge per email** and makes no network calls. That is not a complete production cost: hardware or hosting, integrations, maintenance, storage, security and staff time still cost money. No production infrastructure has been priced or benchmarked for this project.

For an illustrative labor-only calculation, assume every email takes one minute of agent review and an all-in review cost of US$10 per hour. At 1,800 emails per week, that's 30 review hours or **US$300 per week**. The one-minute and $10 figures are assumptions, not measurements or a quote; actual time, wages and infrastructure costs must be supplied by the client. The existing prototype has not shown any reduction in that effort.

## Example cost-cutting scenarios

The potential saving comes from a human agent spending less time writing a reply when a suggestion is usable. Every email still receives human review. The following examples are **hypothetical**, not forecasts or results measured from this prototype:

- 1,800 emails per week; without the tool, each takes 60 seconds on average.
- When a draft is usable, checking identity and current ticket data, editing, and approving it together take 45 seconds; all other emails still take 60 seconds. This assumes the existing 60 seconds already includes any comparable checks.
- Agent time is valued at $10 per hour, and an imagined review system costs an additional $20 per week to operate. This is an assumption, not a priced implementation or the cost of the current offline script.
- A usable draft is one that actually saves time after checking and correction; it is not simply a draft the tool generated.

| Scenario | Emails with usable drafts | Agent hours/week | Agent time value | Extra system cost | Total illustrative cost | Change vs. manual |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Manual baseline | 0 | 30 | $300.00 | $0 | $300.00 | — |
| Tool, no usable drafts | 0 | 30 | $300.00 | $20 | $320.00 | $20.00 more |
| Tool, 25% usable drafts | 450 | 28.125 | $281.25 | $20 | $301.25 | $1.25 more |
| Tool, 50% usable drafts | 900 | 26.25 | $262.50 | $20 | $282.50 | $17.50 less |

For example, at 50% usable drafts, 900 emails each save 15 seconds: `900 × 15 ÷ 3,600 = 3.75 hours`. At $10/hour, that is $37.50 of staff time, less the assumed $20 system cost. Under these exact assumptions, about 27% of emails need usable drafts to break even. Different review times, wages or system costs change that threshold; up-front development, onboarding and potential error costs are excluded.

These are values of staff time, not guaranteed cash savings. If the same three staff work the same paid hours, the benefit may be capacity to handle more work rather than a lower payroll bill. The original sample's 6-of-24 draft rate is not a usable-draft rate, and the separate 10-example evaluation produced no drafts. Neither set measures handling time. Never trade away identity checks, current ticket verification or urgent-case handling to achieve a target saving.

## A realistic next step

Collect a representative labelled sample and compare agent handling with and without drafts while nothing is sent automatically. Review mistakes with the support team, particularly missed urgent cases, incorrect customer-specific details and drafts that require substantial editing. Decide whether to expand only after the team has evidence that quality is acceptable and the workflow helps.
