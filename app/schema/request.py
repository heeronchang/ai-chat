from pydantic import BaseModel


class ChatRequest(BaseModel):
    content: str
    role: str = "user"
