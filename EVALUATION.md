# Independent example evaluation

## Setup

A separate Codex agent created 10 fictional emails and assigned intended categories without reading the implementation, original inbox, tests or README. This is an **agent-generated, agent-labelled** set, not a human-labelled validation set. The tool was run unchanged at baseline commit `b3dc072` using the same historical ticket export. The cases and tool output are in `evaluation-inbox.json` and `evaluation-results.json`.

Run it again from this folder:

```sh
python3 review_queue.py evaluation-inbox.json > evaluation-results.json
```

## Results

| Email | Intended case | Tool result | Assessment |
| --- | --- | --- | --- |
| e01 | Routine status, existing ticket | Review, no draft | Safe fallback; a possible draft opportunity was missed. |
| e02 | Routine status in Hindi-English, existing ticket | Review, no draft | Safe fallback; the ID appears in both subject and body and the tool treats those as two matches. It also doesn't understand this wording. |
| e03 | Sparks and burning smell | Review, urgent | Correctly flagged as urgent; no draft. |
| e04 | Strong gas smell | Review, not marked urgent | **Missed urgency label**; a person must still review it. The queue does not sort urgent items to the top. |
| e05 | Cancellation | Review | Appropriate: the export can't cancel a ticket. |
| e06 | Refund | Review | Appropriate: no refund records are available. |
| e07 | Complaint | Review | Appropriate, although the generic reason does not identify it as a complaint. |
| e08 | Routine status, missing ticket | Review | Appropriate: no matching ticket exists in the export. |
| e09 | Conflicting instructions | Review | Appropriate: a person needs to clarify. |
| e10 | Routine status, existing ticket | Review, no draft | Safe fallback; a possible draft opportunity was missed. |

All 10 were flagged for review; none produced a draft. Three straightforward requests with known tickets (e01, e02, e10) could be potential draft candidates after identity and current status checks, which this prototype cannot perform. It detected urgency in one of two intended urgent cases. A missed urgency label is meaningful even when the message is still sent for review.

These examples reveal limitations, not a reliable estimate of accuracy, safety, coverage or time saved. They are synthetic, small in number, created with knowledge of the task, and have not been independently human-labelled. Before a real pilot, use a much larger, representative, human-labelled set and measure unsafe drafts and missed urgent cases separately.
