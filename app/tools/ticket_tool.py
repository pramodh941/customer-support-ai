import json

TICKET_PATH = "data/tickets/tickets.json"

def fetch_ticket(ticket_id: str):
    with open(TICKET_PATH, "r") as f:
        tickets = json.load(f)

    for t in tickets:
        if t["ticket_id"] == ticket_id:
            return t

    return None