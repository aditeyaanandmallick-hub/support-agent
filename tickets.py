import json
import os
from datetime import datetime

TICKET_FILE = "tickets.json"


def create_ticket(message, reason):
    """Save a handoff case so a human can pick it up."""
    tickets = []
    if os.path.exists(TICKET_FILE):
        try:
            with open(TICKET_FILE, "r", encoding="utf-8") as f:
                tickets = json.load(f)
        except Exception:
            tickets = []

    ticket = {
        "ticket_id": f"T{len(tickets) + 1:04d}",
        "time": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "customer_message": message,
        "reason": reason,
        "status": "open",
    }
    tickets.append(ticket)

    with open(TICKET_FILE, "w", encoding="utf-8") as f:
        json.dump(tickets, f, indent=2)

    return ticket