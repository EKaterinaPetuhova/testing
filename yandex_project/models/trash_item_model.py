from pydantic import BaseModel
from typing import Optional


class TrashItemModel(BaseModel):
    path: str
    name: str
    type: str
    size: Optional[int] = None
    mime_type: Optional[str] = None
    origin_path: Optional[str] = None
    deleted: Optional[str] = None
