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

## A realistic next step

Collect a representative labelled sample and compare agent handling with and without drafts while nothing is sent automatically. Review mistakes with the support team, particularly missed urgent cases, incorrect customer-specific details and drafts that require substantial editing. Decide whether to expand only after the team has evidence that quality is acceptable and the workflow helps.
