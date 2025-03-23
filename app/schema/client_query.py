from pydantic import BaseModel

class ClientMessage(BaseModel):
    text: str

class ClientMessageResponse(ClientMessage):
    id: int

    class Config:
        from_attributes = True

