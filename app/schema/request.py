from pydantic import BaseModel


class GenerateRequest(BaseModel):
    content: str
    role: str = "user"
