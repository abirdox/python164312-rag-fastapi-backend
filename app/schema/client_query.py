from pydantic import BaseModel

class ClientQuery(BaseModel):
    question: str

