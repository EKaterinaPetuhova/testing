from pydantic import BaseModel


class ResponseInfo(BaseModel):
    userId: int
    id: int
    title: str
    body: str
