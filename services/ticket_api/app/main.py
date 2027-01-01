from fastapi import FastAPI, HTTPException
from app.models import Ticket, TicketCreate
from app import store

app = FastAPI()

@app.get("/health")
def health():
    return {"status":"ok"}

@app.get("/tickets/{ticket_id}", response_model=Ticket)
def get_ticket(ticket_id: int):
    if ticket_id not in store.tickets:
        raise HTTPException(status_code=404, detail="Ticket not found")
    return store.tickets[ticket_id]

@app.post("/tickets", status_code=201, response_model=Ticket)
def create_ticket(payload: TicketCreate):
    ticket = Ticket(id=store.next_id(), **payload.model_dump())
    store.tickets[ticket.id] = ticket
    return ticket

@app.get("/tickets", response_model=list[Ticket])
def list_tickets():
    return list(store.tickets.values())

@app.delete("/tickets/{ticket_id}",status_code=204)
def delete_ticket(ticket_id: int):
    if ticket_id not in store.tickets:
        raise HTTPException(status_code=404, detail="Ticket not found" )
    store.tickets.pop(ticket_id)