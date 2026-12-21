# Support review queue

**[Open the visual reviewer guide (PDF)](REVIEWER_SUMMARY.pdf)** - workflow diagrams, evaluation findings, cost scenarios and a proposed monitoring plan.

A small, local Python tool that turns the supplied fictional inbox into a review queue. It suggests a draft for a small set of straightforward ticket-status requests and flags all other messages for a person. **Every draft requires review; the tool cannot send emails or update tickets.**

## Run

Requires Python 3.9 or later. No packages, API key, or network connection are needed. From this folder, run:

```sh
python3 review_queue.py client-inbox.json > review-queue.json
```

The output is a JSON list with one entry per email, identified by its source `email_id`. Each entry has a decision and reason; a `draft` is present only when a narrow rule matches. The supplied output covers all 24 messages: six draft suggestions and 18 for review.

## Test

```sh
python3 -m unittest -v
```

The two tests check all 24 sample decisions and exercise cases such as safety issues, complaints, cancellations, incomplete or multiple IDs, duplicate ticket records and missing schedule details.

## How it decides

The code looks for one complete `SR-` ticket ID and an exact match to a small set of understood English subject and body patterns. It drafts only for a uniquely matched ticket that is either scheduled with a date and slot or awaiting a part without a visit date. It uses only values in the ticket export and includes the export time. Other messages go to human review with a reason. The rules are intentionally strict and tailored to this sample; valid requests phrased differently can be flagged, and the tool does not understand arbitrary language.

The export is a snapshot from 11 December 2026 at 07:00 +05:30, earlier than every email. A reviewer must check current ticket details and verify the customer before using a draft. A ticket ID alone is not identity verification. There are no refund records or actual attachments in this file. The tool doesn't copy original bodies into the output, although both the input and queue should be handled appropriately if real data is used.

With more time, I would test the rules against more varied, human-labelled messages and measure incorrect drafts and missed opportunities before considering a live system.

## Example: one email end to end

The sample email `m05` asks for the status of `SR-40087`. The tool finds the single matching ticket, recognizes the message as a straightforward status question, and produces a draft citing the recorded visit date, time slot and export timestamp. A support agent should verify the customer's identity and the current ticket before deciding whether to use the draft.

For `m11`, the customer reports a burning smell from a microwave. The tool marks it for urgent human attention and creates no draft. Refund requests, cancellations, complaints and unrecognized requests also go to a person. The output uses email IDs so the reviewer can find the originals without copying full email bodies into the queue.

## Efficiency and limits

The sample yields a suggested draft for 6 of 24 messages (25%); all 24 still require a person to review them. This is a sample result, not a measured reduction in handling time or an estimate of production accuracy. The rules are deliberately narrow, so differently worded requests may be sent for review even when a draft would be possible.

The tool loads the JSON into memory, indexes tickets by ID, then examines each email. Its work grows roughly with the number of tickets and the total email text. We have not benchmarked it at the client's reported volume of 1,800 emails per week. A real deployment would also need current ticket data, customer verification, secure handling, review workflow, monitoring and evaluation against real, labelled examples.

The [sample dataset](https://hiring.id8devhub.com/datasets/client-inbox.json) was provided with the take-home and states that all names, numbers and tickets are invented. This repository contains no API credentials.

## Further evaluation and operational planning

- [Independent example evaluation](EVALUATION.md): 10 newly generated cases, their labels and the unchanged tool's results. The evaluation reveals both missed draft opportunities and a missed urgency label.
- [Operational plan and illustrative cost](OPERATIONS.md): the proposed human review workflow, prerequisites for a pilot at 1,800 emails per week, and a clearly stated labor-cost example.

No demo recording is included yet.
