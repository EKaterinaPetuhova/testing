from pydantic import BaseModel
from typing import Optional, List
from yandex_project.models.trash_item_model import TrashItemModel


class TrashEmbeddedModel(BaseModel):
    items: List[TrashItemModel]
    total: Optional[int] = None
