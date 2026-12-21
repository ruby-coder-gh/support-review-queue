import json
import re
import sys
from collections import Counter
from datetime import date, datetime, time
from pathlib import Path


TICKET = re.compile(r"\bSR-\d{5}\b", re.IGNORECASE)
# Only these complete request shapes are understood; everything else needs a person.
STATUS_REQUESTS = [
    r"hi,? could you share the status of \{ticket\}\? thanks\.?",
    r"ticket \{ticket\}\. please confirm the date\.?",
    r"\{ticket\} status please\.?",
    r"can you tell me when \{ticket\} is scheduled\? i need to take leave from work\.?",
    r"my service \{ticket\} - is it confirmed for tomorrow\?",
    r"hi,? \{ticket\},? any update\?",
    r"ticket \{ticket\},? when is the visit\?",
]


STATUS_SUBJECTS = {"status of my service request", "when will my service happen", "status", "service request status", "technician visit"}


def review_reason(text, matches, tickets):
    lower = text.lower()
    if re.search(r"burning|smell of burning|safe to use", lower):
        return "Urgent: appliance safety concern; needs human attention."
    if re.search(r"aadhaar|documents|attach", lower):
        return "Sensitive information or documents mentioned; review securely."
    if re.search(r"refund|returned", lower):
        return "Refund request; no refund records are available."
    if re.search(r"cancel", lower):
        return "Cancellation requested; the export cannot cancel a ticket."
    if re.search(r"rude|cash|consumer forum|third visit|leaking again", lower):
        return "Complaint or escalation needs human attention."
    if re.search(r"following up|third mail|\bagain\b|\bstill nobody\b", lower):
        return "Follow-up or unresolved issue needs human attention."
    if re.search(r"payment reminder|invoice.+overdue", lower):
        return "Supplier payment request; route to the accounts team."
    if re.search(r"partnership|customer support platform", lower):
        return "Partnership inquiry; route to the appropriate team."
    if re.search(r"book installation", lower):
        return "Installation request; a person needs to advise on booking."
    if len(matches) != 1:
        return "No single complete service ticket ID found."
    if matches[0].upper() not in tickets:
        return "Ticket not found in the export; check the ID and current records."
    return "Request needs human review; a status record alone is not enough."


def valid_schedule(record):
    try:
        date.fromisoformat(record["visit_date"])
        start, end = record["slot"].split("-")
        return time.fromisoformat(start) < time.fromisoformat(end)
    except (AttributeError, KeyError, TypeError, ValueError):
        return False


def make_queue(data):
    inbox = data["inbox"]
    export = data["open_tickets_export"]
    records = export["tickets"]
    if not isinstance(inbox, list) or not isinstance(records, list):
        raise ValueError("inbox and tickets must be lists")
    exported_at = export["exported_at"]
    try:
        timestamp = datetime.fromisoformat(exported_at)
        if timestamp.utcoffset() is None:
            raise ValueError
    except (TypeError, ValueError):
        raise ValueError("ticket export time must be ISO 8601 with a timezone") from None
    ticket_counts = Counter(record["ticket"].upper() for record in records)
    tickets = {record["ticket"].upper(): record for record in records if ticket_counts[record["ticket"].upper()] == 1}
    if len({message["id"] for message in inbox}) != len(inbox):
        raise ValueError("email IDs must be unique")

    queue = []
    for message in inbox:
        text = message["subject"] + "\n" + message["body"]
        matches = TICKET.findall(text)
        item = {"email_id": message["id"], "decision": "review", "reason": review_reason(text, matches, tickets)}
        if len(matches) == 1 and matches[0].upper() in tickets:
            ticket_id = matches[0].upper()
            record = tickets[ticket_id]
            body = TICKET.sub("{ticket}", message["body"].strip().lower())
            simple = (message["subject"].strip().lower() in STATUS_SUBJECTS
                      and any(re.fullmatch(pattern, body) for pattern in STATUS_REQUESTS))
            if simple and record.get("status") == "scheduled" and valid_schedule(record):
                item = {"email_id": message["id"], "decision": "draft", "reason": "Simple status request matched to a scheduled ticket; verify the current status before replying.", "draft": f"Hello,\n\nAccording to the service record exported at {exported_at}, {ticket_id} was scheduled for {record['visit_date']}, {record['slot']}. This information may have changed since then.\n\nThank you."}
            elif simple and record.get("status") == "awaiting_part" and record.get("visit_date") is None and record.get("slot") is None:
                item = {"email_id": message["id"], "decision": "draft", "reason": "Simple status request matched to a ticket awaiting a part; verify the current status before replying.", "draft": f"Hello,\n\nAccording to the service record exported at {exported_at}, {ticket_id} was awaiting a part, and no visit date was recorded. This information may have changed since then.\n\nThank you."}
        queue.append(item)
    return queue


def main():
    if len(sys.argv) != 2:
        raise SystemExit("Usage: python3 review_queue.py client-inbox.json")
    try:
        data = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
        queue = make_queue(data)
    except (OSError, json.JSONDecodeError, KeyError, TypeError, ValueError, AttributeError) as exc:
        raise SystemExit(f"Could not process inbox data: {exc}") from exc
    print(json.dumps(queue, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
