from pydantic import BaseModel, Field
from yandex_project.models.trash_embedded_model import TrashEmbeddedModel


class TrashListModel(BaseModel):
    embedded: TrashEmbeddedModel = Field(alias='_embedded')
