from pydantic import BaseModel
from rest_api.models.company import Company
from rest_api.models.address import Address


class UserModel(BaseModel):
    id: int
    name: str
    username: str
    email: str
    address: Address
    phone: str
    website: str
    company: Company
