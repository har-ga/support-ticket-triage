from app.models import Ticket

tickets: dict[int, Ticket] = {}
_counter = {"next": 1}


def next_id() -> int :
    ticket_id = _counter["next"]
    _counter["next"] += 1
    return ticket_id

def reset() -> None:
    tickets.clear()
    _counter["next"] = 1
