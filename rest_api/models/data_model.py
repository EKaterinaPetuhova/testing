from pydantic import BaseModel
from rest_api.models.user_model import UserModel


class DataModel(BaseModel):
    valid_get_id: int
    valid_get_userId: int
    invalid_get_id: int
    get_user_by_id: int
    user: UserModel
    created_userId: int
