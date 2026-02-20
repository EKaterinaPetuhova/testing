from pydantic import BaseModel


class PostData(BaseModel):
    userId: int
    title: str
    body: str
