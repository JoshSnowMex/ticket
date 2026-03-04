from pydantic import BaseModel

class TicketBase(BaseModel):
    title: str
    description: str
    priority: str

class TicketCreate(TicketBase):
    pass

class TicketResponse(TicketBase):
    id: int

    class Config:
        from_attributes = True