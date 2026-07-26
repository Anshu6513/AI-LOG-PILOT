from pydantic import BaseModel


class LogCreate(BaseModel):
    filename: str
    content: str
    status: str