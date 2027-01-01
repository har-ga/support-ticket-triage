from pydantic import BaseModel, Field
from datetime import datetime, timezone

class TicketCreate(BaseModel):
    title: str = Field(min_length=5, max_length=120)
    description: str = Field(min_length=10)
    customer_email:str


class Ticket(TicketCreate):
    id: int
    status: str = "open"
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))