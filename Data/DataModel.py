from pydantic import BaseModel
from typing import List
from UserModel import UserModel


class DataModel(BaseModel):

    users: List[UserModel]
    age: int
    date: str
    file: str
    alert_text: str
    confirm_text: str
    prompt: str
    text_parent_frame: str
    text_child_frame: str
    tab: str
